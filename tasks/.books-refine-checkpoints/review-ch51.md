# Ch51 第二轮独立实质语义复核

- 唯一 owner：`INFER-SGLANG`。仅修改 Ch51 与本收据，不写共享 State/todo 或其他章，不恢复 Research。
- 本章重新完整读取 `AGENTS.md`、`ROADMAP.md`、`PROJECT_CONTEXT.md`、`LEARNING_PHILOSOPHY.md`、`WRITING_GUIDE.md`，State 只读顶部 Books 授权；不读其他章作者/审核收据，不继承旧判断。沿用 documentation-and-adrs 的 why/约束/状态职责核验方式，不建立额外 ADR。
- 先创建完整私有快照并核同，再读正文：`/private/tmp/sem-ch51-20261117-VOHFtY/ch51-baseline.md`。
- Baseline SHA256：`7aef9335fb8e9adf4ed99829cef9b87b1bdba5207a53502ee125b0e51a658872`（426 行）。
- Final SHA256：`086fdf92384842d2682dc306809880c420d6843703e35194c3ec9eb4219ec01b`（432 行）。

## 实际读界与全文独立判断

正文按 baseline L1–160、L161–320、L321–364 连续实际读至真正 `## Review notes` 前；baseline Review notes 在 L365，final 在 L371。最后一次有界输出也覆盖证据尾，只用于保护，并未按既有通过结论验收。必要相邻仅读 Ch50 小结与 Ch52 开篇 L1–45。

全文主线是多调用程序暴露结构 → exact-prefix/cache identity → 树与物理状态 → typed/hybrid restore → dependency-aware composition → adapter readiness → constraint state → 异构执行图与配置/版本职责 → distributed handoff。分别核了以下机制的前置、工程代价、失败和退路：

- Radix 与 PagedAttention 的索引/物理页分工，2130 token positions 非 FLOPs/latency 倍率，分支私有写与 CoW。
- Typed cache state、LSM payload/index、recurrent checkpoint 不可向前裁剪、SWA 窗口存活、Attention/GDN/conv 联合 fork；均未把 metadata hit 视为 restore 完成。
- Dependency-aware blocks 不冒充任意文本拼接等价；adapter stream/event/generation 与 consumer lifetime 共同提交。
- 原 constrained-sampling 公式、token 跨字符边界、回退时 KV/文本/grammar 同步；后续 DFA 历史、propagator 调度、static trie、模板分区、lexer/GLR、span binding、记录级停止都各自保留状态和局限。
- 语义 safe-pruning、可完成性、partial-graph、solver Unknown/timeout、preference-domain 排除彼此有明确资格差异，不把语法合法或模型偏好冒充语义/形式安全。
- 多模态 control/data/compute、ServerArgs 适配、graph/EP/PD 三类 release ownership、routed row metadata 与分布式 selector 交接保留分责和 fallback；未用 feature list 或局部论文实验批准全部产品版本。

## 具体缺口与最小修订

原文已有状态保全和大量后续研究分支，但核心历史设计还只停在操作名/通用约束层。两个纯 insert 区、仅新增 6 行（3 个自然段），原 426 行全部保留：

1. Prefix Tree 节列出 lookup/split/evict，却没有说明压缩 radix 边怎么匹配/拆分、何时能驱逐，以及树为何影响调度。复用原 `[a,b,c]` 例子，说明 `[a,b,c,d]` 边被拆为公共部分与 d/e 分支、KV 区间仍映射原状态；再把活跃引用保护、LRU 叶先驱逐、缓存与请求争容量、最长匹配优先和 starvation 风险接成闭环。明确这是论文 v2 历史策略，不推广为所有当前 SGLang 版本。
2. Structured Generation 有通用 mask 公式和后续优化，却未解释原 SGLang compressed FSM 的加速原理。补唯一字符转移合长边、jump-forward 后批量补齐 KV，说明少串行轮数不等于免模型计算；重编码可能改变 token 边界，需重新对齐 KV，并保留原论文对概率失真的未解边界，不把格式合法签成逐 token 分布等价。

## 定点 primary 与保存后验证

- [SGLang exact-v2 §3](https://arxiv.org/html/2312.07104v2#S3)：实际读压缩边、LRU leaf、running ref count、共享 pool、longest-shared-prefix-first 与在线 starvation 边界。例子的具体 a/b/c/d/e 是解释性构造，不是实测或实现 trace。
- [同稿 §4 与附录 B.1–B.3](https://arxiv.org/html/2312.07104v2#S4)：实际读 compressed singular-transition edge、jump forward、retokenization 与 distorted-probability 边界；不刷新或扩审 unchanged 的 2026 release/全部旧论文，也不声称实现或 benchmark 复现。
- 初次 apply_patch 因引号转义的长行匹配失败，未产生写入；改用唯一章节/过渡锚点后成功。最终只有两个 insert 区，没有 baseline 行替换或删除。
- 完整 baseline→final diff 已实际读取；共享树新增 final L82–85 连同双侧 L77–112，FSM 新增 final L194–195 连同双侧 L176–209 已实际读回。原上文例子 → 索引/回收闭环 → typed state、原 mask 公式 → compressed FSM → 三类后续分支均能自然顺读。
- 全部 baseline 行按原序保留；Review notes 后 9510 bytes、20 个 HTML markers、11 个完整 fenced blocks、30 次旧 URL 逐字保留。新增两条 exact-v2 primary 链接已打开核可用，本地 Markdown 目标无缺失。
- 限定本章 `git diff --check` 通过；本收据另做 no-index 空白检查。未 stage/commit/push，未修改其他 ownership，未派子 agent，未恢复 Research。

本结论仅覆盖 Ch51 全文语义和两处解释补齐，不授所有历史来源重审、实现正确性或生产性能。Ch51 ownership 已释放，等待 root 分配。
