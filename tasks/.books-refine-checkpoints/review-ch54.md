# Ch54 第二轮独立语义复核

## 授权、上下文与范围

- 本轮仅负责 `books/part-05-inference-system/54-gpu-memory.md`（`INFER-GPU-MEMORY`）与本收据；不继承其它章或旧审读结论。
- 重新完整读取 `AGENTS.md`、`ROADMAP.md`、`docs/PROJECT_CONTEXT.md`、`docs/LEARNING_PHILOSOPHY.md`、`docs/WRITING_GUIDE.md`；`docs/LEARNING_STATE.md` 仅读顶部 1–8 行的 Books/Research 路由。本章以 root 当前明确分配为授权，Research 保持暂停。
- 必要接缝实际读取：Ch53 `53-kserve-llm.md` 194–228（控制面不创造容量及交给本章的约束）、Ch55 `55-pd-disaggregation.md` 1–67（容量约束到两池交接及字节账）。不扩大到邻章审读。
- 写前完整私有快照：`/private/tmp/books-ch54-independent-bUOrHz/54-before.md`。初始复制/阅读批次的输出因上下文上限未显示，未计作实读；随后实际核验当前章与快照 SHA 一致，并重读相关区间。

## 连续实读与独立判断

正文连续实际读取 1–1049：分批 1–127、128–262、263–399、400–503、504–603、604–702、703–801、802–925、926–1049，所有这些输出完整可见。真正 `## Review notes` 从 1050 行开始；没有阅读该节或旧作者/审阅收据来替代判断。Review notes 只作字节保全检查。

本轮逐段检查的链为：固定驻留基线与 memory hierarchy → 逻辑表示/权重及 KV 下界 → admission 与阶段峰值/生命周期 → 容量与流量区分 → 有损/无损压缩及数值资格 → 页共享和提交/回收顺序 → 分层取回窗口、可撤销 peer tier 与恢复 → MoE 预测和真实路由权分离 → KV 身份、共享可见性和故障语义 → accessor/layout 与新介质算术资格 → 测量、可靠性及下一章两池取舍。

具体核对包括 80 GiB 账本中 KV+fragmentation 的 20 GiB 余量、2.875 理想剩余容量倍率不等并发倍率、变长 KV 求和与未来增长 margin、重算/远取 break-even 的带宽条件、expert miss 的数据移动下界和可隐藏等待的区别，以及量化/稀疏/路由改变不能混成无损放置。这些前提与工程费用在正文中已有连接，不为增加差额重写。各研究分支保留其原方案、受限证据和失配回退；未重新审查所有旧论文，也不将本收据解释为所有外部实现或 benchmark 的复现通过。

## 一处最小修补及定点证据

原/现 789 行的 Storage-backed MoE 段把“减少 active experts”与 host offload、更小 resident model 并列为 bandwidth knee 不满足时的回退，却没有指出减少真实激活专家已改变原路由执行。它与本章前文明确分开 residency hint、router 选择、模型近似的条件不闭合。

仅在该句补明：若减少 active experts，要作为新的模型配置重新验收质量，不能当作原模型的无损回退。保留两种 bandwidth knee、原有回退选项和 source-family marker；不新增性能、质量或硬件可用性结论。

定点读取 primary：[Trillion-Parameter MoE in a Box v1，§II Workload and Design Space / Methodology](https://arxiv.org/html/2609.15636v1)。其 Table I 固定各模型 Top-K，方法按每个模型的 expert count/Top-K 实例化路由负载，枚举的是 memory/host-link/near-HBF 配置；没有给出任意减专家数保持原模型质量的证书。因此这里只补齐模型配置改变的验收边界，不从其模拟结果外推出新的裁剪效果。

写后实际读取完整本轮 `diff -u`（仅一行替换）以及快照/当前章 779–793 双侧上下文，确认不改变相邻 physical region map 与 chiplet locality 论证。

## 保全与限定验证

- 章文件 1362 → 1362 行，244018 → 244150 bytes，净增 132 bytes；唯一不同的行是 789。将这一行恢复为快照对应行后，全文逐字节等于快照。
- 写前 SHA-256：`5c695849e82282f1bf343e697b141118b97eee4c99eef0f632fe6478649054fb`。
- 写后 SHA-256：`fde4496f9467c4d49e1576919d2bd3bad1eaad511e3a50d04b63f4112f5c8c5e`。
- Review notes 后缀 60398 bytes，前后逐字节相同；SHA-256 `f020de70f70510ff19fd5d973d29ed7c8f26ac2057f8a26a2077ea20480144ed`，起点仍为 1050。
- 全部 HTML 注释 168 → 168，顺序与字节相同；全部 URL 出现项 160 → 160，顺序和 multiset 相同。正文/证据标记、来源与尾部保留。
- fenced-code 标记 28 → 28（14 对），完整 fenced-code 内容相同；12 个相对 Markdown 链接目标全部存在。
- 目标章 `git diff --check` exit 0；新增本收据后对章与收据两文件再执行同一检查，亦 exit 0，完整收据已经实际读回。
- 初始章为 `M `（已有 staged 内容）；写后 `MM`。当前 index 的 SHA 仍等于写前快照，说明本轮没有触碰已有 index。未 stage/commit/push，不改共享 State/todo、其它章，不派 agent。

## 完成与停点

本章机制正文全量独立语义复核完成，精确边界 1–1049；未读审阅尾 1050–1362，未扩大旧论文/邻章审读。范围内仅上述一处修补，未发现需另行改变机制的具体问题。完成后释放本章 ownership，等待 root 实读本收据与差额验收；脚本保全结果不是语义验收的替代。
