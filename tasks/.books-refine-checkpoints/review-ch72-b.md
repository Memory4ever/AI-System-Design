# Ch72 B 段独立实质语义复核（第二轮）

## 授权、基线与真实读界

- 仅 owner `PLATFORM-SECURITY` 的本章及独有收据，不改共享 State/todo/index 或其他章，不委派、不恢复 Research、不 stage/commit/push。此收据只验 B 段，不继承前段通过或旧作者/审核结论。
- 切段完整重读当前 `AGENTS.md`、`ROADMAP.md`、`docs/PROJECT_CONTEXT.md`、`docs/LEARNING_PHILOSOPHY.md`、`docs/WRITING_GUIDE.md`，State 仅读顶部 L1–8 Books 授权/Research 暂停路由。未读取旧本章收据作判断。
- 先私有全文快照 `/private/tmp/sem-ch72b-20261117-TPPfB4/ch72-baseline.md`，SHA 与当时工作文件核同；基线 7016 行。Baseline SHA-256：`d0c926cd3a60bf5494577486d98a23e658e7d32f49ec3ef545af36ce7f0a1acd`。
- 连续实际读本快照 L1003–2004（1002 行，末尾保留 framing 案例的限制/回退完整段）：读取输出分别为 L999–1102、L1103–1222、L1223–1342、L1343–1462、L1463–1582、L1583–1702、L1703–1822、L1823–1942、L1943–2010；各机制输出均完整可见，L999–1002 和 L2005–2010 仅交接，不扩大正式验收。没有标题扫描代替正文。
- 真正 Review notes 位于本快照 L4978；B 段未到正文末尾，不声明全章 done。下一正式起点：本段基线/当前文件 L2005。

## 本段推理判断与最小差额

顺读链为共享状态/缓存来源 → policy-bound 隐私 sensor → 联结与成员身份的匹配对照 → 可提取性和全观察面 → 正式 DP 机制/单位/实现会计 → 能力控制与拒答干预 → 动态 policy/历史状态/独立验收 → 输入影响与真实动作授权。各研究分支原有权限前提、测量分母、成本、残余失败与旧路径仍有效，不按来源数量判通过，也不重审全部旧论文。

唯一必要修订在基线 L1462：公式直接使用未定义的 `S`，又只说一对相邻数据集“满足”，未明确 DP 对全部邻居和全部输出事件成立。改成先固定邻接关系，并明确“任意这类相邻 `D,D'`、任意可测输出事件集合 `S`”均满足才称 `(epsilon, delta)-DP`。这补齐数学对象与全称条件，防止将有限测试事件误当全分布保证；原不等式、user/example 单位、clipping、敏感度、sampling、composition、accountant 和下游研究全部原文保留。

定点 primary 核验：[NIST SP 800-226 原文](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-226.pdf) §2.1.1 与 Appendix B.1（PDF p85，正文 p75）明确 all neighboring datasets / all outcomes，并给相同 approximate-DP 不等式。只核本次定义，不改变近期论文结论或引申法律合规。作者版 privacybook 两次超时，未将失败打开算作证据；采用上述可见 NIST 正文。

## 保存后验证与保全

- 实际读完整本段快照→最终 unified diff：仅一条正文行替换（L1462），无其他 hunk；保存后实际读 L1447–1480，覆盖上游导出梯度/归因、DP 开篇、完整不等式、参数/单位和下游裁剪/packing，前置对象及后续衔接一致。
- 逐字核：基线 L1–1002 和 L2005–EOF 全部 byte-exact；Review notes 全尾逐字相同；HTML/source/semantic markers 全序列、全部 fenced blocks、URL 全序列均原样相同；7015/7016 旧行完全相同。既有 A 段修改和全部范围外内容保留。
- 围栏成对；全章现有 Markdown 本地文件链接均存在。`git diff --check -- books/part-06-ai-infrastructure/72-security.md` 无输出通过；本收据单独 whitespace 检查。未修改代码、引用、原公式或 index；本章 staged blob 仍为 `788938c68dbbfd05d85a78cb86b81008b3650ac3`。
- Final SHA-256：`813af72efe0b859aab2846fcb48897eb9b623117ffe9d0592b85a86303a631f0`；7016 行，行号未位移。

B 段完成，按授权直接进入同章 C 段，从当前 L2005 开始；此状态不表示其后正文或全章已通过。
