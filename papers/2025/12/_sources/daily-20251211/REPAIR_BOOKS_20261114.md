# Exact Books proposals, before SAVE

Read current ROADMAP/State2025, PROJECT_CONTEXT, LEARNING_PHILOSOPHY, WRITING_GUIDE. Actual owner Ch22 effective-utilization and fixed-kernel bridge/ReHyAt context, Ch21 opening/handoff; Ch23 time/provenance context and Ch24 opening/factorization boundaries read. No chapter lock or third approval. Only proposals below; no SAVE/POST yet. Sole must review complete prose/source boundaries, writer will then reread anchors and check same-gap collisions before applying exact approved text.

## A. 08061 LUNA: no proposed Books write

Owner MODEL-LONG-CONTEXT, Ch22 already explains finite nonnegative phi with S/z sufficient statistics and nonzero denominator, length-versus-feature cost, and under SF-2026-ARXIV-2601-04342 the learned kernel summary / teacher-feature warm-start / whole-model adaptation branch. These cover the factorized-state and learned-map migration center, not merely a shared attention title. LUNA's specific learned scalar-channel parameterization is a useful local instance, but its claimed conversion-budget parity is internally inconsistent (main5.2 vs appendix10), and no universal kernel quality result is adopted. Proposed family disposition **暂缓** for that central empirical claim; valid construction and existing-covered subclaims remain explicit, not family NC. Needed reopen: author clarification of conversion stages/matched baseline budgets or a corrected precise artifact. No infinite theory/code search; score5 retained. This is not claiming all LUNA contribution disproved.

## B. 08082 Short-Context: proposed Ch22 measurement gap

Unique owner MODEL-LONG-CONTEXT. Current 'Effective utilization 为什么不能由长度推出' distinguishes available versus used evidence, retrieval versus multi-evidence composition and replay versus task answer. It does not explain why confident-correct next-token selection and one-token versus distributional equivalence can give different 'minimum context' claims. No MCL/DaMCL/LSDS or exact source family in current body. Gap is the measurement contract, not a global short-history deletion rule. Standard necessary definitions/control/extra-cost domain already read; confirmed gap deepens only this adopted measurement explanation, not all appendix.

Insert after exact paragraph ending `反过来，平均 QA 分数也可能掩盖特定位置退化。` and before existing `诊断还须区分`:

> 还须区分“这个真实next token仍能被猜对”与“整个下一token分布已基本不变”。先只保留完整context下预测正确且高置信的样本，再寻找仍能复现该token的最短后缀，会得到受模型、筛选人口和置信阈值共同限定的局部性测量；它不是全部语言依赖的长度分布。改以短/完整context的输出分布距离作为条件，便不再需要已知真实next token，却仍依赖解码策略与距离阈值，较严格的分布一致性可以要求更多历史。[一项受限比较](https://arxiv.org/html/2512.08082v1#S3)正好展示这两种测量不能互换，不能从多数token可由近期上下文预测，推出长程证据可安全丢弃。
>
> 这也限定了分布差检测器的成本与权限：它要同时取得完整context和短后缀的预测，额外短forward不会因多数样本局部可解而消失；依这份差异重新加权候选token又改变了解码分布，须另验答案质量，而不是一种无损KV删除。短输入上额外调用可能主导成本，较长输入上也只在实际cache复用、模型和采样设置下讨论摊销。筛选/阈值失准、分布改变或任务回归时，保完整context、原解码与显式证据回读，不让oracle的局部性统计替部署中的未来查询签字。<!-- source-family:SF-2025-ARXIV-2512-08082 -->

Append a Review-notes bullet within existing end notes (not new mechanism after notes):

> - `SF-2025-ARXIV-2512-08082` — Daily2025-12-11补Dec10；exact-v1 §3–6及E.4标准必要，2+2+2=6；仅MCL筛选人口-v分布等价测量及额外full/short读出成本gap深入。保oracle/阈值/采样条件、CAD反胜与短输入额外费；不采普遍历史可删、无损解码或服务倍率。未核代码/复现；完整PRE/实际SAVE/自读/solePOST以后到本日记录为准。

## C. 08094 SEA: proposed Ch23 temporal-alignment gap

Unique owner MULTIMODAL-REPRESENTATION. Current time/provenance section records clock/sampling/calibration/augmentation and temporal-order supervision; no sign-subtitle alignment/SignCLIP/monotonic subtitle span cost mechanism. It does not yet distinguish source speech timestamps from semantic signing intervals or separate reusable segment/embed producers from per-episode span consumer. Ch24 owns generation factorization, not observed sign/subtitle alignment. Gap domain only these module/temporal-support choices, already read in exact-v1 methods/controls and limits.

Insert after exact paragraph ending `数据表面合法，控制语义已经被破坏。` and before existing `时间身份也可作为表示训练目标`:

> 观察流的语义对齐也不等于时钟同步：字幕可以准确跟随语音，却因手语转译延迟、连续动作或省略而不对应画面中的同一语义区间。一个可复用分支先由预训分段器给出动作候选，再将候选与文字映入共享空间，最后用全episode的单调、非重叠span优化联合时间偏移、时长/停顿与语义相似度；分段、表示和区间选择因此可分别替换或适配。[SEA的四数据集对照](https://arxiv.org/html/2512.08094v1#S3)显示，更好的分段F1未必给出更好的字幕对齐，原字幕质量、语言资源和固定offset仍会改变结果；有足够标注时，端到端对齐继续合理。
>
> 这条接口须保存原字幕/动作时间轴、segmenter与embedding版本、局部候选窗、代价权重及offset的学习来源；语义相似只是匹配信号，不认证每个动作都被解释或字幕绝无缺漏。全episode优化不具在线因果资格，CPU区间搜索的分钟数也不包含上游特征、预训与语言适配费用。无关字幕/动作、糟糕初始位置或新域偏差可使错误传播；条件不合时保留原时序、监督式对齐与人工回读，不从共享embedding或单调路径批准真实同步、完整理解和免费迁移。<!-- source-family:SF-2025-ARXIV-2512-08094 -->

Append Review-notes bullet in existing end notes:

> - `SF-2025-ARXIV-2512-08094` — Daily2025-12-11补Dec10；exact-v1 §3–4/T1–4/Limitations标准必要，2+1+2=5；仅源字幕-v语义动作span及segment/embed/DP消费者gap深入。保SAT+初始化反侧、segment指标不等alignment、offset监督/域偏差及全encoder适配费；无在线/真实同步/全部理解或净分钟保证。未核代码/复现；完整PRE/实际SAVE/自读/solePOST以后到本日记录为准。
