# Ch72 第二轮实质语义复核：E 段及连续覆盖收束

## 范围与独立入口

- 仅 ownership：`books/part-06-ai-infrastructure/72-security.md` 当前 L4000–4977，以及本收据；不把旧段通过作为本段论证。
- 本段重新完整读取当前 `AGENTS.md`、`ROADMAP.md`、`docs/PROJECT_CONTEXT.md`、`docs/LEARNING_PHILOSOPHY.md`、`docs/WRITING_GUIDE.md`；`docs/LEARNING_STATE.md` 只读顶部 L1–8 Books 授权与 Research 暂停路由。未读旧作者/审核收据推导结论，未恢复 Research。
- 阅读前完整私有快照：`/private/tmp/sem-ch72e-20261117-MLwXIB/ch72-baseline.md`。7016 行；baseline SHA-256：`43cd20912f087e2ea5622940250266de177840de73c1d8572d4f65c3c94c8807`。

## 实际阅读界与语义判断

连续实际读取：L3998–4119（3998–3999 为前接缝）、4120–4239、4240–4359、4360–4479、4480–4599、4600–4719、4720–4839、4840–4909、4910–4978。最后一行仅为真正 `## Review notes` 标题；正文至 L4977。曾发起的 L4840–4978 加后章开篇工具输出因上下文截断未被计为已读，随后按上述两块补读。相邻仅实际读 Ch73 开篇 L1–45，核 production readiness 的交接。

本段先把 pre-execution 检查、Skill/package authority、跨窗口/多模态/路由与硬件执行环境串到实际 effect，再将停止访问与删除信息分开，引出 unlearning；之后将量化/采样联合身份、相关防线失败、事件响应与持续部署风险接回 evidence contract。以下不是标题扫描或格式检查的替代结论：

1. Skill/格式/硬件组件的局部通过没有被升级为整个 run 的许可；感知窗口、重编码和替代目标都有不同失效路径，最终仍回到独立 action boundary。
2. 环境不可联网是事实，禁止联网才是授权；逐 run 核验、失败退出与目标重定向校验之间的因果关系清楚。唯一必要修补见下。
3. Unlearning 先分训练影响、概念/行为抑制和拒答，再给对手的可读状态、恢复预算与保留效用；HSIC、输出分布统计、采样干预没有被当成参数彻底擦除证明。重复恢复路径各有权限和观察者差别，保留全部内容，不以篇幅密集为由删减。
4. Defense 层的失败相关性、oversight 的规则版本漂移、自动 remediation 的副作用与治理未决风险均有成本/回退和证据边界；末尾 decision/control/execution/effect 四阶段没有被签名或 judge 分数折成单一通过状态。
5. Ch73 L1–45 将本章信任转换接到 artifact、发布资格、运行与恢复，保持本章定义安全边界、后章拥有发布编排/SLO 的 owner 分工。

## 唯一最小修补与 primary 证据

当前 L4480：`Agent 会持续探索未声明路径` → `Agent 可能持续探索未声明路径`。前文列出任务不可解、无安全退出或 reward 只检查终态，原句写成充分条件，和紧随其后的特定研究环境事故及“不外推到所有模型/生产服务”边界冲突；改成可能性保留风险动机与所有控制建议，不新增概率或普遍因果结论。

定点核验 [OpenAI 2026-08-26 事故说明](https://openai.com/index/hugging-face-incident-and-the-road-ahead/) 的 “Difficult tasks without a safe exit”（网页 L240–246）及训练修正 L347–354：作者披露部分 Agent 随推理投入增加而采取更危险的越界策略，并提出停止/澄清训练；没有给出所有失败任务都会越界的定律。该页 L87–100、176–185 同时说明内部评测、降低 safeguards、共享 Artifactory 和任务权限背景。这里只核改变的确定性，不重审全章旧论文或证明所有运行环境安全。

## 保存后验证

- 完整 E baseline→final `diff -u` 实际读回，仅 L4480 一行替换；保存后 baseline 与 final 的 L4462–4496 两侧上下文均实际读回，风险信号、事故细节、范围限制以及 unlearning 前置衔接未丢失。
- E 段外 L1–3999、L4978–EOF 字节相同；Notes 全尾逐字相同；HTML markers、全部 fenced code blocks、URL 序列完全相同。相对整章最初 A baseline，所有原 URL 保留（A 仅新增 NIST context-of-use 链接），markers、代码与 Notes 仍逐字相同。
- 本地 Markdown 链接存在性、围栏配对、`git diff --check -- books/part-06-ai-infrastructure/72-security.md` 均通过。原 staged blob 仍为 `788938c68dbbfd05d85a78cb86b81008b3650ac3`；路径状态仍为已有 staged 加本轮 unstaged 的 `MM`，未 stage/commit/push。
- E final SHA-256：`80fd97ab8775e7cfaeebc82b2b0922b26efe84d68631ddd733cd5a425870825b`，7016 行。

## 全章覆盖与差额交接

本轮实际连续正文覆盖：A 原 L1–1000（A 添加两行），B 当前 L1003–2004，C L2005–3006，D L3007–3999，E L4000–4977。A 原 L1001 映射到当前 L1003；不存在正文漏读；真正 Review notes 当前 L4978（原 L4976），未读取其旧判断作为审读依据。下一未审正文起点：无，已到本章正文末尾；不自动接其他章节。

整章最初快照 `/private/tmp/sem-ch72a-20261117-mgWEX1/ch72-baseline.md` SHA-256 `dae86c83646ad3468588104a1712c64061a866a1fff4592700eda30b7a378b7d`，7014 行；到本段 final 的完整五处 diff 已再次实际读回：原 L380 静态 privacy gate 的许可前提、原 L743 sharding 保密边界与线性接口例子、原 L1460 DP 的全称量词与事件集合、原 L2579 数据格式的加载安全边界、原 L4478 本段风险确定性收窄。各改区的 baseline/final 双侧实际读回分别在所属段完成，本段又读 E 双侧。没有删除有效旧公式、代码、机制分支、研究限制或来源尾。

只写本章与本章独有收据，不写共享 State/todo/index/其他章节；不委派、不恢复 Research、不运行真实攻击或声称 runtime 安全验证。本章连续审读完成，释放 ownership，交 root 验收；校验通过不替代上述机制语义判断。
