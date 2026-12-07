# Ch23 独立语义复核：conditional compute 至机制尾

## 范围与独立性

- Owner：`MULTIMODAL-REPRESENTATION`；只修改 `books/part-03-multimodal-world-models/23-multimodal-representation.md` 与本收据。
- 完整加载 AGENTS、ROADMAP、PROJECT_CONTEXT、LEARNING_PHILOSOPHY、WRITING_GUIDE；LEARNING_STATE 仅以顶部当前 Books 授权为恢复依据。未用旧作者收据、todo/plan 或其他 reviewer 结论作语义判断。
- 入口前直接上下文实际读取 4401–4445，另看更早几何交接；相邻交接读取 Ch22 1644–1691 与 Ch24 1–85。它们仅提供 owner、术语与 representation→generation 交接，不授相邻章节通过。
- **逐段连续覆盖 4446–5073**，即 `## Conditional compute 与 modality routing` 至 `Reflection` 最后正文；5074 为空行，5075 是真正的 `## Review notes`。未按固定行数提前截断，也未以 heading 搜索、校验器或旧结论代读正文。
- Review notes 5075–7431 为来源/审阅记录尾，本轮未逐条语义验收，整段字节原样保全；不把本轮范围扩大为全章或全来源通过。

## 实读判断

1. 4446–4485：从 MoE 使用相关性到 encoder 子网/出口、视觉 experts、encoder 池、音频准入，再到 layer/head 与内部重读，区分容量、活跃工作、数据访问与证据权限。小 prefix 的可见性闭包、STE 训练和 top1 推断、controller 三算子差异都有前置解释；没有把稀疏激活冒充语义充分或低延迟。此单元保留。
2. 4487–4640：训练支持、几何辅助目标、producer/consumer 版本、轻量适配与 admission 接到空间算子、共享权重、端云载荷；随后比较 codec metadata 选 RGB 与直接压缩原语，再到内容/运动分解、量化耦合、对象/区域与视频记忆。压缩单位、历史状态、写入/查询预算及回读限制基本完整，dense/原模态退路和各项真实费用均保留。发现 codec 两分支的“前者/后者”被另一种 TIV/TV 分解插开，已原字移回直接邻接位置。
3. 4642–4785：音频语义锚点、transcript 与非词面目标，OCR transcription 与 interpretation、布局/并行元素输出，再到版本碰撞、模态主导、取源冲突、采样 aliasing、train/inference mismatch 和 shortcut。机制与反例能回到“原观测→派生表示→消费者”链。将 temporal reversal/flip 的答案应变统称“语义保持”会与后续条件冲突，已明确为可核验的答案变换关系，保留 static 不变、strict pair、错误伪监督和全部反侧。
4. 4787–5006：视觉写入/语言读取诊断接到 probe、head/state 干预、hidden/logit anchor、输入重复、音频对照、可恢复/可访问/可表达、global/local 消费者、几何方向及各种反事实/steering。逐段核了干预单位、信息条件、冻结权重不等激活不变、matched control、原正确样本损失、额外前向和独立 grounding；未发现需删除旧分支或改写通用结论的具体问题，保留原文。
5. 5008–5073：选择性 contrastive 对比固定候选和内部层读出，再收束感知/行动消费与工程合同。CHASD 原段混淆“生成步是否干预”和“视觉位置如何选”；已核原文后补清最大 next-token 概率阈值→末层 attention 空间选位→局部图像噪声→同 prefix 对比。随后固定候选 margin 与 layer-selection 的分支差异仍成立。收尾把 generation、dynamics、action 与 Training/Serving/Evaluation 分交正确 owner，不新增结构或第二 owner。

## 三项最小修改与定点证据

- 旧4567–4571原字移至现4559–4563：恢复 codec 两分支的直接指代；不删 TIV/TV 分解或改任何技术结论。
- 4777：只消除“语义保持但答案应变”的措辞冲突，保留原 expected relation、strict pair accuracy 和邻接限制；不是新增实验结论。
- 5011：修正 CHASD 的门控对象并补机制因果。定点 primary source：[exact-v1 §3.2](https://arxiv.org/html/2605.23344v1#S3.SS2)，实际核 Eq4–7、Algorithm1 和对应解释；门控是采样前 next-token distribution 的最大概率，空间选位才是末层跨 head attention。未复核整论文所有实验、未执行代码/复现，不授真实风险校准或生产 SLO。原5013的支持域、sensor偏差、扰动错误、费用与回退限制原样保留。
- 使用 documentation-and-adrs 的“记录约束与取舍、验证文档”流程；没有新增 ADR 或公共合同。

## Snapshot、实际差额与保全

- 写前快照：`/private/tmp/ch23-m-semantic-20261117-JI0V8s/23-multimodal-representation.before.md`。
- 写前 SHA256：`4426779ae625b2f039cc033e7206de76837194916d1abf528c99a618c0c5397d`；2,283,813 bytes，7,431 lines。
- 写后 SHA256：`7ef8c830ba3d0498e4eb1a5127234b76847bf2240ba9b479b9f52a2d951e2bfd`；2,284,247 bytes，7,431 lines。净增434 bytes。
- 实际 snapshot→disk diff：`+7/-7`，4 hunks（一次5行原字移动产生两hunks，4777和5011各替换一行）。完整 diff 已实际读回，可用 `git diff --no-index -- /private/tmp/ch23-m-semantic-20261117-JI0V8s/23-multimodal-representation.before.md books/part-03-multimodal-world-models/23-multimodal-representation.md` 精确重建；不是 HEAD→disk 的混合历史差额。
- 精确差额检查：移除同一5行移动块，再仅替换4777/5011后，before与after其余全部字节严格一致；入口4446之前与Review notes起全部后缀分别严格一致。移动块出现一次，旧有效内容没有借重排删除。
- 原1748个外部 Markdown 链接全部仍在，新增1个CHASD exact-v1方法锚点；所有 HTML source/binding comments 顺序与内容完全相同。
- 13个本地链接目标全部存在；26个code-fence分隔符为偶数。此项仅为机械检查，不代替正文实读或source结论。
- 全部最终改动与双侧实际读回：4546–4578、4766–4785、4999–5027；最后细修5011后再次完整读回5001–5021。
- 限定目标的 working 与 cached `git diff --check` 均通过；既有目标文件 `MM` 状态保留，没有stage/commit/push。机械检查不替代上述逐段语义判断。

## 停点

本 lane 的机制正文已连续读至5073；下一标题是5075 `## Review notes`，来源记录未授语义通过。本次只确认4446–5073已独立实读并完成三项窄修，不授Ch23前文、全章或全书通过。Research仍暂停；未写共享state、todo/plan或相邻章节；未启动子agent。
