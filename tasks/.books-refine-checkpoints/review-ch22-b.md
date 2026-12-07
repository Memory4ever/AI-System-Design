# Ch22 后半：第二轮独立语义复核收据

复核时间：2026-11-17 16:09 +0800。Owner：`MODEL-LONG-CONTEXT`。本收据只覆盖下述后半，不授 Ch22 前半或全书通过。

## 实读范围与终点

已重新完整读取 AGENTS、ROADMAP、PROJECT_CONTEXT、LEARNING_PHILOSOPHY、WRITING_GUIDE；LEARNING_STATE 仅消费顶部 Books 复核授权，未继承作者、旧 todo 或旧审阅收据的结论。使用 using-agent-skills 与 documentation-and-adrs 的范围、理由和验证纪律；不扩展结构、不创建 ADR。

本次连续实读接手版 `books/part-02-model/22-long-context.md` 1023–1690：从真实标题“将写入变成学习过程：Test-time Memory 的目标与生命周期”开始，到真正 `## Review notes` 之前的小结结束。自然单元依次读过：

- Test-time Memory：线性梯度写入桥梁、训练资产与请求状态、多时标、关联/行为写入目标、稀疏 slots、credit horizon、优化写入摊销、wake/sleep consolidation、admission/exit 与控制信号权限。
- Hybrid 与迁移：两类状态及 packing 边界、融合/课程分工、按层/头/请求分配精确访问预算、多布局/序列轴选择、跨层表示基底、output gate 与 memory gate、共享历史/计算深度、恢复预算、dense 转换与中间算子桥。
- State continuity 与保存粒度：可访问历史和计算连续性、真实 context turnover、reservoir/派生 latent、增长 slots、句界 gist、RL summary、固定条数 merge、稀疏递推访问图及 successor 记录。
- 外部工作集与执行/评价：持续外存交互、检索/压缩、context-interaction program 与 selection/acceptance、mergeable aggregation、Ring Attention、KV tiering/MLA decode、长度与信息密度、联合架构属性、知识树交接、自检与小结。

直接前文读取接手版 981–1022（渐进容量、register、稀疏 item、状态诊断与 kernel 边界）；跨章实际读取 Ch21 正文末 1250–1309 与 Ch23 开篇 1–58，检查参数容量→序列容量的正交关系，以及“历史怎样保存”→“信号进入 backbone 前已怎样表示/丢失”的交接。未修改相邻章。

本段已读完，无机制正文未读标题。真正 `## Review notes` 在保存版为1692行；只核必要来源边界与章末布局，未把全部历史 notes 或其验收文字重新授予通过，亦未把标题扫描当正文实读。

## 具体问题与最小修改

正文仅四个自然段、五处精确替换：

1. 稀疏 fast-weight 与优化写入两段原把 Attention 的逐 token 寻址直接写成“精确 provenance”。改为寻址/逐项回读接口，并明确 provenance 仍需原文、位置和来源绑定。保留原 RAG/Agent Memory 的 ACL、delete、引用及回退责任。
2. Mergeable aggregation 段明确替代的是逐 token 历史记录/回读接口，不是来源元数据必然不可外带。将笼统“结合律/交换律”拆成重分组需要结合律、任意重排才要求交换律；用字符串拼接给出最小非交换例子。保留原 schema、数值范围、模型映射、执行器 commit、raw store 与分片/最终答案共同验收。
3. 收束段原“更小状态换来更低 memory/compute”过强，改为可能降低部分成本，必须扣除写入优化、额外状态和执行开销，与前面 TTT/双路径费用形成同一结论。

其余已有通顺论证原样保留。未更改任何论文机制、版本、数值或实验结论，未新增论文主张，因此没有重开研究队列或全量旧论文/版本审计；本次修复是正文已有分责和基础代数的解释一致性，不是新实验或复现。

## 快照与保全边界

- 接手前完整文件快照：`/private/tmp/ch22-b-before-independent-20261117.md`，SHA256 `f7768f3e44d1367c2bc1f0d260af526dba76e3dc7c5bca90679acfe3e2f4e4c8`。
- 本轮总基线仍是 `/private/tmp/books-semantic-review-20261117-rNcFM5/books`；持久归档 `baseline-before-independent-20261117.tar.gz` 仅提供本轮起点，首轮完整原稿缺失，因此不声称证明首轮之前全书无损。
- 对接手快照与保存文件按真实起止标题切段，按上面五处替换构造 expected body，再与保存后整个后半正文逐字比较：完全相等。后半由107903B变为108313B；除此五处无其他后半变化。检查时前半与接手快照逐字相等，未抹去接手前已保存修改。
- 后半14个 fenced code blocks、68个 source/semantic comments、55个链接、33个 inline code/formula 串均同序同字保留。不是用数量证明语义，而是连续实读之外的保全校验。
- 真正 Review notes 至 EOF 共119669B，逐字未变，SHA256 `dc0d97b1f1635e7d081534ac27fde24d5cb9ad1ad53fc5da4fc556dea7791139`。没有删机制、代价、反侧、代码、公式、引用或旧 notes。

## 保存后 QA

四个修改自然段与直接两侧已完整读回；merge 段追加一致性修复后再次完整读回。限定后半 diff 只有上述四段；代码/标记/链接/inline 串同序校验、4个本地链接目标存在性及 `git diff --check -- books/part-02-model/22-long-context.md` 均通过。没有运行模型或把 Markdown/链接检查当论文复现。

2026-11-17 16:09 +0800 检查时整章 SHA256：`8a557ac4e7afc99de28b44f2135fde3a6ad4ebaa59dd3c8b48640df7f2ebab1c`。此值绑定当时整个文件；若前半 owner 后续保存，需由汇总方重算整章 SHA，不把后续变化算作本段未完成。

仅写本章所分配后半与本收据；不改 State、todo、plan、其他章或研究队列，不 stage/commit/push。后续交给汇总方合并 Ch22 前后半实际覆盖情况，本段没有待续未读机制正文。
