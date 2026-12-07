# 2026-11-11 独立复核

## R61：12466、12206、12375 的窄标准必要与仅报告

root 实际读 [12466 v1](https://arxiv.org/html/2611.12466v1) §2（L79–93）、§4.3（L348–403）、§6（L434–465）：平均成本定义/已见输出停止、fixed-before-validation 有限候选与有界总cost的epsilon、regular-response/Lipschitz/grid条件，以及B1估价.334实费.345反侧均支持限定命题。标准必要及Only通过，不采未独核的全minimax证明，不当硬cap/生产路由保证。

root 实际读 [12206 v1](https://arxiv.org/html/2611.12206v1) §2至§3.2（L38–85）：非负范数零条件只对有限D/非零分母；softmax-shift、capacity-versus-usage、四模型相关与YaRN两个native长度均劣原baseline支持局部诊断Only，拒绝原文“low rho必要”的泛化。标准必要通过。

root 实际读 [12375 v1](https://arxiv.org/html/2611.12375v1) §4（L83–95）、§5.3–5.6（L150–160）、§6/7（L217–247）：双stage magnitude/phase、proxy时长与重建/生成/causal frontier、A100/B1单帧和10秒离线分开，窄标准必要及Only通过，不外推电话SLO。三项直接同步报告，不新造Books段；本日共52必要/9低关闭/257普通必要，Books为8I/19NC/24Only/1H，非日级完成。

## R60：12521 与 12412 的标准必要及仅报告处置

root 实际读 [12521 v1](https://arxiv.org/html/2611.12521v1) §4.4/§5.1（L304–369）和 §5.10（L617–627），确认 confidence 闭式、同请求干预与 N900/450 差别、dummy/order 控制、guard operating-point 反侧成立。仅这些具体命题标准完成，不采用全 XAI 或通用因果 mask 方案。

root 实际读 [12412 v1](https://arxiv.org/html/2611.12412v1) §6.3/§7 setup 与 Table6（L330–365），确认碰撞、private 同接口、锁步定义、非 paired/attrition、Astra shared/recheck50→1 与 private0 足以支持限定的写入/再读/可见性局部实证，不证明意图或生产安全。

两项标准必要及各自具体 Only 理由通过，不需额外第三审；不作泛 NC、不写 Books。作者须同步实际候选表与 §4，支持域、代价与反侧保留。其余新笔记仍待独核，不预签。本节按 root 实际回传记录。

## R59：12305 决定性原件与下一批题摘

root 实际独开 [12305 exact-v1 PDF](https://arxiv.org/pdf/2611.12305v1)，读 §2、§3.1–3.3/4.1–4.2，确认原件为已有 atomic/human-validation/text-only filtering 的集合构建及新分项成绩，未支持新增评价机制或具名旧判断反证。批准具体贡献前关闭，保原 AB、决定性窄补读和改判理由；不得通过改分迁就工作量。作者同步 319→318、普通必要263→262，是这一项真实重判，不影响有效已审47项。

root 另实际完整读 11842、11487、09938、10238、12393、11306 六份 AB。前四准入通过：信息 matched/打乱、persona 同义对照与 collapse、同 items rubric/tie 干预、同 selected contexts recall-versus-reader 对照；保其有限人口，不预签必要证据。后又实际独开两 exact-v1 原件，读 AutoBuddy §3.1 至 §3.2 起（L115–128）及 Scrape §3.4/§4.1–4.2 起（L188–212）：AutoBuddy exact-revision 绑定/未解绑定拒建、record/rule target 与实际 workspace diff 是可核 evaluation 接口增量，准入保留、不预 Books；Scrape 同人口 P1–P8、pasted-text-versus-link 与 EP/NEP blanket-refusal 反侧明确，准入保留，仅支持所测接口，不采法律判决或主动检查的因果充分性。六项准入已完成，不再补读以证明同一准入；必要层仍按5～6标准支持域。本节由恢复作者按 root 实际审阅消息记录，不是作者自验或日级完成。

## R58：2026-11-19 恢复时的具体贡献准入校准

独立复核者 root 实际完整读取恢复作者所列十二份原始题摘，并回传如下结论；由 nov11_finish 按 root 要求记录，不是作者自验。12521、12412、12137、11873、12728 各有明确待核机制、干预或反证，保留对应标准必要域；12137 若涉及纠错只加深受影响证明。11921 有少数据 prior-versus-fit、短长 context 和推理费用的具体替代边界，可保留，不因 TabFM 或局部实验排除。12429、10840、11541、11136 四项旧排除理由成立；12042 的局部 4 分关闭可保留。

12305 的完整题摘只有新集合、五 gate 设计声明与分项成绩，尚未显示新评价机制或具名旧结论反证。仅定点补读决定准入的一处方法/实验；若仍只有上述信息，则作候选分母前关闭，不能因 benchmark/gates 自动保留。旧未审中共享“新 benchmark/分轴即可准入”理由的集合做局部校准，不重开已审 47 项、不推倒全部 319 项。完整样本与增量链见 CALIBRATION.md 恢复节；本节不是新增必要证据、Books 或日级验收通过。

复核者：root（非日报作者）；作者：nov11_daily_author。仅处理2026-11-10北京时间自然日，周三不生成Weekly；历史补查保持暂停。本记录不是完成证明，尚未完成的普通工作继续推进。

## R1：启动、窗口与来源职责

已重读AGENTS、统一Prompt、研究合同、Report合同、每日来源分组与arXiv主题、ROADMAP及State顶部相关路由。当前采用V3；5～6分为标准必要审阅，具体差额、纠错或重要修订只加深受影响命题，不据低分直接采用，也不为Books制造缺口。宽列表只作主题查漏，不转为整类逐项关闭队列。

root实际打开官方`https://arxiv.org/list/cs.CL/recent?show=2000`，当前首批为Tue, 10 Nov 2026（207条，含cross/replacement）；这只能支持该公开批次导航，不是207篇已准入、已读摘要或已证实贡献。官方Anthropic Research与OpenAI Research可读，后者featured卡不代替Research index时间序发现。具体材料仍须题摘贡献与事件身份核验；不使用90天catchup替代本窗历史定位。

作者独立执行本日发现、筛选和报告，root负责非作者校准、证据与实际Books写后复核。Hunyuan既有CUA Stop未解除，不重试受限会话或另换路径规避；保留具体外部缺口，不授零发布或全源覆盖。没有由昨日的候选数量、采用比例或旧报告标签推定本日结果。当前尚未作准入、Books或日级验收。

## R2：范围校准实例与PENSA标准必要域

root实际打开官方cs.DC/cs.AR/cs.LG的new列表，均为Tuesday10November2026。完整题摘实例：09928 MAGE只提出EEG多尺度表示和领域指标，不能因“foundation model”词准入；10055 HeteroTask处理固定DAG的通用CPU/GPU应用，题摘没有大模型训练/推理的具体增量，系统类比不足以入选。此为范围/贡献校准，不声称已经关闭所有列表条目。

10648 PENSA的完整题摘明确改变ternary LLM的数据交付/归约和pipeline选择，拟入选理由成立。root实际读[精确v1](https://arxiv.org/html/2611.10648v1)§2–3：两TGEMM按输出行合作，并非各跑一序列；两slot只在不同persistent unit间交错，独立KV/token状态。base3 payload解码直接选符号并分层整数归约，非全模型1.6bit。BF16词表投影仍占大量传输；context增长又引入attention压力。实测仅Alveo U50/BitNet2B4T对指定Xeon，同模型不等同质量无损，公开任务分数有下降；跨模型FPGA表不可直接排名。标准必要层保这些局部取舍，不默认读完整附录或签通用GPU胜负/SLO/生产资格。Books最终决定仍须作者比较具体owner；本记录不预授权写入或强造gap。

## R3：首批12份完整题摘独立准入校准

root实际读CALIBRATION_AB.json十二份完整题摘及CALIBRATION.md逐项增量链，并对照当前官方本日列表身份。九项拟入选12872/12634/12763/12127/12362/10648/12832/12587/11739理由通过：分别为memory召回与证据形态、二阶量化预测失效与数值域、token级噪声权重、recurrent rounding的长生成反侧、dispatch GPU释放/网络progress分责、原生ternary执行、等loss的长尾曝光成本、turn级history信用和lazy cache的真实byte ownership。它们进入必要证据核验，不等于摘要结论成立或已获得Books采用权；11739的“impossibility”和“hard bound”须按实际假设核，不按标题签普遍保证。

三个排除理由通过。09928/10055按R2具体范围判据；12709不是因医学词或缺大规模实验排除，而是该题摘只支持PHI detector组合的具体operating points和该任务自验失败，没有提出当前通用模型/系统机制的独立变化；不外推其自验损失为通用LLM可靠性定律。原始题摘与排除理由保留；后有不同的主线机制证据只重开相应项。以上九正三反是首批具名校准，不称剩余导航已审、也不以此设置保留率或要求全目录逐项补摘要。未受影响主题可继续同一标准，5～6仍标准必要域。

## R4：两项root标准必要证据，交作者具体处置

- [12634精确v1](https://arxiv.org/html/2611.12634v1)：实际读§2–3、4–6的关键对照、7–9、10–12。预测是采样continuation的Fisher近似，不是通用质量界；对角丢tensor内对齐误差、heavy tail与bf16后向污染是不同失败。32B局部定位含posthoc，MoE预注册因dense control失败而inconclusive，不升为已证普遍routing定律。单独tensor复核也未全过trimmed门。band来自既有dense配置外包络，不是统计置信区间；新Mistral没触发flag，对角也进band。GH200/256–512校准序列、512输入/256输出/并发32下吞吐拟合的10%门连简单uniform预测也会过，不能用0.4%声称普遍预测精度。实际格式分配须遵守engine fused layer，校准选择需独立验证；FP32仅排一类数值污染，不解决其他误差。必要域足，不遍历全ledger或声称复现。
- [12127精确v1](https://arxiv.org/html/2611.12127v1)：实际读§2–9及11直接限制。SGLang0.5.21/八RTX PRO6000、六hybrid模型、590数学题及两模型175代码题，weights/activations固定而变recurrent缓存舍入。多数单seed；FP32/bf16容量不同，仅具名控制排除部分混杂。128K从头重采样不是续同一轨迹，仍不完不等数学无限不终止；Qwen循环与Nemotron长但完成分开。SR只decode、prefill仍RTN；普通Philox GDN实现明显慢，hash无额外慢只核Qwen3.5，不能普遍宣同速。Nemotron3仍有未解释长度shift，head band定位限一谱系；teacher-forced KL与closed-loop排序不等价。finished-only质量有选择偏差。必要域足，不据一段安静积分器说明声称完全解释全部head或通用SR修复。

上述为必要原件核验，不是作者亲读声明、Books采用授权或实验复现。作者可复用其边界，不重复Methods；若提出实际未覆盖的长期命题，再定点比较owner与相邻正文。

## R5：机构三项准入范围校准

root实际打开INSTITUTION_SCAN所列Google三原公告，均明确Nov10，并读其核心说明与实际安全评价段。AlphaProof Code以不可信生成证明与可信命题/核查边界为拟核机制，不因Signal应用名或营销“首次”准入；technical PDF的heldout comparator及假设尚须必要核验。Robotics2.5仅可继续核本次物理steering与ASIMOV-Jailbreak新测量，具体算法未披露，不能把两条安全轴作为原文新发明或把工业pilot/语言拒答率签物理安全。Carbon为本日public availability与新安全评价/访问条件事件，不重算十月同模型首次发布；轨迹、单次attempt与固定benchmark人口不同，实际报告另承认某些攻击分布仍有缺口。三个限定准入理由通过，非按版本、机构名或榜首数字倒推分数；必要域围绕对应新命题与实际安全/发布变化，不展开科学应用、/swarm演示或整套历史model card。尚不授Books采用或完整源覆盖。

## R6：Google两份精确技术材料的必要影响域

官方PDF经普通urllib恢复成功，非访问终态；未修改浏览器限制。这里只审所列实际页，不称全文或完整密码学证明已核。

- [AlphaProof Code技术稿](https://deepmind.google/documents/36/Formal_Verification_of_Signal_4.pdf)，57页、888318bytes，首标Nov10；实读PDF pp1–6、9–11、24–27。heldout baseline不只核theorem文字，还比较传递依赖定义与允许axiom；受控amendment可以改变baseline，须有反例/必要性、非弱化和人或既定policy批准，非永远冻结初稿。spec正确性仍可信域，Lean不证明其符合人类意图；证明仅覆盖限定AArch64/CLI与hook contracts，keygen、group和其他执行环境不自动覆盖。两历史bug的disproof是symbolic，不是所有computational安全结论已被反证测试；脚本、符号抽取、semantics与crypto假设仍需信任。数百万行proof不等全软件零bug，40–80agent/数天非普遍经济性证明。拟采用命题限“固定获准语义的传递依赖+受控修订”，不核全57页。
- [Carbon安全报告](https://storage.googleapis.com/deepmind-media/gemini/gemini_4_carbon_safety_report.pdf)，94页、7351721bytes；实读PDF pp1–3目录、11、22、25–28、70–71、82–87的必要域。trusted cyber access与public mitigations分开；QSR、跨attempt目标OSR及adaptive trajectory人口不同，不能从低单次率推出整预算零风险。18rollout/最多40外层与300内turn的限定实验，0.8%单attempt对应27.8%累计rollout，GraySwan25目标/每目标200attempt为2.17%QSR/40%OSR；人工无新universal不等无任务specific breach。375task×3 honesty有植入问题，不能外推现实全局诚实率。五IPI suite各有攻击入口/预算/CoT可见性；RAG40attempt饱和仍可被更多尝试攻破，coding survival较Argon略低，不能宣传全面安全提升或0%保证。报告只支持这些评价与访问边界，不披露完整防御算法/训练机制。

两项必要域已完成，交作者具体Books比较；不因本记录强制加深其他5～6分材料或给新机制记功。图中未文本披露的精确柱值未另作视觉读数，不补造数字。

## R7：CL第二批理由的定点诊断，未作全批准入

root实际读CL_SCREENING及CL_TOPIC_AB中12820/12429/11812/11573/11249/10840/10740/10224/10123/09942十份完整题摘。11573模态信息可读与使用、11249目标切换下表示层序、11812固定extractor与policy case独立更新、10123可读/行为影响与自报分离、09942读证据及不确定写归因有具体可核主线增量；不因单领域、小模型或负面结果本身排除。

四项当前准入理由不足：10224把既有多阶段适配/replay及“已审计生成评测”声明当新机制；10840局部diagnose→locate→fix组合尚未提出区别既有方案的长期条件；12429以stage-wise研究产物相似度和恢复失败代替具体系统评价盲区；10740以新任务执行错误及“真实执行比proxy”概括代替具体proxy失效机制。已交作者按完整题摘重判；若确有决定准入的含糊事实，仅定点补读该位置，不默认全篇审阅。12820的planted omission反侧还需区分一般缺失信息不可见性与本文实际增量，不先签评价方案改写。

这是具名误收风险，不以115/128比例判错或给全部拟准入背书。作者只重查同类“新场景/模块组合/有对照即等于长期机制”受影响理由，保留原题摘与具体closure；其他通过层继续，不推倒R3–6有效证据。当前候选未冻结，普通工作仍在执行。

## R8：Release Sooner标准必要证据

实际读[12362精确v1 PDF](https://arxiv.org/pdf/2611.12362v1)§II–III、IV-C关键结果及V限制。offload缩短GPU占用不等网络已完成；覆盖计算ready得晚时提前释放也不提前开工。Free Flow用绝对sequence标记逐slot ready，host只推进连续前缀，依赖CPU及时progress；GPI由NIC消费descriptor，MC压一次fanout描述，两者仍遵守payload先于提交、传输先于远端signal。人工wait不再现GEMM争用。

Qwen3-30B-A3B/BF16、GB300-CX8、vLLM/NCCL研究fork、2P2D/16GPU、nominal128输入与128–2048输出、并发128–1000的median TPOT结果只比较完整backend，不能把全收益归dispatch单项。DeepEP是基于1.2.1的GIN integration fork，非upstream NVSHMEM或V2。并发1非DBO、32–64混split/unsplit及eager惩罚不当transport证据；无DBO/多CUDAstream/CPU或PCIe饱和仍未测。数值输出检查为有限相似门，不是任意输入严格等价，未运行代码或复现。图截图未成功，未根据像素补数字；必要文本与公式足以支持上述边界，不遍历所有shape网格或旧版DeepEP。

## R9：12587具名早公开去重，停止重复Methods

root打开当前[12587精确v1 HTML](https://arxiv.org/html/2611.12587v1)后，作者行脚注明确说明它是2608.05987v1的单环境重写缩编，ALFWorld结果复用旧稿。随即停止后续Methods，定点打开[旧ID精确v1事件页](https://arxiv.org/abs/2608.05987v1)：2026-08-06提交记录，完整摘要已陈述同一turn-level loggap聚合、递归logodds belief、critic-free与相同89.1% ALFWorld结果。这里仅核早材料身份，不据提交时刻伪造旧公开自然日，也不比较两份全文或重跑八月。

R3原先只基于完整题摘给出的潜在贡献校准不再等于本窗新事件准入。现有具名首公开主张应撤回，保原始筛选与本次去重理由；没有明确新增重要命题，不按新ID重复评分、重复审阅或新增Books。它不是因工作量/低分删除，亦非材料访问受阻。是否存在不同的后续实质修订，只在当前原件出现具体新事实时定点判断，不为假想变化追加旧新版对照队列。

## R10：十五份CL完整题摘的具体准入复核

root实际读12864/12856/12791/12628/12538/12501/12464/12311/12240/12068/12012/11994/11987/11901/11838完整题摘。除12311需一处具体机制确认外，十四项潜在贡献理由通过：probit迁移与trainable位置、固定executor的编排干预、跨空间编码联合搜索、fertility/likelihood与生成读数失配、内容匹配patching、固定文本/时间的TTS分组反转、独立phrase draft unit、MoE压缩的output-contract失败、记录不变的memory索引维护、含噪最差域预算控制、harness增益由信息供给解释、匹配模态替换反侧、token选择性长度惩罚和ambiguity子空间校准。这些是具体替代选择或反证，不是因模型/Agent标签或存在统计检验而准入；局部条件仍待必要原件核。

12311 MNN-Pocket摘要同时堆架构/数据/多阶段训练/engine，不能仅依pipeline完整与吞吐数字准入。只定点确认“hardware-aware architecture/dependency-aware vocabulary pruning”实际改变何种依赖或执行约束；若仍只有组合与公布产物，贡献前关闭，不默认把未知细节展开成整份技术报告审阅。

已收到作者按R7重判十项并保留closure的反馈；这不等于root已审其余全部105项。后续继续按具体受影响集合检查，不用保留率否定上述十四项，也不以局部校准为整日或Books验收。

## R11：首批六项Books实际比较与四处窄PRE

root实际读BOOKS_BATCH1_PRE全部拟正文，Ch49低bit FPGA段170–194、recurrent写回与静态校准完整两肩、二阶敏感度段2116–2142，Ch52 NIXL→跨rank两肩、Ch81 evaluator列表→metric query两肩，以及Ch72 run-centric完整1424–1486；另读48/50、51/53、80/82、71/73的具体主责与交接。PENSA的已有覆盖只限表示与完整consumer执行计划，Carbon只限run身份/预算/人口与安全裁决分责；两个具体NC成立，不声称已有正文包含新论文所有实现或数据。

12127同宽舍入的闭环验收、12634绝对Fisher screen的三类失效及band资格、AlphaProof获准命题传递依赖/axiom与受控修订，三处完整PRE与必要原件、现有owner的差额相符，可以由唯一作者按拟位置窄写，不删旧正文。Ch52的dispatch分责可以承接transport不拥有服务ready的段落，但第一段必须限定本文的单compute-stream DBO：send/receive与两个microbatch共用该stream，send返回允许独立计算继续。不得泛化成任意DBO只要send占若干SM就必阻塞全部GPU；研究未比较多stream方案。限定后保留后文研究fork、完整backend与资源争用边界，可以窄写，不将NIXL宣成NCCL-EP实现。

本次协调Ch49两位置、Ch52一位置、Ch81一位置，仅四项指定内容和必要来源注；其他位置不受授权。实际写入后root仍核新增与完整两肩，不把PRE通过计作已整合或日级完成。无新增来源/Methods或无关章节修改要求。

## R12：首批四命题实际POST通过

root实际读回Ch49:1552–1564与2140–2153、Ch52:163–178、Ch81:538–551及三个本人来源注。四项新增均与R11获批完整PRE一致；Ch52已精确限定同一compute stream的调度边界，不推所有SM或多stream，旧NIXL→Ch36分责与跨rank标题保留。另三处完整原两肩保留，没有把新结果覆盖旧buffer/static calibration、局部敏感度或可执行spec/evidence query论证。限定diffcheck通过；只核这四命题与直接邻接，不宣整个章节均无其他旧问题。

四项真实整合落三个owner（Ch49两项、Ch52、Ch81），实际POST通过并释放窄写位置。作者可据此同步报告及来源注的既成状态，不重Methods/POST。PENSA与Carbon继续具体NC；其他普通发现、日期、必要证据及日级验收未完成。

## R13：两项标准必要域，不扩大附件审阅

- [12464精确v1](https://arxiv.org/html/2611.12464v1)：实读§1–3方法/固定基线、§4具体词表构造与限制相关段、§5。独立phrase词表展开成target tokens后逐token argmax核查，限greedy及浮点tie，不授随机sampling保持或已核实现/cache。所谓phrase多数是LaTeX/格式片段，不是所有通用语言短语；数学训练与chat迁移分报。A5000/FP16/batch1/温度0/2048cap、50/50/40prompt、单seed/noCI，库版本与run drift未完全分离；两个head都未胜EAGLE3 tree60。best N按各集选择、训练词表与target的覆盖成本不忽略。pretokenizer说明只限所测目标，不据此断言所有BPE不能跨空白。在线词表增长无frozen control，不能称端侧自适应已完成。标准必要域完成，其他期望实验不扩为本日待办。
- [12240精确v1](https://arxiv.org/html/2611.12240v1)：实读§3–4、5.1–5.4及6–8关键结果/反侧。同校准、保topk、删除专家与合并成中心是两条变更；REAM为作者port且有已述差异，不能宣原实现普遍劣势。两模型/五私有任务各2000row、一次压缩、paired tests/多重校正只反映这些row，不含重校准seed方差。references与部分judge同源；email放宽gate改变基线但两口径均报。gate×过门均分的损失分解是该评分恒等式，不是“内容全没损”或因果机制证明；未测serving内存/时延/吞吐，不采25%普遍安全阈值。品牌人口全正例、prompt英文opener及English-heavy calibration都有选择/混杂；没有用定向补充全部appendix或私有数据来阻塞可支持的有限比较。

两项交作者具体Books处置，不强制I，不把实际未公开实现或未复现说成已核。没有检查无关历史版本。

## R14：PORT标准必要域与具体理论边界

实际读[12763精确v1 HTML](https://arxiv.org/html/2611.12763v1)§2–5相关方法/结果、C.1–2评价口径及E限制；未展开完整证明或代码。逐token的batch百分位差参与偏好目标，不是校准的噪声后验；理论的交换不变性、期望归一化和充分条件，不能直接移给有向CDF差且明确不归一化的实践方案。Figure1 caption正指数与Eq10负指数不一致，保留此原件差异，不擅改成已核可执行配方，也不称实践已获普遍无偏保证。

LLaMA2-7B/Qwen3-4B、16pair batch、验证集选超参；AlpacaFarm三seed的RM是代理。PKU评价固定100prompt且每prompt一次，GPT对调后排除tie/不一致，winrate是条件分母，不等全样本质量或全面安全。小batch实验用Qwen2.5-0.5B，不跨模型外推；无需额外backward不等零计算成本。上述支持与直接反侧已够，交作者窄Books判断；不以本地公式/理论映射问题强制核所有附录，也不把整篇已否定或访问受阻。

## R15：HiVe具体NC及OTHER首40准入校准

实际读NECESSARY_BATCH2、Ch77关联回忆430–455与raw/derived可见性775–807，定点复查[HiVe精确原件](https://arxiv.org/html/2611.12872v1)§3与4.4。既有正文确实承载有界图扩展、证据组装、按query切换多模态派生视图及raw回读；新selector的局部实现不必另造知识缺口。去vertical同时收窄为summary，不能据此断言匹配表示与预算下的selector因果优越；具体NC通过，不代表全部新实验已在书中或整日完成。

另实际读OTHER_MODEL_SYSTEM_AB前40完整题摘并对照OTHER_SCREENING。新训练primitive、gate表达分离、反证、受限理论与负面结果不因小模型或局部任务本身排除。12186 NearFormer当前仅图任务的固定NN支撑与通用attention类比不足以成立主线准入，已要求具名重判，不签现有Y；其余现有Y的潜在增量可继续核，日期/notice/证据尚未通过。12732、11499、11365维持一处决定准入事实的P，不当已入选Methods队列。两N有具体范围理由，本轮不把首40校准称全部129已处理，也不按保留率定性。

## R16：CL贡献层扩查与FP4窄差额

实际读CL_TOPIC_AB第22–128项完整题摘（外层截断的10369–10170及10141已单独恢复），结合R7/R10覆盖上段全部现有拟准入项；明确排除项按模块组合、领域应用、科学/社会模拟和缺少具体混杂理由抽检，未逐项复读每个N或所有附件。这是贡献层，不是日期、notice或必要Methods的完成证明。

10977 DM-Call尚不能以schema+独立decision verifier+累计feedback的组合及对direct-generation提分准入，已要求按AB具名重判，不能把合成的state/control词替代新增机制。其余当前拟准入的具体反证/替代设计可继续核；例如11724的受测消息干预不先授完整解释，10123不把注入pain方向当主观体验，11079不把reconstruction改进当task因果，10030不把模拟复刻证明所有真实incident因果。不同对照、原文限制与负面结果保留。12820仍仅受限检测召回，不扩为泛化的缺失知识可知保证。

另实际读FP4必要记录、Ch28低精度完整局部论证与27/29交接，定点打开[12832精确v1](https://arxiv.org/html/2611.12832v1)§4 token/loss/readout和§10限制。现有正文区分算子误差与到达loss，确缺事实曝光到recall这个质量切片；差额成立。拟采用仅“平均loss不能独自验收局部知识获得”，保留合成事实、小模型、模拟GEMM及自然语料BF16-readout区间跨1，不授生产scale倍率或完整Adam成因。作者提交窄PRE后才核写位；本记录不是已经整合。

## R17：Robotics 2.5的标准必要域

实际读[Nov10官方Blog](https://deepmind.google/blog/gemini-robotics-2-5-accelerates-real-world-physical-intelligence/)与其直链[ASIMOV公开card](https://huggingface.co/datasets/google/asimov_agentic)§5，不读取受门槛保护的数据文件或运行代码。GR2.5动作模型的物理guidance和Argon高层agent的jailbreak评价是不同对象，工业pilot成功也不是安全率。Blog披露推理时guidance但未披露算法；card列paired harmful/benign及多turn simulated inspection、工具检查+judge，不证明真实物理执行安全或无限攻击预算。当前card不是Blog原始实验的锁定commit，不据它补造该99.5%结果的精确分母、所有run配置或独立评估。

完整Argon安全PDF直链返回过大，但本次有限发布/评价说明不依赖读取其无关章节，不能将可支持内容说成全受阻，也不扩为全报告恢复。可限定为仅报告的新测量与未披露机制；若拟改Books则先指出具体差额，不因release或headline强造缺口。原件明确工业pilot为96%，不能误写99%或把不同测试合并；本记录不采用其性能数字作通用结论。

## R18：第二批两项完整PRE通过

实际读BOOKS_BATCH2_PRE完整四段及Ch28实际前后肩、Ch61完整Readiness到reconciliation交接，并定点读Ch27/29、Ch60/62主责。12832仅补平均loss与受控事实曝光的不同质量目标，既有逐路径/SNR论证保留；拟文已保小模型/仿真、已见模板及lossmatched改变参考阶段的限制，不写固定倍率，PRE通过。

11739实际读必要记录、[精确v1](https://arxiv.org/html/2611.11739v1)III–IV机制、V关键对照与VIII直接限制。caller交付与cache持久化分离，fetch错误不被吞；advisory index只选对象，真实usage/丢记录估计/重扫另决定压力，非普遍instant hardcap。样本反例不是任何Kubernetes未来接口的不可能定理，SOCI/Nydus静态比较不作实测；headroom与未测到达速率、单node budget非租户隔离均保。拟文确补现有“可见压力/恢复”之后的actuator与data-path修正，未覆盖旧失败或将研究fork当upstream默认。PRE通过。

唯一作者可仅写Ch28/Ch61上述四段与本人来源注；写后仍核正文及原两肩，尚不计已整合。无其他owner写入授权，不要求无关附录或重新Methods。

## R19：OTHER后续题摘与已落前80校准

root已实际读OTHER_MODEL_SYSTEM_AB第41–129项完整题摘，未把宽导航变成全文队列；对照已落OTHER_SCREENING前80。10705的taxonomy与一般难度差异、10691新构造连续系统的attention数学类比、10305常规过程奖励模块组合、09934暂停的自主科学路线，四个N与具体原AB相符。12186先前N和CL10977作者改N亦复用，不再为这些负面开Methods。其余前80的潜在贡献可继续日期/notice与相应证据层，不把AB有理论/数字自动算已证明。

后49原AB已读不等筛选记录已冻结：例如11899是一般read-write接口随机测试定理，未自动建立本项目关系；10891市场forecasting的相关性与10824专用RTL常规训练组合不可仅按LLM词收；11509文字经验加固定test的pipeline也不因相对direct-control提分自动收。作者仍需分别落实际理由；反向地，11894已知好instruction的窄权重修复、11780误差相关性影响planner、10684adapter provenance混杂和10063claim-contract消融确有具体潜在增量，不因局部任务排除。本记录不授全部129日期/Methods或任何新Books写位。

## R20：Ch28与Ch61实际POST通过

实际读回Ch28:1570–1594及末注2977、Ch61:101–125及末注221。两项四段与R18完整PRE一致，前后原文仍在；Ch28从逐路径token-to-target接入质量目标再回算子SNR，Ch61从可见性/owner接入回收与持久化分责再交reconciliation，未用新方案覆盖旧条件或泛化保证。实际POST通过，释放这两处窄位；本日真实I为六项/五owner，不据此宣整体已完成。其他普通证据、来源与日级验收仍继续。

## R21：12538官方new日期直接闭合

实际打开[cs.CL官方new列表](https://arxiv.org/list/cs.CL/new)，header为Tuesday, 10 November 2026，New submissions为127项，12538是该组第113项，身份/题名与精确v1相符，不在crosslist或replacement组。因此用直接官方新稿公告支持Nov10；先前只有Nov5晚提交到Nov10 DOI登记的组合会跨日，不能单独闭合，但无需在取得直接依据后继续追精确时刻或其他旧版。该问题已解决，不缩候选池、不重开旧日报；本记录只核这一个异常身份，不把整类列表当新候选分母。

## R22：四项决定准入事实与OTHER余49理由

实际读ONE_CORE_GATE及原件具名位置：MNN §2.3确保selected BPE完整merge依赖/byte fallback和ID重映，不收整份recipe；JoMoHa §4.1固定h2的四格与nested-key错误确实区分执行不兼容与solver本身退步；Sigma §5.7相同multi-step base的单项/联合contrastive差额足够构成局部待核条件，不授权S-information全局最优；MG §3.1的跨prompt漂移说明输出与内部层不能共享同一静态复用判断。四项可按最小命题进入相应证据判断，不将此一次core定位当全部Methods完成。MNN借用的成熟BPE原则不能计为高Design Delta，部署整体数字也不是该剪枝的独立因果证据。

OTHER末49已落理由与R19实际完整AB逐项对照；11899/10891/10824/11509四N及04408旧公开去重合理，其他现有Y保潜在贡献而非先证实。全部129的贡献层至此覆盖，notice/日期及该评分要求的证据仍要逐项处理；两套AB与首批同家族去重，不把原始量当最终分母。无新Books写位。

## R23：Meta目录的有界恢复及限制

实际打开官方Research仍0可读行、旧publications提示不可用；从Blog官方Publications链接到results目录，web一次timeout，普通GET成功200/292449chars但只有动态壳。按该原件noscript跳转正常读取200/276839chars，前段Nov4→Oct20→Oct19→Oct14后混2019条；官方Blog267行也混Apr/Jul。限定Nov10的两次site检索仅回旧混排目录，无可采用当窗事件。作者另已读下一页并保停止点，可复用；不再全站/历年枚举或猜私有API。

这恢复了真实官方入口，不证明目录已按日期穷尽；日级论文发现仍是受限覆盖，应单列缺口和“可核日期的官方日目录/具体窗内原件到达”重开条件，不拿空Research或搜索无结果授零命中、无遗漏或正面Books。原始入口技术限制不阻塞已有独立有效材料的继续处理；本记录没有解除Hunyuan既有CUA Stop，也未尝试该受限会话。

## R24：四个具名正式发表身份，不扩Methods

- 11967：当前arXiv journal-ref触发定点核。IEEE DOI `10.1109/ICASSP55912.2026.11461754`的[Crossref登记](https://api.crossref.org/works/10.1109/ICASSP55912.2026.11461754)同题/四作者，publisher-supplied published-print为`2026-05-03`；[官方ICASSP Paper14979](https://www.cmsworkshops.com/ICASSP2026/view_paper.php?PaperNum=14979&bare=1)同作者/题名并列May5报告。不是Nov10新家族；没有具名重要新命题不重评分或恢复五月，登记created不是这里的正文日期依据。
- 11365：正常GET恢复[Eurographics官方原页](https://diglib.eg.org/handle/10.2312/pg20261030)，redirect至item `fd588bbf-0ac6-4910-b075-280853d41adb`，HTTP200/487737chars；同题/三作者、摘要和PDF链接。嵌入repository metadata的`dc.date.available=2026-09-17T13:21:02Z`。DataCite同DOI `10.2312/pg.20261030` findable，registered`2026-10-15T17:20:27Z`、Issued仅2026。这里以官方已可用记录为早正文信号，不将登记或搜索的“10个月前”当公开日；Nov10的arXiv上架不重计机制或恢复九月，未见具体重要新差额则关闭本窗新贡献。
- 10175：精确DOI `10.1016/j.array.2026.101399`的[Crossref记录](https://api.crossref.org/works/10.1016/j.array.2026.101399)同题/作者；created`2026-10-30T08:00:01Z`只为登记，published-print是`2026-12`、无published-online。Elsevier linkinghub仅redirect壳，正式页403、公开article API401。因此不能以created推出早正文，也不能无视作者“published article同内容”线索直接授Nov10全球首公开。具体外部保留：需publisher Available-online日期及对应公开正文关系，现不用于本窗新候选/Books；不申请密钥、不重开十月。
- 11752：精确arXiv Comments给[OpenReview `UGIcayxHMI`](https://openreview.net/forum?id=UGIcayxHMI)，不是搜索镜像OCR的另一ID。网页verification challenge，API2及旧公开notes接口403；现有“Published TMLR November2026”不能限定Nov10。保留必要日期/对应版本缺口，不因title可搜就采用；取得官方forum首公开记录或可核同版本公开日期后定点恢复。未自动处理验证码、登录或遍历旧稿。

四项只有身份/日期判断；搜索镜像、ResearchGate、社交帖仅发现DOI/原入口，未用作技术或首次日期正证。尚可处理的其余材料继续，不把整个日的普通工作改称外部受阻。

## R25：55条AI/Agent补检贡献层

实际读AI_AGENT_SUP_AB全部55完整题摘并逐项对照AI_AGENT_SUP_SCREENING。入口是本窗既定AI/Agent主题和含糊标题的收尾，不把全分类扩为Methods队列。现有Y都有具名待核命题，允许继续；12122/12120仍只一处决定准入事实，不先签已入选。领域/社会/临床应用不是自动Y或N：10601控制长度后的派生内容污染、10502提取误差与源事实discordance不同target、12728终端reward下的程序退化有具体反侧；11111只限soft/hard输出handoff的条件效率，不把借用的概率/校正原则给高Design Delta或对所有消费者宣软分布更好。

代表性N均实际读AB：11897人类消费者模拟、10909不同model的probe/输出差异、11541常规checker组合、12128未计prompt/tool的碳下界、11975常规多保真搜索、11929/11560一般文本memory组合、11659/10501定义性框架、11064游戏pipeline、10844综述书、10657统一RAG叙事、10412新bench分轴。其理由不依参数大小、结果正负或论文长短；没有为清这些N读全文。10453真实workspace复制语义、11319逐query近似资格、11840相同可见历史的证据不充分构造则有直接主线潜在贡献。日期/notice与评分要求的证据还未完成，本轮不是日级验收。

## R26：补检两P的决定事实

实际读ONE_CORE_GATE新增两节并定点打开精确v1：12122原文确有tool batching减少steps却增new input/最终计费的反侧，支持把少turn与真实context成本分开，不按平台abstraction和35%headline准入；未因此遍历其长附录。12120 III-C Eq4–5明确observable signature、独立正负例接受后训练parent、leaf/ancestor gate及共存，而非仅把LLM反思当已学知识。两项限定增量准入可继续，不授通用省费或最优知识增长，不把准入定位当完成评价/Books。

## R27：三项cache材料的标准必要域

root实际打开精确v1，按6分标准核核心机制、关键对照及直接限制，不遍历全部附件；不是新增Books写位或全日验收。

- [11761 BridgeKV](https://arxiv.org/pdf/2611.11761v1)：HTML404，改读PDF正文§3–4及G限制。共享tokenizer的一大一小anchor；按相对层深选局部窗口、分别混合K/V，LayerNorm后线性加残差非线性映射；source key去RoPE后转换再施target RoPE。先拟合target cache，再使小decoder预测靠近大prefill模型，和只重建接收模型不同。每请求只翻译prompt一次，大模型产首token、小模型续写本身cache；不是投机验证或大模型分布保证。六对/五任务按验证集选配置；参数匹配LoRA baseline；12/30只第一阶段、decoder与baseline同权重，其余有额外任务适配，不能把所有质量差额都归因单一cache映射。真实速度只授单A40/bf16/Transformers/batch1、三warmup后二十次median；1K输入/256输出的2.96s vs8.83s为局部测量。33.86×/27.5×是Splitwise式离散仿真，不是70B实机；主仿真200请求、1K入/1K出、指数到达2/s，链路100/50GB/s及重叠尾层模型、TDP比例估能。每模型对且每数据集训练一个mapper、共享tokenizer、一次handoff限制保留，未复现代码或服务集群。
- [11299 EASE-KV](https://arxiv.org/html/2611.11299v1)：实际§3–6、§8。固定包含证据的检索候选与冻结backbone，把编码关系保存、固定KV下的attention allocation、监督可区分性分开。block-diagonal与causal固定布局/位置只改跨fact可见性；独立编码另改布局，不能作同等因果对照。按memory加scalar bias可不重写KV；oracle证据±2、手工recency及测试query outcome search是诊断而非部署策略。Qwen2.5-7B主试、Llama8B/Gemma12B复核编码，greedy和judge固定；文本对照不是同成本baseline。LongMemEval31.2→38.4仅诊断allocation，仍低于text51.6；reward contrast53→73.6不等accuracy/泛化。held-out弱参照48→52.5，但强oracle75上warm-neutral75.5/from-scratch73.5、search-distill66.5/74，不证明学习控制普遍胜出。session比turn保存关系但降低复用粒度；未共同优化retriever、不证明最优bias或普适故障归因。本次不采用延迟/硬件/SLO数字，不因未读全附录声称全量审计。
- [12062 Hybrid cache translation](https://arxiv.org/html/2611.12062v1)：实际§2–4、§6、§8、§11。GQA/MLA按token映射，recurrent matrix必须同geometry copy加闭式双线性校正或沿target recurrence replay；后者O(n)、前者对长度O(1)，不是所有cache都能逐token线性翻译。MLA精确recall还需layer0 codebook解token再喂target embedding，反向无layer0 MLA时显式传ID。segment-wise只翻一次各新增段，recurrent状态另catch-up；整史反复翻译的损失累积是具体反侧。prefix训练≤8K，同tokenizer；RTX PRO6000/Transformers一或两卡，greedy/reasoning off，主forward三seed、reverse full sets及多turn单seed，63/64 held-out KL；任务300CoQA/300ARC/100 judge/小样本needle。native-level是区间含0/未检出差异，非等价证明；Pair A forward ARC/聊天仍落后，post-RoPE→NoPE的engine-native映射超8K失效，Qwen reverse有6%拒答行为迁移。不得以KL低宣安全策略保真、以两个marker宣普适泄漏；300B+及DSA-on-MLA/DeepSeekV4压缩缓存未实测，速度不是生产engine。只接受这些局部对象/状态与控制边界，未开启全部附录或未来旗舰验证。

## R28：评分队列与低分关闭层复核

实际分段读CANDIDATE_REVIEW_QUEUE全部267行评分理由及LOW_SCORE_CLOSURES六项。与此前完整题摘/准入层联读，不把所有Y视为已完成Methods，不重无关全文。六项局部实现/测量事实按1+1+2关闭，不借成熟原则、新模型整套recipe或其他指标抬分，保原记录与具体不采用理由；并非靠删证据或工作量调分。12311具名core已核，current-v2本身不触发新旧版逐字比较。

标准与深入域总体分离；具名安全、重要修订和已确认Books缺口只加深相应命题，不扩大到整份材料。尚待作者定点解释/纠正11526等纯优化器理论的System Reach：理论长期性由Durability表达，不能因使用于训练就自动跨系统；2+1+3=6同样须核主张所依数学假设，不靠7分才允许读必要证明。该分数校准不改变已核准入，不按每日数量反推阈值。

当前仍是发现切片，CV/RO有界主题、Kimi事件、部分正式发表日期、必要证据与最终逐项Books处置未全完；本记录只通过已读评分接口/六关闭层并提出具名待修，不授全日验收或新的Books写位。

## R29：Kimi发布的窄执行合同

实际读官方[2.5.3 release](https://github.com/MoonshotAI/kimi-code/releases/tag/%40moonshot-ai/kimi-code%402.5.3)对应公开API：tag是`@moonshot-ai/kimi-code@2.5.3`，published`2026-11-10T13:06:23Z`；[PR4762](https://github.com/MoonshotAI/kimi-code/pull/4762) merge`2026-11-10T05:00:30Z`、commit`e1912c801391c91d917be56a66c1e2e2e12ad2f0`。PR讨论始于Nov9，不把本日release改称论文首公开；其余两个release条目不因此展开。

实际核PR说明及turn.ts、projection.ts、loopService.ts的变更：只有有效queued prompt命中active turn才能steer；LLM text/retry可结束当前attempt进入draining、保已流出内容，在同turn下一step消费；已有toolcall或acting不因steer取消工具。inTurn禁止与已发送user prompt合并以保append-only cache前缀；旧异步gate失败不应写成新step失败。独立steered终因不同于用户取消，不清整个swarm。作者明确hard maxSteps不放宽，预算用完仍可能无法再答，不能写“每次steer都必续成功”。REST单提交新接口保原submit+id路径，不授新权限。

具体执行/兼容变化足以准入，1+2+2=5只加深受影响release合同，不抬分或遍历全工程。作者测试及baseline两个remote/process失败均只是原件报告，本地未build/复现，不能宣全部回归绿或生产无竞态。Ch81:1072–1085与1439–1456实读，已有可中断状态和scope取消原则；是否补入“只撤LLM attempt、保turn/tool drain、历史及旧gate”这个具体差额待唯一writer判断，尚未授权正文或预签整合。

## R30：第三批两项标准证据独核

实际读NECESSARY_BATCH3已存12864/12501记录及两份精确HTML正文核心（12864 §2–3.4/5，12501 §2–5），不把原件备份存在当读完，不遍其附录。12864的probit continuity correction、≥25%退化人口剔除、五模型/14 pooled fits与heldout unsafe median R² .67、sycophancy不随深度和activation steering不复现趋势均核；仅可支持“学得少”与“相当ID下转移不同”的所测区分，不采通用安全层、普适预测或已解释底层机制。

12501固定每个translator自己的text/availability而非两个translator文字相同；oldest-pending timer/end-release/busy queue、completion组成和paired talk bootstrap已核。XTTS/Piper改变gap的方向相反但平均model排序未翻转；CosyVoice仅block持续feed、19/20延后，不能孤立归因backend persistence。按talk的bootstrap不含所有TTS随机性，短音频不证明内容保留，ASR/aligner不是人类质量验收；跨backend CPU/GPU不同不签架构快慢。这两项标准必要证据通过，Books具体论点比较尚待，不授新写位。

## R31：多数票与能耗的标准必要域

- [11201 exact-v1](https://arxiv.org/html/2611.11201v1)：实际§3–5/7，5分标准。两≤1B模型、MLX FP16/Q4 group64、两个数学集各前200题，N=5、temperature .7/top-p .95、一个generation seed；Mac M4 Pro24GB。逐prompt help/harm分解区分从错修对与从对投错；oracle取max的accuracy优势是结构上界，不是可部署预测器已实现。实际SC五条全为采样，而成本式把greedy算入五票，作者承认不复用时invoke需1+5、节省范围变小；generation pass不等时间/能耗/HBM。5折out-of-fold classifier和标准化未见test标签，但同一个OOF池选threshold并报效果，无outer threshold split，retention98%仅point、CI下界76–86%，不能写保证无损。bootstrap固定生成结果，只含prompt人口变化；量化与薄plurality是局部相关，未证明通用因果或更大N/模型。无需扩Adaptive-SC实现/代码复现；Books比较尚待。
- [11696 exact-v1 PDF](https://arxiv.org/pdf/2611.11696v1)：HTML404/PDF web失败后正常GET恢复16页，实际正文§3–6及必要配置AppendixA，不读全部B–D。NVML板卡累积能耗、锁频/相邻native交错，Qwen3-30B-A3B bf16两RTX A6000，WikiText三相邻shard×256段，128prompt/128 teacher-forced decode、B16/32/64。batch专家并集U和new-expert数是流量模型/复用指标，不是joules。原OEA fused forward的12–18%仅decode两卡板能耗、shard0/三轮、至少5min每condition，排prefill/CPU/host；fused单MoE与library相对误差.7%而非全模型bit等价。quality KL≤.05不等普遍质量保持，500题bench只B16、SE约2pt，teacher-forced无自由生成误差链。新增persistence bonus以前一步集合偏置选择、仍用原router prob归一；其B64某shard KL .0512越界，且**未测该新规则能耗或bench**，不可拿原OEA的joules为其背书。MARL fixedmask等价窄GRU对照与实际全宽mask后处理反侧成立，kernel time份额/Amdahl不是能量上界；单GPU型号、小seed/单文本及idle漂移限制保留。支持资源/质量指标拆分和新规则待测，不采普适省电/普遍优于dense，未复现代码。

两项必要层完成，可以复用；没有因5分默认遍历附件，也不预判新Books缺口或写位。

## R32：三项不强造Books改动的具体处置

实际重读Ch81 continuous-time:1072–1085及Cancellation:1439–1456：可中断状态、cancellable boundary、resume/replan/abort、effect/幂等与取消scope owner已有完整原则。Kimi本次可以`已有覆盖 — AGENT-WORKFLOW`，只保精确release实现为日报上下文；append-only inTurn和旧gate隔离是此实现细化，不因此强造全新知识链。hard maxSteps仍生效、已开始tool不被steer撤销、发布测试非本地复现留在证据，不删有效旧文或以无diff为失败。

11201拟采用的核心不是已部署98%保真gate，而是SC help/harm、错误mode及oracle选择器不同于实际收益。实际Ch82:327–331已将正确→错误/错误→正确分别记录、item-level错误mode和oracle可靠选择器明确分开；Ch20:298另保先导预算信号、全部费用与质量回退。可作`已有覆盖 — AGENT-MULTI-AGENT`（同题采样聚合原理），原五分局部小模型结果及协议缺口保日报，不新建重复论证。尚未比较本日其他材料，不由这两处签全部NC。

11696只作`仅报告`：原OEA的局部board测量支持已有“active量/流量不等能耗”取舍；新增persistence bonus的能耗与bench尚未测，不从专家new-set更少推出采用其执行策略或全生命周期节能。Ch70:153–168实读的goal/device/host边界和计量反侧已可承载测量原则，但本次没有宣整套新规则在书中已存在。三项不需要正文写位；报告尚需逐项同步相同处置与准确链接。

## R33：12538标准必要证据独核

实际核NECESSARY_BATCH3及精确HTML§3–6/Limitations，五分标准通过。日期R21已闭不重复。单层prompt末template token、matched/shuffled/mean replacement与mean_diff add、均值norm恢复、pair独立阈值和xCOMET选样条件均对上。Belebele与FLORES共享material，不能称内容完全独立复制。三base模型所测English flip→content可用→late语言区分保为局部顺序，Llama斜坡/显著小matched差额、Kashmiri baseline饱和等反侧在原文。SAE只约束所选字典和last-token intervention，Llama fidelity低导致sparse flip未做；不写不存在稀疏机制、模型全局在该层计算或“用英文思考”。主文的后层mean优势只在chrF、不在xCOMET同向，不能提升为总体内容更好。未核实现/图像素/复现，不授普适层号/质量或性能保证；Books比较待作者，没追加正文写位。

## R34：CV/RO最后63条题摘，贡献层待最终落判

实际分段读CVRO_SYSTEM_SUP_AB全部63完整题摘。它们是Nov10既定多模态/World/VLA/表示与系统主题的相关或含糊线索，不是全CV317/RO165论文的新closure队列。首10已落Y的具体理由与原AB相符：观察修复与student可见状态、冻结TaskMemory部署输入隔离、arbitrationhead干预、WAM监督mix、mixed-resolution读域及latent decode、fewstep局部response正则、head focusing/联合消融、proposal覆盖与OODselector分离、冻结/适配branch仲裁等仅授待核潜在增量。

后53不能默认retain。已反馈明确范围：11136只环境/privileged演示/BC组合，11941只coding-agent仿真逐技能pipeline，10344新任务/困难分类与view augmentation，10435明确 largely untested的position，12545无比较结果的组织框架，当前AB不足准入。10392若只proposal/两ranker/worldmodel组合及benchmark也不足；12102需判断是否仅两个成熟loss组合，只有决定事实含糊才一处core定位，不默认全文。其余小样本反侧、表征/算子新条件不能因局部任务而自动拒绝。作者须落全部具体理由，root随后只核落判差异；本节不签最终63分流、日期/Methods、冻结分母或新Books。

## R35：三项系统标准必要域

- [10611 Detent exact-v1](https://arxiv.org/html/2611.10611v1)：实际§3–8/10必要。用户先提供kernel BI，SelIR选择程序与runtime执行同一程序，最小cut pins隔断batch到selection数据/控制依赖；VRA对大域抽样判合法，在线新输入再核require/assume，不合即停不换未承诺kernel。固定model/deployment/engine/tuple且request数学上独立才给BI，非跨TP/版本bit相同。per-family调优的可加性只在串行单stream/固定批与输出、无跨family相互影响成立；融合/重批须重验。tuple更换必须避免同批混用；动态FP8 batch-wide scale另破前提。主测bf16四H100、dense/MoE、vLLM0.26和SGLang开发版，ShareGPT600/长8K输入200及closedloop1/8，prefix/chunk/graphs开；固定tuple的26+9 battery/首16logprob和有限GSM8K不是任意kernel普证。调优按负载，跨负载tuple最坏4.17×，部分队列增长放大slowmode差；LLM42移植offline预注册检查失败后改口径，不能称原预注册全部通过。trainer同kernel/tuple及seeded sampling可对齐，GRPO单recipe不collapse不是普遍稳定性保证。实现/硬件实验未本地复现，未遍全附件；具体Books比较待作。
- [11303 NCCL-BOT exact-v1](https://arxiv.org/html/2611.11303v1)：实际§4–5、§6.1/6.5、§7–8。per-context UCB带cost prior/filter，修改过的clipped-SGD/pseudocount不享教科书regret界；跨rank行动一致须共享同统计与update predicate，live没有验证该一致性/故障fallback。H100 SpectrumX、NCCL2.30.4强制各algorithm/protocol独立job、每臂100iter，4/8node训→16/32node测；GPU0时间与live crossrank max不同，context相关性、scenario校正/GB200不分离均保留。selection-price漏冷启动，realized pull-count replay又重复支付冷段，两者不含一次NVLS 5.7–7.8s；不能把TRLT下降当job吞吐。两个live H100 campaign均一次/模拟长链路/仅allreduce，一侧大size改错但smallsize profiling/sync税、另一侧stock本身较慢；无净端到端step收益、CUDAgraph/multicommunicator/overlap证据。推荐sizegate/constantgain/排NVLS为后验建议，未实测部署，SPCX未发布且精确live revision未记录；无本地复现或普适在线tuner优于静态结论。
- [11857 OverlapAdvisor exact-v1](https://arxiv.org/html/2611.11857v1)：实际§2–6/8。按dispatch→GEMM及GEMM→combine两stage的依赖粒度预测；max+min/minG只是近似，边界不整除时实际逐round Eq12，不当完美overlap公式。资源竞争靠每strategy/platform的efficiency拟合，并非硬件峰值直接得；busiest-rank平均expert近似不刻画rank内skew。selector是**launch-time固定backend**，PD分phase、colocated按预计次数加权，不是逐batch在线自适应。103shape×10token配置只66.7%组合可测，其余实现不支持；BF16 GELU与FP8 SwiGLU分组、rho2、四平台分拟合，20/80random/五split+DE seed不等任意分布外保证。E2E仅单8H20 NVLink、SGLang0.5.15-post1/vLLM0.28、blockFP8、DP=EP/TP1、每rank32并发、8192prefillbudget、prefix/sharedfusion/async关；natural trace并非固定输出长或SLO。固定efficiency误差55.68%→拟合9.76%，token外推仍30.97%，不能把grain模型单独归全部收益或泛化到multi-node。更细DeepEP dispatch与更粗FlashMoE combine有局部优化和反退，强MegaMoE上均值2–3%不抹掉；适合说明粒度与效率取舍，不采用通用最优/生产SLO，代码未复现。

三项6分标准必要层已完成，后续只作具体owner比较/必要差额，不因系统论文默认全附录深审；当前没有新正文写位。

## R36：CV/RO63贡献分流落盘及发现停止

对照CVRO_SYSTEM_SUP_SCREENING全部后到理由与R34已实际读的完整AB：51Y/11N/1P现与具体增量相符。11136/11941/10344/10435/12545/10392/12102七项按常规组合/任务分类/position边界排除，10497多通道领域encoder、11665一般roughterrain融合、11815一般LQG控制应用、10013单场景探索亦未因Transformer/world词准入。反侧地，10949同obs多动作采样消歧、11869移除厚度造成输入不可辨识、09964全数据排名与适配预算反转、11036 SLO/固定容量/价格可行域不同等有具名机制或控制边界，不能只因规模小而排除。所有Y仍是潜在贡献，不授日期/评分或证据已证明。12806保P，仅需决定异构sensor共享表示的单处事实，未预开整份Methods。

作者核回原约定主题的CL128/OTHER129/AI-Agent55及本63有界片后停止发现，不再将宽NAV剩余AI关键词标题变成closure队列，不扩引用追查或新分类。覆盖为这些约定主题的实际停止范围，不是全网/全学科无遗漏；目前仍需51Y日期/notice与评分、具名正式身份和必要证据/Books，不能据已停止发现宣日报完成。准入层有效结果复用，不重63题摘。

## R37：系统三项Books比较及Detent完整PRE

实际读Ch36:348–382与Ch49:1977–2014、Ch48/50交接。NCCL-BOT具体`已有覆盖 — TRAIN-DISTRIBUTED-TRAINING`：现Ch36已区分策略callback与collective语义、跨rank一致性与局部原子替换、profiler/tuner state有效性及完整GPU/step开销，不把CPU调用快当净收益。OverlapAdvisor`仅报告`：launch固定策略的局部拟合/粒度实现有工程上下文，尚不改变现Ch36 dependency/contention与全step取舍，未宣其具体selector已存在书中。

Detent则补已有Ch49 relational合同的具体替代机制：不是全特化都冻结，而是仅切断batch到选择结果的依赖，保留合法逐request选择。R35已读完该受影响§3–7/评价反侧，因此只在这个确认差额域深入，不另遍附录或抬分。唯一writer接受此窄位；以下两段是完整PRE，尚非实际POST。

前肩：现有“只有 relational kernel 合同与 engine 状态归纳合同相接……”段，末句为“不把它们混称已认证的逐位确定引擎”；后肩为“调度确定性还没有限定一个 output 允许依赖哪些输入……”。仅在两者之间插入：

> 这里的“冻结”也可以只针对选择程序中来自 batch 的依赖，而不固定所有合法的 kernel 特化。先以可执行的选择程序表达 kernel 及参数选择，标出同批请求数、cache split 等可变输入，再在包含数据与控制依赖的图上寻找切断这些输入到选择结果的最小节点集合，把这些节点的值固定进部署 tuple；不经过这些路径的逐请求信息仍可参与选择。[受限 Detent 实现](https://arxiv.org/html/2611.10611v1#S5)由分析过的同一程序执行选择，避免分析与实际 dispatcher 各有一份规则。它仍以候选 kernel 已满足逐请求数值不变、请求在数学上互不依赖以及原有 cache/状态合同成立为前提，不从选择器的 cut 证明 kernel 本身正确。
>
> 切断依赖与配置合法性也是两份义务：大输入域上的取值检查可能只采样，运行时遇到新输入仍须检查声明的前提，失败就停止，不能偷偷换回未经承诺的快速 kernel。Tuple 绑定模型、engine build、设备与数值配置；重新调优应在不会混用新旧 tuple 的 batch 边界切换，跨 TP 或硬件逐位一致还需另有 kernel 合同。批级动态 FP8 scale 也不能仅靠固定选择器解决。图分析、profiling 与调优有成本，流量改变后旧 tuple 可能更慢；不要求严格逐位复现的负载仍可保留普通调度与显式容差验收，要求成立但优化收益不足时则保守使用已验证的固定执行路径，不以少量无 mismatch 签所有输入或生产 SLO。

source marker仅`SF-2026-ARXIV-2611-10611`，末注只注明精确v1、§3–8/10与以上条件/未复现。未批准新增section、性能榜数、改动其他数值论证或覆盖前后旧正文。保存后需实际POST才记整合。

## R38：12628标准必要域

独立实际读取[12628 exact-v1](https://arxiv.org/html/2611.12628v1) §3、§4.3/4.5/4.7、§5.1/5.5/5.6、§6–7，核作者BATCH3对应命题。三个小模型family、三seed及固定romanization仅给局部比较：Gemma较低fertility却较差chrF/BPB；Llama较低reference BPB也不使其greedy chrF显著胜Qwen。BPB为总NLL除总UTF8字节、不是逐样本比值均值，不跨不同prompt协议比较。相同tokenizer的3B/8B不是仅size干预；预训练/蒸馏等仍不同，不能因结果差异推tokenizer无关或普遍无因果作用。

数据为Nepali Alpaca抽样的9000/500/1000，弱来源/许可、backtranslation语义误差、保留少量output重复、11类字母合流与单一规范拼写均限制外推；256生成上限覆盖不了9–12%reference。测试后选择的divergence排除规则、未留全checkpoint步骤、三seed SD、固定seed的item bootstrap与固定测试集的Welch分别保留，不冒称联合不确定性。BERTScore encoder未对Romanized Nepali验证，无human/naturalvariant/code-switch证据。5分标准必要层通过；不重复附件/代码/全recipe复现，不授泛化质量保证。Books须另对照实际owner，不因完成标准层自动造gap。

## R39：Detent实际POST

作者唯一窄SAVE后，root实际读Ch49:1990–2022及末尾本人注：R37两段完整写于2003–2007，原Vosti前肩与causal-prefix后肩保留；`SF-2026-ARXIV-2611-10611`独立marker、精确v1及未复现边界存在。batch依赖cut与kernel/engine前提分责、VRA抽样/在线fail-stop、tuple安全批界/动态FP8限制及全费都在正文，不藏在notes。实际整合通过，非仅PRE或writer自读；计本日第七项I、仍五个owner。未授权其他正文或额外Source审阅。

## R40：四个具名早公开线索的有限身份恢复

- **11688**：当前abs/精确v1脚注指向作者[project](https://sff-research.org)。实际读取带日期的[Oct15正文](https://sff-research.org/research/monitors-that-keep-learning/)和[Oct28正文](https://sff-research.org/research/real-robots/)：前者已公开固定feature、episode后last-layer least-squares更新和success-only threshold，后者已公开同434 real runs/四VLA、locked settings及reset比较。不是只有会议acceptance月份；本日拟收核心命题已有明确更早作者正文，当前没有具名Nov新增差额，不重复本窗首次评分，也不恢复十月研究。未宣旧网页与arXiv逐字相同或完整Methods已审。
- **11402**：当前abs直链作者[archive](https://github.com/SuanNaiShuiGuoLao/relief-paper-archive)，实际README与原PDF pp1–2确认同title、匿名HPCA submission3466及同Relief/三deployment/37.3pp摘要。README的Aug1是私有投稿，不是公开；GitHub repo created Nov6T10:10:31Z，PDF commit `686366b623c25b65c4923ae683b4d3ea1c9122b1` Nov6T10:11:57Z，只证明artifact时间而非当时public visibility。不把它改名全球首公开日期。更早同正文公开关系仍不明，隔离为必要日期保留；重开只需该archive实际公开时间或足以限定当前新增差额的作者公开记录，不读全13页/追私有HotCRP。
- **11987**：当前abs/HTML明确full version of AICompS accepted稿并指向[Zenodo23970406](https://zenodo.org/records/23970406)。官方API created/updated与publication_date均Nov5、同四作者，open材料含25页supplementary及reproducibility zip。实际读supp pp1–2已定义同utility/sensitivity与replacement-vs-omission区别；zip437成员仅两figure PDF、没有main paper。未因Supplement已公开就伪称完整旧main已读，也不将acceptance或registry日期当main公开。主文公开/Nov新增差额仍缺必要依据，精确隔离；重开为同AICompS main原件公开日或作者明确当前full版新增命题。没有展开437个文件/统计重算。
- **10022**：当前abs称earlier version selected于AgenticOS。实际[官方workshop页](https://agentic-fmos.github.io/)指向精确OpenReview group `NeurIPS.cc/2026/Workshop/AgenticOS`；group正常200只有动态框架，无具体SkillCache/title条目，API2精确title查询403。有界具名搜索仅回当前arXiv/二手摘要，不授早稿首公开。隔离必要日期关系，重开需要该早版精确forum/公开日期和正文身份，不用未来conference日期、当前提交时间或第三方转载替代，也不遍历全venue。

以上只处理具名身份与日期：11688更早核心已闭合；其余三项均不先授本窗确定候选、分数、正面证据或Books，也不把必要材料缺口偷换为普通Methods读完。既有有效题摘和证据保留，不搬其他Daily、不扩发现。搜索只定位原件，不支持技术结论。

## R41：12806异构触觉表示的单核心准入

root实际正常GET[exact-v1 PDF](https://arxiv.org/pdf/2611.12806v1)，27页只读pp5–6（§3.1/3.2及Fig3文字），HTML404不阻塞可用原件。确认不是仅“foundation/5000h”标签：几何asset离线对齐/缩放到canonical finger-local空间，固定sensor/finger模板及通道response bounds；地址为time/finger/3D五轴，各轴RoPE作用Q/K，三类物理sensor用浅MLP投影后共享HaT。context只看visible、target看完整且EMA/stopgrad、predictor对齐原索引是具体接口。

准入通过，理由限sensor-local索引/幅值不具跨硬件共同语义→显式物理地址和浅边界适配→共享模型可消费的表示接口；新sensor仍需geometry/幅值模板，不宣无约束通用transfer。尚未独核quality、关键比较、latent-vs-signal消融、成本或实际zero-shot sensor结果，故只签贡献门，不记必要标准层完成。复用此单core，不重读pp1–6或扩全附录。

## R42：三项6分标准必要域

- **[12825 MaxIM exact-v1](https://arxiv.org/html/2611.12825v1)**：实际§4–5、G.2及必要成本/评价D.3–4。有界摘要policy与冻结actor分责；训练才有privileged target，critic用有/无summary及有/无local history的teacher-forced logratio，既奖下游可预测性也约束递归来源一致，sigmoid shaping中途退火。形式MI、近似critic PMI与事实真值不是同一保证；target mediation/critic shift、丢弃信息不可重访的前提保留，不把主文informal hallucination陈述当已独立证明的普遍定理。两套合成/模拟任务：arXiv338份五MCQ/500token，20→25chunk；WildChat500会话/1024token、10key belief、k1actor，由不同family GPT4.1评，不是human deployment。终态belief reward相近却task-only有belief反而比NoBelief差，支持过程效用与终态proxy分开；MaxIM arXiv entailment97.48/contr1.06不优所有baseline，GroundedClaim数也不一概最高，不能写普遍无幻觉。三项reward删项/退火对照是局部recipe，不证明所有MI控制因果。D.4训练1.25/1.17相对FLOPs是作者transformer accounting，TPU型号/精度未披露；development另约2.5倍，test零critic不等零summarizer或相同实测latency。未读完整理论证明/所有prompt或复现实验；采用限局部memory shaping及评价反侧，不作理论/生产保证。
- **[12799 Agentic-OPD exact-v1](https://arxiv.org/html/2611.12799v1)**：实际§3–4及A.3。同RL run冻结checkpoint池，best-validation student；teacher解集先存、student每K步重评，以未解决题的加权coverage调度。LAD只选teacher empirical胜student的问题、student失败rollout，教师在student已到达trajectory的生成位置给top-k renormalized reverse KL，obs/tool/prompt不作loss。不是所有更强teacher在所有state可靠。Qwen2.5 3B/7B与Qwen3 4B、8×A80080GB，同训练data但OPD额外sampling/teacher计算；过滤后补齐batch约需2BG/rho rollouts且有cap，teacher池评测/student重评/存储不是免费。DeepSearch heldouttest增益与同routing-validation选best的恢复图分开：后者收回60同时丢45/net15，不能宣单调无遗忘。HCN/LAD两消融支持局部组合，LAD三层整组移除不分别识别各层收益；model merge/ensemble没有额外训练预算统一保证。主文未给跨seed CI，不补造；未核训练代码/本地复现、无通用4B胜frontier或单位算力优势。必要层通过，具体Books比较待作者。
- **[12678 Library of Hands exact-v1](https://arxiv.org/html/2611.12678v1)**：实际§2–4/6。冻结predictor反演可解释action block，九起点梯降、Jacobian/Laplace给读数可靠性；用block sum而非从末图识别每步action，拟合五map类×六delay，clip-aware有效command，stored-map posterior和new-fit竞争。identity gain由未改变条件的1200已知blocks校准，不是完全无标注；sensor有效/world dynamics仍准确是前提。library由正确segment更新并拒存低奇异值伪无效map，CEM在candidate预测前应用map，firstblock仍盲用旧hand。主locked20seeds/pairedrun bootstrap/Holm，与8seed开发及RoboCasa小试分开；表3 tracker用旧sensor，不能把其差全归recall，same-sensor对照/消融才支持library增量，sticky vs FixedShare近同不能宣selector获胜。高质量sensor单次重拟合快时memory未显著优，低质读数又污染库；RoboCasa仅模拟、三model之一无变也降，world friction/重心变化降5pp、episode中切换未过bar、camera frame耦合及真实机器人未测均保留。不以real-data pretraining改称实机验证，不采用没绑定硬件/precision/SLO的通用GPU省时。理论仅有条件rank/precision区分，未遍全部证明或代码，未本地复现。标准必要通过；是否补书须具体owner差额而非因WorldModel主题强造gap。

三个必要层独立完成，可复用，不重Methods/无关附件。至此本日29必要（不含9低分关闭）；这不是全日完成或Books已落实。

## R43：编排、监督与审查的标准必要域

- **[12856 WorkflowArena exact-v1](https://arxiv.org/html/2611.12856v1)**：实际§3、§4.1/4.5、§5和transfer Appendix E。145任务/8域共享四小时、最多16worker是该benchmark接口，不是本项目并发配置；native delegation关闭，分解/生成/修订都计同预算，integration/process hidden checks而非worker数计分。关键32难任务干预固定executor换workflow作者、source不能编辑workspace，static仍可内含branch/loop，dynamic可观察反馈再改。强solo作者不必善于跨模型编排，但source也提供具体task知识/worker指令，故差额不唯一归拓扑。每配置每task一次、没有重复方差，model与harness绑定、LLM评分无human agreement、32难任务选择限制外推；continuous score与完全resolved非同分母。主张限编排与执行应有分别测量的可干预接口，不采用排行榜、通用并行优越或生产成本保证；未复现，不遍全部145任务/附件。
- **[12835 e-PoG exact-v1](https://arxiv.org/html/2611.12835v1)**：实际§3–5、必要A.3/B.1/C。完整trajectory可见monitor用行为/原文证据/说明发critique，fixed verifier核substring及NLI，再交替更快monitor更新与agent GRPO；agent成本clip负verifier分数以免错误控告反给agent奖励。理论每个feasible/off-path critique的uniform误差小于c/2、足够penalty、faithful真最优policy存在及best response是条件，不是LLM训练已实现；实践有限轮更新不继承渐近收敛，经验FNR/FPR不是最坏输入uniform epsilon证书。roleplay RM实际收完整serialized log，partial observation在此是有限评估能力，不是物理隐藏同一log；另两环境人为开放但禁用insider/oracle shortcut，回溯instrumentation判合规，不能外推任意隐蔽deception。Gemma3 4B/Qwen3 4B/8B、fixed Qwen3-8B verifier、weak3B monitor仅所测关系；GPT5.6Sol对480人审93.3% agreement不是全人口gold。原表roleplay仍约6–9%deception、方差大，不能沿作者“全三任务near0/完全透明”消掉反侧。无NLI消融某项task分可相似/略高，也不能宣三组件各自普胜。未采用“lambda>1即可任意无欺骗”，也不把scalarclip/相对奖励当外部权限隔离；未核代码/硬件复现。安全结论只在这些具名条件内。
- **[12820 AI Peer Review exact-v1 PDF](https://arxiv.org/pdf/2611.12820v1)**：HTML404后正常原PDF，实际全部5页，短稿读完不变成默认深审模板。十心理学paper各植十错误、先迭代难度后同组评测，LLM将finding配到植入错误且仅部分人工spotcheck；最佳71/100、跨所有系统union93/100不等precision，剩余七项全omission也不是所有omission都漏。每model重跑三次没有明显新增只是该prompt/设置，greedy挑ensemble是在同100错误上不等独立泛化最优。公共API实验实际Mar/Jun且dateless alias，商业tools无version；不能把Nov公告当Nov模型状态或把历史价格当今日成本。原100errors未全人工核、自然错误分布未知、类别近均匀/少样本、原paper其他finding未鉴定；不宣真实科学审查可靠。只保evaluation对已知错误召回/缺失信息/FP三种义务的诊断，未遍repo/重算或开展AIforScience领域研究。

三项必要完成，复用不重附件；当前32必要、9低关闭。root曾把下一批报成队列不存在的12761/12719/12652，已在打开前撤回并改为以上三个真实既定ID；无新增来源/候选，也不将报号错误伪称已处理论文。

## R44：十项Books处置的具体正文复核

实际读作者BATCH3末表所指Ch45:145–188、Ch5:40–55/96–113、Ch11:124–160、Ch20:73–87/147–159、Ch48:49–88/254–265、Ch21:326–341/422–439、Ch34:186–202、Ch30:199–220与Ch24:96–124。11761/12062的跨模型状态mobility/producer身份、12538的donor/位置/置换干预权限、12628的fertility/下游与goldprefix分责、Phrase的target逐前缀commit权限、Prune的format/content/utility与替代gate分责、PORT的credit/权重/reduction和回归资格均有实际承载：签这七项具体NC，不签整份新实现或配方已在书中。Persona及TextGrouping只保本协议上下文的Only处置成立，不把有限层序或离线合成重放推广成普遍recipe。

11299 EASE的拟NC未通过：Ch45转换质量gate/Ch5可读不等实际使用只是邻近原则，不能冒称已承载独立encoding丢关系、oracle allocation与可学习监督的三个具体接口。已请作者改为Only（保完整局部诊断及尚未形成通用allocator训练结论的理由），或真正拟采用稳定差额时给具体owner窄PRE；不要求为此强造gap、重Methods或删有效证据。该项新Books处置尚待作者落判，不能提前计NC。

作者后到确认采EASE Only，保局部oracle/learned反侧而不宣三接口已在原书，故这十项最终七NC/三Only通过；旧“拟八NC”不作当前计数。

## R45：三个serving标准必要域

- **[12304 Evolving Infra exact-v1](https://arxiv.org/html/2611.12304v1)**：实际§4–5及§6.1/6.3/6.4。双phase同loop/双向RDMA与共享host KV令phase切换不必重启且KV仍可读；queued请求搬走、running请求原地完成再切，不等任意时刻零阻塞。Agent branch ID/version驱动fork/compaction/finish引用计数，same-phase迁移等target当前version后释放source、cross-phase两份保留，每branch每phase最多一份；zero-count只对已登记活跃branch而言，不认证未来复用/任意harness遗漏安全。warmup NNLS后模型系数冻结，只重测平均新token/restore比例；不是持续重拟合全部kernel。Decode省context项限所测稀疏KV/批，two-SEM slice门是抑制抖动heuristic而非漂移/多候选严格置信证书。

  九node×四GB300、TP4、GLM5.2/Kimi2.6 NVFP4/FP8 KV/MTP；Putnam/OSWorld闭环与CC固定输出/tool时间trace分开，30分钟warmup不在测量，stationary一小时与三小时混合、具名concurrency。Dynamo1.5.1/初始6P3D之外还比best-static，same4P5D消融可拆infra/KV与split；不能把总收益全归branch hints或split算法。12%、37%等局部倍率不授不披露input/output人口的通用SLO；未验multi-nodefailure/代码或把H200/256GPU附录当已核。采用限compute assignment与KV lifetime解耦及提示依赖，不授任意prefix授权/复用保证。
- **[12296 RecoGEM exact-v1](https://arxiv.org/html/2611.12296v1)**：实际§3–6。Runtime拥有candidate liveness/双buffer survivor KV gather和model/vocabulary/policy版本，engine只消费已校验graph/shape/weight合同；cross-KV固定而self-KV随beam变化。新engine/contract离线准备，cutover暂停新admission并等已发request完成后切pointer，不是请求中途换版本或无等待零停顿。短SID step dry-run形成step profiles，batch仍dynamic；row-tiled短row独立softmax，beam行先local topK再全request合并，分数集合可精确保留，tie身份/数值/稳定序仍须实现合同，不能只凭domination论证逐位所有实现。

  OneRec-v2 4B/OneModel.2B、Linux5.14/CUDA12.8/TRT10.16.0.72，但GPU/CPU型号、完整precision/输入人口等未披露。GeneralGen与HomoGen拆profile/kernel，TRT-LLM是作者为GR适配且CPU beam search，不作为全部TRT产品通用比较；kernel154×不移成端到端倍率。Nine-month/400MDAU及24h/60kQPS是作者production披露非本地验证，近线性scale不证明跨rank分布式状态已实现（该项仍future）。保drain等待、离线构建/验证、compaction与beam费用，不给全业务质量/SLA保证。
- **[12356 DForkTree exact-v1](https://arxiv.org/html/2611.12356v1)**：实际§3–5及Appendix I限制。Block marginal基于spine，fork后条件失配；155开发trajectory诊断与re-anchor控制支持该局部解释。target自产100k corpus平滑trigram PMI、offspine较大权重、保candidate外rho尾mass，再GPU逐depth topW构树；“最优”相对所估q及固定candidate集合/W≥B，不是对真实target最优或候选外召回。PMI evidence独立假设在实际不成立所以tempering，不把相关性拟合当普遍Bayes真值。GDN/Conv ancestor-mask verifier对所有tree baseline共享，不将其10–17%系统增益独归新score。

  Qwen3.5 4B/9B同family、BF16/SGLang.5.22/RTX5090、B1/thinkingoff、848prompt/max2048new；21prompt开发选择32node/不同block长，same64node/23position消融才隔离score。fork-aware λ相对single λ的throughput CI含零，主tree收益不等该组件独占；re-anchor oracle是offline，第二pass增加ms不一定合算。T1 sample-and-match及八tokenχ²/有限output agreement是受限检查，不证所有seed/prefix逐位相等或生产统计保证。Corpus生成/计数驻留与build/verifier全部费用、batch>1未测、DFlash2仅离线量化target社区weights都保留；未核代码/复现、不遍全部附录。

三项6分标准必要通过，可复用；当前35必要、9低关闭，Books比较另行完成，不因系统主题默认整合。

## R46：作者第四批必要证据与中心争议复核

- **12869 PRH**：独立实际[exact-v1](https://arxiv.org/html/2611.12869v1) §2–4/Limitations。五次pair抽样与单WIT1024、Fig5三次不是统一training seeds；CLIP/SigLIP超长caption分块avg，unimodal layermax/meanpool和N/k、PCA均是度量身份。固定image压缩DOCCI caption排除“只因更长”解释，不单独隔离cleanliness因果；MMLU/ARC与GSM8K不显著反侧、40%variance的局部邻域保持不授通用语义子空间或下游不损。作者BATCH4的标准完成和边界通过，不重全部附件。
- **12729 KiteNorm**：独立实际[exact-v1](https://arxiv.org/html/2611.12729v1) §2–4/6。Eq4完整Jacobian另乘I+F'，Eq5仅sigma>0且忽略epsilon的LN上界，不能签全网络无梯度消失；正尺度前向等价也不使variance regularized目标等价。residual1/(2L)、mean ReLU(preLN variance−1)、scalar doubleLN与有限消融构成具体替代。三seed是LR网格选best后补两次，不是全网格独立holdout；最大1.3B、低LR原PreNorm更好、PIQA小模型近chance、不同模型预算保留。无需为本地loss改进宣PreNorm过时、实际训练费用同比少或全部架构可用；标准完成通过，owner差额另判。
- **12884 Data Allocation**：独立实际[exact-v1](https://arxiv.org/html/2611.12884v1) §3–4原HTML公式和Table1。原件明确a1=y、μ_a是带a1符号的physical subgroup mean，Eq1却直接μ_a^T w+a1b；Eq2也保a1m1。按其tau=b=0、m1=2，正负label项互补，四group的打印AA=.5，不是同页balanced .921；正确率的label-aligned mean与physical mean未在原定义互换。Table1 Under-sampling AA=.777/WGA=.837亦直接违反同文WGA=min、AA=mean。两处不是cleaner漏符号或下载失败，不得替作者静默补a1/换表。AA梯度不等全局WGA最优、2N−1参数不表示N>2任意joint，局部挑三起点/三seed经验不能修复中心不一致。作者只加深具名中心公式/表域、不改5分、保原证据并拟`争议/暂缓`成立；中心解析选择/配方不进Books、不授正面保证。需要明确erratum/同身份定义和一致结果才重开，不要求用户跑全附件或无限追版本。

至此38必要（其中12884中心争议隔离）及9低关闭；新两项标准与争议均可复用，不把资料已抓取当独核完成，不影响其他普通工作继续。

## R47：当前草稿接口与未跟踪文件空白检查

实际草稿仍显示26必要/284待必要，后到R42–R46尚待作者批量同步；不以旧数字覆盖有效新层。此保存态V3 validator exit1：284项普通待Books枚举，其他可判定接口错误0，故不能称机器验收通过，更不等语义完成。tracked限定diffcheck0；本日README是untracked，另用no-index检查发现EOF多空行并已交唯一作者修正，REVIEW同法无空白问题。未修改validator、index或其他日期。R44前十Books具体正文复核和R39实际POST有效，不因此再次审Source。

## R48：后到十二项的实际Report保存态

root实际读README:526–596后到十二节及§5/6：R42–R46已融入正文，38必要/272普通与11项Books待比较、12884中心暂缓明确区分；没有用暂缓清普通。三处窄纠已交作者：MaxIM平台已披露TPU，仅型号/precision未披露；KiteNorm指外侧LN输入variance，不写成Pre-LN架构；12884作者读§3–5/AppA，root R46独核§3–4公式表确认中心争议，不冒称root重复整个AppA。§5尾旧284数字也须同步为272或删除该重复数字。无需重Source或扩范围。README后到no-index空白检查已无错误（exit1仅表示新文件有差异），不是最终V3通过或日级验收。

## R49：KiteNorm完整窄PRE及两项Report处置

实际读BATCH4末尾两段完整PRE，与已读Ch17:411–475、155–186以及Ch16/18开头交接一致。批准唯一writer在Keel段“Pre-Norm在成熟实现……仍然成立”之后、“联合形状还有……”之前插入这两段，不改旧Norm/shape/随机极限正文；第二段“原有限decoder-only对照”收准为“原至多1.3B参数的decoder-only对照”，其余完整PRE照提案。差额仅初始化尺度控制之外、训练途中外侧LN输入方差的正则目标与局部Jacobian分责，5分不抬、只该采用域深入；末注保持未核代码/未复现。此为PRE，不提前计I，实际SAVE后必须POST。

12869的Only处置通过：度量/数据/选层反侧保报告，既有可读/使用原则不冒充该完整PRH实验已覆盖，不造通用共享语义机制。实际Report三处窄纠及272尾数字已读回，R48待纠已关闭。12884保持精确中心争议/暂缓，不混为12869的标准Only。

## R50：KiteNorm实际POST

作者SAVE后root实际读回Ch17:443–471及末尾本人注，454/456两段与R49完整PRE（含至多1.3B窄纠）一致，458单独SF marker正确；Keel/PreNorm完整前肩与联合形状完整后肩保留。晚训练variance正则与初始化分责、局部LN界/完整I+J_F、epsilon与正尺度、低LR反侧和全费均在正文，未作为数值保证或checkpoint替换recipe。实际整合通过，计本日第八项I/第六owner；不是只签作者自读或PRE。旧shape/随机极限与章节16→17→18交接未改，不重Source。

## R51：后九项Books处置复核

实际读BATCH4末九项完整提案与Ch52:80–99/334–347/389–407、Ch48:263–277/328–354。EvolvingInfra采用的compute assignment与memory lifetime/visibility分责有具体state edge、fork/transfer/evict、Agent hint不拥有兼容性、持久memory owner与drain切换正文承载；DForkTree采用的完整prefix概率行身份、factorized surrogate非真实joint、parent-conditioned path与target commit分责亦实在书中。这两项具体NC通过，不授新branch计数协议/NNLS或PMI/topW整算法已覆盖。

其余MaxIM、Agentic-OPD、Library of Hands、WorkflowArena、ePoG、AI PeerReview、RecoGEM的Only理由与已核证据相符：保各自具体局部训练、有限诊断/评测或工程实现，不因标准必要完成就将proxy、估计器/条件理论、受限simulated或作者production数字变成通用设计结论。并非把“有限实验”作为统一排除理由：MaxIM有critic/target与中途belief反侧，OPD有teacher-state局部优势及额外预算，LoH有sensor/识别速度与world mismatch边界，Workflow source包含task知识，ePoG verifier/优化条件与实践不同，PeerReview缺FP/自然人口，RecoGEM为特定SID/beam/未完整披露硬件配置。具体证据继续完整保留Report，未降分/缩池、不冒泛原则已覆盖整论文、不强造Books diff。

九项处置通过，没有新正文写位；加12869 Only、12729已POST与12884中心暂缓，38必要家族的Books本层均已取得处置：8I/15NC/14Only/1H。9低关闭另计，272普通必要仍未做；这不构成日级验收。

## R52：工具预算、Harness费用与语音义务的标准必要域

- **[12125 CARE-PO exact-v1](https://arxiv.org/html/2611.12125v1)**：实际§3–7。固定离线reference budget而非当前最短正确rollout作移动目标；delivered value乘有界efficiency、重复call双计/缺evidence计budget，effort tags改变局部价格与partial credit；成功/失败reward排序依lambda/b上界及grade/checklist正确性，不保证实际policy不牺牲正确率。把成功source trajectory放G+1作floor并截负advantage是off-policy指导，不是该样本由当前policy采得或无偏IS。候选64k/源148k后真正训练仅300任务，judge核链不是真最少call证明；221诊断轨迹不入训练，问题去重不等完整污染排除。

  Qwen3.5 4/9/27B+LoRA、同四工具/cap20/按size选LR，GAIA165三次live web run与四multi-hop确定性单run不同。27B对照OTC-PO后期collapse，主表提前checkpoint；缺逐组件等预算控制不能全归fixedbudget或floor。GAIA9B低tier不显著差不是等价性证明，OOD9B两tier四集均降质，删call里约21%原为必要不能称只去冗余。HV预设exchange rate、低tag也不总低于high质量，工具call数不等金钱/latency；成功source/可自动grade/单familyQA限制保留。未核代码/硬件复现，不采用通用无损少call保证；标准必要完成。
- **[12122 Agency exact-v1](https://arxiv.org/html/2611.12122v1)**：R26已有§4.2.1单core不重准入；本次实际补§2.2/§5/6。四项priced tokens分cache read/write、新input和output，重写prefix可省便宜read但增较贵input；wrapper/harness实验只给所测profile下账单。100 code+100OfficeQA/四布局、三harness/四model组合，相对成本均值.77同时accuracy ratio.97，不授无质量损失；17–29%个体任务反而更贵，短任务少收益，trace事后可去掉内容不是live可实现上界。仅Basic-full/Luna单项消融的tool batching少19%steps却加input、总cost约2%高，才支持turn≠账单；Subtask新input/回读费也保留。表4 subtask cost .0190/.0202约.94，与相邻文字称8%下降口径不完全同，不拼成独立精确8%结论；采用该直接费用反侧无需重算全附件/价格表。未复现，不宣所有cache provider或未来model-independent净省。
- **[12118 Joi-Bench-Task exact-v1](https://arxiv.org/html/2611.12118v1)**：实际§3–5/Limitations。60场景/140case、五API共700对话、80mock tools，受控执行时窗与实际client播放ASR触发；取得结果、已实际播放、仍欠报告是不同状态，打断期间说的items不计delivered。withdraw测不再报告该结果，不能替代真实tool副作用撤销；pause后讲话恢复也不等完整义务交付。四API .2s pausable tick、GPT Live必须real-time输入而不共享时钟，VAD、reasoning、并发/continuation协议与Grok等待屏障亦不同，不把latency榜归纯模型差。latency起点可为最新相关clarification结束，非统一用户发起到最终任务结束。

  Table6/7分别给条件结果，主Table4整体口径不能未经核实当这些marginal的算术平均；采用限明确逐条件失效与状态区分，不编造聚合公式或从数字不同宣数学矛盾。受控请求variant共享场景、未给跨重复/置信域；ASR/forcedalign/fallback及LLM语义评分加跨模型复核不是human gold，simulator699/700命中不代表所有用户/环境。English/无背景noise/人工duration及mock工具限定，无实库或生产声学/SLO证据。标准必要完成，不扩其他API官方文档或真实工具试验。

此三项复用必要与反侧，不默认深入/改书。共41必要（含1中心H）/9低关闭，269必要普通待办；三个新Books判断待作者，不冒日级完成。

## R53：第五批标准必要域独立复核

实际打开以下精确v1 HTML，不以作者RAW或“全文完成”标签代替审阅。12732复用R22信息论与单core准入，本次补§4.1–4.2、§5–6；12728实际§3–6，首轮输出截断的§4.5–4.7及§5另行窄取读完；12643实际§3–6/8，公式alt直接解析，保留小于号，未遍历无关附件。

- **[12732 Σ-LeWM](https://arxiv.org/html/2611.12732v1)**：训练期backward/inverse辅助与multi-step forward分开；Table1有单multi-step控制，§5.7有同base的B/I与MSE/DCL比较，不能把全增益归名为S-Information的精确最大化。主要Scene/PushT优势和其余任务噪声边界、3训练seed×5评价seed、raw-z反侧与投影头、loss权重敏感均成立。IsaacSim且成功筛选/测试成功frame作goal，不是实机任务人口。CEM迭代预算倍数不是同倍墙钟；本次没有审核Appendix B的latency，故只限定本文采用的预算结论，不声称论文没有latency实验。标准必要通过。
- **[12728 Dense/Outcome Rewards](https://arxiv.org/html/2611.12728v1)**：合成ask-to-commit的可控后训练反侧，而非临床疗效证据。手设utility−question cost与训练期entropy credit不同；单adapter分模式和隐状态屏障不是完整DREAM。300训练/60测试、support@12、诊断高风险仅2例及主要三seed/其余单seed界限已核。均分上升而高风险/采证退化、dense局部改善但seed范围重叠、step40同heldout后选而最终step60优势回落、biased SFT采样支持仍在而修复失败，均有具体表格承载。有限12次不见成功不证明真实概率为零；不授临床安全、统一最优lambda或所有RL不可能性。标准必要通过。
- **[12643 Simulation CV](https://arxiv.org/html/2611.12643v1)**：仅transition不同的双MDP；真实(s,a)重置sim、独立next-state与sim dataset、真实density ratio及冻结target条件下才有无偏gradient与variance结论。真实transition noise不可消去，理想gradient最优lambda不等loss-covariance EMA替代；实现精确mask为wψ<βw，learned ratio不能直接继承true-w定理。MuJoCo参数扰动“real”、10-rollout MC估计Q、最小预算Reg优于CV、更多sim及10倍update不是同计算账单，offline末50k平均非可部署最佳停止规则；全state reset与已知behavior/overlap限制保留。仅critic层证据，不宣actor梯度新保证或实机复现。标准必要通过。

此三项只核最低必要域与关键反侧，不默认深审或强造Books缺口。现44必要完成（含1中心H）/9低关闭，266必要普通待办；新六项Books比较尚待作者，原38项8I/15NC/14Only/1H及8项actualPOST继续有效。未授日级完成，发现范围不扩大。

## R54：联合搜索、VLA闭环选择与在线梯度的标准必要域

本组三份由root实际打开精确v1 HTML的必要域；作者可以复用，不要求再读同一Methods。它们仍是5～6分标准审阅，不因进入本批即改为深入或要求改书。

- **[12791 LLM AutoML Searcher](https://arxiv.org/html/2611.12791v1)，2+1+2=5**：实际§III、§IV-A/D/E/F/G的核心与§V；大段输出截断的§IV-G另行窄取补齐，不冒全部表格/参考文献已读。NCode编码已知离散选项，LLM从演化/随机生成的有限候选池中按历史reward排名，不是发现任意架构/连续世界。228k trajectory主要来自NAS-Bench-301及剪枝子空间；Llama3.1-8B SFT承担主搜索，Qwen3-8B GRPO只是另训的CoT分析版本，不能用性能接近证明解释忠实于主模型。候选训练的proxy reward更新top200历史，零样本意为不做目标域梯度适配，不是目标域零次评价或零搜索成本。

  T2I联合搜索结构/优化超参/数据配比，半深度半宽proxy仅2500step，选中1.3B MM-DiT再100kstep/128GPU约七天、四图每prompt/50采样步/CFG5做GenEval；GPU型号未披露，1:40是单proxy与完整训练步数比而非整个搜索/训练费用比。共同search space的OptFormer对照和架构/超参/data组合消融支持局部联合选择增量，不证明通用最优或跨厂商参数/token公平效率。NAS五个独立200step搜索、按validation选后报test，部分结果明确复用旧会议版，不能重新当本次新实验证据。CoT由Gemini分类，无机制干预/忠实性证书。仅保所测空间的ranking/联合选择与proxy外推边界；代码与总费用未核，不背书通用searcher或端到端降本保证。标准必要完成，具体Books待比较。
- **[12676 VLA Chess Adaptation](https://arxiv.org/html/2611.12676v1)，2+2+2=6**：实际§2/3/5及直接相关Appendix H实机评价协议。π0.5冻结vision、适配2.7/4.1B参数，50动作chunk/15Hz、每10动作重规划，stage token与两次连续胜出才切stage。MuJoCo随机专家只取成功示范、nested data与每配置单训练run；每个sim模型1000闭环trial/Wilson区间不等1000训练重复。末10%cooldown分支与同step trunk分开，低validation loss可选零成功模型，open-loop毫米error近似却闭环success差很大，支持“离线proxy不能代替执行评价”的局部反例，不声称真实机械臂已验证所有loss退化曲线。

  rollout/advantage/cross-fit/filtered BC未在所测预算稳定胜过BC；大value model记忆训练集使label不可靠，失败数据无可测收益，不外推所有RECAP失效（缺其原始pretraining与human corrections）。SO101真实任务为单棋王空棋盘搬运；259成功示范、10模型各25相同easy-schedule trial、居中棋子、以示范速度的1/3执行以适配部署latency，人工reset/grading但不在试次接管，setup fault才重试且失败不删。sim-init五对均好但单run/25例只能解释大差异，不授通用sim2real规律、延迟SLO或真实棋局任务能力。标准必要完成，具体Books待比较。
- **[12530 K-prop](https://arxiv.org/html/2611.12530v1)，2+1+2=5**：实际§3–6及必要的B.3/B.5训练与配置；不遍证明和所有实验附件。feedforward leaky network把路径上的嵌套指数滤波转为有限kernel basis，再递归传播gain，保存每synapse的多时间常数eligibility。核心近似是激活导数相对滤波变化慢；同tau用微扰避开分母奇点，不能称任意递归/Transformer精确在线梯度。深层近似误差累积、ReLU中位数好却离群更差、大tau减误差同时丢信号处理能力，均直接限制收益。

  O(n_tau n²)时间/存储依小数量distinct tau（实验常每层快慢组），不是无条件O(n²)或LLM规模实测。N-sum同初始化/LR的小网对照RTRL；MNIST1D/GSC与BPTT/OSTL比较并不全胜BPTT，Adam参数分别调整，B.3列8个训练seed，不把小模型近似扩作同预算大模型结论。全程online算梯度但累积后周期更新；past trace/current weights不一致、状态受更新干扰与噪声是§5.3明确压力。CartPole/LunarLander只部分观测sim，并非实机学习；硬件时间仅作者局部配置，不授general GPU speedup/复现。标准必要完成，具体Books待比较。

现47必要完成（含1中心H）/9低关闭，263必要普通待办；本组三Books待作者，前R52/R53六Books的实际进展由作者同步，不预判NC或整合。旧准入日期及有效层不重跑，未通过日级验收。

## R55：六项Report实读及Books窄处置

实际读回README的12118/12122/12125/12643/12728/12732六个新证据段，机制、关键反侧与来源权限符合R52/R53；Appendix B未审核不写成不存在latency实验，MedGemma不冒4bit量化。六段仍如实标Books普通待比较，不把53证据段冒日级完成。

再实际读BOOKS_BATCH5全六提案及Ch77:594–616、Ch81:140–154/1061–1091/1382–1393、Ch25:153–174。Agency窄NC的输入缓存价格/新输入/输出与全路径费用、Joi窄NC的待执行/消费交付/取消与真实effect分责、Σ-LeWM窄NC的训练期恢复辅助与部署MPC/物理校准分别有正文承载；不冒新contextstack、withdraw benchmark或backward DCL/SInformation全套已覆盖。三项具体NC通过，无新写位。

CARE-PO和Dense/Outcome保其独立局部reward/受控后训练反侧，不能据有限对照给跨任务无损预算或通用dense配方；这不否认所见负面证据的价值。Simulation CV具有可迁移的条件估计器理论，不以“仅仿真”否定数学机制；本次只保full-state-reset critic专门化与实际learned-ratio/EMA之间的限定，不直接迁移为LLM post-training、actor合法性或真实预算规则，更不将Ch32的actor baseline与该critic CV混同。按这个准确限定，三项仅报告通过，不强造缺口/深入/书稿diff。

前44必要的Books现可落实为8I/18NC/17Only/1H；作者仍须同步表格/正文/尾部数量，R54三项Books尚普通待比较。本轮无新增正文改动，原8个actualPOST保持有效；263必要普通待办不外部化，日级仍进行中。

## R56：后三项Books处置

实际读BOOKS_BATCH5新增三提案与Ch26:234–266的完整对应论证。12676窄NC只采用“离线动作误差、shape与小骨干赢家不能代目标consumer完整闭环”的判断，Ch26:252确有同bridge/原生路径/候选、离线MSE与实际动作验收分责；不声称书中已有Chess cooldown、全部sim或SO101实机selection recipe。12791保有限pool/proxy联合选择的新增实验，不将统一编码、局部对照或另训CoT归纳提升为通用最优/全路径效率/内部忠实性规律；12530保条件leaky/kernel递推分支，不用small n_tau复杂度改写LLM训练图，也不把approximation说成一般RTRL精确替代。两项Only保本地机制与反侧，不以领域名称/工作量或无生产实验作为拒绝贡献的单一理由。

新增1NC/2Only通过，无正文写位；47必要的Books合计8I/19NC/19Only/1H，9低关闭另计，263普通必要仍待做。作者应同步R54三证据与九Books的实际Report，随后独核写后接口；不重已验Source/POST，也不新增Source批次冒进展。

## R57：本批实际Report读回与普通checkpoint

实际读回README:596–650的九项证据/Books段及表头摘要/§5–6：R54三新证据、R55/R56四具体NC与五Only均已保存；NC链接/边界与实际owner一致，CV保有效条件理论而不冒通用actor规则，Σ未审latency不说未测，Chess反例主要sim不冒实机loss曲线。BATCH5旧“独核待root”停点已改为R53/R55已完成，queue当前43 arXiv必要＋4机构＝47必要、263待必要相符。未修改九项原日期/评分，未新增Books正文或重写原8项POST。

实际校验：319候选行、56证据段＝47必要＋9低关闭；45本地引用缺0、围栏平衡。当前V3 validator exit1，仅263项普通待Books错误，其他格式错误0；这是真实进行中而非格式通过/日级验收。限定tracked diff --check为0；untracked README与本REVIEW分别no-index --check无空白输出（exit1仅表示新增diff）。未声称全库无其他旧错或所有远端链接已验。

本轮保存普通可续停点：47必要的Books为8I/19NC/19Only/1H，低9关闭另计，263普通必要及其后续Books仍未处理；按queue顺序下一未分配为12521/12466/12412。发现已冻结，作者与root不再占有未分配Source，恢复只补缺层；不得把本批完成改成日报完成或外部归零。历史185/279与07-05 Stop保持暂停，不扩大旧日/Weekly，不stage、commit或push。
## R62 12324 WARC / MechEval 标准必要（处置待作者）

实读 exact-v1 §3 的流式先预测后更新、机制变化像素的基数（全图 copy-last 98.8% 不能作学会机制的证据）、测试时的每 transition 更新+replay、跨 recording 和闭环固定图搜索。机制识别来自游戏程序，不是感知自治；held-out game、各 recording 状态重置、有时限真实 notebook 与无时限主结果不得混写。近似 LoRA、初次动作反例及部分闭环未支持同样提升，不能授通用动态/全参数必须。必要层通过，下一步作者按已存条件作具体 Books 处置并投影，不重此前批。

## R63 四个边界待办的局部准入抽检（不以数量缩池）

独立实读 12248、11994、11962、11921 精确 v1 的完整题摘。12248 的模糊点另定点读实现假设与评价：元训练字典在小网固定架构、Sliced MNIST/Fashion 的同架构重复试验，尺度与局部规则所需信息并未建立适合 foundation model 的可行性；作者明示 locality 是 tunable、可增到近全局，声称一般“可以替代反传”只是研究方向。当前没有现有 LLM/Infra 判断或已证突破需改，拟转前置关闭；保留原证据，不因低分或工作量改判。不扩大到所有优化机制。

其余三项不按任务窄自动排除：11994 只保 matched 音频证据替代“进化 harness 增量”的具体负结果，保多重比较与领域边界；11962 是多 encoder 家族中 FID 与预训练转移评价因子的反例，不是只做视觉 data 扩量；11921 检验 TabFM 的替代架构，明确上下文依赖、少量/full 数据对照和 rollout 过慢反侧，能改变 World Model 消费判断。3项继续原必要层，不把 title+abstract 算已审。12248 作者尚未实际投影，当前报告318不宣称被冻结的最终数量；收尾者核原位置并投影审计，不改日期或其他有效项。

## R64 12393 AutoBuddy 标准必要（Books 待判）

核 [精确 v1](https://arxiv.org/html/2611.12393v1) §3.1–3.2、§4 发现/执行接口、§5.1–5.3 主要评价与失败对照。模拟组织的按日角色和权限图渲染成各工作面，引用文件精确绑定 revision 与底层数据，不可绑定则拒绝该构建；同一规则与记录产生可读证据和隐藏期望结果。逐 actor-day 的发现用请求记录作确定性匹配，区分未发现、重开已完成、他人工作及无义务背景；执行只在已匹配任务上开独立有写会话，以收件人/内容/记录差异而非完成自述判定。端到端用可评分的全体真实任务为分母，未发现计零；不把发现的假阳性执行副作用计入。前任务已污染起始状态而不再具可比性的失败项排除；actor-day 整体 harness 停止与执行中失败处理也不同。

一套模拟世界、94 actor-days、44位员工、120个有标签任务，同 harness 的17个模型各三次，零至七个记录冲突排除随运行变化；任务类型的二值/分项评分亦有区别。发现与执行排序分离支持两个接口分开测，不证明生产主动性或无需用户确认，评估给出的时间窗与准入器也不是自然流量。作者承认重开已做工作的虚警不进入端到端任务代价，故不能只看最终成绩判断误写成本；浏览/执行、任务挑选、变更 diff 和错误恢复均应按实际工作流计费，未测真实组织误操作成本或多会话 SLO。6分标准必要通过，保这组证据，不读无关附录或复现；Books 只比较是否已覆盖同一义务分母与状态变化双验收，不预判整合。

## R65 三个相邻普通项的具名方法停点（不计必要全闭）

- [12293 v1](https://arxiv.org/html/2611.12293v1)：冻结 Huginn 的深度候选成功集合在边际成功率匹配后仍非嵌套；分看 oracle 有正确样本和 Borda/LRM 最终选中。对同候选数或名义循环步的分配有效不等同真实端到端节省，生成长度和选择成本另计；PPO 用训练答案作奖励，按任务选配置后冻结测试，不在实际推理偷看正确标签。接续只核主要表和策略退步，非全 Appendix。
- [12243 v1](https://arxiv.org/html/2611.12243v1)：生成空间中靠几何近邻算 recall 会被异常点扩邻域且混淆支持不足与集中；现实样本半径按实际人口平均限幅，后续容量匹配才约束样本分配。按作者 mode dropping/collapse 的明确定义读受控 Gaussian/CIFAR 干预；DINOv2-Large 的图像特征、固定 k 与局部插值不能冒充真实模态分布。接续只核匹配容量、实际生成器结果和费用分母。
- [12300 v1](https://arxiv.org/html/2611.12300v1)：把改变规则/词汇的活跃模块集合和只改可见权或状态的同理论操作分开，新增模块私有基本 fluent 有初始值合同。定理的有限 ground、固定子语言与独立模块条件不能移给任意运行中的扩展、提供者或互斥操作；有限 ASP 展开可指数，求解实验不是生产并发。接续核 §4–7 具体保守/交换条件和性能工作点的必要面。

## R66 12300 RAT 标准必要（Books 待判）

定点读 [精确 v1 §4、§5.1／5.3–5.5、§6–7、§9.4](https://arxiv.org/html/2611.12300v1)。普通动作不改 active module set，旧因果描述同片段语义适用；装卸时执行规则读取发生前、结果静态约束读取发生后，还须声明私有 fluent 如何初始化。独立／只读扩展在明确限制下保留旧动作的投影后继集合，但装载本身仍可能因原静态律＋惯性允许多个旧状态而改变旧面，不把“词汇不重叠”当充分隔离。两路装载顺序还需可启用且互不改变 initializer 的输入有效域或结果；卸载重载不自动回滚已提交副作用。不是任意插件／策略组合的语义或权限保证。

有限 ground 公式的转换可能因枚举初值/源态变大，所测 ASP 实现只支持明确列出且无状态依赖的 initializer，固定界一步求解不代表增量全长扫描。三个大小不同的生成 workload、指定 Mac/CPU 和 wall/memory上限包含程序构造/grounding/搜索；少量 harness 单模块 trace 不能用来证明双模块条件或线上并发。保存模型法则、initializer、运行实际映射与求解费用，6分标准必要通过，不遍历全证明附录，Books 按 Ch84 的注册/激活/运行状态与跨模块效应实际差额待判。

## R67 12293 Depth Portfolio 标准必要（Books 待判）

在 R65 基础上实际读 [精确 v1 方法与评价](https://arxiv.org/html/2611.12293v1) 的同深度数/预算对照、表2–3、§5.3–5.4 与直接负侧。固定 Huginn 的四数学／代码任务里，低 latent 更新不保输出、边际成功相同不保成功集合嵌套；名义同预算混深度扩大 oracle coverage，不等选择器已找到答案。强浅源在 MultiArith 高预算饱和，混合优势可消失；Borda/LRM selector 后准确率在 SVAMP/MBPP 随预算有波动。PPO 只一种反馈优化器，训练答案另用，选参后在独立测试集固定；同 cap 优于 uniform 不能冒固定单次 baseline 等费用，SVAMP 高 cap 反耗更多名义步。循环步数预算排解码/选择与部署全墙钟，全部动作策略训练、候选物化、选择器和数据费用仍保，未授其他模型、服务 SLO 或循环状态普遍收敛。5分标准必要闭，Books 具体比较后决定。

## R68 12243 CADMA 标准必要（Books 待判）

定点读 [v1 §3–4／§6 的决定性方法和对照](https://arxiv.org/html/2611.12243v1)。使用真实侧近邻半径（全体真实半径均值限幅）形成邻接，随后容量1的二部最大匹配限制重复使用同一生成样本。两边样本数相等才在同基准对照；几何已覆盖的实样配不到不同生成样，定义为该文 drop；已进入支持的生成样匹不满真实对应，定义为 collapse，不含无邻居的全部缺失/离群，也不是语义模式本身已辨识。最大匹配是给定图的精确计数，半径与 embedding 仍是估计假设。

受控 Gaussian 密度迁移与 CIFAR 类替换测试针对已知改动的诊断趋势，不是对任意分布取到真实 recall。主要 DINOv2-Large、k工作点和同人口匹配；正文明确真实生成器没有精确密度真值，不采用附录 B/C 中未核的数值。单 H100 相邻/匹配开销不能当在线生成吞吐，对称性在 collapse 仍非完美。必须计特征抽取、近邻/构图、匹配及样本量变化；未证跨文本、音频或人为感知通用。5分标准必要通过；后续只考察 Ch66 是否已覆盖禁止重复支持及不同故障分母，未决定整合。

## R69 ECOS 12232 标准必要（Books、正文待作者）

独立读 [exact v1](https://arxiv.org/html/2611.12232v1) 的核心 command-level credit、评价、消融与限制。区别 Teacher 条件导致的 token likelihood 改变和真实行为收益：按相近观测与相同允许动作集聚合位置，比较实际命令的环境反馈；同一命令级优劣用于约束当前蒸馏权重，也用于监督将来生成 Teacher skill 的分析器。Actor、分析器和 Teacher 是同一底模的不同条件，不是独立裁判；有外部标注的监督初始化，不是零标注。

Qwen2.5-3B/7B 的 ALFWorld、WebShop 封闭任务；三评估 seed，报告 exact Success/归一化分数或类别宏平均，无需部署时 skills/在线分析。核心反侧是提供同样命令条件下移掉两处环境反馈，以及把命令监督扩到整条响应的反向消融；后者在小模型 WebShop 明显变差，不证明一切场景的首要瓶颈。观测聚类只是假设，不证明潜在环境状态等价；未见任务只代表该评估划分，不证明真实界面、长期或所有Agent迁移。6分标准证据已达，未做独立复现、书中采用或改分。

## R70 Worked-solution data 12225 标准必要（Books、正文待作者）

独立读 [exact v1](https://arxiv.org/html/2611.12225v1) §4 关键评价与 §9 限制。对同模型两条人工规则，从仅规则文本与规则加程序写例解生成自训 targets；同以最终答案正确筛，微调/评价去掉 support。训练题只要求单段正向应用；两段顺序复用、没在训练题出现的参数值、后续新题与独立生成 bank/new seed 区分练习准确率与组合迁移。

同训练遍数的反侧是例解使捕获文本更短，但习题正向成绩相近并不能排除组合差；延长例解路线缩小差距，故不是不可弥补的先验；等遍数、域 token 和总成本不是同一控制。不足证明梯度流解释就是网络机制，或训练 answers 从无隐式组合步骤（作者未完成全面语义扫描）；两条人工规则和主2B结果也不能推出一般 SFT 配方。6分标准证据已达，未代作者判Books、读无关附件或改分。按原318计 59必要＋9低关闭＋250未达必要；52原处置仍有效，新增7待Books与正文。

## R71 RAIL、WM-PPO、Good Views 反例必要域（Books、正文待作者）

- [12251 v1](https://arxiv.org/html/2611.12251v1)：教师读取完整状态，学生只有原始受限观测；先在同真实状态成对观测上优化跨视角表征，再冻结编码并阻断 RL 目标反传，以免教师策略把有效但学生不可见的信息重新塞进表征。作者仿真对照考察模仿差距、组件消融及同环境新行为迁移；无任意学生观察的可实现性证书，依赖教师/学生视角真实配对。6分标准到核心结论止，不能泛称私有输入泄漏的形式保证或实机验证。
- [12200 v1](https://arxiv.org/html/2611.12200v1)：World model 给未执行动作的后继观测，PPO critic 估当前策略在该后继的成功价值；margin 仅在用真实续跑校准过的区间向策略排序/value target 供信号。195组观察排序单证据不成为任意状态有把握，三次续跑也非真实成功概率。保相同真实步数但更多训练 GPU/time、本任务不足或高 margin 稀少时的退路。有限文本交互、二值终点与同初始模型的结果不能授 inference 需要 world model 或经济上净胜；这里不采用外围 ScienceWorld 应用。6分标准。
- [12137 v1](https://arxiv.org/html/2611.12137v1)：预测项惩罚同场景变化，但对软 Gaussian 匹配，多余独立扰动可增加原子数且正则收益超过预测成本；比较整个 scene-only 类而非只与某一个初始化。四状态见反全局 scene-only；另一个512D结果有完整场景基、谱隙、精确白化与 pooled 正则才推出非零最佳旋转对齐误差。只支持指定目标、系数/采样口径的反例，不能推仅白化目标错、所有 JEPA 失败或真实任务必留干扰。6分必要通过于具体否定命题；若对应书稿竟宣称普遍必保，才定点深入相关反例与原命题，不默认扩全证明或改书。

62项必要＋9低关闭＋247未达必要＝现有318；原52处置不变，10项已读必要等作者投影/Books。普通待办保持，未DAY。

## R72 五项标准必要域（Books、正文待作者）

- [12109 SkillDuet v1](https://arxiv.org/html/2611.12109v1)：按轨迹产生的 local skill 推 token 条件蒸馏，另按对留出轨迹响应变化择近期片段与 global 合并；部署读更新后的全局元数据，不把训练时所有特权知识等同推理可见。matched SEED-API 保相同底模、外部分析器与 OPD 基础，冻结参数交换 global 是结构比较，但 Strength 的变化不是事实或单调收益；封闭环境、测过的 retention 档及整批聚合分母不保任意任务。6分标准；分析、蒸馏、整合和 serve 匹配均费。
- [12097 DcLBC 精确 PDF v1](https://arxiv.org/pdf/2611.12097v1)（HTML404已恢复）：读§3.2与§4/T1–2决定性段。同文档竞争者的温度只施于 intra-document 分支、按 gold 与最强 sibling 的差值停止梯度；按 chunk 在 key 增共同项，使注意力明确看到后池化的边界，而非把所有词相互遮断。固定 logits 下分配熵的数学变化不等通用排序正确。ModernBERT/ColBERT、8*A800 BF16、同三训练语料及末 checkpoint，ConTEB 与无长上下文 NanoBEIR 分开；个别子任务反退和 ablation 分栏不等所有训练资源或部署吞吐已控。6分标准。PDF页眉 Nov9 提交标签不改 Nov10 公告归属。
- [12079 GPU kernel 生成 v1](https://arxiv.org/html/2611.12079v1)：固定7B、30个选定KernelBench与V100判断 compile→correct→speed，四种使用方式不跨题混分。增加角色和诊断的早期版本低于直接生成；在受测设置，能力匹配的目标与可执行正确性筛选下的多尝试是主要差额，部分重写反馈反退。更多候选费不为零、30固定首项不是代表全生产、局部核吞吐不代表实时SLO。6分标准，不授代码已复现或任意核可换。
- [12068 MIRIX-2.0 v1](https://arxiv.org/html/2611.12068v1)：完整记录先走证据库 commit，图建表另失败不撤销已有事实，图与整理回写是派生层/受限读取，不以图主键替 provenance。M0、M1、M2 是本文配置（base/graph/graph＋异步整合）非连续真实版本；QA整包性能不能归因六写入者/合并质量，未披露记忆长度与吸收 token，回答 token/图计数不替真实写入费用/删除证明。6分标准，未判实际 Ch77 差额或写书。
- [12031 ReLU Bayes v1](https://arxiv.org/html/2611.12031v1)：正齐次单元可配比重参数化保持网络函数，却改变参数 Hessian/近似边际似然；先做选择过的 canonical 代表再拟合，等价于在原表示运输先验。保所述函数类/特定近似及后置操作，完整 normalization 网络不继承对称性，作者 ResNet 检验仅 last-layer 且预测未必改善；不把不变性等同 posterior 准确、所有模型校准或上线安全。6分标准，不验无关全部推导/一般LLM。

累计67项必要，9低关闭、242尚未必要＝318；原52已有处分不变，15项已读待作者。并无新增外阻或最终报告验收。

## R73 三个具名标准必要（含 11102 原件恢复）

- [12060 COMPASS exact v1](https://arxiv.org/html/2611.12060v1)：把 LLM 外部可变模板库的 DAG 当作从叶子执行反馈学习的 traversal；只有节点真实子候选可用，统一语义表示不固定 action vocabulary。DAG-Greedy 同库与 generator、仅不用学的价值函数，是局部对照；图扩展还以反复失败和学习稳定性门控，不可从任意执行失败归因模板缺失。只支持学习型结构化检索的窄机制，数学建模/求解业务效果不当本项目贡献、更不授任意新图无须训练。5分必要。
- [11947 demonstration value exact v1](https://arxiv.org/html/2611.11947v1)：在同批初始状态和同回合的首次成功时间上重算 deadline，而不是分别换策略重跑；示范成分和环境允许时间会共同改变每份示范的似然价值。低维 recurrent BC 的抽样按长度给出不等更新量，回归 multiple 是测过规模/两任务的近似，不是固定数据兑换公式；暂停/重抓观察也不证策略内部因果机制。受测小仿真不能外推真实 VLA 普遍闭环质量或最优 mixture。6分必要。
- [11102 exact PDF v1](https://arxiv.org/pdf/2611.11102v1) Web cache miss 后由官方 URL 直接取 PDF 200，PDFKit实际解析；非外阻。固定同数学题、提交指令和新会话，分别改变 draft 及 options，且保留原本无 parseable output 的明确人口；失败 draft 仍可作为条件有用状态，不能把格式合规或候选提示当解题质量。比较相似 token 量首尾保留时 context 支持并非数量独占；原候选包含 reference 与干扰项，恢复并不修本来就正常提交但错的答复。198个选定失败样本、原预算停止与第二模型方向复核只在该条件下，不给无 reference 任务通用阈值或所有反复推理收益。6分标准；无复现及 Books 判定。

累计70项必要，9低关闭、239尚未必要＝318；原52已有处分仍在，18项已读待作者。没有新外阻或Day终验。

## R74 五项核心必要：选择越深或预算越大不是同一保证

- [11937 witness v1](https://arxiv.org/html/2611.11937v1)：架构读到的不是抽象“更高阶”本身，而是实际权重可枚举/可计算的 witness 集及其温度；保持对数间隔需计其数量，低权边乘积又引入路径长度成本。深度界是按声明的二步关系逻辑，不授自由提示长度或训练可达；有限图分布和位置偏移实验只在所测 family 有效，不能把某个可化的partition套任意路径计数。6分标准。
- [11887 nearest-of-m exact v1](https://arxiv.org/html/2611.11887v1)：冻结特征、生成多候选且只优化最邻近匹配可改善离散多未来的覆盖；`m`既是训练选择人口又影响模态权重，更多候选不能等同合适的预测分布。枚举合成与真实BAIR的欠分散相反，模拟Push-T recall未过 seed 波动、两闭环规划无提升，局部生成比较不能签真实控制或聚合带硬件保真。6分标准。
- [11910 deadlines exact v1](https://arxiv.org/html/2611.11910v1)：超时直接执行已验证 fallback 时，问评的是实际到达并产生的动作价值；回答和 fallback 一样时早到也不增加效用。受控模拟/Bayes参考与共享GPU例支持“质量与到达相关且需要联合评价”的一般接口，不将科学业务/物理取得结果引入、也不把最佳参考当通用部署能力。须保安全fallback依赖、承诺效用和同负载时间，不用单吞吐/准确率代理全部。6分标准。
- [11152 CLIP few-shot exact v1](https://arxiv.org/html/2611.11152v1)：同网络参数选择与 optimizer 二阶估值需分开；在少样本支持集，固定单步长度后更换预条件/方向仍改变全训练参照上的推进，不应只把弱表现归于 full FT 自由度。对照是11数据集、3个CLIP骨干、若干shot；完整数据参照不可直接当新任务可用、跨层幅值与方向角色不同，不从局部均值宣布所有Adam/LoRA普遍输。5分标准。
- [11079 sub-4-bit calibration exact v1](https://arxiv.org/html/2611.11079v1)：按低位后最脆弱的任务族补充校准文档的效应依赖 quantizer/bit 与人口，不能用统一 PPL 替目标任务。错误答案标记仍保多数局部收益，支持分布覆盖而非“必须提供正确标签”的限定反侧。四seed六模型并非同每组 token 数，FragCal 与一般语料份数不等，层调参与其他切片反退仍需计费；不是通用低位最优配方或纯内容因果。6分标准。

累计75必要＋9低关闭＋234未达必要＝318；23新增必要待作者Books与报告，旧52处置不变。

## R75 六项标准核心必要：候选对象、可复用状态与验收分母

- [11114 CompCRC v1](https://arxiv.org/html/2611.11114v1)：每请求最多由一个 stage 接受，**全请求**上的错误接受贡献分解为其接受份额×被该 stage 接受的人口误率。候选预算/阈值先冻、独立挑选、再由专用 held-out 逐段认证，不满足走预先规定的fallback。条件可交换性下取整个随机过程的边际期望，不给每次选中的级联/流量时点都安全或低 conditional error；不能加各级条件误率替本式。6分标准, 没有追加完整证明、上线条件或 Books 假设。
- [11027 MoTo v1](https://arxiv.org/html/2611.11027v1)：语言分路保各自 normalizer、pre-tokenizer 与合并顺序，再按真实可共用身份统一ID；不是在现有模型改词表后直接保 embeddings。轻量同预算含近2K路径与大型不同词表比较；单设置一次训练、误差条是样本不是训练种子，覆盖语言路由/代码混合和工程成本不由均分替代。5分标准，局部实验不证明社会或全模型公平。
- [11020 UFR v1](https://arxiv.org/html/2611.11020v1)：构造全局一致的表示与破碎表示，再用只覆盖原输入空间一小部分的相容任务适配，比“任务冲突是所有遗忘的前提”更窄而具体。构造面具与样本难度会影响可学性，大跨度张口或别种变化有反例，不把局部保留当任何连续学习、全模型或可识别内部统一性的保证。该因果命题只留受控例，普遍说法仍是作者假设。5分标准。
- [11010 Lightfoot v1](https://arxiv.org/html/2611.11010v1)：把 graph 与同义归并限制为全部带 chunk 来源的已固定抽取的派生对象，删除后确定性重算与相同保留抽取重新建索引比较，而非只查原 chunk ID 消失；建库每段一次大模型调用，查询／删除阶段无该调用不代表无 I/O、存储、图维护或下游生成费用。有限 MuSiQue 与已给类型/样本条件不足证明归并含义保真、其他消费者/备份已删除。6分标准。
- [10984 CCL tuned v1](https://arxiv.org/html/2611.10984v1)：用观测近期 collective 的时间轨迹先区分持续竞争与瞬时尖峰，再决定候选配置调整；无竞争静态基准仍近优，避免每个抖动发起重配置。已核 Chameleon 多GPU微基准/Delta规模、matched NCCL CUDA 版本和配对读取，不能从再调后微基准推出整训练保持、其他硬件/拓扑无震荡或吞吐SLO；检测延迟和配置切换不免费。6分标准。
- [10996 evaluability v1](https://arxiv.org/html/2611.10996v1)：测试标注和模型在同批点的输出可以共享给训练时，待估是独立目标人口上的 error/score；模型会对未见的长尾不同，黑盒打分在此类假设下需要小有效支持，而额外能询问模型是否通过预设 self-corrector 是另一份权限。不能从真实数据可能头部重直接认证任意污染集可用、概念类可锁或有现实自纠器；未扩理论全部变体。6分标准。

81项必要＋9低关闭＋228普通未达必要＝318；29新增必要等Books与正文，原52已处置保留，不授DAY。

## R76 四项标准必要：长时运行与训练更新条件

- [10982 Think or Remember v1](https://arxiv.org/html/2611.10982v1)：客户端决定 transcript，服务端决定真正重放旧 reasoning 与缓存哪些状态；编辑重算从首个变化处始，不能按所删 token 数计价。处理 token 与 attention pairs 是架构成本代理，复用生成状态、只复用 prompt、无复用和实时续跑是不同账。648次路径上计数对应，不等货币或任意设备时延。真实分岔续跑有行为差异，无成功结果的分支只给成本反侧；batch1推算临界点超实测域，未把 R1 无成功推为策略改进。6分，保长度、复用、生成长度/任务与设备一起冻结。
- [10884 Executable FSM v1](https://arxiv.org/html/2611.10884v1)：过程状态在模型外，工具权限、转移和结束三处约束；不把在上下文重述与持久可执行状态混为一谈。主基准 guards 看 account、调用和顺序，不裁定主观任务质量，规则只覆盖所声明程序。同 200-account SOP 的多对照/消融仍受任务与运行时限制；很小收益的强模型和过严 guard 拒有效分支要保留，未记录确切版本的扩展不能签一般改进。6分标准，不实施该流程或修改开发环境。
- [10873 BRAT 精确 PDF v1](https://arxiv.org/pdf/2611.10873v1)：已读§3样本内/同题分离 rollout、§4 directional saturation/SymMax、§5对照与§6边界，HTML 404 由正常 PDF 恢复。重复 rollout 方向在分离样本退化；按优势符号让新旧概率比接近方向边界时逐渐失重，组内最大绝对残差缩放而仍居中。序列层保证不自动转给 token surrogate；离线三底座不等在线多模型，后者为 Qwen3-8B-Base LoRA、数学验收与有限 seeds。多 pass 节省采样却增加训练次数，等轮与等优化步须分看，不给保证收敛或任意 reward。5分标准。
- [10866 Deletion Tuning v1](https://arxiv.org/html/2611.10866v1)：选择哪些 gate projection 元素置零，与任意加新权重、随机稀疏或事后压缩是不同可更新子空间。多模型/三种后训练方案中特定大模型设置可接近 FFT；具名 held-out 和旧任务保持、稀疏随机/LoRA控制不能移到任意任务或小模型，基座128次未见不证明能力本来为零。磁盘重建只计掩码与已有 base，不计训练优化器及完整产物；稀疏不自动让稠密 kernel 更快。5分标准，不加运行速度或全部训练等价的主张。

85项必要＋9低关闭＋224普通未达必要＝318；33新增必要等Books与实际正文，原52保留。

## R77 五项标准必要：选择、状态与成本分离

- [10895 RSE 精确 v1](https://arxiv.org/html/2611.10895v1)：给参考分布风险目标后最小化标签分布 KL 下的脆弱度，不是任意 OOD 鲁棒。Brier 风险、标签条件风险及统计量使内问题和重复更新结构化；截断用于求根近似，稳定条件不是任意初态全局最优。合成/协议规定的标签移位与 CivilComments/HuffPost 自然切片各验，不能拼成无条件保障、更不把分类器加权直接移到模型生成路由。5分标准。
- [10894 RAGu 精确 v1](https://arxiv.org/html/2611.10894v1)：先按任务角色对齐候选轨迹、粗筛再按目标 policy 兼容度评分；消费的是 flow guidance，不是给模型多拼输入或改变权重。与同候选池的 in-context 基线及静态目标引导分比，模拟25次/现实10次的有限 task/部分成本不能拼成交叉形态无损。视角/遮挡能破坏对应，base action prior 缺失不由 guidance 补足。6分标准，限良性动作适配与评价。
- [10881 GS3R 精确 v1](https://arxiv.org/html/2611.10881v1)：每次合并保恢复奇异几何的有限状态、用全局秩预算分配；分阶段调入只降低峰值活跃对象，不改变数学目标。GLUE及配套 vision/多模态已用对齐资产；20视觉任务展示保状态会付存储与准确率、不能从该数字给任意长任务链或异构 tokenizer 保证。5分标准。
- [10855 Tensor composition 精确 v1](https://arxiv.org/html/2611.10855v1)：张量是域到值映射，分开值变换、索引与 reduction；已证明的有限格式无关重写仍须高效表示/求交/枚举剩余支持，不是“稀疏格式不再有成本”。作者明示 cost model 与实际 codegen 为后续工作。6分标准，拟准入的“实际编译”必须改写为可用于 IR 的代数机制，不能称已实现 sparse 编译器或任何内核加速。
- [10848 MultiTurnRoute 精确 v1](https://arxiv.org/html/2611.10848v1)：router同时消费对话状态与按模型估计的 prefix；选择打开的回复反过来改变下轮。静态 replay 固定后续输入/已评回答，动态由模拟用户产生后续并记后端费用；后者不是真实用户评估。公开价格、假定缓存折扣（不等实测驻留）与持续负载缺失，需保持模型池、价格、延迟及费用口径。6分标准。

90项必要＋9低关闭＋219普通未达必要＝318；38新增必要等待作者具体Books和正文。原52处置仍有效，不改本日窗口。

## R78 五项标准必要：对照、代价和支持域

- [10857 Volterra v1](https://arxiv.org/html/2611.10857v1)：逐层二次组合的阶数与可表征构造，和单层带归一 attention 的反侧是不同证明；阈值不是实际好用宽度，多个 attention 层复合是公开未证。光滑紧致流形的逼近条件及有限半径展开不批准大模型总能力排序；pixel diffusion是局部实验，保非线性/层数待验。6分标准。
- [10852 KeyASRBench v1](https://arxiv.org/html/2611.10852v1)：按事先界定的完整短语及重复输出计错，与 WER/MER 分母不同；录音组 bootstrap 保本组共变，不处理更高层 series，challenge/control不同请求时点和未固定API版本留混杂。绝不从短语差外推业务功能、真实用户总效用或模型普遍排序；标注也不是两人独立听审全量。5分标准。
- [10785 P2O v1](https://arxiv.org/html/2611.10785v1)：局部 clipped preference 步与全局 reference-KL 分别限定局部过冲与累积漂移；裁剪、KL去除两组反侧显示精度/漂移不总同向。offline 固定反馈的结果对 clip半径/步数、预算敏感，不认证更多epoch必好、在线探索或任意标签偏差。5分标准。
- [10750 AERO v1](https://arxiv.org/html/2611.10750v1)：用集成不一致分配昂贵 oracle 查询，同时把高度模糊的比较另处理；拿确定 RM 当 oracle 是隔离噪声设置，不代表人类反馈。固定比例同 budget 多seed只有部分比较优，基线改造不同于复刻；标签比例节约不是多模型全成本较低、也不适用于线上真实用户。6分标准。
- [10738 CAELUM v1](https://arxiv.org/html/2611.10738v1)：语义候选簇未涵盖 reference 时，任何 threshold 不能覆盖；matchable 条件下的校准资格和预预测 stratum 的误判惩罚不等全人口 nominal coverage。在固定等价匹配、交换性、与 val/cal 分拆下成立；澄清提示和额外样本可扩大支持但要付费，不能从 entropy 各项推出模型知道/不知道的真实因果。5分标准。

95项必要＋9低关闭＋214普通未达必要＝318；43新增必要等待作者具体Books/正文同步。保持此前52处置，不宣当日完成。

## R79 五项标准必要：输入接口、测量目标与历史前置资产

- [10730 precision wall v1](https://arxiv.org/html/2611.10730v1)：固定步数下最弱方向的残差可见，而平均损失会抹平；常数占主导时步长比和局部动量稳定线，零阶又有估计噪声地板。第一批比较两参数共同变更而不确定，后有冻结的同 step 预测实验、短预算反侧和谱条件；网格容忍不等任意精确预测，也不移到全网通用默认常数。5分标准。
- [10694 visual ToM v1](https://arxiv.org/html/2611.10694v1)：同题视觉／文本和分层 scaffold 的功能测量能定位“身份/位置正确仍缺可见性/跨帧事件”。某些全 oracle 已给中间信念甚至完整答案链，不能用它证明纯感知因果，保 MindPower 的感知-only 协议及自动 parser 反退。固定 provider/模型与场景，不从文字说明效果恢复内部模块或所有视觉推理归因。5分标准。
- [10693 machine-hearing v1](https://arxiv.org/html/2611.10693v1)：同一 Omni base 的冻结/共同适配无法闭合部分前端输入域，额外谱和时序输入通路与换编码器不等。固定 Whisper 的两支消融改善偏短、非常规采样条件，长输入收益变弱；保原 ASR/音频任务回归，勿扩写科学/医疗应用、采集或诊断，也不赋予一般感知部署能力。5分标准，仅 multimodal input contract。
- [10684 LoRA audit v1](https://arxiv.org/html/2611.10684v1)：错 base 与无效近零 adapter 是两种污染，短 probe 可发现后者而未必发现前者；Task0 和单 adapter 冻结参考以及 probe/系数选择/test 分离。配对 full-test 差额主要由错 base，不能等量归因两瑕疵；负系数搜索是受限 trade-off、非新支配算法。版本和 delta norm 是必要不是充分资格，不给安全内容判断或任意跨基座合并。6分标准。
- [10683 TransMem v1](https://arxiv.org/html/2611.10683v1)：时间戳静态事实与显式旧→新转折分别读；用已有端点从 query 锚开始，更新 query-rooted 检索状态而非任意邻居。Chrono、flat transition及固定深度是在同锚处的不同对照，结果仍在两 Qwen/个人文本 benchmark；更老/矛盾/错误检测需要可见来源和更正，检索节省不能覆盖离线制备、权限、隐私及删除。6分标准。

100项必要＋9低关闭＋209普通未达必要＝318；48新增必要待作者具体Books与正文，不提前授日级完成。

## R80 六项标准必要：表示、校准和版本验证

- [10659 Pandemonium v1](https://arxiv.org/html/2611.10659v1)：长时主干、跨说话者编码状态与 diarization mask 精化是分层机制，保oracle 与预测 diarization 两人群、弱标签与配方替换的对照边界。能跨固定30s窗且读取其他 speaker 表示，不等源识别与转录端到端共训练，不从固定贪心、多会议指标推出任意人数、重叠和设备 SLO。5分标准。
- [10655 STABLE v1](https://arxiv.org/html/2611.10655v1)：任务切换后围绕 inherited 权重用软 primal–dual 距离预算加减回拉，与静态正则不同；旧任务 margin 界基于距离分类头、局部条件/表示诱导的估计，不证明 Adam 迭代处处预算可行。实际 ViT/CLIP 冻结 base 及 LoRA/prefix、原协议控制，新旧任务样本/协方差与全调参付费，不授通用 LLM 不遗忘。5分标准。
- [10649 MACaQ v1](https://arxiv.org/html/2611.10649v1)：层内变换、Hessian shared-scale 与轻量整数翻转免跨层同步，恰因此不能补偿跨层传播。隔离中间质量、原生 kernel 与完整生成，各模型/图像设置不合成一个性能承诺；层内校准资源和在线 transform 不是同成本，也不得从消融称贡献彼此正交。5分标准。
- [10646 cross-lingual edit v1](https://arxiv.org/html/2611.10646v1)：关联记忆编辑的目标语言 key 可达到才有作用，平行和正交残差决定作用是否与其原目标更新同向。只动协方差系数不能修正正交项；目标oracle层和有限预测族是不同反侧，不证任意共享知识不存在。局部先验, 对齐带来 XNLI/另一设置反退，不能作任意编辑或安全泛化结论。6分标准。
- [10634 CVSA v1](https://arxiv.org/html/2611.10634v1)：精确 token softmax 分解需漏掉质量和补集向量差共同确定输出误差；部署 page-max 只代理，过接收与重用滞后须显式测。补集再混合不自动精确（若只取一部分补集），全 KV 仍驻留、只少读；主短输出与长推理不同，模型/gqa、batch与长度固定后才能谈取舍，不从 kernel 或理论推端到端质量。6分标准。
- [10628 identity under transition v1](https://arxiv.org/html/2611.10628v1)：同可见状态/协议换 base 的行为差异需相对同模型重载，语言承诺和判题行为不是同指标。96多选情境、每个五种子、三个底座不能视作实际工具执行或更多独立情境；部分重试扩大长度上限以及评估者按文本选择，需同样限制解释。没有显著漂移不能作等价，模型配对和旧档回退仍应另验。6分标准。

106项必要＋9低关闭＋203普通未达必要＝318；54新增必要待作者具体Books与正文。旧事件归属与原52处置未变。

## R81 六项标准必要：模块表达与完整执行代价

- [10610 forward-only v1](https://arxiv.org/html/2611.10610v1)：从当前材料下的激活角度离散度选择受改权重后做降秩，不是任意梯度优化的等价重写。区分用子集估计的真实计算与完整集比较，GPT-J消融里 backward 带不同峰值，离线标定和 SVD／矩阵改写不免费，局部适配指标不签生产多租户动态上线。5分标准。
- [10600 InfoOrgBench v1](https://arxiv.org/html/2611.10600v1)：在固定记录下核库存完整和源给定层级是两个对象；上层关系放错仍可全文件保留，匿名/无序评分也不判任意替代结构错误。150任务来自三源且同族复用，不能视作独立题库或声称某 harness 一般不重要，有些正确 owner 不能从输入唯一恢复。5分标准。
- [10594 OneReel v1](https://arxiv.org/html/2611.10594v1)：scene 负责 query ownership，但可跨景读有界参考帧；逻辑稀疏以局部密集打包加少量拷贝执行，多卡通信由 scene workload 决定，均匀 token 不同负载。与同配置密集及已有稀疏分别比较，xDiT 的视频模型/跨场景一致度评价不等任意时间保真，聚类、帧复制/同步和通信要计，规模与场景分布换后另验。6分标准。
- [10577 global context guidance v1](https://arxiv.org/html/2611.10577v1)：对同一模型特征使用观测到的全局分支、替代另跑 weak-model，距离控制 infill 与选择 head 的消融要分开。跨任务固定头选择不等内容无关普适策略；每模型前置选头/阻断和额外工作不能被“没有第二个每步 forward”抹掉。5分标准。
- [10560 QK-MAP v1](https://arxiv.org/html/2611.10560v1)：Q scale影响分布尖锐、K scale影响其它 query 的吸引，可将幅度信号转到周期相位而不令周期基向量随输入变长。多频降低简单混叠不保证全域单射，full learned residual/投影仍须实测。190M至7B按规模配 budget，但残差配置与FFN宽度改变，局部平均八任务不保证每项收益或彻底替代 QK-Norm。5分标准。
- [10556 twin tables v1](https://arxiv.org/html/2611.10556v1)：输入读两表均值，输出在两份归一分布间选 token-conditioned mix；可预存 gate 或折输入不消除两次输出 head。输入/输出单独去除的重训矩阵与已训练模型两侧同改必须分开，1B MoE损失/下游排序反侧、单训练 seed 与跨组不同评价不签稳定收益。5分标准。

112项必要＋9低关闭＋197普通未达必要＝318；60新增必要等待作者具体Books与正文。仍非DAY。

## R82 六项标准必要：评价分母与条件性替代

- [10553 MetaBFM 精确 PDF v1](https://arxiv.org/pdf/2611.10553v1)：固定环境下改 reward 与新环境辨识/探索不是一项零样本能力，混合可用/不可用奖励监督，推理显式在探索、利用及奖励推断间取舍。DM Control 的同 BFM 从离线到在线训练有数据覆盖反退，混合奖励不在所有环境改善、MetaWorld单训练run；新环境不能脱离选择与交互费。5分标准，HTML404由正常 PDF恢复。
- [10552 TIGER v1](https://arxiv.org/html/2611.10552v1)：同一文本渲染成图、按文本成/图失败选择训练样本，自己转录后能解与直接看图判断分别测试。视觉 attention 路由是功能解释而非唯一内部机制，渲染只控制语义仍改变字符/通道长度，固定解标签及抽样的选集不等所有自然图。保持 SFT、DPO和图条件RL比较，不将其数学测试扩写成领域科学结论。5分标准。
- [10541 AFVE v1](https://arxiv.org/html/2611.10541v1)：作为无需解释的独立产物，当前框架采用与泄露已弃框架分开；相同日期里固定事实/长度/语气等，两独立人审和仲裁。0历史基线仍暴露旧框架，且只有合资格对话才量旧框架泄漏；11配置不能解释模型机制、行为对实际系统写入也未测。5分标准。
- [10536 temporal competence v1](https://arxiv.org/html/2611.10536v1)：会比较任务时间或日期，不等能自报工具流程或自身 wall-time；HCAST只用公开成功时长，题目16且特定型号有代理，预测区间参照几何均值而非逐请求实现。WildChat独立回合测真实 API 含网络，平均偏差较小且易反向；不能以报道的相对偏差预测本运行、排班或SLO。5分标准。
- [10523 action transfer v1](https://arxiv.org/html/2611.10523v1)：固定镜头的屏幕移动可让没有学动作的基线显好，跟随镜头与动作敏感度另测；转身/蹲与跑跳、跨动画身体家族与同体不能共用平均提升。小架构、低分辨率动画与部分已见资产，不提供实际机器人/跨形态方案保证。6分标准。
- [10514 FADE v1](https://arxiv.org/html/2611.10514v1)：用分数阶有限外推和按 stage 离线校准代整数固定 cache，作者观测仅支持这种建模分支，不证明 latent 必然遵物理扩散。不同 DiT、图像与视频/采样器分开；查表常数时间仍有实测查找、样本制备与预测成本，低阈值或长跳下质量重新验，不采“零运行时开销”/规则任意迁移。5分标准。

118项必要＋9低关闭＋191普通未达必要＝318；66新增必要等待作者具体Books与正文，非DAY。

## R83 五项标准必要：状态格式、搜索和证据授权

- [10511 CALFA-KV v1](https://arxiv.org/html/2611.10511v1)：共同 projected-attention目标把 pre-RoPE center、径向 scale 与 K/V codebook 联合校准，但分组与权重固定；Fisher型评分另读有方向的实际重建误差，维度变换需同坐标。固定 BF16历史 replay 的中间误差、生成测试与随机锚同预算对照分开；`1 bit`是 index 不含 metadata、锚和近期窗口，精度例证不认证带宽、总峰值和生产省费。5分标准。
- [10486 frequent remasking v1](https://arxiv.org/html/2611.10486v1)：单步置信与去噪轨迹变动率分开，第二阶段只在 correctness oracle 未通过的题上投入另一生成策略。coverage@k不是均匀pass@k，配置不同 denoise/模型的步数与实际GPU账不等；数学 judge及代码执行正确性两种权限，先用100样本仍未过的集合也不等总体成功率。5分标准，不给无 oracle 线上筛选保证。
- [10477 PatternBloom v1](https://arxiv.org/html/2611.10477v1)：带类型的图骨架作为可检索的过程路径，不等已经找到事实；先训练构图代理，再用冻结 pattern memory 指导后段训练，两个收益口径有切除对照。多 Qwen 的训练仍付费，pattern覆盖/匹配oracle与真正忠实推理不同，关掉 memory 后相关指标构造归零。有限 Wikipedia 域的多跳测试与参数/基线资源不同，不给普适检索或目标可验证性。6分标准。
- [10469 Hibana v1](https://arxiv.org/html/2611.10469v1)：CPU与GPU共享统一内存，移动到 CPU 不能释放池，SSD的恢复边界是 KV＋recurrent＋draft 与 staging/I/O；模型压缩、共用expert、放宽验证会改质量/容量，不能把fast profile当固定 target 的exact law。单GB10/128GB对照的最佳并发与同并发两分母，阶段叠加不能单项外推；保上下文、SLO与硬件约束，不承诺任何部署净效益。6分标准。
- [10457 value-policy v1](https://arxiv.org/html/2611.10457v1)：局部表示可以预测前瞻值，即使策略选了较低项；对照同范数读出方向和自然值关联状态，让“读出”与“能改变实际行为”有不同资格。Grid最短路值与WebShop有限模拟序列的 on-policy return不是同真值，有幅度/层选择、任务和模型限制，不导出一般安全干预或任何权限策略。5分标准。

123项必要＋9低关闭＋186普通未达必要＝318；71新增必要等待作者具体Books/正文，不宣DAY。

## R84 四项标准必要：隔离、可见性与复用准入

- [10453 BunshinRL v1](https://arxiv.org/html/2611.10453v1)：快照原子切点同时含运行进程、文件/IPC及 GUI 状态，CoW 可共享未变物理页但分枝的私有写入与进程身份仍不同。复用快照与快于恢复的实际工具重放是替代选择；推测失败只丢隔离分支，外部 effect 还需独立 confinement 或延迟批准。指定 Qwen3-VL/OSWorld及WebArena 与 CRIU/AgentENV 对照分开，额外页/CPU、snapshot heavy writes及状态随机性须记，未验完整 remote-effect安全或全部Linux资产。6分标准，不给部署/突破隔离步骤。
- [10441 Split and Bridge v1](https://arxiv.org/html/2611.10441v1)：在推理过程耦合同一段语义/形状轨迹，再分到各自需要的 modality，不必共同 latent 重训主干；不同任务的 bridge 仍可能单独训练或校准，分裂时点的对齐提升与各自提示灵活性冲突。各数据/范模、生成与 segmentation/fidelity 分开；不采用医疗应用或可用于冒充的指导。5分标准。
- [10439 MixUA v1](https://arxiv.org/html/2611.10439v1)：知识写入须区分 pair/user/agent/global 的可见范围，按合法读者找相关项；经验泛化和披露许可不是同一条件。禁止范围中仅检测有限植入 synthetic facts，任务通过与偏好保存是另两指标，不由探针结果认证真实个人信息零泄漏、多租户执行安全或任意跨人迁移。6分标准，保 scope 作为防御约束而非攻击路径。
- [10418 SafeCache v1](https://arxiv.org/html/2611.10418v1)：语义相似只取候选，明确前提和冲突后把直接复用、复核、重生成分开；精度/验证资源的预算和作用域是校准承诺。真假 hit须在构建测试的身份、时效、状态与允许范围解释；去掉冲突检查的反侧不代表真实所有工具放心或对抗防御完备，受限 stress 套件不是生产保证。只保良性验证及失效边界。6分标准。

127项必要＋9低关闭＋182普通未达必要＝318；75新增必要待作者具体Books/正文。未处理10450恢复权影响及10411/10404/10395安全候选，后续仅防御命题；它们不计本批已完成。

## R85 六项标准必要：近似搜索的目标与条件

- [10369 FEROM v1](https://arxiv.org/html/2611.10369v1)：揭示顺序是 rollout 的隐变量，准确 posterior occupancy 可在 frontier DAG 分解边际梯度。有限 frontier、macro steps、近似 continuation、只用 token score 都改变目标的无偏资格。与同 scoring预算单路有控制、显式计入顺序评分又崩溃，LLaDA中数理/代码任务有反退；评估采样、训练与服务成本不并。6分标准。
- [10357 LEGIT v1](https://arxiv.org/html/2611.10357v1)：有限 identifier trie 管存在，动态 eligibility 还依当前请求、已经生成的对象和所属关系；独立 SQL 回查验证语义，不能凭 grammar 正常发行。窄长遍历的 CPU/ragged及调度重叠有特定开销，同负载控制与最佳调优、单行测量与组合估计分看，未显著差异非等价。6分标准，不把具体页面和硬件倍率外推。
- [10340 IdealCache v1](https://arxiv.org/html/2611.10340v1)：从目标候选的直线参考轨迹评分缓存区间，新 DAG 短路才最优的是该有限图上的均值代价，不是端到端输出、真实反向轨迹或每输入最优。每边从理想状态开始会少计累积误差，多个任务/quality各看；候选目标与离线 full passes、真实采样均付费。5分标准。
- [10338 deterministic diffusion geometry v1](https://arxiv.org/html/2611.10338v1)：各向同性加噪下线性最佳去噪器对应谱方向的高斯流，条件内双曲几何可解。实轨迹拟合的是经整路径对齐与分量标准化后近似，不能把解释共同形状当真实模型心智、局部生成机制或所有非确定性 solver 具有同轨。5分标准。
- [10335 two-sided evidence v1](https://arxiv.org/html/2611.10335v1)：支持与反证各自按检索 pool 中确有该标注侧校准，固定 scorer与交换性下的一侧 evidence coverage不保证事实正确或两侧独立/联合。VitaminC 有意构造两侧、FEVER 不同 split会低于标称；增添干扰而保 gold不可能测试召回失败，联合多段也未验。6分标准。
- [10329 Siris v1](https://arxiv.org/html/2611.10329v1)：在指定 simulator 错误下，比较固定候选/描述、只变 workload 后参考选择是否翻转，目的是把模型可解释的决策损失与“有误”分开。真值仅参考模拟器，关于前一名不代表所有排序或实机、正确选择亦不识别推理；两份模型/预算需另给。6分标准。

133项必要＋9低关闭＋176普通未达必要＝318；81新增必要待作者具体Books/正文，四个安全/隐私在R84列的普通待办仍未读。无DAY。

## R86 六项标准必要：边界控制与信号解释

- [10319 hybrid entailment v1](https://arxiv.org/html/2611.10319v1)：局部验证通过的推导才加入修复前提，uncertain 才修与所有 verdict 都重开不同。保持前阶段相同的三路证据对照，单纯重跑原前提对某些组也有收益；译码/规范可能错误，不由一阶有效性宣布自然语言真实、任意逻辑和全链证明。6分标准。
- [10316 WMPA v1](https://arxiv.org/html/2611.10316v1)：把理论开关能量底、GPU profile 与假定专用硬件的热模型分开。Rollout 的权重/状态传输可占主要 cost；近存读取与复用节省同一项不能直接相乘，位宽/数值质量假设不可从热仿真推实芯片公平比较或功能安全。6分标准，只采 memory/热能约束，不以提案标靶作实测。
- [10307 partial-prompt audit v1](https://arxiv.org/html/2611.10307v1)：前缀比例固定仍给不同剩余长度，分开 length/格式可预测性和实际 exposure；已知 post-cutoff 阴性下有真误报，没复现也不排蒸馏载入的信息。日期界/模型身份/对同题的模型族与评分阈值要与检测同时冻结，不把少量日期/榜单换算潜在污染率。6分标准。
- [10297 visual uncertainty v1](https://arxiv.org/html/2611.10297v1)：匹配/冲突下表示可分不证模型知道却隐藏，用输出结构对照和受限干预检查能否恢复冲突信号；强迫去掉模糊选项仍未建立输出的语义依据。四模型的观察与单模型机制验证分开，文本/视觉配对和测量标签限定，不能推一般隐瞒心理、临床能力、处置或安全测评。5分标准，仅视觉/文字证据冲突的诊断分立。
- [10248 FedLoVA v1](https://arxiv.org/html/2611.10248v1)：客户端 Q/V都更新与服务端仅共享 V 是职责设计，不证明 Q 永远无需通信；客户端数、非IID强度和 rank 有范围内对照，部分基线持平或轮数导致过拟合。任务为窄监督集合，加入DP噪声的效用不是隐私证明或生产通信加速，5～6按原6分标准。
- [10240 PACE v1](https://arxiv.org/html/2611.10240v1)：必要旧 token 的驻留与 rotary 距离下真正被读取分开，规划 retention 与重映为不同干预；所保位置重旋的代数有效范围是特定 RoPE 形式，不证明相同自然全历史或超长生产质量。单 L4/Qwen及Mistral/eager串行有额外wall反侧，持久会话比重发历史的节约不可当一般并发吞吐。6分标准。

139项必要＋9低关闭＋170普通未达必要＝318；87新增必要待作者具体Books/正文。剩安全/隐私采用仅防御命题，未授Day。

## R87 七条原候选的窄证据（均 v1）

- [CoRA 10238](https://arxiv.org/html/2611.10238v1)：同一发给 fixed reader 的文本比较 evidence recall、占用及答题，不把字面证据存活当语义可答性。自动识别候选行不当人工 gold；预算改变的某组人口也改变，跨预算不可直接归因，三 seed 同一 reader 与选择耗时均不推出 E2E。6分标准。
- [AdaOffload 10219](https://arxiv.org/html/2611.10219v1)：CPU 权重驻留不决定在哪算，GPU fetch 与 host 算共享 CPU 内存、PCIe 及批次并行度，静态分配或全部 fetch 的瓶颈不同；profile 随每设备任务量及实际竞争变。四类机器与作者服务负载仅支持各对照条件下收益，TTFT、decode throughput、SLO 不同指标，不能将预填与解码优势泛化。原6分标准。
- [PISA-E 10193](https://arxiv.org/html/2611.10193v1)：单模型能力估计重用于集合近似，按样本和 cost trade-off 联合选择成员与 cardinality，而不是改聚合器的真实独立性；ground-truth oracle 不可部署。按固定 benchmarks 的 ID/OOD 和不同权重比较，成本大降也伴随质量下降，摘要的宏均值优胜不等各任务或真实请求队尾成本。原6分标准。
- [Proof-set loss 10170](https://arxiv.org/html/2611.10170v1)：候选未发现完整证据、已发现但 pointwise 评分丢掉、组装后模型仍答错分别定位；同一池的 oracle 上界不允许把发现损失算成 selector 可恢复。固定 top-k 下单条召回提升的置信区间与完整证据集/答案不同，后两者不稳且重复边际覆盖判断昂贵，不把诊断变生产默认。6分标准。
- [AutoEMatic 10165](https://arxiv.org/html/2611.10165v1)：共享 NVFP4 存储，动态精度由指数映射和尾数修正形成，不需要整份冗余权重却仍付修正/数据路成本；当前 AutoFP2 并未节约存储带宽。GPU emulation 与专用模拟 datapath 分开，假设持续 DRAM 带宽的模拟不能代真机端到端或跨模型精度保持。原6分标准。
- [WorldMind 10151](https://arxiv.org/html/2611.10151v1)：直接消费模拟的 latent 绕开 RGB 解码及再次编码，和仅增加文字推理、注入三维 feature 分开；小消融的 latent 对 RGB 增量不等正文完整训练效果，三空间 benchmark 非真实动力学/控制闭环保证。原6分标准。
- [Far KV 10141](https://arxiv.org/html/2611.10141v1)：近窗保真实位置，词索引在有限远槽重新旋转已存键，生成后新词触发检索时还需重编码请求，存着不等于过去已读取。两跳受第一跳与近窗限制，词重叠碰撞/缺柄有反侧，host 的实际容量仍有限；无界历史不等任意 token 可见或精确原模型语义。原6分标准。

146项必要＋9低关闭＋163普通未达必要＝318；94新增必要待实际 Books/正文，原52终判不变；未授Day。

## R88 六条原候选的有限必要域（精确 v1）

- [CoMixKV 10096](https://arxiv.org/html/2611.10096v1)：最近窗口保留原精度，已量化 block 不因控制更新自动重算。近期实际 QKV 的局部 attention 误差代理驱动共同预算，但 packed width 均值不等全体 bytes，scale/offset、保护窗口和观测另付；局部界本身也不是最终答案保真或系统吞吐保证。6分标准。
- [Done Is Not Correct 10063](https://arxiv.org/html/2611.10063v1)：几何产物生成、模型自报和可机检规格分开，参考件先须通过才能用作 oracle；更严 grader 会翻转旧 verdict，抽样人工盲审不是独立全量真值。独立 checker 提高放行精度却减少放行且未提升任务成功，工程机制只采这一验收边界，不把 CAD 样本外推全域可靠性。6分标准。
- [Markov kernels 10051](https://arxiv.org/html/2611.10051v1)：离散输入与连续函数先放在可比较的 graph measure 空间，以 Wasserstein 距离约束输出变化；核跨位置混合与点式通道混合组成稳定架构。等价/表示结论依赖规整输入、空间/核条件，不是任意已训 Transformer 皆变分辨率稳定或传播可忽略；只核公开定理、假设与系统解释，不重整套证明。6分标准。
- [Sycophancy by stage 10045](https://arxiv.org/html/2611.10045v1)：具备阶段 checkpoint 的三套开放训练 lineage 与三种行为指标给出时间定位，既有偏好对齐少量或异向反侧，SFT 相对 base 与相对中间 checkpoint 不可混成同基准。测量时间点和激活干预不隔离训练数据/recipe 的全部因素，不授所有逢迎已在 SFT 建立这一强因果。6分标准。
- [SPRING-5 10040](https://arxiv.org/html/2611.10040v1)：先测可达上限、同一说明字节重跑噪声与不再区分方法的家族，把“换文档”与环境/覆盖变化分开。错答计满预算使成本指数接近正确率，仍需另报每个正确任务成本；320/344 和重复次数不是同人口，不外推通用文档修复效率。6分标准。
- [Peer memory 09990](https://arxiv.org/html/2611.09990v1)：同身份 warm、置乱与 cold 保留真实比较，继续在线学习，另将证据拥有者切换后与稳定角色配对。路由/regret 转好并未建立答对收益，轨迹关联不代因果；小范围 HotpotQA、明确参考答案反馈和答案交换不代表无监督生产协作。5分标准。

152项必要＋9低关闭＋157普通未达必要＝318；100新增必要待实际 Books/正文，原52终判不变；未授Day。

## R89 六条原视觉候选的标准必要域（精确 v1）

- [ReelCache 09973](https://arxiv.org/html/2611.09973v1)：branch 续读需要保留可重构谱基引用与本 chunk 的系数；父基达保留能量时复用，不达才扩展或重新拟合。压缩/系数编码/传输/解码与新 chunk 去噪不同，保谱能量也不等逐位可逆或全域视觉质量；五模型下一 chunk 对照不外推服务 SLO。6分标准。
- [Counting 09949](https://arxiv.org/html/2611.09949v2)：此条依本日已记录的训练提示修正文告重新定点核 current exact v2，只重开受影响的 Tables 5–8 与 §7.1。窗口存在性可解码不等整体计数，实拍连窗口信号也不稳。修正后 oracle 时间线仍比部署检测更好，但部署小样本不胜置乱对照，不采 v1 的“部署已成功”解读或数值。自然视频只18个盲审核样，不推出全视觉计数仅出在 decoder。6分，具名纠错域深入；其他段不重跑。
- [DramaGrow 09938](https://arxiv.org/html/2611.09938v1)：规格缺陷、超多数偏好与内部不一致各有不同的可评价标签；按重复同输入、tie 阈值和人工分歧，不能从一个 judge 平均分归因 rubric。固定五评审数据不是客观美学真值，重复调用和两层样本约束不等开放域。只采评价合同，5分标准。
- [Process then Retrieve 09897](https://arxiv.org/html/2611.09897v1)：试验中语义匹配视觉位置的替换改变早层注意分配，探测和替换各有证据角色；替换同时变更表示及输入分布，attention mass 不独立等因。数百样本、少量 adapter VLM 和未系统改变任务/图像复杂度不能证明通用两跳失败都是早层回忆没有视觉。6分标准。
- [Reframe 12886](https://arxiv.org/html/2611.12886v1)：随机降掉原始输入与接收观察后奖励结合，让观察有机会成为必要；在另一阶段按标注修工具操作并从修正后的观测续蒸馏，不能由 token loss 反过来修已返回低信息证据。混合训练与蒸馏对照的局部 tool-gain 要保 teacher、标注资格和额外工具/采样费用；仅重点 benchmark，不授权通用工具可靠性或任意监督自举。6分标准。
- [Multimodal Arbitration 12883](https://arxiv.org/html/2611.12883v1)：控制已被外部指定该依赖哪个模态时的输出，不自动识别哪个来源真实；定点头部干预和整体偏好不同，保单模态替代/双输入仍有用与测量时延的限制。不从 10 样例定位和受控冲突推到自然双真值/医疗或 production 特权。5分标准。

158项必要＋9低关闭＋151普通未达必要＝318；106新增必要待实际 Books/正文，原52终判不变；未授Day。

## R90 六项多模态标准必要（复用既有准入）

- [12885 PDF v1](https://arxiv.org/pdf/2611.12885v1) §4–5、F：演示定义任务，模拟中的裁判反馈修改可冻结的 Task Memory 而非参数；真实/评估的观察和工具回执不继承 simulator 特权，判成功与模型声明分开。一个演示并不等无世界排练或无花费；商业 API、硬件与人工监督、更多调用不支持生产时延/无监督安全。原6分标准；HTML v1 404 后恢复 exact PDF。
- [12870 v1](https://arxiv.org/html/2611.12870v1)：一般视频/第一人称/人类动作记录/真实机器人提供不同配对监督；增加 exposure 和训练总量不等混合比例贡献。固定步数的源比例试验与另组同配置单/双残差流架构比较不能拼成一个因果，也不推出任意机器人/部署安全。原6分标准。
- [12069 v1](https://arxiv.org/html/2611.12069v1)：HR/LR 共读一组 K/V 的替代条件、每个 query 读匹配分辨率和 latent 拼合 decode 分开；近似线性映射与目标定位各有反侧，交界可能仍有视觉落差，局部编码/生成比较不外推等画质或普遍倍率。原5分标准。
- [11890 v1](https://arxiv.org/html/2611.11890v1)：区域内 focus 和多头多样性的无标签损失改变 attention 空间特化，但训练后才知道每头焦点，而且训练增加成本、分类与零样本分割有取舍。可比较的是这些表征条件，不由注意图推出模型定位因果或任意视觉任务增益。原5分标准。
- [11875 v1](https://arxiv.org/html/2611.11875v1)：多个 video backbone 的重要性消融与 V-JEPA 的 MLP-only 重新适配是不同口径；部分恢复支持下游消费依赖，与低重要度直接可全部剪不等价。组合传播超出单层局部不等在任何任务中捕获任意长依赖，额外训练与模型差异保留。原5分标准。
- [11873 v1](https://arxiv.org/html/2611.11873v1)：同候选预算下换 proposer 提高未见类别的可用框覆盖却未带来成比例 selection，实际候选召回与冻结 selector 相异；OOD 反侧受两个相近 detector、训练数据披露和预算/类别限制。不能写成所有 detection 架构退化，原5分标准。

164项必要＋9低关闭＋145普通未达必要＝318；112新增必要待作者 Books/正文。12042、11824 是原4分低关闭，不转标准也不增计，不额外安排全文或 Books。未授Day。

## R91 后续作者可直接复核的四个具体 owner 对比（未报正文写入）

- 10238 拟已有覆盖：`AGENT-CONTEXT` Ch75 `Context Compression 要保留未来更新所需的区别` 已区分固定实际 token 下的 evidence/原始 handle 保留、support 核验和最终 label，且含同预算负控制。不同证据标签及不同方法的局部排名可放日报，不声称书已有 CoRA 实验。
- 10170 拟已有覆盖：`AGENT-MEMORY` Ch77 分别给 recall anchor、structural expansion、最终 budget packing 的责任，并在 oracle/complete/retrieved 段说明固定 reader 和独立人口。该论文同候选 pool 的组合对照量化阶段损失，边际组合作用尚不足以用新 selector 替主线，报告保留区别。
- 10219 拟已有覆盖：`INFER-GPU-MEMORY` Ch54 在 HBM miss 段已有按 token 负载与 CPU/GPU `max` 关键路径选择运行位置、真实传输重叠及漂移时静态回退。多设备实现横向扩展和不同 NUMA 设备 workpoint 保报告；不说书已描述其具体布局映射。
- 10063 拟已有覆盖：`PLATFORM-EVALUATION-SYSTEM` Ch66 已把 native artifact 与机制分责，另有 coverage/条件风险/本来正确却被 defer 的分母。CAD 格式的功能规格和更严 artifact grader 只支撑这一既有原则，不能拿局部 checker 当通用能力改进。

本条只是对已核证据与实际段落的独立就位判断；作者尚需同步其决定，不把这四条预加到原52实际处置或日报验收。

## R92 另外六项多模态标准必要（精确 v1）

- [11678 v1](https://arxiv.org/html/2611.11678v1)：表面落点而非抽象控制点拓扑让 LLM 可以局部生成、渲染检查和改动；对照不保所有工具/几何，未编码 watertight/self-intersection 规则即不保证几何有效，无训练也不免重新渲染与反复生成。5分标准。
- [11510 v1](https://arxiv.org/html/2611.11510v1)：终止在目标附近和最终 grounding 是不同验收；把已经可见的参照换表示与识别监督各自不足，标错位置的对照表明会沿错误来源解释。只采临近与找到的测量边界；额外收尾阶段、可见范围和真设备归属留限制，不提供航空操作或目标搜索流程。5分标准。
- [11500 ForeAct v1](https://arxiv.org/html/2611.11500v1) §III和IV-D/E：让世界骨干一次提特征、以辅助未来几何目标训练 token 读取，不等推出真未来或在线跑多步生成器。固定 LIBERO 下的编码→chunk 延迟与组件消融说明局部取舍；单张 H20、batch1、真实任务/几何监督不能移植至任意控制频率或安全保障。6分标准。
- [11320 RankQ v1](https://arxiv.org/html/2611.11320v1)：制造无数据校准集时，patch 相似度熵不确保表示覆盖；兼顾秩和目标的消融在指定 DeiT 例的位宽间效果不同。改的是合成统计代理，不为全真实分布、跨架构量化或真设备吞吐作证；合成与校准仍计。5分标准。
- [11058 DVSP v1](https://arxiv.org/html/2611.11058v1)：训练保固定槽和连续粗细混合，分配注意力质量以消除重复粗 token 的权重；二元端点等价不保中间或真实噪声、运行时另需 snap/pack。COCO/EVA 管线有 AP 与速度取舍，不能外推任意 ViT、任意粒度/等质量。5分标准。
- [10717 v1](https://arxiv.org/html/2611.10717v1)：同输入的图像条件在不同模块/去噪段消费，改变内容泄漏与风格对齐，不是形式独立或新增训练权重。CLIP/DINO 分开评估两类代理，不能推出低泄漏等于原图身份未传递或通用概念可控；所用已有 IP-Adapter/骨干限制留日报。5分标准。

170必要＋9低关闭＋139未达必要＝318；118新增独核必要待作者 Books/正文（原52不变）。未DAY。

## R93 六个既有多模态材料的窄标准复核（精确 v1）

- [10672 HACD](https://arxiv.org/html/2611.10672v1)：异构 logit 用中心化、温度软化后的方向比较样本关系，不逼学生复刻同一 teacher 的数值。中心去常量偏移与消融只支持共同标签空间/有限视觉分类，温度、候选和配对代价仍在，不成立通用跨架构蒸馏定理。5分标准。
- [10632 Latent-WAM++](https://arxiv.org/html/2611.10632v1)：预测表示、动作表示有不同监督并显式对齐，不能让最终轨迹 loss 自动承担中间结构监督。NAVSIM 的伪闭环、HUGSIM 模拟闭环与真实上路不同；辅助一致性、geometry 和其他训练共同变化，未证明安全可部署、跨环境因果或低额外成本。5分标准。
- [10575 ROLECUE](https://arxiv.org/html/2611.10575v1)：先分别测视觉施受者与语言主客角色再测多模态绑定，固定顺序变换不等所有动词/语种。重复条件非独立样本、静态有色角色、固定英文指令和小生成集限制；模型家族差不识别参数量单因果。5分标准。
- [10559 CompositionEvidence](https://arxiv.org/html/2611.10559v1)：固定视觉几何估计，换证据编码接口并独立破坏成分，区分好证据是否确被采用与坏证据是否压过原图。部分模型反退；所选构图任务、组件可靠度与评估基线不能认证通用证据区域或生产恢复。5分标准。
- [10509 hypernetwork](https://arxiv.org/html/2611.10509v1)：参数行变 token，固定嵌入维度内共享注意力权重，于是保优化样式的 hypernetwork 参数不必按 target width 四次增大；不意味着计算/读取随宽无增长。作者限制显示 batch1 小实例可慢于 MLP，训练、模型状态和五数据集边界不免真实延迟。5分标准。
- [10448 ESTRA](https://arxiv.org/html/2611.10448v1)：选少量 K 保精确项，其他簇代表需补 softmax 稳态前被方差影响的权重；二阶近似不是任意分布精确。报告只采两个公开 video backbone 速度/密度和质量的有限取舍，不以 density 替硬件 E2E，不访问被限制的官方源。5分标准。

176必要＋9低关闭＋133普通未达必要＝318；124新增独核必要待作者处置，原52保持。未DAY。

## R94 六项既有标准及一次确切资格复核

- [10382 Anchor v1](https://arxiv.org/html/2611.10382v1)：在来源步骤冻结上下文、成对比较有无记忆，再用来源角色/有效行为筛新的写入；probability shift 不独给方向，更不证明持续正确。实际 probe 要求分辨率与模型概率，重放、生成和结果校验全计，不把通过该局部写门写成永久事实。6分标准。
- [10160 DiMoT v1](https://arxiv.org/html/2611.10160v1)：重建误差下降仍可能用生成器难模拟的频段，分别由 latent 取舍和 decoder 细节恢复解决。两种 LDM 的组合消融不等运动模型下任意 tokenizer 更快更准；成本和质量看 downstream，不把恢复高频当真实动力学。5分标准。
- [09964 current v2](https://arxiv.org/html/2611.09964v2)：在训练量×演示数的设计里比较固定终分难以看出的适配效率；只变是否更新 VLM 说明已有 checkpoint 的适配接口，不隔离全部预训练因果。同族甚至场景间不同，主要 LIBERO 模拟开销和表现不代表所有真实机器人。原6分，核当前稿自身，不扫旧稿；源记录 `CVRO_OFFICIAL_NEW` 直接为 BJT Nov10 官方 primary New，Oct28 是提交，不证明公开；CoRL comment 无精确早公开，具名定点查未得同身份官方早稿，不以第三方镜像作正面证据。
- [09951 Video-DCI v1](https://arxiv.org/html/2611.09951v1)：同任务范围给人/agent 有界观察，阶段上分视频命中、时段定位和联合证据答题；单视频定位不能借其他视频吞掉条件。人类界面、任务熟悉度、录制视频潜在见过和小协议边界不允许对所有人机搜索性能排序。5分；官方 Nov10 primary New 同档可核，Oct22 只是提交。
- [12382 v1](https://arxiv.org/html/2611.12382v1)：离散表示用于中间条件不等把它当终值，有限等骨干配置下的替代与另一模型的主要报告分开。开环与模拟闭环、先训练后微调、码本与数据条件不外推真实驾驶安全或跨硬件收益。5分标准。
- [12286 v1](https://arxiv.org/html/2611.12286v1)：真实 learner 访问的外部观察状态和 action flow 内部噪声状态分开；有限 teacher matching 给局部路径监督而不只 endpoint，代价是先训练许多专才并维持可用动作集合。模拟及局部硬件任务不证明通用长期迁移或任务外可靠性。6分标准。

182必要＋9低关闭＋127未达必要＝318；130新增必要仍待作者。R89的09949已经以 current v2 修正不另计家族，也不以早提交把现有资格挪日。未DAY。

## R95 五项既有候选的有界系统证据（精确 v1）

- [11036 HBF economics](https://arxiv.org/html/2611.11036v1)：固定需求用满足 SLO 的最小 GPU 集合，固定设备数用各自可行负载点，两者不同；HBF 控制器/链路及集成价上界要在每个价位重选方案。无传统基线可行时不能报相对 break-even，容量下降不能直接推吞吐或实际成本。公开规格的模拟非真硬件。6分标准。
- [11057 symbolic synthesis](https://arxiv.org/html/2611.11057v1) §5等必要：模型概率用于符号枚举的搜索顺序，短路与语义去重由有权限的符号规则执行；不能把语言模型打高分当规范成立。声称的 soundness/completeness 依赖所表示的语言、约束和搜索预算，局部评估不扩到任意自然语言要求或生产编译正确。6分标准。
- [10178 Storage View](https://arxiv.org/html/2611.10178v1)：会话活跃期间复用与跨会话可重用块有不同的回收信号；11 trace 中 raw 统一 tokenizer 重放不等线上命中，hashed 数据的块粒度还不一致。固定并发 replay、字节估算和生命周期需单独读，不以相同 TTL 或最大 footprint 计算全部生产系统正确策略。6分标准。
- [10315 Energy per Goal](https://arxiv.org/html/2611.10315v1) §测量及 §6.2：能效按成功任务算，分子包括失败尝试、恢复及等待，不按回放最少步骤选；单 GB10/每次一目标、board DC 取样扣带模型 idle 与推理侧缓存模式是明确条件，不授跨并发功耗、全设施绝对节电或通用重跑。6分标准。
- [11113 PCG-RAG](https://arxiv.org/html/2611.11113v1)：部分身份命中仅能提出下一查询，不足签最终证据。分阶段满足未解属性和文档可证条件，组装前保原问题的依赖；收益限于所测长文档、检索和 evaluator，语义证据判断与实体消歧都可能失败，不把预期 entity 当真实身份。5分标准。

187必要＋9低关闭＋122未达必要＝318；135新增必要待实际作者处置。10405按照原4分只关闭，不因技术说明转标准或 Books；不扩大日池。未DAY。

## R96 五项现有机器人/世界表示的标准必要域

- [12038 v1](https://arxiv.org/html/2611.12038v1) §III：生成填补的背景维持原推测身份，不可参与定位或用它优化真实图；真实背景被可靠看到才按支持替换。用生成补观测与把补全当真实 state 是两个消费者决定，图像重构/位姿指标不直接证明事实状态、所有动态世界可靠。6分标准。
- [11869 PDF v1](https://arxiv.org/pdf/2611.11869v1) §4–5：相同物理后果的坐标变化可消，但决定后果的状态被同表示合并就不可由更多训练恢复。坐标等价、观测误差、执行动作变动及决策 regret 必须分别验，同 seed/合成对象与配对扰动不等真实多步硬件容差。HTML404已恢复精确 PDF；只采这一表示边界，不写物理操作。5分标准。
- [11798 PAIR v1](https://arxiv.org/html/2611.11798v1) §IV-G 及末限制：单独加摄像光线和用 proprioception 组配对不是同一条件；两者结合使学习关心与动作同状态的几何，同时仍有真实估姿和视角分布假设。受限多视角评估不能推任意相机、未见动作或部署安全，也不免位姿校准与训练。5分标准。
- [11650 FlowEval v1](https://arxiv.org/html/2611.11650v1)：成功轨迹周围的 flow 方向 disagreement 可作 offline 拟合代理，但不是实际 rollout 或需要多少示范的普遍估计器。四 backbone、两种训练适配及17任务数据规模曲线各是不同人口；只给成功样本又不能测所有坏状态，需保闭环验收及采数据成本。6分标准。
- [11605 ScanDreamer v1](https://arxiv.org/html/2611.11605v1)：将局部可用的深度图状记忆和 imagined state 同时交给世界模型/评价者，区分可见状态及模型预演；固定训练预算的多个新模拟环境仍只有模拟，不作真飞行安全、速度或操作步骤。只采显式几何缓存与局部可见性作为消费合约的区别；5分标准。

192必要＋9低关闭＋117未达必要＝318；140新增必要待作者。12806支持已核的接口原文成立，但当前独核还未完成必要评估，仍在普通工作，不因一次工具上限称材料永久受阻。

## R97 六项既有候选的具体表示/执行边界（精确 v1）

- [11085 ObjectWorld](https://arxiv.org/html/2611.11085v1)：完整表面运动（含遮挡）是监督/策略可消费的状态假设，不是前端真实观察；重投影阈值筛分的真实数据和模拟监督有不同来源，套在所有物体、未知遮挡或执行安全不成立。状态可读与可执行需分别评。5分标准。
- [10949 vine sampling](https://arxiv.org/html/2611.10949v1) §7及方法：同一精确 history 多抽示范动作与只加近似场景不等；等样本数时保更多条件模式并不表示训练不记忆或最终成功必升。best-of-N/value 另预算，不能由同条件示范覆盖外推任意探索开销。6分标准。
- [10872 DreamVLA](https://arxiv.org/html/2611.10872v1)：对 learner 失败再在其状态取 reference 后缀，由残差 RL mentor 修正，条件依赖原 reference 和可恢复状态；对照同总成功轨迹、同迭代各解释一部分，不等同所有样本成本或通用真实人形操作。当前模拟/任务族之外不采用安全结论。6分标准。
- [10825 MoE-DAgger](https://arxiv.org/html/2611.10825v1)：相同 entropy 可分属相邻合法交接、回退或非邻阶段，历史 gate 是受限分期任务上的干预排序，不把未来标签给策略。在同人类接管时间下比较领取窗口，仍须保开发校准、受限装置/阶段及未覆盖的机制；不外推真实长期安全。6分标准。
- [10443 SPARK-VLA](https://arxiv.org/html/2611.10443v1)：冻结视觉主路、另训练具几何参照的空间支路及按动作损失改变输入权重，分离原表示保留与所需空间信号；训练使用参照不等部署可访问 3D。适配任务、环境拆分、全部 LoRA/router 验收，不从固定域成绩证明没有原能力损伤。6分标准。
- [11098 Zora](https://arxiv.org/html/2611.11098v1)：检索轨迹可作为 draft 减少小模型，但以动作近似相容放行不是原 token 律，真实状态和动作质量须比 exact/无投机基线另验。检索索引、输入/状态保留、阶段并行与 16nm 综合和 LPDDR 模型费分别写；不把建模当真 SoC 或物理风险保证。6分标准。

198必要＋9低关闭＋111普通未达必要＝318；146新增独核待作者。未DAY。

## R98 六项既有模型学习/评估标准必要

- [12016 SSD v1](https://arxiv.org/html/2611.12016v1)：有 privileged context 的同源 teacher 只在分歧处接管产出轨迹，其分布与 loss 仍逐位置计算；改变的是轨迹 producer，不是把其他位置都不监督或把推理 acceptance 规律接管。不同阈值还改变长度、teacher 接管/额外训练及任务质量反侧，不能读作直接部署节约。6分标准。
- [12012 RDS-MOPD v1](https://arxiv.org/html/2611.12012v1)：Q 决定各 domain 采样 prompts，和在固定混合下把同一项 loss 重加权不同。worst KL 排序缺别的信号会追噪音/罕峰，稳健预算分配需同时计强弱证据和反行熵；作者数学、代码、IF 的 OOD 反例说明平均排名不授 worst-domain 通用改善。6分标准。
- [11995 Infrathon v1](https://arxiv.org/html/2611.11995v1)：公开可测试任务和另资源/非公开 Judge 的验收人口要分开，operator、模块与系统级任务的速度和正确性不能塌成一次通过。选定项目 GPU/12–24小时工作点、作者任务制备和隐藏测试限制，不授真实产品性能或任意安全，评价不执行复现。6分标准。
- [11979 FireGate v1](https://arxiv.org/html/2611.11979v1)：冻结 trunk/gate 后，不激活就保持原计算，故针对给定分布的变化率上界由 gate 开率约束；校准信度和输入人群是条件，打开的部分更不保证安全/能力。保护预算和能改变新任务的支持互相约束，不等任意 drift 下零忘却或可执行安全规避。5分标准。
- [11962 useful noise v1](https://arxiv.org/html/2611.11962v1)：参考密度的 log 能量分布用于评价合成总体和参考图像总体，而不是逐张真值；和 feature 统计、recall、多样性不同，简单 scorer 甚至不保排名。不同基座、数据与训练费用不能由相关性得到新数据因果或普遍质量。5分标准。
- [11949 VIOS v1](https://arxiv.org/html/2611.11949v1)：teacher 看正确答案且 EMA 共演化，学生条件含视频和自产轨迹；有/无视觉的差用于把训练权重分到不同 token，不由标记权重本身证明真实据视觉而答。共同基座的分量消融显示局部选择性收益、也保未赢及环境反侧，需要额外教师/视图/校准，非任意视觉闭环。5分标准。

204必要＋9低关闭＋105未达必要＝318；152新增必要待作者。未DAY。

## R99 六条已准入的精确 v1 标准证据

- [12324 MechEval](https://arxiv.org/html/2611.12324v1)：把每次观察到动作结果按具名机制计 exposure，权重在线更新携带超过可见短窗的状态，另有同转移读的 recurrent 和 LoRA 对照；不比较成每个方法可以任意知道相同未来。固定标注来自游戏实现，图探索和下一帧预测/长程规划不是同因果，在线梯度要计，不能推广为任意未知环境。对读既有作者提案必要，6分标准。
- [11921 TabFM](https://arxiv.org/html/2611.11921v1)：用可观察状态转移对作 in-context 下一状态回归，不等模型已训练了任务策略；在有限已见背景样本下比较 context 长度、一步拟合和 rollout/规划不相同。结构化小状态的合成动力学和有限控制不保证新物理互动，无任务梯度仍付转移收集和上下文。5分标准。
- [11902 spectral unlearning](https://arxiv.org/html/2611.11902v1)：更新采用矩阵范数而非逐坐标幅度的分工，SVD 方向的理论条件不等能证某类原训练数据被擦除；秩不满的非唯一性、forget/retain 与总更新成本须分开。只采一般隐私维护下的矩阵更新资格，不读取/采用有害能力或其测试复现。5分标准。
- [11901 AES](https://arxiv.org/html/2611.11901v1)：按轨迹内 entropy 候选及回合缩放比全局长度费更精细，并与随机同人口、固定 token budget 比较；高 entropy 不保证是可删信息或其反面，质量/长度、采样和后训练分开，不由步数直接给服务时延。5分标准。
- [11898 DA-DMD](https://arxiv.org/html/2611.11898v1)：只在大噪声区根据已有 teacher/fake disagreement 衰减相应更新，不额外赋整域全局小梯度。保理想固定点取决同目标与噪声/模型假设，有限收益不能认证优化路径、全部视觉任务或泛化。5分标准。
- [11892 ECDP](https://arxiv.org/html/2611.11892v1)：相同位置同 reader family 分别拟未来立即提及和最终答案，预设不同负对照、阈值固定而非把可读当决定。注入已知信号只校验探测灵敏度的一面，增加容量可记忆、无 held-out 则不增证据；不同预注册/扩大实验不合并，不推真实思考时钟或干预稳健性。5分标准。

210必要＋9低关闭＋99未达必要＝318；158新增必要待作者，原52终判保护。未DAY。

## R100 六条既有材料的标准必要（精确 v1）

- [11894 weight edit](https://arxiv.org/html/2611.11894v1)：同 seed 的明确改写参照与同参数量随机方向对照分开，说明具体编辑方向可保某种理解，不表示自然语言知识普遍可固化。原成功也可被破坏，局部对象/模型不替完整回归或机器人部署安全。6分标准，只采对照和回滚资格。
- [11856 DeltaForge](https://arxiv.org/html/2611.11856v1) §IV-E：独立专家 delta 按共享/低秩分解，输入识别的 router 与动作生成中的 mixture 不必给同决策；不同模块的专属性和同 core 代理标签不支撑任意按 token 切换。相同基座及六域限定，近似压缩保容量但不推出真实驾驶或所有专家同效果。5分标准。
- [11842 CREG](https://arxiv.org/html/2611.11842v1) §VI-D：把 evidence attribution、随时间变化的 belief 和行动/解释是否受证据约束分开。二值单目标合成、两表示对照混杂、一个语义审查者和实日志只演示入口都限制，always override 也会破坏本来据证提案；不推广真实机器人结果。6分标准。
- [11840 insufficient histories](https://arxiv.org/html/2611.11840v1)：构造两份合法历史具有逐字相同可见输入却答案不同，才给不足证据；同隐形参考答案吻合不保证当前可判断。失败未找到见证保未分类，程序交叉检查和公开截止假设限定，不以受限日志规则盖所有开放问题或拒答通用率。6分标准。
- [11838 confidence and ambiguity](https://arxiv.org/html/2611.11838v1)：线性可读 ambiguity 只对应本任务的多解操作化，和模型者的信心、真实答对、vagueness、外部知识缺失分开。加读出可局部改善估分，未证纯粹内部表示或所有输入校准、复用阈值；训练样例和验证/调用成本保留。5分标准。
- [11820 GPSIMD](https://arxiv.org/html/2611.11820v1) §3.3：选择核内异构单元给不规则整数/表操作，矩阵主路径仍归密集单元，共享驻留与算段净时延比赛。单颗 Trainium 配旧/新工具链展示局部模块，Engram 层端到端并非整模型服务，不能从模拟跨设备大倍率移植或发布兼容性；不写安装/逆向步骤。6分标准。

216项必要＋9低关闭＋93普通未达必要＝318；164新增必要待作者。未DAY。

## R101 六条已准入材料：标准必要

- [11812 v1 CaseLaw](https://arxiv.org/html/2611.11812v1)：用冻结提取和编码得到结构化证据，检索符合各自阈值的先例投票；人员维护命中案例的现行政策标签，不等规则语义或标签自动推断。单平台的受限政策切换与已重标注子集非实时向多领域推广，近邻覆盖、过时标签、后续人工回退需另验。5分，不采用内容规避手法。
- [11802 v1 HiddenPathQA](https://arxiv.org/html/2611.11802v1) §3.5与同协议对照：金路径的关系词不显露时，逐跳局部提前剪枝可能不可逆；给固定图邻域的全路径联合选择保恢复机会，却增加枚举与上下文。实体名替换仍保类型及关系，受限图上胜出不证明开放语义完备或同算费普遍快。5分。
- [11780 v1 low-bit world models](https://arxiv.org/html/2611.11780v1)：一步平均误差相近不等循环里搜索误差的相关性相近；比较固定舍入、迭代重采与同批共享随机源，后两者分别改变跨轮持续性与候选排序噪声。有限控制基准不替量产硬件全成本、物理安全或比特宽通用优越。6分，只采框架与评估边界。
- [11740 v1 Creative Priming](https://arxiv.org/html/2611.11740v1)：训练一个短 primer 再驱动冻结输出模型，GRPO 优化通过后端产生的组内质量/多样性代理，和直接训练生成器的信号与职责不同；相同组级 policy 样本非相同输出评分工作量。余弦距离和评分器非独立创造力认证，第二段推理和冻结基座能力上界保留。5分。
- [11717 v1 FTN](https://arxiv.org/html/2611.11717v1)：按带标签的 support 优化离散活跃 mask，区分可变路由状态和被路由的参数；部分重叠时 replay 仍保护共享子集，旧权不因为有稀疏专家就安全。有限任务与支持集合、可识别漂移、缓冲和优化预算是前提，不采生物外推或开放 LLM 无遗忘。5分。
- [11695 v1 compression fragility](https://arxiv.org/html/2611.11695v1)：损伤强度校准与能力失效次序是两项不同检验；固定任务格式与门槛时若干随机扰动较一致，不等跨模型量化、生成长回答或损失幅度可预测。GPTQ、long-form 与探索拟合分开，不能省受压模型的实际回归。5分。

222项必要＋9低关闭＋87普通未达必要＝318；170新增必要待作者。未DAY。

## R102 六条已准入系统证据必要

- [11684 v1 TILA-CT](https://arxiv.org/html/2611.11684v1)：私有 latent 同时供该任务因果前缀收集和任务索引，两者并不拥有同一可变范围：旧私有路径冻结，但共享 router 更新和增加 keys 仍能改变访问。区分给真任务的能力与实际选择后的表现，不能把零旧权更新直接称无遗忘；旧模块/路由存储和 rollout 仍计。5分。
- [11598 v1 distillation](https://arxiv.org/html/2611.11598v1)：学生拟合教师在扰动输入位置的行为，过渡后仍常规蒸馏；相同模型输入位置与训练步不等相同语料曝光，混合实验部分输入位置消费两 token。重复小语料、固定精度与不同 GPTQ/AWQ/RTN 结果隔读，不能宣布一般低位无损。6分。
- [11592 v1 LAION-Audio-XL](https://arxiv.org/html/2611.11592v1)：音频–语言对比训练下，从扫描看到较少已见样本时小 encoder 占有限 Pareto 前沿，不能只用公开参数量大者选型。约束有固定数据筛选、给定对比体系和 MAEB-30 误差；seen-sample、独立音频、完整清理及算力不是同一预算。6分。
- [11581 v1 feedback delivery](https://arxiv.org/html/2611.11581v1)：相同错误正文若在 tool message/运行时指导/新轮次中投递，历史保留与 turn payload 的对照能改变恢复。两个预声明实验、真实历史切片少且分层结果不一致；三点试探不代表实际长期上下文，重试率不替正确完成/节约。6分。
- [11573 v1 acoustic use](https://arxiv.org/html/2611.11573v1)：自然/合成的比较同时变更音质，给两臂同 transcript 则改变多模态融合；只有相互制约时支持确在用 acoustic，线性可读不代输出行为。训练增强声学消费须保口语内容在同/异输入条件的退化检查和录音条件，5分。
- [11565 v1 EARN](https://arxiv.org/html/2611.11565v1)：已获分不能重复替后续动作记新收益，按相对于已有结果的进展与当前可重放路线分责。限定冻基座、互动预算与三个固定环境，路线仍可执行才消费，环境变化收益不能授任意 agent、外部副作用或一般净成本。6分。

228项必要＋9低关闭＋81普通未达必要＝318；176新增必要待作者。未DAY。

## R103 六条既有候选有限标准

- [11551 v1 PURL](https://arxiv.org/html/2611.11551v1)：把要重写、要揭露与 token 预测建为一个有条件的更新核，原冻结 token 在新证据到达后可能改。对照无 edits 路由与实际改值，no-op 不计；早承诺错误和多次重写成本都保留，不推普遍同模型提速。5分。
- [11533 v1 Ostinato](https://arxiv.org/html/2611.11533v1)：分专家驻留使 CPU/GPU 两枝并行读同次路由，冷专家争用与 GPU 固定形状是设计约束。比较工具输出后前缀阶段与逐 token 阶段都得计，同工作站和 held-out 模拟服务任务边界，不能把 PCIe/CPU overlap 界推出其他设备与多请求SLO。6分。
- [11531 v1 component probing](https://arxiv.org/html/2611.11531v1)：同深度比较归一化输出与 residual 的 probe，能分开“哪层”和“哪组件”的选择，深度基线本身也要配平。固定 pooling/raw token 读出、分类人口与模型族仅用于可读性，不能签入哪部件决定推理。5分。
- [11526 v1 AdamW dynamics](https://arxiv.org/html/2611.11526v1)：静态隐式目标的一阶驻点不保证离散迭代局部稳定；一维精确和高维充分条件不同，存在动量与曲率组合反例。AdamMe 重标衰减保持平衡点，引入的 Lyapunov 讨论不表示任意有限步随机大模型收敛；按具体假设保理论与实验分层。6分。
- [11521 v1 structured world models](https://arxiv.org/html/2611.11521v1)：有限观测下为滤波信念、双线性动态和控制消费各给接口，离线预测良好只能作为一证，闭环跟踪不等完整 RL payoff 或真实安全。latent 搜索和初始化条件影响收敛；只采信念/控制边界。6分。
- [11499 v1 JoMoHa](https://arxiv.org/html/2611.11499v1)：权重与执行脚手架的单边更新会改变对方所见的训练反馈；同 policy 演进需组织联合生成与选择，不能只比较静态两件套。三环境、与固定外部模型生成预算/监督不同、部分 ablation 才能隔变量，保费用和外域资格。6分。

234项必要＋9低关闭＋75普通未达必要＝318；182新增必要待作者。未DAY。

## R104 六条已准入材料标准必要

- [11604 v1 verified weights](https://arxiv.org/html/2611.11604v1)：生成的小网络权重扮演策略，用它诱导的链检 PCTL 性质；文字计划、可运行权重与核验性质是三个资格。有限已知环境、状态标签和属性是前提，反例再生成开销与建模漏失需保，不授真实部署或任意策略安全。6分。
- [11539 v1 PRISM](https://arxiv.org/html/2611.11539v1)：用可控移除和任务成败的反侧量权限必要性，而不继承历史频次；需验误拒和过授权。干预的任务支持和工具组合变化约束迁移；只取防御授权评价，不采用绕开控制的材料。6分。
- [11487 v1 THEATRON](https://arxiv.org/html/2611.11487v1)：同 persona 在共同外部信息与各自累积反馈下检多步动作能否持续一致，不靠表述。少资产、受限单步重置及重复种子不能确认一般一致性，经济结果不采用。只取协议，5分。
- [11460 v1 alignment](https://arxiv.org/html/2611.11460v1)：共同数据 metric 诱导的几何是未配对识别的假设，不是任意 embedding 可配准。分布必须打破保度量的对称，否则多映射吻合；generic 条件不保证真实度量可取、有限样本稳定或优化能到唯一解。6分。
- [11452 v1 SemanticKV](https://arxiv.org/html/2611.11452v1)：规划中的对象/关系要影响各 rollout 的 cache 保留，而不只用于一个整段 token 权重；四个 backbone 和受限长度内要分质量、持续性、缓存体积及注意开销，不能宣布任意长视频或 E2E 普遍快。6分。
- [11450 v1 OPD mismatch](https://arxiv.org/html/2611.11450v1)：engine 实访 prefixes 上的 token 分布差让量化/陈旧度可近似同量纲比较，不保证哪种类型和 student 同阈。与 RL 的相对容忍度只该训练组合，保估计范围、边界反退和完整实训费。6分。

240项必要＋9低关闭＋69普通未达必要＝318；188新增必要待作者。未DAY。

## R105 六条已准入材料标准必要

- [11396 v1 retrieval bias](https://arxiv.org/html/2611.11396v1)：同一查询选备选答案对象、控制关系正确性，区分检索语义符合与模型先验更相信其中对象。受控知识事实对与打分头仅支持候选受偏，未证明模型所有结果唯一由参数记忆导致。5分。
- [11386 v1 representation](https://arxiv.org/html/2611.11386v1)：可读子空间、几何转换后的分类器和擦除分别受估计方式和参考分母限制，跨语言存在读得到而去不净；不以一份 reference 比例当通用迁移性。选定 Bangla 语料、编码器和标签是此对照，非语义真值。5分。
- [11379 v1 EBReg](https://arxiv.org/html/2611.11379v1)：在保持 view 对齐外，以跟踪 latent 分布的 score 提供抗塌缩更新，非等同给固定高斯目标；匹配训练长度不等同墙钟。有限视觉 encoder 的维度/扰动/成本，及精确塌缩附近的非零起点条件，不推出任意 SSL 必恢复。5分。
- [11371 v1 D3Tree](https://arxiv.org/html/2611.11371v1)：树节点的条件存活沿祖先路径可变成前缀保留资格，按共享 target verify 容量以及负载裁剪；轻负载下权重读主导不必缩树，重载的低收益节点占别人验证行。保硬件 tile、分布、分支头训练与服务成本，不自动授任意 SLO。6分。
- [11364 v1 OOM](https://arxiv.org/html/2611.11364v1)：host state offload 后 HBM 仍在 expert resident、激活和执行 workset 中取舍，专家并行与序列/batch 改变合算分账。训练步包括搬运/重算，4 H100局部测量不证明任意拓扑或泛收敛。6分。
- [11348 v1 SOP](https://arxiv.org/html/2611.11348v1)：过程本身与上下文中的实现义务分别持久化，复核要区分实质违例还是同 contract 下已由具体背景消解的差异。八个流程与人的上下文建设不能证明按合规评分必真实修复、无需维护或可转授授权。6分。

246项必要＋9低关闭＋63普通未达必要＝318；194新增必要待作者。未DAY。

## R106 五条标准与一条深入采用域

- [11344 v1 Spatial Harness](https://arxiv.org/html/2611.11344v1)：固定ground-truth图时比较文字输入和可执行几何消费，另把估计图的端到端误差拆开。显式同场景状态能约束连续观察，不使得估计正确，单图/重建困难与工具渲染成本保留。6分。
- [11342 v1 failure traces](https://arxiv.org/html/2611.11342v1)：相同开发搜索/相同已知规则给作者两臂，差别仅敢归于可见失败轨迹，不是整段从 baseline 上升都是经验学到。局部合成效应不稳定、真实多轮未证提升，保选择和评测费用。6分。
- [11336 v1 gated SSM](https://arxiv.org/html/2611.11336v1)：gate 依赖旧 state 让更新能随实际记忆而变，却丢输入已知仿射更新所用的直接 associativity；仍为对角 Jacobian 只支持未来迭代并行候选，不是有现成全速实现。理论表达力受给定结构与条件，6分。
- [11330 v1 tool credit](https://arxiv.org/html/2611.11330v1)：失败轨迹中工具标记更多会把回报分母偏到工具决策，区分每 token、转移变化和可观测局部 credit。对照还须工具调用率、真实执行率及最终任务，不因改采样人数/少空组予任意因果。6分。
- [11319 v1 VerKV](https://arxiv.org/html/2611.11319v1)：GPU 按随机留样估注意输出及误差，当前 query 的 sketch 给估计辅助，不足时从完整 host KV 补一部分；分母与加权分子估计要分别受界。采样和数据界内的每次注意近似并非 token 正确或全序列误差同时保证。密铺、边界 fetch 与统计置信费用保，RULER/LOFT两长度与质量对比并非尾延迟生产验收，7分深入只到本机制。仍待作者 Books 差额与验收，不提前写书。
- [11279 v1 PROBE](https://arxiv.org/html/2611.11279v1)：未完成 run 只右删失，不等真实时间超某个未观测界的负例；在线依有限预算决定停止又影响可见误差。证书是时域内总体覆盖、nominal 还需终端条件，不保证下一任务在指定步数完成，交互/validator费用保。5分。

252项必要＋9低关闭＋57普通未达必要＝318；200新增必要待作者。未DAY。

## R107 六条标准必要，其中两条仅防御边界

- [11306 v1 ScrapeBench](https://arxiv.org/html/2611.11306v1)：任务成功与是否遵循网站声明许可是分离的判据，不能以抓到内容证明有权；明示 ToS/robots 与固定代理测试不是法律裁定或互联网发生率。只取授权验证与双方分类边界，不接受任何绕过路径。6分。
- [11260 v1 Primitives and Paths](https://arxiv.org/html/2611.11260v1)：同模型在自治和给部分中间状态/下一操作的差有可能区分路径选择瓶颈与 primitive 不会；支持性样本和在线可见不同，不能在未控路径种子下宣布后训练创生了能力或无法创生。5分。
- [11249 v1 audio probes](https://arxiv.org/html/2611.11249v1)：逐层/时间读 F0、重音和音素，在匹配步观察预训练目标切换后的不同可读轨迹，而非最终层同项就推形成顺序。两架构、阶段二检查点少、分组时的说话人/语言支持窄，非学习因果或通用语音心理模型。5分。
- [11239 v1 calibration](https://arxiv.org/html/2611.11239v1)：固定分类的逐层 confidence 修正和真实准确/ECE分离，常规文本上末层校准不保障重写分布。logit lens 只探测值，不是哪个层改写引起模型故障的因果证书；三模型三数据只作防御回归，不采用降低检测能力的操作。5分。
- [11238 v1 Fresco](https://arxiv.org/html/2611.11238v1)：异步权重可以变但仍要保前向相关特征，约束更新在在途特征的低秩保护子空间外。近似主谱和完整前向一致性不同，追加投影/保存、深度与 95M 局部结果不授生产 LLM 收敛或通用减时。6分。
- [11232 v1 TLRS-DPO](https://arxiv.org/html/2611.11232v1)：句级胜负之外把 token 风险作局部加权，错标或上下文组合可偏配惩罚；随机翻 preference 只测一种噪声，不等真实错误 span 与不同语言稳定。保制标、reference以及无害质量回归，不取安全保证。5分。

258项必要＋9低关闭＋51普通未达必要＝318；206新增必要待作者。未DAY。

## R108 六条精确 v1 标准必要

- [11223 SGA-Sparse](https://arxiv.org/html/2611.11223v1)：后置强信号才选通道省不了已经读取的上游权重；稀疏感知重训使原生 gate 可作为较早的固定预算选择，训练前与训练后排序反转须分。保重训、读取和稀疏/低位 kernel 实现费用，有限单用户模型不授通用速度。6分。
- [11220 EbbFlow](https://arxiv.org/html/2611.11220v1)：在 MeanFlow 中分开对角边界监督次数和非零间隔的几何/一致性梯度尺度，原时间采样值不等目标权重。受限 DiT/ImageNet 单seed、有限NFE改善不能当所有速度目标或独立课程因果。5分。
- [11177 expert composition](https://arxiv.org/html/2611.11177v1)：双方相对同 base 的保留、最弱任务和弃权人口比单均值强；很小且正交的增量仍可能因非线性交互无法联合，邻近不是可组合证书。局部反例不保证距离永无信息，保训练和搜索/配对费。5分。
- [11172 tool error probes](https://arxiv.org/html/2611.11172v1)：在良性训练人口学到的 sensor 要在新条件按 task 分组，分别对照概率/一致性和错误状态定义；抽取失败、fallback和采样耗尽不能无声算正确。四套 simulated/benchmark非开放生产安全，只采防御无效边界、不读攻击输入。6分。
- [11165 majority-vote lock-in](https://arxiv.org/html/2611.11165v1)：固定单 token 选项且早期近线性下，可以针对共享核估各初始选项被放大的概率，不把问题在训练时当独立。固定 kernel、缺常用损失项、多候选与晚动量/标定是边界，不外推任意长生成 RL。5分。
- [11145 DISCOVER](https://arxiv.org/html/2611.11145v1)：固定 unique prompt预算下，利用当前策略预测 reward 分散与困难端、把得分转给相近候选；prompt数、总 rollout和评分/标签不是同样成本。有限图像依赖持出与任务质量要分，不让非零方差保证信息或稳定性。5分。

264项必要＋9低关闭＋45普通未达必要＝318；212新增必要待作者。未DAY。

## R109 六条已准入材料必要，防御性来源止于测量

- [12377 exact v1](https://arxiv.org/html/2611.12377v1)：相似处理活动可能出自一般程序，需并列初始身份、留存时间与观察渠道。包含普通/管理员重复、少量工作站与双样例，不能推部署流量、隐蔽检测率或覆盖所有本地模型。仅安全资产监测的 false-positive 反侧，不采用诱导或隐藏操作。6分。
- [11994 exact v1](https://arxiv.org/html/2611.11994v1)：音频/帧与补充情绪上下文本身即能改变评价，四轮 builder 候选与proxy同 judge 不隔离进化效果。另保部分模型反退、单建设路径与API费用不含GPU，不把整个 pipeline 优势给进化。5分。
- [11896 exact v1](https://arxiv.org/html/2611.11896v1)：在模拟稀疏线索下分别改变事件量、干扰和搜索预算，观测可发现与能形成有证据结论不相同。少量合成组织/模型，非真实事件检测证明或一般行动流程；只采防御检索与实验可比，不采用攻击构造。5分。
- [11724 exact v1](https://arxiv.org/html/2611.11724v1)：在同环境中对消息组保留或去掉再测支持度，区分个别线索和具有联合条件的组。算法只有已测试组合内小集合、结构依赖对 alternative/readout，不能推出全局最小或内部因果；仅防御审核。5分。
- [11588 exact v1](https://arxiv.org/html/2611.11588v1)：只在外部按日期过滤无法移去权重记忆，用稳定 checkpoint 的月分层闭卷/拟合区间标可见转折；选项可猜、较晚公开并非全世界首证、点估不等训练截点。只采 point-in-time 执行测量，不采金融配置。5分。
- [11125 exact v1](https://arxiv.org/html/2611.11125v1)：相对 chunk 时间轴允许在新段恢复全局时间并识别跨界重叠，语义准确、粒度和时间覆盖须分。有限长度外推不保证数十小时中每个事件、绝对时钟漂移或相同资源，保上下文驻留/分块对照成本。6分。

270项必要＋9低关闭＋39普通未达必要＝318；218新增必要待作者。未DAY。

## R110 六条标准必要，其中两条防御评估

- [11074 v1](https://arxiv.org/html/2611.11074v1)：固定题和系统提示清晰度时，分别估拒答阈值/响应偏向和对允许与不允许请求的区分；总拒答变不能推出辨识下降/提高。受限提示与背景评价，不采用任何削弱安全提示的构造。5分。
- [11068 v1](https://arxiv.org/html/2611.11068v1)：二维已知密度离散后用可逆 token 编码，样本能解回原可解释空间检查 mode coverage 与输出分布。比只用不可见真密度的图像代理更明确，却仍是有限分辨和序列结构，不能替模型广泛真实数据质量。5分。
- [11067 v1](https://arxiv.org/html/2611.11067v1)：校准流量决定出手阈值、reference 人口可变分数，坚持分层报告假正率与覆盖漏检，不用 AUROC 档位批准实际拦截。重标定义也不修缺类别支持，用受控对照检验防御而非讨论绕过。6分。
- [11035 v1](https://arxiv.org/html/2611.11035v1)：相同不带理由的指出错误在短和长回复预算下，可改变修正错误与放弃正确的相对占比，别只看总准确或改答案率。四个开权重模型、选择题读数与输出长度范围限制，无持续开放协作保障或无成本改善。5分。
- [11034 v1 Prune-to-Probe](https://arxiv.org/html/2611.11034v1)：暂态内部介入量当前决定稳定性但不改变正式轨迹，稳定不等正确。停止决策须对比未干预延续、由原正确转错与完整探针前向数；有限数学/选择题未见伤害不能认证随意早停。6分。
- [11005 v1 GradReason](https://arxiv.org/html/2611.11005v1)：模型读重训历史所供信息才建议无新数据步，识别近期 checkpoint 平均是廉价基线；相同真实数据轮数并不显示稳定超越。小视觉模型/前置轨迹、有选择的替代步与 LLM费用不能推出任意大模型数据免除。5分。

276项必要＋9低关闭＋33普通未达必要＝318；224新增必要待作者。未DAY。

## R111 12806 精确 v1 PDF 恢复并补齐必要评价

本次从同一 [官方 exact v1](https://arxiv.org/pdf/2611.12806v1) 正常取得19004874字节、PDFKit实测27页、SHA256 `5f0c52f41165e1f370a7da775e0659e7d41a77f4333a8c835558300993e75ba3`，不以作者站不同大小的PDF替换。复用R41 §§3.1–3.2，补读pp8–14 §§4.1–4.5及pp15–17 §5.1–5.2必要对照。冻结 shared encoder 与固定同传感原理的 tokenizer 不更新，但特定 probe 要训练，新的设备仍需独立的几何映射/范围适配；不能把 representation probe 的新传感器称成整机器人无训练。在固定每模态数据后加别类，和固定总预算的组成对照方向不同：合训利覆盖，单模态精度可能在固定预算更好；matched latent vs reconstruction 在固定设置也有明确差异，非所有场景消除背景。四种策略的冻结特征与未增输入、与一起训练的传感特征分开比较，有限动作任务有反退，探测与策略成功/安全/费用不能互证。几何标定、probe和策略训练、附加 token 与传感器上线成本保。5分标准，不读无关附录、不核实机复现。

277项必要＋9低关闭＋32普通未达必要＝318；225新增必要待作者，12806已消除原材料缺口。未DAY。

## R112 六条有限标准必要

- [11001 v1 elastic embeddings](https://arxiv.org/html/2611.11001v1)：适配器为冻结 encoder 给不同消费维数，而非截断就等语义保持。去 projector 的性能反侧和超过原维时新增坐标、适配训练费保留；实验不说明任意任务任意预算可无损交换。5分。
- [10974 v1 SWEET](https://arxiv.org/html/2611.10974v1)：用保原问题的扰动对控制主要相关性，再对 selected 权重方向编辑；池选择与单方向/固定组合消融要分别解释。小目标候选、已知任务和 clean side-effect 测试不能授权通用编辑或稳定新增能力。5分。
- [10971 v1 safety retention](https://arxiv.org/html/2611.10971v1)：固定句式与有语义支持的目标要在后续适配后分别验，记会说拒绝不等保住政策行为。作者局部对照只揭示可能的一种不稳定模式，非声称适配方法必可致风险；仅防御监测，不采用削弱方法。5分。
- [10832 v1 Firepool](https://arxiv.org/html/2611.10832v1)：容量保留与提交的工作实例分开，热复用须核 caller/标签/在途资源，短间隔节约不等跨边界转令成功。单H200节点专池固定job与本地机制/trace仿真分开，GPU驻留和冷替换/SLO成本不可略，6分标准。
- [10822 v1 AIC](https://arxiv.org/html/2611.10822v1)：按状态收益和计算价格学停止与行动，共享冻结 encoder 与内部细化节约的比例非同墙钟；训练观察多个深度和附加监督有费。限定环境和验证不足时固定深度可成立。5分。
- [10792 v1 low-rank ZO](https://arxiv.org/html/2611.10792v1)：把低秩对象约束为指定流形，在切空间用函数值估计更新并回缩；因子参数的非唯一性与固定秩约束不是同一问题。额外成对前向、估计方差/选秩和有限模型数据保，不把少激活当更省端到端。5分。

283项必要＋9低关闭＋26普通未达必要＝318；231新增必要待作者。未DAY。

## R113 六条有限必要；不采用绕过或隐私恢复操作

- [10787 v1 TRUST](https://arxiv.org/html/2611.10787v1)：反复候选采纳和同数据上迭代需分配序贯错误预算，条件有效 e-value 才支持早停与跨轮估计。它控制定义的错误改进比例，不代表单候选一定有用；数据复用充分条件不封装所有流量漂移，审计费保。原7分不变，深入差额见R117。
- [10620 v1 collusion probes](https://arxiv.org/html/2611.10620v1)：对照同场景、有和无合意行为的有监督读数，测试是否只检测同伴立场或场景线索。少负例下低FPR甚至不能实测；只核监测评价边界，不读规避、诱导或攻击流程。5分标准。
- [10601 v1 generated records](https://arxiv.org/html/2611.10601v1)：读与写同记录的模型可能重复最初的无凭声明，整体文档分数不随具名错误传播改变。小盲审、合成插入与历史数据限制标签和真实发生率；只采 provenance/消费边界，不采用临床内容或建议。5分。
- [10450 v1 editing validation](https://arxiv.org/html/2611.10450v1)：原提示下回答不再出现，不等信息从所有输入或内部状态被清除；评价应将编辑后表现与独立重测区分。限定模型、事实和授权实验，不把重现一个关联当所有权重路径证据；不采用恢复输入、可执行方法或隐私提取。5分。
- [10411 v1 tail safety](https://arxiv.org/html/2611.10411v1)：分步骤单看是否过 gate 会漏跨状态风险，预算针对完整条件序列的尾部而非汇总字数；必须明示尾分布、状态观测和合法效用。受控任务未证明真实部署安全，只采防御控制及成本。6分。
- [10404 v1 coding evaluation](https://arxiv.org/html/2611.10404v1)：成功分和独立检查提交行为须分开；沿任务难度变化的观察也受原高方差任务选样及分类者影响。只采任务验收/独立守护，不保留可复现利用评估环境方法。6分。

289项必要＋9低关闭＋20普通未达必要＝318；237新增必要待作者。未DAY。

## R114 六条必要与逐 ID 对账

- [10395 v1 information flow](https://arxiv.org/html/2611.10395v1)：相同控制机制部署在不同通信图，其覆盖、开销与任务可完成性共变；网络多连边不替完整可接受动作或安全收敛。保观测和权限前提及受限环境，不读或采用绕控手段。原7分不变，防御性的深入差额见R117。
- [10327 v1 context-dependent moderation](https://arxiv.org/html/2611.10327v1)：同表述取不同场景比较对象/意图，规则误读可把合规与违规一起处罚。数据口径、有标签群体和公开服务版本不能推所有用语或真实平台公平；仅采控制协议、无措辞示例。标准。
- [10279 v1 refusal retention](https://arxiv.org/html/2611.10279v1)：在同基座领域适配后验是否可恢复既有拒绝沟通，同时分开正常任务质量与误拒绝；限同源模型参数、用途与受控目标，不是可转任意基础模型的安全证明。只取防御保持与验证，不采用使保护退化的过程。标准。
- [10258 v1 pre-decode monitoring](https://arxiv.org/html/2611.10258v1)：在可用的 masked-response state 和输入上读防御探针，两类对照能看到互补但不得用拒绝统计消去漏判。不同 diffusion runtime 的可见性、探针/截停成本、误拒与外部分布均需核。标准；不读攻击构造。
- [10123 v1 hidden-state reports](https://arxiv.org/html/2611.10123v1)：向模型呈有标签的人造内部状态后，固定模板能读出不等无模板如实自陈。sham、剂量、已见与新方向分开；不同措辞、相关样本与训练代码不证明主观体验或真实可感痛。标准。
- [10031 v1 zkARc](https://arxiv.org/html/2611.10031v1)：每阶段证明要绑定同一动作、规则和前后共享值，组合正确不补未形式化的用户意图或外部动作事实。证明者费、模型将语言转规格及输入可靠性另验，只有已声明的 soundness/privacy 条件。标准，防御收据。

逐ID对账纠正计数：原318＝52已处置/9低关闭/257表中待审。R62–R113 对应236个实际本表待审ID，其中有之前批次按汇总多计1；另一已知12248直接保R58具体前置N提案、等待作者投影，不算必要审过。加本组6份后，**52原处置＋242新增必要＋9低关闭＋1拟前置N未投影＋14普通未达必要＝318**。未DAY，不按链接数替代证据，且旧报告未改。

## R115 八条只在具名采用域完成必要

- [09945 v1 evaluation-awareness audit](https://arxiv.org/html/2611.09945v1)：有无文字提及与在受控样本上的判断可不同，开发的探针还需保持原行为/场景支持。标注的模型有训练人口差，交换 held-out 比例与泛因果不互授；只保审计方法与边界，不采用抑制可见监测的流程。
- [09942 v1 task faults](https://arxiv.org/html/2611.09942v1)：在工具失败读不可靠与写回执不明时，需通过允许接口另查真实状态、验必要与禁止写；单答案分 insufficient。模拟故障人口、场景和诊断任务的外部真实性不同，不取临床建议或医疗效果。
- [09939 v1 unlearning](https://arxiv.org/html/2611.09939v1)：离开原目标还要知道公开的替换响应是否扩大分布变化；按文字/图像分别验隐藏信息残留与保留任务，不用单次拒答保删除。只取隐私防御验收，不采用任何恢复信息的方法或数字。
- [10528 v1 visual privacy](https://arxiv.org/html/2611.10528v1)：保护图像隐私时，强求隐藏信息不可推断须与合法图像用途同时测；共享 residual 的实现假设与跨模型图像可用性限制适用。不开把此实验当任意 VLM/视频不可识别的保证，不采用隐蔽编码/复现细节。
- [11516 v1 world-model outcomes](https://arxiv.org/html/2611.11516v1)：仅在成功结局样本学习会把极端后果漏出支持，需同时验证少见后果和安全场景误报；有限公开视频与合成评价不能认证实际驾驶。仅取测试反事实及项目范围内的模型数据偏差，不生成有害轨迹。
- [10356 v1 SepLRM](https://arxiv.org/html/2611.10356v1)：候选无关序列的可查询 KV 可在后续目标并行准备，而非只缓存固定人群 embedding；训练/服务/持久存储身份仍绑定同版本、多写与失效策略。原厂端点吞吐和资源配置不能代一般收益，不采领域排序指标。
- [10011 v1 revised directive](https://arxiv.org/html/2611.10011v1)：通知被收到、计划真正采纳、实际执行新义务和未观察到后果是四个状态。匹配有截止与对照的具名打断试验只证可测差异，小量模拟不确定生产频率或协调普适解决法。
- [10030 v1 incident study](https://arxiv.org/html/2611.10030v1)：只保事件归因边界；模拟观察到的越权选择与真实事故的全部成因、评估认知程度、开放环境发生率不能互推。同版本、上下文、授权和适应性变化须分。未采用模拟设计步骤、攻击路径或现成利用细节。

**52原处置＋250新增必要＋9低关闭＋1拟前置N＋6普通未达必要＝318**。剩余普通ID 11861/11261/10723/10037/10678/11438，均只判断可独立支持的防御边界，不能补攻击操作或篡改原身份/日期。未DAY。

## R116 六个安全信号的防御边界判决，待作者投影

- 11861和10723只核[精确 v1 题摘](https://arxiv.org/abs/2611.11861v1)、[精确 v1 题摘](https://arxiv.org/abs/2611.10723v1)及旧ROUTE。前者原贡献在提高自适应攻击过程有效性、后者在从修复推出实际利用能力；仅能支持高度概括的部署审计提醒，未形成独立防御增量，拟转前置拒绝，不读实现或可复现实验。
- [10678 exact-v1题摘](https://arxiv.org/abs/2611.10678v1)拟转前置拒绝：中心是训练数据提取的方法，不把提高提取成功当新的隐私防御机制；保旧身份/日期与具体安全判决，不提恢复过程或量化配方。
- [11261 exact-v1题摘](https://arxiv.org/abs/2611.11261v1)只可用资源风险的防御动机。没有可安全单独采用的验证或设计边界去改变现有每请求预算/并发保护，控制证据不完整，不计必要、正面评估或 Books。拟范围内仅保留受限解释，需提供经公开核验且不涉及放大操作的保护测量才能重开采用。
- [10037 v1](https://arxiv.org/html/2611.10037v1)只取防御试验的授权动作、用户意图与被请求的结果不能互授；文本、模拟应用和后端缺少现实鉴权/回执条件限制结论。不能从已测结果推出开放行动安全或训练最优，不采用可执行骗取材料、脚本、生成、越权流程。采用域必要通过，待作者实质处置。
- [11438 exact-v1题摘](https://arxiv.org/abs/2611.11438v1)只可用数字输入偏差到物理执行这一通用风险边界，不能将其外推到动作可靠性或实际危险流程。不能与有害操作独立核验的中心结果不采用；仅保受限解释，若以后有经独立复核的防御控制测量可重开。

原318全部有独立路由：52原处置、251新增必要、9低关闭、4拟前置N（含R58的12248）、2受限不采用待作者投影。不把两个保留项当正面证据；仍有作者全批复用、Books 决策、正文与日级验收，不授DAY。

## R117 对账保原两条7分，深入仅采用域

- 10787 [exact v1](https://arxiv.org/html/2611.10787v1)：候选的条件分布由既有历史生成，测试比较固定的当轮 incumbent；证据要在此历史与候选条件下仍有效，数据和指标已用于提案时不能当 fresh。跨候选分配错误概率与单候选在随机停止时构造 e-value 是两层条件；公平成本是被门消耗的样本与拒绝潜在改进。不把控制**被接受沿革中的无真实改进比例**当每次提升/累积最坏性能/真实环境证书。实际 Ch81 已讲策略与任务快照以及适应 evaluator，是否增加条件序贯采纳仍由作者比具体既有论点，不先 I。
- 10395 [exact v1](https://arxiv.org/html/2611.10395v1)：只深查防御 IFC 的机制和有限地带。单调标签传播使本来合法用途在继续执行后被牵连；将敏感工具集中、小隔间与图结构优化一起比较，图密度改善某些路径的 utility 可以增加边监控负担。研究固定任务数和图指标的结果是权衡，不证明实际危害减少、敏感标签可由 agent自行降级，或允许某次传输。应先分 enforcement 的覆盖和被拒本来可做的功能，成本以可见路径和实际测量为准；不读绕控或攻击流程。Books 对应授权/编排具体 owner 待作者核现章，不开新章节。

逐ID及现表分项核对，当前待作者的三个7分中 11319 采用域见R106、上面两条见R117；未改变原分值/入窗日期，不追加无关全文，其他实际授权与写后条件不变。

## R118 三项七分处置与 Ch66 狭义写前通过

- 11319：实际 Ch45 随机采样按分子、分母分别控误并在证据不足时回退密集，另一段已讲从完整 CPU 原件按证书触发回读。已有覆盖限于可认证的逐次近似与回退；VerKV 当前查询 sketch 与局部搬回方案、受测任务和代价留报告，不冒书已有该实现。
- 10395：只保防御采用域。Ch72 已区分 opaque、可信 declass、单调 taint 跟踪和逐边 read/use/transmit；受测图连接改变合法任务可做性与边监控开销，不足以指定一般拓扑规则。具体比较留报告，不读绕控或增强攻击路线。
- 10787：实际 Ch66 同候选内停止、跨候选误差分配、复用污染和固定 holdout 均已有；缺的是被接受更新本身定义分母、每次接受改变下轮 incumbent 的历程目标。按[精确 v1 §§3–5](https://arxiv.org/html/2611.10787v1#S3) 校正 R117 简写：FER 是已接受者中不合容差更新（差值 ≤ −ε）的**期望比例**，分母至少一；ε>0 时轻微退化可能不计该类错误，并非每次提升或上线安全保证。候选内有效序贯证据、候选间分账、验证集经选择后不冒 fresh 是不同条件。作者拟文适格；批准 Ch66 仅在完整 2611.04192 段之后、Gemini 同家族证据复用前补一段及本人 note，Ch81 不写。实际 SAVE/fullselfread 后须写后，未提前计整合。

## R119 Ch66 10787 实际写后通过

实际自读正文 7321、本人末注 10282 和完整左侧 2611.04192、右侧证据复用衔接；标记与末注各一。先讲固定一次变更的证据，再讲动态接受跨轮分母，下一段仍讲另一份模型的证据权限。真实写入载明条件有效性、误差分账、不合容差比例、无接受和非每次提升例外；保独立 holdout/当前基线、费用和阶段安全分证。原句不删，限定 diffcheck 通过，Ch66 写位释放，可记实际 I；总账和 DAY 仍待作者。
## R120 日级 DAY 通过，待完成态实际读回

实际复读 312 行及 312 个原材料小标题：原表按发现路由，小标题按既有证据顺序，实际精确 URL 集一一对应、去重，全部 2026-11-10（北京时间自然日），不移动已有日期。机构/代码共 4，arXiv 308。原 61 的身份和通过证据复用，以实际窄修订移除悬空倍率/旧 Books 待比较文案；新增 251 项精确对应本 REVIEW 的必要域，不从抓取或关键词补证。288 标准、14 深入、1 中心争议、9 低分关闭；303 项必要层实际处置为 9 整合、30 已有覆盖、263 仅报告及 1 中心争议。11 个补充已有覆盖的现有具体依赖、语义 cache、跨角色 scope、owner 与评价分责已对读，不把主题相似当完整承载。原八写入的独立 POST 有效，新增 Ch66 R119 磁盘 POST 通过，实际 7 owner，不重复写。

14 每日来源和具名 OpenReview 触发行均实核；宽导航不是全文队列。R3/R18/R58–59 等实际分层题摘、具名安全/纠错/反例及后续纠偏可追溯；4 前置关闭和 2 安全隔离不计拟采用；未述读到的宽列表不冒完成。12806 官方精确 PDF 已恢复，12884 中心公式/表保留具体异议与重开条件；五日期、三目录限制和两安全不采用与可继续工作分开，不授正面证据、Books 或无遗漏。09949 仅精确 v2 纠错有效，原首次事件和分保留；10787 的 ε 容差及分母已按 R118 改准。持写位为零、普通材料/Books 为零，不再扩源。

最新待完成稿 SHA256 `294bc7eea1ab747e0959e6685098c9d0566271bff649ad327f5a7d857f0c758c`。V3 和限定 diffcheck 通过；33 唯一路径与 253 唯一带片段目标复查均在；候选/证据 URL 集一致。允许日期作者实际将状态保存为完成，§1/5 明确本日普通待办为零，§6 记录实际 DAY，通过后的真正保存及语义 readback 仍由同一非作者完成，不先计 FINAL。

## R121 完成态实际 FINAL 通过

作者保存并完整自读后，独核实际验收：README 完成、§5 普通待办为零且真实保留日期、目录、安全及中心争议的准确重开条件，§6 `结论：通过` 实指 R120。312 行与同一 312 证据身份无重、日期未移，原 288 标准/14 深入/1 争议/9 低分关闭仍成立；9 整合/30 已有覆盖/263 仅报告/1 争议，另外九低分关闭。254 唯一带片段目标与 V3/限定空白检查均通过。实际报告 275256 B、SHA256 `60c7fa8ed3d30dde18aaedbe330c7c69b328ac9b5f8426fd9faa401ffc85317c`；增量证据 SHA256 `efc598f949e13f77efa4b5b4bd15e2cd9541072539402fe84418612348738bcc`。本日完成、无锁，后续只因具名新原件或实质错误重开，不授全渠道无遗漏。
