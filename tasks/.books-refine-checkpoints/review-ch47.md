# Ch47 第二轮独立实质语义复核

- 唯一 owner：`INFER-PAGED-ATTENTION`。仅修改本章和本收据，不写共享 State/todo、其他章节或 Research。
- 为本章重新完整读取 `AGENTS.md`、`ROADMAP.md`、`PROJECT_CONTEXT.md`、`LEARNING_PHILOSOPHY.md`、`WRITING_GUIDE.md`；State 只读当前 Books 授权。未读取旧章审阅收据，未继承上一章或首轮判断。
- 相邻内容仅读 Ch46 小结（止于其 Review notes 前）及 Ch48 开篇 L1–50，用于核 memory-capacity → serial-dependency 交接。
- 使用 documentation-and-adrs 的解释 why/约束/取舍原则；本任务是静态书稿语义复核，不是 runtime 验证，不建立额外 ADR 或开启研究。
- 完整私有快照先于本章正文读取与修改创建：`/private/tmp/sem-ch47-20261117-dQI9qA/ch47-baseline.md`，创建后与工作文件 SHA 核同。
- Baseline SHA256：`213d2125ac3549166fe4ed46465cbaf1b97b02d02d5ed31e455b57f74abb3792`，298 行。
- Final SHA256：`d58260fb8f35f06d01bbcea34b121cb45a12ab99c492223560ac5e126d10bbbd`，313 行。

## 实际读界与机制判断

正文按 baseline L1–160、L161–269 连续实际读取，真正 `## Review notes` 在 baseline L270，未以标题扫描代替。第二次有界输出还覆盖证据尾，用于保全核对，不据其中旧通过结论授予本轮结论。

逐段论证：未知输出长度先产生预留浪费/外部碎片，logical→physical block table 再把位置身份与存储解耦；ceil/waste 例子解释末页内部碎片和粒度权衡；共享 prefix/CoW 的 8-token/6-token 例子落到私有写与 refcount；故障完整性明确 ready/seal/reuse-check 与同步窗口；kernel 的 block/offset 数值例把 RoPE/mask 保在逻辑坐标；后续 head-group shape、跨模型 slab、token eviction→relocation 都说明物理节省如何兑现及暂时双驻留成本；HOT/COLD 与可组合 paged tensor 将布局分支带回身份和质量；PAT 共享加载并不共享 query 输出；最后保留 VMM、预测连续桶、普通 full-retention/uniform-page 等替代与回退。未发现需要删除既有有效机制或重建 owner 的证据。

发现并补齐两处实质缺口，仅新增 15 行，原 298 行全部保留：

1. 原 prefix-sharing 例子直接由“相同 8-token prefix”进入共享物理块，但没有前置定义 cache identity。新增共享资格：完整 causal prefix/逻辑位置、模型/adapter/mode/KV identity、隔离域一致；多模态 placeholder 不能取代真实输入身份。然后才进入原共享/CoW 例子。
2. 原 PAT 只说保存 max/LSE/value partial 并合并、“不能平均”，不足以推导合并如何保持同一 attention。新增固定 query/head 的 disjoint legal sets、分段 LSE 和 normalized value 公式，推出全局权重 `exp(ell_g-ell)`；解释 unused/masked slots 不进分母、不同 query 不共享统计。这使 paged tensor → 分段数值 → 跨 query KV load 的过渡不依赖论文名。

## 定点 primary 与验证

- [vLLM Automatic Prefix Caching](https://docs.vllm.ai/en/stable/design/prefix_caching/)：本章重新读取 cache-key 的 parent hash/block tokens/LoRA、多模态 input hash 和 isolation salt；用于新增共享前提，不引入具体哈希算法或版本保证。
- [PAT exact-v1 §7](https://arxiv.org/html/2511.22333v1#S7)：实际读取 per-query/per-head max、LSE accumulator、partial value-weighted sum 和 online-softmax merge；正文公式为该标准 softmax 分段合并的显式推导，不声称作者 kernel 恰好物化 normalized `o_g`。
- 用 Python 标准库独立算 100 组随机 scores（-100～100）、三维 Value、三段分区，比较整段 softmax 与分段公式；最大绝对误差 `6.927791673660977e-14`，低于 `1e-12`。这仅验证代数表达，非 GPU 数值/性能复现。
- 完整 baseline→final diff 实际读过；新增共享段 final L93–94 的双侧 L87–124，以及公式/合并段 final L208–220 的双侧 L191–237 已实际读回；公式排成 aligned 后再读 L201–227 并重读完整最终 diff。
- 保全：所有 baseline 行按原顺序保留、两个纯 insert 区；Review notes 后 4793 bytes、11 个 HTML markers、9 个完整 fenced blocks、10 次旧 URL 全部逐字保留。新数学 display/align 成对，本地 Markdown 目标无缺失。原公式、代码、COW、故障检查、slab、eviction/reclamation、HOT/COLD、sparse、PAT 全部限制及证据尾未删改。
- 限定本章 `git diff --check` 通过；本收据另做无索引空白检查。未 stage/commit/push、未触碰无关已暂存内容、未派子 agent、未恢复 Research。

结论仅为 Ch47 当前全文的独立语义复核及两处补推导，不声称所有旧 primary 重新全文审阅或服务运行正确性。Ch47 ownership 已释放，等待 root 分配。
