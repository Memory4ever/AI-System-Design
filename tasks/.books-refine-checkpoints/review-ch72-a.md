# Ch72 第一连续段独立实质语义复核（第二轮）

## 范围与独立性

- Owner：`PLATFORM-SECURITY`；仅 `books/part-06-ai-infrastructure/72-security.md` 的本次基线 L1–1000 与本收据。此为大章第一段，不代表全章完成，也不把局部读取的边界续文计作下一段完成。
- 本章 fresh 完整重读 `AGENTS.md`、`ROADMAP.md`、`docs/PROJECT_CONTEXT.md`、`docs/LEARNING_PHILOSOPHY.md`、`docs/WRITING_GUIDE.md`；`LEARNING_STATE.md` 仅读 L1–8 的 Books 授权/Research 暂停路由。未读取旧本章收据、旧作者判断或继承以前章节通过结论。
- 先复制全章到私有快照 `/private/tmp/sem-ch72a-20261117-mgWEX1/ch72-baseline.md`，核与当前文件 SHA 相等，才开始本次正文实读。全章基线 7014 行、1492949 bytes。
- 相邻交接仅读 Ch71 真正 `Review notes` 前 L153–182：tenant identity 到完整 threat model 的交接，与 Ch72 开篇一致；本段未到章末，未扩读 Ch73。
- security-and-hardening 技能仅用于按资产/权限/输入/实际 effect 复核威胁边界，不执行应用认证修改、凭据探测、攻击复现或依赖审计。Research 未恢复；未改共享 State/todo/index、其他章或旧收据，未委派、stage、commit、push。

## 连续实际阅读边界

- 完整顺读本次基线 L1–1000。按实际可见输出补齐后的无缺口分段为 L1–99、L100–136、L137–240、L241–340、L341–440、L441–540、L541–640、L641–740、L741–840、L841–940、L941–1000；最初 L1–180 与 L100–180 输出有截断，后续 L100–180 / L137–240 重叠补读，不以进入命令或标题扫描计作读过。
- 另实际读 L1001–1010，仅核从平台条件后门/压缩读域到跨租户量化统计的局部交接，不扩为第二段语义验收。
- 真正 `## Review notes` 在基线 L4976（本轮保存后 L4978）；未把本段或任何靠前来源标记当作正文终点。后续正文尚未完整实读，不声明全章通过。
- 本次正式覆盖对应保存后 L1–1002；下一正式起点为本快照基线 L1001 = 保存后 L1003（空行，其后 L1004 为 `### Runtime 优化统计也可能成为跨租户共享状态`）。

## 具体问题与最小修订

1. 基线 L380 说仅按字段敏感度判断在“单主体、固定接收方”就“足够”，强于前后关于许可、用途、外部联结和语境的论证。限定为用途/接收方固定且披露许可已独立核验时的简化基线，明确这两个条件本身不是许可或无推断风险证明；保留原多主体、recipient、purpose、co-ownership、最终 reference monitor 和低风险简化分支。
2. 基线 L743 把普通静态 sharding 本身写成假设不合谋/不收集的安全方案，混淆分布式放置与额外的保密合同。只改其开头，说明仅将部分持有当作保护时才增加该假设；原跨时刻聚合、代价、故障/合谋/恢复及 TEE/MPC 回退均原文保留。
3. 同段仅陈述“跨时刻不兼容”，缺少为何能保持本次计算又破坏直接跨时刻拼接的原理连接。在后面增加一个可吸收线性接口变换的两段例子：`W1 T_t` 与 `T_t^-1 W2` 同 epoch 相消，跨 epoch 留下桥接项；同时明确不是攻击者无法恢复桥接矩阵的证明，也不把线性例子推广到任意非线性/normalization/残差或有限精度模型。

只有两个基线改区：L380；L743（改开头并增加后续解释段）。没有重排研究、删减有效机制或为造差额而扩写其他段。

## 变化断言的定点 primary 核验

- [NIST SP 800-122 原文](https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-122.pdf)，§3.2.3–3.2.4：字段敏感度与 context of use 分开，同种字段因用途语境不同可有不同保护影响级别。仅用作限定式风险/设计说明，不引申法律合规或当前监管结论。
- [PyTorch 官方 FSDP 文档](https://docs.pytorch.org/docs/2.15/fsdp.html)：定义为跨 data-parallel workers 分片参数，并说明 all-gather/完整参数路径；据此区分计算布局与保密责任，不改变任何 FSDP 版本、性能或安全实现结论。
- [UPM exact-v1 原文](https://arxiv.org/html/2605.23464v1#S3)，§2.1–2.2、§3/3.1：明确分片模型设置、跨时间收集威胁、在相邻接口插入随机可逆变换及其逆并折入两侧权重。所加例子是该机制的受限代数解释，不声称验证完整协议、执行源码或所有攻击；未扩展重审全部旧来源。
- 使用标准库 `Fraction` 和固定 seed，对 100 组可逆 2×2 有理矩阵例子做精确检查：同 epoch 100/100 保持乘积，所取跨 epoch 100/100 改变乘积。它仅排除本段代数示例的抄写错误，不是密码安全、真实模型精度、生产防线或运行性能证明。

## 保存后实际读回与保全

- 实际读完整私有基线→当前文件 unified diff：仅上述两个 hunk（基线 L377–386、L740–748 周围），共替换 2 条旧行并增加 2 行；7012/7014 条旧行逐行完全相同，替换长行中未涉及的原机制、证据、成本与回退均保留。
- 保存后实际读回 L367–391、L735–765，覆盖每处改动的上/下相邻完整论证；另核最终 L991–1010 的基线/当前映射。字段规则仍自然接多主体授权，分片例子承接 activation 暴露并转到表示保护，没有让代数例子承担真实安全证明。
- 自动逐字核：基线 L1001–EOF 是最终文件的 byte-exact 后缀；真正 `Review notes` 全尾逐字相同；全部 HTML/source/semantic markers 顺序及内容相同；所有 fenced blocks 内容相同，围栏数量成对；全部旧 URL 的出现次数完整保留（只新增 1 个 NIST 原文 URL）。
- 全章已有 Markdown 本地文件链接均存在；本次没有改代码块、旧数学、来源标记、Review notes 或范围外正文。`git diff --check -- books/part-06-ai-infrastructure/72-security.md` 无输出通过；本收据另做限定 whitespace 检查。现有 staged 修改保留，不触 index。

## SHA 与交接

- Baseline SHA-256：`dae86c83646ad3468588104a1712c64061a866a1fff4592700eda30b7a378b7d`。
- Final SHA-256：`d0c926cd3a60bf5494577486d98a23e658e7d32f49ec3ef545af36ce7f0a1acd`；最终 7016 行。
- 仅第一连续段 done；释放本段/本章写 ownership 等 root 分配，不自动扩段。下一正式起点仍为本快照基线 L1001，当前文件 L1003。
