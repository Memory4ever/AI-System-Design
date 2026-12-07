# Ch72 D 段独立实质语义复核（第二轮）

## 范围、独立性与快照

- 仅本章 `PLATFORM-SECURITY` 和独有收据；每段 fresh 完整重读当前 AGENTS、ROADMAP、PROJECT_CONTEXT、LEARNING_PHILOSOPHY、WRITING_GUIDE，State 仅顶部 L1–8 Books 授权/Research 暂停路由。未读取旧作者/审核/收据作通过依据，不据前段结论扩大本段验收。
- 先全文私有快照 `/private/tmp/sem-ch72d-20261117-ZYHrQt/ch72-baseline.md`，SHA 与当时章文件核同：`43cd20912f087e2ea5622940250266de177840de73c1d8572d4f65c3c94c8807`。基线 7016 行，真正 Review notes 在 L4978。
- 正式连续实际读 L3007–3999，共 993 行，停在下一完整节标题前。工具可见输出为 L3001–3126、L3127–3246、L3247–3366、L3367–3486、L3487–3606、L3607–3726、L3727–3846、L3847–3966、L3967–4020，全无截断缺口。L3001–3006 和 L4000–4020 仅读交接，不计 E 段完成；未用标题扫描代替机制。

## 实质复核结论：本段零差额，不强造 diff

本段从支持集合上的 safe-commit 证书推进到工具执行顺序、控制图/来源/感知绑定、审批恢复、出站信息流、context admission、memory/删除/恢复、canonical action、撤权/支付/审批身份、权限图与跨域委派，最后说明外置 host/DPU/集群观测及 Unknown 传播。该链把“模型提出什么”“权限允许什么”“执行了什么”保持为不同对象。

具体核验了以下容易断开的推导而未发现必要修订：

1. 前置工具图限制控制流，不认证分支事实/点击对象；后续 GUI race 与对象绑定继续补该缺口，没有让 execution graph 未变继承为业务安全。
2. 来源/参数限制经 context budget、memory lineage 与当前 scope 衰减延续，摘要或新 session 不自动降密；SPI 写入/装入/激活的条件乘法明确要求同一嵌套人口，不假设阶段独立。
3. 精确动作/短期许可之后继续检查实际 sink、撤权 barrier 与在途工作、幂等 identity、付款与服务回执；审批摘要再分真实 reviewer 身份，没有以 signed ticket 或 human-in-loop 外观跳过 effect。
4. DPU/外置观测明确更换 failure domain 而非天然可信，并将缺失/过期/无法对齐的证据保为 Unknown；层级 verdict 不代模型原始事实真值。

原有单步检查、静态 RBAC、手写 allowlist、独立外部 guard、只读/隔离与人工恢复均保留各自合理区间，来源研究的前提、成本及残余失败没有被新分支覆盖。本段没有改变技术断言，故未为造差额扩审旧论文或新增 primary 搜索；不把这次语义判断称为所有原论文/实现已重现或生产安全认证。

## 保全与限定验证

- 完整私有快照→当前文件 diff 为空，整章 byte-for-byte 相同；全部机制、公式、fenced code、URL、HTML/source/semantic markers、真正 Review notes 及 A/B/C 和运行前修改全部原样保留。
- 无保存改动，故没有“改段双侧读回”可执行，不把格式检查冒作该证据；正式全文顺读与接缝实际输出如上。
- 围栏成对、全章 Markdown 本地文件链接存在；限定 `git diff --check` 无输出通过；本收据另做 whitespace 检查。本章 staged blob 保持 `788938c68dbbfd05d85a78cb86b81008b3650ac3`，未触 index。
- Baseline = Final SHA-256：`43cd20912f087e2ea5622940250266de177840de73c1d8572d4f65c3c94c8807`。
- 仅 D 段 done，不报全章 done。下一正式起点当前 L4000（Pre-execution Guardrail）；按授权直接进入 E 至真正 Review notes 前。未写共享 State/todo/其他章、未委派/恢复 Research/stage/commit/push。
