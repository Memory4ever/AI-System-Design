# W45 独立复核

复核者：`w45_independent_reader`，独立于 Weekly 作者 root，且不是 ORG、INFRA 或七份 Daily 的 Source 作者。唯一写入范围为本文件；不改 Report、Books、State 或 index。

## R1 — 来源边界、Daily 复用与 Ch22 实际写后

本轮已完整读取当前 AGENTS、研究合同、Report V3、统一 Prompt、来源使用说明/每周组、ROADMAP 与最新相关停点。窗口为北京时间2026-11-01～11-07，运行周日2026-11-08所属 W45；未启动历史任务或另一日期。

实际读取 ORG、INFRA、DAILY_REUSE，并核七份 Daily 的磁盘窗口、完成态和复核范围：11-02～11-08恰覆盖Nov01～07，候选记录分别0/147/260/193/184/131/1，共916条。Kimi Code 2.5.0与2.6.0 canary按同项目不同发布事件归一，保留事件及原评分/采用差异，得到915个日级唯一家族；不把它们说成本周新论文或新Books写入。Daily11-03 R115、11-07 R14与11-08 R2的实际完成保存记录亦已读回，其余有效分批Source、具体NC和POST按研究合同§7复用，不第三遍全附件。

每周来源只检查注册的机构/工程组及必要的具名触发。ORG保留各目录停止点，不把Ai2精选页当日期完整论文目录，不把SandAI API/history不可取片段洗成零事件；INFRA按实际release发布日期逐项过窗，20项/列表末或早于下界是公开停止依据，不用版本号或README旧事件推新日期。未将宽列表或release changelog扩张为逐普通PR队列；没有重新抓取每日组。已读记录内首批全部拟P、代表N及其root实际primary校准和窄纠，复用这些未变化层：版本prompt-logprob与vLLM快照差异保持限定，后续周报必须按最终投影验收，不能从研究者建议预签最终处置。

Ch22实际POST：**通过**。已实际从官方immutable对象读取PDF §3 p4–8，5,519,198 bytes、30页、SHA256 `29e174cbd28b8ed85fa964dc2ab87fc5bf8b266a1672be7501e4a4b17d6a2b56`，与ORG定位相合；不是仅凭摘要或作者消息验收。实际顺读“共享结构的取舍还取决于目标任务与恢复预算”两段、完整前后论证及该来源Review note，并读取项目写作/学习约束。

- 源文p4–6的相近PPL与不同agentic表现、知识型评价未见同差距，支持目标任务条件化的选择，不证明所有共享/窗口都失效；正文保留这一范围及same tokens≠same FLOPs。
- p6–7明确移除CLA/YOCO时为原consumer补KV producer权重；复制最近已有producer只是初始化，后续仍需恢复训练。正文未把配置切换写成无损恢复。
- p7 §3.2.2区分8e22完整phase2+midtraining与8e23仅surgery+midtraining，后者保YOCO更好；最终移除SWA/CLA但原global后半仍共享。正文准确保留此关键反侧：放开窗口不等所有层独立生产KV，也没把小规模恢复外推成全规模必然去共享。
- 上文共享拓扑/跨层表示瓶颈保持原有效内容，下文dense→hybrid转换明确是另一方向的分支；成本与回退在机制附近，未新增性能数字或运行/复现承诺。当前受检文件diff无删除；不据此认证无关dirty修改。

本R1只验上述已发生范围，不预签周报全稿、候选总数、最终NC/Only决定、DAY或FINAL。待root实际交付README后检查全部新采用的报告投影、跨日归并、具体Books处置和隔离项；不因等待全稿重审已成材料。

## R2 — 三处已确认差额的原件、owner 与实际 POST

root后到确认三处窄差额后，本reader定点读取官方 ToyBlocks 的数据生成/空间泛化/high-low oracle、MoL2 的 shared/rebuilt、replay 对照及engine/limits、MagiAttention v1.1.7/1.1.8 的数值/兼容核心；没有重扫来源或无差别拉取附件。实际比较 Ch26 Evaluation ladder、Ch45 Prefix reuse/provenance与Ch30既有CED placement、Ch36 CP partial归并，三者确有下述差额，不是因为缺少论文名或通用主题而造缺口。6分仍按标准审阅，仅实际确认的长期差额及数值/正确性相关段加深。

已从磁盘顺读三段真实新增、完整前后邻接和各自Review note：

- `SF-2026-TOYBLOCKS` / Ch26：先固定训练支持，2/5→3/4是内插；特权示范生成不等部署观察，high/low oracle只诊断阶段而非内部因果或真机安全。新增置于Evaluation ladder开头自然承接前述恢复测量，原轨迹/任务/安全分账仍完整。**POST通过**。
- `SF-2026-MOL2-SERVING` / Ch45：仅补shared producer不变量、目标adapter重建局部state、有界replay与真正route apply；不重复Ch30旧placement，保留授权域、producer revision、短hash不足及完整Prefill回退。原source-independence与replay-v-full-recompute的区别成立；已请root将“它与完整历史重算逐位等价”的代词窄改为明确的目标输出/有界重放对象，避免误指共享global状态。除此之外**POST通过**；该一句的实际读回另在后到记录闭合。
- `SF-2026-MAGIATTENTION-117-118` / Ch36：partial合并的log-base/dtype、empty-row及reduce accumulate/single-writer overwrite资格均由原release直接支持，后端声明/CI不替sink-gradient数值验证。插入多环partial合并之后、buffer容量之前，正确承接数值归并与驻留生命周期，未把数学可组合直接当执行正确。**POST通过**。

另实际读取具体NC承载：Prime由Ch66公开/隐藏标签权限、反馈通道与one-bit受预算transcript，结合Ch72“Deny也是Information Disclosure”的拒绝oracle/provenance共同覆盖；Inkling由Ch72 Pre-execution sensor与effect authority分责、Incident Trigger→Check→Remediation→Revision共同覆盖。无需再写同一长期论点；其新实验与版本事实留报告，不授生产或普遍安全保证。

不预签尚未到盘的Weekly正文、最终处置计数或完成态。

## R3 — 本周一次 DAY：通过，待作者实际完成保存

实际完整读取已落盘Weekly六部分、13项新增表行与13段证据、来源限制和三条跨日关系，不以作者消息或V3通过代替全稿。随后仅复查下列受影响窄修，未第三遍Methods、原915项或四处有效POST：

1. 来源表在arXiv与每周组之间的空行原会中断Markdown表格，已删除并读回；29项每周ID与当前来源注册表逐项一致，无遗漏或重复。
2. Anthropic的FlashProve首公开/Nov02增量、Qwen至少Nov02目录片仍未闭；覆盖表原“已检查”与原日/本周§5隔离不一致，已实际改为“受阻”及精确缺口。有效已读层保留，不把外部片当零或正面Coverage。
3. Mistral原“并非所有层full attention”混淆full-context读取与独立KV生产，已实际改为窗口放开、但不是所有层独立生产KV的baseline；保留YOCO反侧与Ch22准确原段不变。
4. Inkling原将未充分披露对象写成NVFP4 recipe，已明确为StableReinforce RL recipe；NVFP4与route/cache等共同变化不作单因子归因。

Ch45后到实际窄句现为“目标输出对源adapter不变，不等于有界重放与完整历史重算逐位等价”，已从磁盘读回；R2代词消歧事项闭合，**Ch45实际POST通过**。四处新Books及来源注/邻接全部通过，具体范围由R1/R2承载；没有新增章节或重复搬运Ch30既有placement。

实际独立复算七份Daily的表行/处置，与归并说明相合：916条记录中Kimi两发布归一，915家族＝489整合/180已有覆盖/237仅报告或关闭/9暂缓。原日必要证据、具体NC、真实POST和精确保留项分层复用，不称重审915篇或新写489段。新增13＝4整合/2具体NC/7仅报告；Magi、FlashInfer、Ray和METR的多事件均在对应§4保留事件链接，不重复评分。总928＝493整合/182已有覆盖/244仅报告或关闭/9暂缓，不以整合标签消掉同家族隔离子命题。

全部13新采用已核实际表/证据投影及Books决定，未将5～6分默认全附件深入：Mistral/Prime按7分必要深入，其余明确安全/兼容/正确性或已确认窄gap只加深受影响内容，METR标准必要完成。Beam的harmful PASS方向、MoL2源独立vs完整重算、Inkling事后发现vs预先防止、工程release事件vs机制首发和vLLM artifact资格均保正确限定。四真实I与Prime/Inkling具体NC分别有实际owner依据；七Only未伪称全部exact patch已有覆盖。

来源范围先于候选验收：29周源的实际入口、分页/停止点已逐行核对ORG/INFRA；仅必要具名证据触发，不扩会议/全部PR，不重扫每日来源。代表N复用root实际primary校准的Studio、Frameboy及工程普通接线/局部数字排除；另核ORG保存的Sakana活动、Hydrogen科学应用、EverMind比较/教程、Kian/VidMuse说明及INFRA按日期/模型名/单shape/普通typing分层理由，未发现需重开同类集合的共同错误。机构12项前N不是候选或评分分母；未独立逐篇重读它们全部附件，也未对宽目录的窗外项或所有普通commit做全量语义审计。已见安全/正确性信号保留在各入选family必要域，不被普通N理由盖掉。

独立机器检查：V3通过1份；29项到期每周来源全部有行且无重复；七日与周报的表行/处置数重算相合；本次5份周级Markdown的60个本地引用文件存在，四Books与本周范围限定`git diff --check`无诊断。作者另行检查的原件/State范围以其实际输出为准，不据本记录称全仓或index清洁。机器检查仅授接口/可判定一致性，不替代语义审阅、运行或实验复现。

**本周DAY通过，普通来源、证据、Books和报告语义待办0。** 作者可将已发生复核结果同步§1/5/6并保存完成态、自读变段；随后由本reader只核实际终存及受影响段。当前未预签尚未发生的最终保存。Ai2/SandAI片段、五类原日外部范围、必要日期/早稿与中心争议、vLLM artifact验证继续精确隔离，不授全渠道无遗漏、性能或安全保证。历史任务仍暂停，未stage/commit/push。

## R4 — 实际完成保存 FINAL：通过

收到作者真实保存与变段自读后，实际从磁盘读回Weekly完成态、检查时间2026-11-08T10:03:44+08:00及§1/5/6。928家族、13新增的4I/2NC/7Only、四处实际书稿与原915层复用不变；原日来源/日期/争议及周级Ai2、SandAI、vLLM资格保留项仍明确不支持正面证据、Books采用或无遗漏断言，重开条件精确，普通待办0。

实际终存SHA256 `ffa9088a59f68ab9ba590360663bc4ad541c44d71b42cb15dca1226042cc4b06`与作者所交对象相同；最终V3及本周Report/本REVIEW限定空白检查通过。其余未变技术/POST/链接层复用R1～R3，不重审全稿或新增材料。State当前已移除本轮完成停点，年度185/279及历史暂停保持；只核状态，不改State。

本周独立复核与实际FINAL均通过。作者与本reader可结束W45，无待交回的Books写位或普通研究工作；外部/争议隔离项不被完成标签洗白。唯一写入仍为本REVIEW，未stage、commit或push，不接新日期/历史任务。
