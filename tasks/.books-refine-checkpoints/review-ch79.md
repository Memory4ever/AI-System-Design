# Ch79 Planning：第二轮独立实质语义复核

## Ownership 与 fresh 入口

本轮只 own `books/part-07-agent/79-planning.md` 与本收据。已重新完整读取当前 `AGENTS.md`（67 行）、`ROADMAP.md`（215 行）、`docs/PROJECT_CONTEXT.md`（13 行）、`docs/LEARNING_PHILOSOPHY.md`（32 行）、`docs/WRITING_GUIDE.md`（32 行）；State 仅顶部 L1–8 的 Books 授权与 Research 暂停路由。知识 owner 按 ROADMAP 核为 `AGENT-PLANNING`。不继承其他章通过或旧作者/审核收据判断。

实际读章前完整私有快照：`/private/tmp/sem-ch79-20261117-lRc54V/ch79-baseline.md`，1414 行，339770 bytes。baseline SHA-256：`361ff162575a5710cdf0a7e4d0dd7359c69f612577d35c01573becc680abe610`。起始目标章路径状态为 `M `，已有 staged 内容受保护；index blob 为 `9d8afaafe7a5dc9596f1b408ea63a51fad25f180`。

## 连续实际读界

实际按 L1–140、141–260、261–380、381–470、471–560、561–650、651–740、741–840、841–940、941–1012 连续读取，全部工具返回未截断。真正 `## Review notes` 在 L1012；机制正文到 L1011，Notes L1013–1414 未读其旧判断作为论证依据，也未改动。相邻只读 Ch78 L1258–1282 closing 与 Ch80 L1–42 opening，核单次工具合同→多步规划→反馈修订的交接；未审读其他章节正文。

## 独立语义判断及保留理由

本轮未找到必要的实质修补，因此章内容零改动；不是以格式通过替代语义验收。具体复核如下：

1. **概念前置与贯穿任务。** 开篇先区分用户结果、路径偏好和不可由 planner 改动的边界，再引入部分可观测性。状态、observation 与 belief 不是三个同义的上下文摘要：概率式说明条件历史，接口简写也明确包含状态推进和 action；“接受发送请求”与“实际送达”例子把抽象式落回业务事实。固定脚本在完整稳定条件下仍合理，没有为引出开放规划否定旧路径。
2. **结构化计划的必要性。** Typed node 的字段对应“能否开始、怎样交接、失败谁处理”，不只是列 schema。联系人与资料可分支，草稿版本、批准对象和发送条件必须汇合；图处理依赖，状态机处理等待/失败，二者关系已解释。局部验证函数、语言 judge 和 solver 各自只获得其声明范围，不把自写 predicate 当用户目标真值。Plan 表示及枚举/schema 的研究也说明消费者负担，而非只列方法名称。
3. **分解和并行的推导。** 子任务单独成功不代表组合成功；共享版本与边界赋值要兼容。HTN/过程先验、不同抽象动作、约束图和语义算子是条件化替代分支，制备费与支持域在机制旁边。关键路径式明确限固定节点时长且忽略排队的下界；无依赖边不排除读写冲突，因而再引入执行期间不变量。Subtask 并行需要合并不同产物，trial 并行需要选择竞争解，commit 与取消语义未混同。
4. **候选未来与实际状态。** 状态摘要能递归更新不等充分 belief；主动查询也占 horizon/成本。Transition model、教程、latent/state 生成、分支 VM 与 value 预测的接口分别解释，预测、只读真实资料、沙箱观察和主环境事实未被合并。Return 条件化改变随机后继权重，不保证真实 rollout 能控制同样的幸运结果；这使“高分未来不授执行权”的结论有机制而非口号支撑。
5. **形式模型与搜索。** 先解释 domain/problem、可行性和 execution-conformance 的分责，再讨论自然语言翻译、缺省逻辑、修模和 proof obligation。可解析、solver 内可满足、局部已证与原意正确分开；模型补入事实仍是待核假设。完整 b 叉树求和式只计节点，批量候选和 evaluator 费用另算。搜索状态身份、共享/去重、候选覆盖、selector 与独立终验分别保存；成功示例、proxy、同源 judge 和 best-run 都未获得普遍保证。沙箱回溯不被当现实副作用撤销。
6. **预算、训练与重规划。** 总额度、lookahead、每步 effort、信息获取/停止和消费者训练分别有自己的状态与费用，learned budget 合规不代替 executor hard cap。校准答对概率不等校准继续搜索的增益，信息熵降低也不等行动价值增加。Replan 回到同一草稿任务：版本变化失效对应后继，发送 timeout 先核 effect unknown；commitment、active constraint、question pool 和 goal stack 各自追踪不同义务，没有互相替代。终验同时回原目标、现行约束与完整结果，不因停止或每节点 done 自签成功。
7. **章节交接。** Ch78 closing 拥有一次 action 的参数、权限、重试和回执；本章组织未来依赖与可修改计划。Ch80 opening 从真实差额产生有界诊断/候选修订，Ch81 的持久执行被具体点明而非本章冒领。World Model 供候选、physical controller 拥有实际动作的关系也保留。

本章已有较密集研究分支，但上述接口、适用条件、费用、失败与回退已在对应正文共存；没有仅为缩短篇幅删除有效旧研究、数学或工程细节。不新增或改变技术断言，故未扩为全旧论文/版本核查，也未启动 Research。

## 保存后证据与范围检查

- 完整私有 baseline→final `diff -u` 返回 0、无差额；最终章 bytes 与完整快照严格相同。无改段，故不存在需要伪称完成的“改段双侧读回”；本轮连续实际读完正文并对完整 diff 作空差额核对。
- Notes 全尾、HTML markers、全部 fenced code blocks、所有 URL 序列逐字相同；30 个围栏边界配对，2 个本地 Markdown 目标存在；`git diff --check -- books/part-07-agent/79-planning.md` 通过。
- Index blob 仍为 `9d8afaafe7a5dc9596f1b408ea63a51fad25f180`，路径状态仍 `M `，没有新的章 unstaged 修改。未 stage/commit/push，未修改其他章、共享 State/todo/index，未派子 agent。
- final SHA-256 与 baseline 相同：`361ff162575a5710cdf0a7e4d0dd7359c69f612577d35c01573becc680abe610`；1414 行，339770 bytes。

Ch79 正文 L1–1011 全部独立审读完成，下一未读正文起点：无。释放 ownership，交 root 验收；不自行接下一章。这里完成的是机制与连贯性复核，不声称已执行所有研究代码、重新验证所有旧事实或获得生产安全证明。
