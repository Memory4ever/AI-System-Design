# 机构artifact必要证据（作者，本日）

## 37651 GEPA-Curator — 作者必要层完成，待一次独立证据核

原件[BODY_37651v1.html](https://arxiv.org/html/2610.37651v1)。此前§3.1–3.2/B2 criterion决定域由作者/root R29完成，本轮实际补§4.1–4.3、§5.1–5.4、A1–3、B1、C1–2及E直接反侧，不遍历其它附件。任务skip是暂时/每epoch复议，uncertain先run；同task prior success还需另一个independent clean success，缺证可abstain，skip不得提供anchor。Curator只有proposal/训练人口选择权限，不是真实impossible/flaky oracle；C1作者手工归因仅对已被它诊断的75/1581训练题，18impossible/65flaky有8overlap，保speculative与后来overturned，不提供全人口falsepositive/recall或证明全部skip正确。

§4 actor gptoss120b，optimizer Gemini3.1Pro/Opus5各run包含Reflector/Curator，手写seed、minibatch16、每16轮validation选best（tau每4轮），WebArena各site3:1:1拆分/5000rollouts；ALF150train/50valid/134unseen、AppWorld1500rollouts、tau115原test scenarios去userinteraction后48/32/35再分，故非原交互tau协议。报告five repeated runs/std，不补未披seed独立性/CI或显著性。Curator基于greedy-singlelineage，原GEPA Pareto被移除；GitLab520train/200validation消融中GEPA82.8±1.6、无Pareto82.5±1.9、taskonly84.2±2.9、successonly84.7±3.1、full88.6±2.0，只同site validation支持组件互补，不是所有domain独立test factorial。Methods matched rollouts不等全部LLM/tool/环境总费。

§5.1 motivating分类用preliminary优化日志挑Easy/Optimizable/Impossible/Flaky，不是独立随机真实部署先验，Figure2在训练集每4轮评；A2一条aggregate8→9接受mutation却拖累原五步成功任务，支持局部过度泛化反证，不能给出普遍污染率。数值curriculum对照是失败+1、成功减k、超b永久移除的特定实现（A3），不能外推所有数值controller均逊LLM。MetaHarness迁移每method/setting只一次optimization、三次test样本非三次独立search；memory制备费排除，ProofBenchaccuracy/USPTO反退、ArxivMathDec打平，非普适提升；只采用generic curation机制，不采用具体医学/法律分类应用。E纯QA不取successanchor，HotpotQA65.0<GEPA66.3且总收益小，明确结构化干净oracle下增量有限。

§5.4 efficient版同时改skipinterval、history摘要/近期记录和保成功reference，非逐组件隔离；WebArena部分更差而AppWorld更好，不能说严格等效或免代价。T8成本是作者按API token单价估计train+validation一run，排finaltest/hosting，actor真实自托管而用Together价估，不当实测账单/能耗；Web总776.88 vs594.05、非Web173.98 vs132.65约1.31x，更多accuracy不授无费用提升。H100-96GB×8与H200-141GB×4跨optimizer并非同硬件，作者承认时敏Webseed差0.7pp；TP1/DP8或4、temp1、API默认及额外高reasoning均保。所有curator/reflection历史、成功采集/审校、环境执行和最终独立回归付费，未运行artifact/复现。可采命题是选反思人口与reference证据资格须分责，原criterions与局部对照足支持有限6，actualowner/日期尚待，不入Books先行。

## Kimi Code 2.4.0 — 作者授权/恢复变化深入必要，待独立与owner

精确事件为官方releases tag @moonshot-ai/kimi-code@2.4.0，published_at Oct28 11:45:13UTC（BJT窗内），原件KIMI_kimi-code.txt实际92releases、单页per_page100，不是100页。完整release Minor/Patch已读；已有#4428 sha461c6e9的状态统一/旧client404/cancelled重放由root精确核前日有效结果直接复用，不重Methods或新增I。以下仅本次artifact交付的4247/4430语义，不将Oct23/26 PR firstpublic改归本日。

4247精确merge0325b755db46f865f2dc0bca0d6c3d95ad817fcb，PR body完整核心与API files原件KIMI_PR4247_FILES.json共80files，只定点读必要patch：planService.ts/exitPlanModeTool.ts/exitPlanModeReview.ts/toolApprovalService.ts/run-v2-print.ts/planGuard.test.ts。删除模型EnterPlanMode、主Agent用户入口仍在；ExitPlanMode在auto/NeverAsk同样request review，无法展示review不退出、fallbackexecute明确error。nonInteractive approvalService默认deny，plan专用deny保持planactive；新printsession跳过default_plan_mode，恢复旧plansession保状态等待以后interactive review，不把无review当同意。**Plan不是全域read-only sandbox**：PR明确Write/Edit仅planfile，但Bash/委派随permissionmode，print是auto；subagents不继承plan，test专门assert leave tools unguarded。所以不能声称“主Agent在plan即所有后继无副作用”。测试patch有auto下用户批准/取消、noninteractive保状态、subagent拒绝plan但走原permission的断言；只源码读到，不声称本地测试运行。

4430精确merge93137cad204eed4a6a66196e85cafbaf722a1d65，PR body与API files共14files；实际读runAgentTurn.ts和subagent-task.ts必要patch。按turnId收AssistantDelta/stepstart/retrying，重试段丢弃；保最近32K（有codepoint边界与truncation标记）不依靠可能被compaction丢失的上下文。completion.finally退订，失败/中止/forceStop写partial only once，迟到completion不重复追加；成功仍使用完整summary，状态completed/failed/killed不被文字改变。partial notice明确incomplete and unverified，不是模型额外生成“完成结果”；TaskStop仍抑制终态通知，父工具结果/后续TaskOutput只获得已有文字和resumehint。PR已列当前turn-only/no-thinking、retry丢段、强停与latecompletion、重载后输出和父子forkParity测试；本作者只实际核上述两个实现patch，未逐读所有测试或运行测试。原PR称部分全量测试main亦失败，不补成all tests绿。

采用边界：前者分开plan的交互审批与通用tool权限，后者分开partial内容可用性、任务终态与父消费者资格。无独立安全/生产保证；eventbuffer/32K截断、持久化、父prompt读入/人审与approval/恢复路径均有成本。旧已结束任务没有新partial视为空，不能从可恢复文字推完成或事件exactly-once全局证明。具体Books先比较Ch78审批/Ch81 workflow/Ch82父子handoff是否实际已有同义承载，默认不为release功能列表制造差额。
