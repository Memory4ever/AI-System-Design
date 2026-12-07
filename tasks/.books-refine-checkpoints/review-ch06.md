# Ch06 独立语义复核（2026-11-17）

- Owner：`WORLDVIEW-TRANSFORMER`；仅改 Ch06 与本收据，不读首轮作者收据或 todo 通过结论，不改邻章/共享文件，不恢复研究。
- 实读：完整 AGENTS、ROADMAP、PROJECT_CONTEXT、LEARNING_PHILOSOPHY、WRITING_GUIDE；State 顶部 Books 授权与研究暂停路由。Ch06 原206行机制正文至 Review notes 全读；Ch05“从机制演进到系统设计”至小结（1321–1365）及 Ch07 开篇至资源分配动机（1–27）核交接；修后 Ch06 全210行重新读回。
- 发现与修复：开篇未当场接住 Ch05 的上下文化表示问题，补一段桥接；GPU 节“训练时已知整段输入”未解释其与禁止未来泄漏怎样同时成立，补右移输入、causal mask 与已给定前缀的批量计算链，生成阶段不满足相同条件。
- 新增说明仅定点核[原始 Transformer §3.1](https://arxiv.org/html/1706.03762v7#S3.SS1)的 decoder masking 与 one-position offset；未全审旧论文、未重开 Daily 或核全部新研究证明/实验。
- 其余保持：固定窗口/递归合理性与长路径压力→动态加权路由→短路径及 block→规则矩阵/GPU→二次成对交互、生成串行与 KV 状态→替代架构适用域，数学、执行与成本在同链。soft/hard 的0与2聚合例已解释接口差异，且保留读取次数/局部计算限定、表达/可学/长度泛化分责，不以论文名或有限失败代机制；无需为改而改。
- 有效命题保全：mask 单向可见、特殊递推扫描例外、短路径非学会保证、Attention 不必物化矩阵、MLP/Attention 成本随 workload 转移、causal KV 可复用条件、streaming/卷积分支与软硬路由反侧均原文保留。只插入两段，不删改现有段落；第14/17–19章细节 owner 与第7章预算问题边界保持。
- 保全证据与缺口：与本轮快照 `/private/tmp/books-semantic-review-20261117-rNcFM5/books/part-01-worldview/06-why-transformer-changed-the-world.md` 对照，仅两处插入（4物理行）。其 SHA256 为 `4e44ce10b4873441f2be47682c8c3404a373476d6c94f548f1476cbac80970c0`。另读 Git index 的实际 diff hunk，仅覆盖有限旧稿；首轮完整快照已清理，不能据此声称首轮绝对无损。
- QA：实际 apply_patch 保存、完整读回、快照 diff 与限定 `git diff --check` 通过；代码围栏配对、Markdown 标题与链接语法核对，新 primary 链接已实际打开；不是 runtime/benchmark 复现。未 stage/commit/push。
- Ch06 最终 SHA256：`291eb92456d8865c5188113591029ff21a9db3d07217b72199e1512c870b3edc`。
