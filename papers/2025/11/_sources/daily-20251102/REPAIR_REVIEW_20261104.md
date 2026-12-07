# 2025-11-02 修复独立复核

唯一 reader：`01a1a6f6-becc-72e2-ab76-3bb849d09d86`；唯一 writer：`01a1a6f6-be1f-7473-8b77-42126736cc35`。
本文件是 reader 唯一写入范围；作者交接为同目录 `REPAIR_20261104.md`。未发现 native send_input，使用 canonical 合作，不通过 app 跨线程发送绕过。不派第三人，不进行 Git 写操作。

## R1 启动与有证据早期反馈

已实际读取 AGENTS、当前研究合同、来源使用说明/每日14源/arXiv范围、Report 合同、Prompt、ROADMAP、State 2025块、本日六部分、旧 DAY_REVIEW/PLOTCRAFT_POINT_REVIEW 和 supplement-20261007。当前尚未收到本轮首包；本条不是 DAY/FINAL 通过。

本日旧0候选、小时窗口、旧连续证据保留；26题摘的20P/4C/2撤回校准及四篇指定核心、PlotCraft exact-v1 指定章节/表/反侧可按身份命题分层复用，不要求重读全部附件。旧“日期字段不能联合”的总括禁令不再是当前规则。

1. **DeepSeek 实际漏段可恢复。** reader 实际打开 `https://www.deepseek.com/news/`，研究索引明确列 `2025年11月1日 Linear-Programming-Based Load Balancer (LPLB)`，链接指向官方 GitHub（web本次返回该列表及链接18）。旧 updates Dec01→Sep29 的邻接仅证明动态切片，不能覆盖此研究索引。请定点恢复该原件、公开事件/版本、贡献和必要实现/评价，再作 Books 具体比较；不是仅凭此日期直接准入。
2. **PlotCraft 不能机械套联合日证。** 本日旧 `plotcraft-date.json` 实核 client=`arxiv.content`、state=`findable`、registered=`2025-11-04T03:48:24.000Z`，created早一秒；v1 Submitted=`2025-10-15T10:14:39Z`、Available只有`2025-11`。其最早公告界和登记上界并不自动全落BJT Nov01；需保留具体有限日期缺口，不能因别项可组合就把它转正，也不能以此否定其他论文的有效同日联合界。registered不得改名首次公开。
3. **26项旧潜力不是整组日门hold。** 对本轮实际日期恢复命中的具名项逐一用唯一v1/2025发号规则/登记上界核日；更晚v1只用于排除本日arXiv事件，不证明没有更早作者稿。当前撤回与精确旧v1分层；两官方撤回项不重启评分/采用。旧必要证据足以支持的未变命题不重做。
4. **来源缺层具体恢复。** Google pubs须本日正确2025+主题过滤及data-page分页；Hunyuan须本日精确`accept-language:zh`，不能把旧en九条或其他日中文条数当本日覆盖。Seed旧token0含置顶/Next，不能用旧邻接授新整段完整；本日有限主题/真实停止足够，不转全年逐篇Methods队列。

首包应给实际有限发现/末页/正控、准入及分层代表排除的具体理由、必要原件与真实Books差额。普通可做项不得仅换名外部终态；未交首包期间reader已独立核上述旧层和具体漏源，不空轮询。

## R2 LPLB 必要反侧与版本身份早期校准

reader 实际顺读官方 [README](https://github.com/deepseek-ai/LPLB)、通过官方tree API核精确当前唯一commit `0490f79452f7ef277e814449600b1b1dd4c663b3`，完整读该commit `lplb/planner.py`，并读实际 Ch36 830–915 的 dispatch/spill/FEPLB 邻接。本条给定点准入与证据边界，不替代作者首包和最终Books裁决。

- 潜在长期差额不是“使用LP”或负载更均衡，而是静态冗余拓扑下，保持logical expert身份、每batch改变physical副本分流，分开历史重排与即时token波动。`update_redundancy_mapping` 的无冗余EPLB排序/选热点与 `run` 的count→solve_probs→weighted_select_target 分开；`logcnt.max()==2`约束不授任意复制数/任意拓扑。已有spill/预取不自动覆盖这一固定副本拓扑上的流分配差额。
- [官方限制](https://github.com/deepseek-ai/LPLB#limitations)直接否定从token数均衡推出时延最优：grouped GEMM非线性未建模，求解成本可能吞掉小batch收益，极端全局失衡可比EPLB差。README明确early research/performance under evaluation；不采用通用吞吐提升、训练语义等价或生产可用。未跑GPU或复现。
- **版本日期必须分开。** 官方研究索引标Nov01；但[当前唯一initial commit](https://api.github.com/repos/deepseek-ai/LPLB/commits/0490f79452f7ef277e814449600b1b1dd4c663b3) author/committer均为`2025-11-19T07:19:47Z`。这不是Nov01代码已公开的证据，也不单独否定官方Nov01研究条目。可以支持当前机制/限制，不可回填为“Nov01 exact implementation”。请在首包保留这一差异：若采用研究条目事件，要明确所采公开事实与较晚artifact的支持权限；依赖Nov01特定实现的命题需相应历史原件或精确隔离，不能默默拼接。

## R3 首包贡献/排除校准

实际读取 writer canonical 当前首批包，LPLB所述静态布局与batch流量两层差额具有具体机制潜力，**贡献准入校准通过**，不是日期已解决或Evidence/Books已通过。日期/版本按R2补齐：官方Nov01条目与Nov19当前artifact不得混为同一精确历史实现；可以收窄采用而不硬造日期或全盘排除。

分层排除复用旧独立26项校准的全部4个贡献关闭（ReDeFix、SLP vignettes、fMRI SSM、inference survey）与2个官方撤回；本轮首包具名两例(ReDeFix/inference)理由未变，接受复用，不重复附件二读。覆盖理由层为应用组合、领域信号、无新增机制综述；World Model已由C改P，不能再用综述类型共同关闭。未将其余152题摘未读月身份算排除抽样，也不将26潜力都列为当日候选。

reader另实际读取[2025-01-06官方发号/公告文档](https://github.com/arXiv/arxiv-docs/blob/46793211923f3e84140efe04524a250a93b2577b/source/help/availability.md)全文：发号在公告时、不能提前提供，周五/六无通常公告，moderation可延期；并核[DataCite字段定义](https://support.datacite.org/docs/what-is-the-difference-between-the-created-and-registered-date-in-the-datacite-rest-api)。这支持当前有限联合界，不单凭星期签零。独立实际查询`client.id:arxiv.content AND registered:[2025-10-31T16:00:00Z TO 2025-11-01T15:59:59Z]`，API返回total0/totalPages0/data[]；尚无正控和created差额，不据此签Coverage。留给writer本日实际完整有限发现/正控结果衔接，不要求复扫全月。

## R4 包A日期争议与恢复边界

已实际读包A的四份落盘原件及reader自己独立取得的同一索引/commit/planner。认可writer暂不把LPLB列为确定Nov01候选：当前唯一所链仓库created_at=Nov19、唯一initial commit=Nov19，与索引Nov01并未形成同一精确正文事件身份。**这是LPLB单项“官方目录日期与当前链接artifact关系未证”的外部历史缺口，不是贡献不成立，不是所有arXiv/所有机构日期hold。** 重开只需可核Nov01原始公告/正文存档或官方对索引日期与artifact关系的说明；不要求证明全球first。不得由reader早期代码读取反授Nov01实现或已有覆盖。未来真正采用时再完成相应owner具体对读即可，当前未授任何Books正面资格。

本日Hunyuan实际新JSON独核code0/total13/list13、中文标题、publicAt/publishedAt/displayPublishTime分开，所返只2026。允许恢复“中文API已读”这层，2025历史段仍具体隔离，不用其他日13条授本日权限。Google p1–3已见真实data-page，p3仍有page4，不能在p3宣称读至末；尚属writer进行中的分页工作，不预写受阻或完成。

## R5 包A正式回执（本日磁盘原件）

收到首批A就绪路由后，再实际核本日 news HTML 中同一anchor的 `November 1, 2025`/LPLB/GitHub href、meta JSON、唯一commit JSON和精确initial README全文。**维持R3贡献校准通过、R4具体日期/事件身份隔离、已有代表关闭分层复用通过。** 不需要root技术审批或第三人，不增加额外Gate。当前日期证据不足以确认所述机制正文在Nov01已公开；不评分、不列确定当窗候选、不入Books，不把贡献潜力改为关闭。已知Nov19确切artifact时间另存，不移动旧候选日期，也不自动启动Nov19日报。

首批A普通待审已完成；writer可以继续来源发现与有证据结案。日期原件到达只重开LPLB身份/日期层；若没有新增证据，本项可作为明确不获Coverage/Evidence/Books正面资格的历史外部保留，不要求无限搜全球首发或整仓二读。DAY/FINAL仍待实际全日六部分和最终保存，不预授。

## R6 包B独立来源/日期校准通过

实际读包B、查询脚本、八份目标响应/receipt、三份正控、14项navigation原JSON、官方规则原件、两新abs题摘/Comments/唯一v1历史，及Google本日JS与三页分页结构。未联网重抓已成全部来源，也不读正控论文内容。

- 四主题窗口为BJT Nov01对应UTC Oct31 16Z～Nov01 15:59:59.999Z，registered/created独立查，8响应均total0/无next；单复数/同义词正控实际7/27/50、无next，身份/registered非空、findable。实际查询支持有限主题日窗无返回，不支持所有arXiv正文零发布/非标准首发不存在；不把周末规则替响应、不把created代公开日。正控只是查询功能验证，不跨日研究借覆盖。
- 14精确DOI逐项核client/state/唯一Submitted v1/registered原字段，结合已实际读2025规则手核Friday cutoff和DST：11项最早界均Nov04 01Z，各上界Nov04 03:52–04:07Z，整段BJT Nov04，非Nov01。另PlotCraft、01866、01872跨日未解。reader另运行既有函数复算一致，机器非独核替身。11项不是已审重复/准入关闭；3未解不将其他项集体hold。
- 两新增题摘潜力可留：EdgeReasoning是模型/预算/并行的accuracy-latency联合取舍，不只是edge部署标题；IISWC2025说明不定first日。Learned Cost是吞吐代理替代手工cost model的可核潜力，未读必要实验、不采用31–52%或5.6%；DAC style(2022)不等2022已发表。二者只能作为日期/关系未解具体项，不授本日候选/Evidence/Books。
- **R4本人字段判断纠正。** 实际读p3完整next anchor：page4同时`data-max-pages=3`、disabled class及`aria-disabled=true`；last-page3亦disabled。早期仅凭data-page4称仍有可执行Next不成立，以本条替代。三页到真实末页可接受，无需请求p4。已核JS依location.search保过滤设置page；年条目不是Nov01材料，也不是强制Methods队列。
- Hunyuan中文13项权限按R4保持；LPLB单项日期/正文身份隔离按R5保持，当前不授已有覆盖或整合。旧26有效贡献分层校准保持，不从方法更新自动重审所有旧潜力。

包B所列有限来源和日期边界通过；普通剩余为writer实际六部分报告保存、机器检查与本人DAY/FINAL，不得由此提前称日级通过。没有新的确定候选、没有本日Books写入，故没有PRE/POST待办；不是以工作量否定长期差额。

## R7 DAY 通过（实际磁盘六部分）

唯一reader Banach实际完整顺读包C及当前磁盘日报六部分，日报SHA256=`cb8995902cf44f96b7c19d5384bf806992f0efc44d2ddb68837d51e8ea535299`。**DAY：通过，附下列精确权限；尚非完成保存后的FINAL。** 作者可据本条同步完成态并全稿自读QA，再交本人磁盘FINAL。不要求第三人/新Gate/重复附件二读。

实际核验：

1. §1漏斗0确定家族与日期隔离一致，LPLB贡献潜力不是关闭；三跨日项不充候选，11个Nov04界仅窗外线索。旧0候选/空评分没有被当作不能新增的冻结配额。
2. §2逐行14每日源与本日原件/复用层对应。新主题8响应/三正控、Google真实末页、Hunyuan中文已核范围复用R6；Seed新增明确复用本日旧token20，reader实际核两原件total94/45、20/18项、next40/has_more=true及更早日期，仅有限切片，不是整库。其余未变来源复用同日本身旧独核，不从其他日借覆盖。未扩weekly或会议全站。
3. §3全部确定候选为空，故无遗漏的确定候选规定证据/评分/Books行。LPLB、EdgeReasoning、Learned Cost潜力不靠降分或仅报告逃避，正文/日期身份不足具体隔离；未将全部宽导航变逐项Methods队列。
4. §4旧连续块逐字保护，新段明确旧“本轮”口径与当前联合界区别。实际读本日minilp.cu 218–278，原件/副本ratio及max-load矩阵只支持有限机制，不认证全solver。LPLB旧静态EP/spill与新固定拓扑batch LP差额具体存在，但不能越过未证本日身份写书；不是NoChange/已有覆盖正面授予。现有Ch36及Ch21邻接实际对读已在R2/R4做过，不重复。实际Books写入0，无新增正文/两侧/本人注，无PRE/SAVE/POST欠账，也不编造POST。
5. §5外部保留精确：LPLB目录/artifact关系、PlotCraft/01866/01872跨日、Google/Meta/Hunyuan/Z.ai历史片段；明确恢复原件与范围，不授Coverage/Evidence/Books正面通过、零发布/无遗漏/性能安全保证。旧WM/CRAGRU争议不因可读正文或工作量删除。普通剩余仅完成SAVE/作者自读QA/本人FINAL，不改称外部H。
6. §6唯一writer/reader分工正确，旧4C/2撤回及26题摘有效层按明确旧独核复用，不声称本人新全量二读；未读152题摘/DC313/导航后页/代码运行边界明示。

实际独立运行V3退出0/1份；限定diff-check无诊断。另读QA实现并运行：6节/14源/50本地引用无缺失，旧小时窗及完整连续旧§4不变；旧块SHA256=`2f54b3421833dab207f0acbddf67b227b93be1be5c39249dda11d5bc76102118`，启动基线SHA256=`84f1794119fd0b2b74e24001d4a5c7edf90f1375dbf277da3dc5c98105e08c3c`。这些结构检查不替上述本人语义核验。本人只追加本review，未改报告/Books/State/其他日/公共合同/暂存区。

## R8 FINAL 通过（完成SAVE及作者自读之后的最终磁盘）

**最终独立裁决：通过。** 已实际读包D的完成SAVE/作者全稿自读QA记录，随后再次完整读当前磁盘日报六部分，不以作者自读、hash或脚本代替本人阅读。最终日报SHA256：

`0add19e0ec54cc033ddc5a97cb34e4af47bd66bb7de34dd48c7638175f1c0fdc`

该SHA与作者包D所交一致；完成态/§1/§5/§6已按R7同步，§5窄改明确“本窗终态保留项”及不授证据/Books/无遗漏的边界，没有把普通研究工作换成H。最终六部分、14来源、0确定家族/0评分/0实际Books文件和正文衔接无新矛盾，旧小时窗/连续旧§4实际保持。R7技术判断与R6来源/日期分层结果继续有效，无需重做首批/附件/Source。

**Books实际写入复核：** 本日作者实际修改集合为空、总数0；没有本日新增正文、两侧或本人注需要POST，不能把其他并发Books diff当本日产出。读盘Books只用于潜在差额/既有承载论点核对；未授LPLB正面已有覆盖/整合，没有虚构完整两侧/本人注写后链。全仓Books存在大量原有/其他日并发修改，保持不动，不把本日0写入说成全仓干净。

**精确剩余限制：** LPLB Nov01目录与Nov19artifact关系；PlotCraft2511.00010、EdgeReasoning2511.01866、Learned Cost2511.01872跨日区间；Google pubs日级历史字段、Meta目标段、混元2025目录与Z.ai11月段；旧WM/CRAGRU未变中心争议。重开条件按最终§5逐项保留，这些都不获得正面Coverage/Evidence/Books、零研究/无遗漏/性能或安全保证。11个Nov04联合界仅条件公告日、不是global first，不迁移旧日期。未审152旧题摘/DC余313/分类后续页、年导航与正控非Methods队列、不做GPU/实现正确性或复现保证的范围保持。

实际最终检查：V3通过1份；QA 6节/14源/50本地引用、原窗/旧块/围栏/尾空白全部通过；限定diff-check无诊断。reader还用HTMLParser独立重计Google三页15/15/7、总37/唯一37 URL，禁用末页字段已核；不是37家族。完整旧块/基线SHA均同R7。最终完成依据本人上述实际语义/磁盘复核，不依据作者自签或工具判真。

本日独立任务到此完成。仅写本review；未改报告/Books/State/公共合同/其他日，未stage/unstage/commit/push。FINAL后不为行政同步重存已验日报/Books/注；不递增State、不启动下一日。
