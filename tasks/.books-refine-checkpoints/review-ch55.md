# Ch55 第二轮独立实质语义复核

- 唯一 owner：`INFER-PD-DISAGGREGATION`；仅写本章与本收据，不修改共享 State/todo、其他章，不恢复 Research，不派子 agent。
- 本章 fresh 完整重读 `AGENTS.md`、`ROADMAP.md`、`PROJECT_CONTEXT.md`、`LEARNING_PHILOSOPHY.md`、`WRITING_GUIDE.md`；State 只读当前 Books 路由，不继承旧章/旧作者/旧审读结论。按 documentation-and-adrs 的 why/约束/工程责任原则审读，不建立额外 ADR。
- 完整私有快照先行且与工作文件 SHA 核同：`/private/tmp/sem-ch55-20261117-2G7PhM/ch55-baseline.md`。
- Baseline SHA256：`eeae7f24294b7e8fb8ca4c1a60f9e55070e0ac4018209f6112d3240dee46ee16`（790 行）。
- Final SHA256：`1328eb6918f4ef38ea4e71eea2fbf2c4d46a0215a89ad043ef32ec0a8ad321d6`（795 行）。

## 实际读界与独立全文判断

正文按 baseline L1–170、L171–340、L341–510、L511–646 连续实际读完；真正 `## Review notes` 在 baseline L647（final L652）。最后一段有界输出也覆盖若干证据尾，不据旧通过结论验收。为定位 Lynx primary 另只读章内 L700–750 的来源入口；不扩其历史审核记录。相邻仅读 Ch54 小结与 Ch56 开篇 L1–45。

本章顺序从两阶段资源差异 → 两池和 KV handoff → ownership/abort/readiness → bytes/带宽/容量/break-even → 降低 handoff 成本 → 更细拓扑 → role/precision/共驻/power → 地域/多轮与调度。逐段核实其前置、推导、代价与 fallback：

- 原完整 KV bytes 公式、全局 bytes 与每 rank 路径区分、source/destination commit 和 abort→remote-write-retired→reclaim；数据校验不代替模型/位置/layout 身份。
- 布局重排、bit-exact codec、NIC 恢复、activation/KV 选择与 GQA 比值、按层流水、硬件 traffic-class 和路由预约均说明省掉哪一项，以及 buffer/metadata/网络/synchronization 仍付费。
- Progressive handoff 区分 provisional 与 committed，split-body/codec 的训练后质量身份，P/D/A/F 不是单向取代；MoE replica/collective/epoch、Q-first 重排、异步 expert 与恢复角色保留成立条件。
- Best-vs-best 同预算 ledger 和 request-bearing-capacity tax 不被局部 kernel 倍率替代；power/precision/参数 pair、SUN 与 PrefillShare 的 producer 方向不同且有兼容训练/回放成本。
- 同池 collective 全局顺序、linear 共 GEMM/attention 分路、不同 chunk 角色、Encode 共驻、token-prefix partial split、SM/TPC/API proxy 与 PNM 不混成同一隔离保证。
- 跨地域临时 decode authority、多轮 local/remote incremental Prefill、hybrid state groups、双 storage-read 路径和 diffusion 分工均回到 payload、完成条件、真实费用与目标人口；没有从局部证据授全部实现或生产 SLO。

其余有效论证保留；本轮只修正以下两个具名问题，没有为形式或篇幅强造改动。

## 两项具体语义修正

1. Baseline L101–107 的容量式把 `decode_active_work` 与 capacity 并列，未给单位，也缺 handoff offered-load 条件。改用已接纳 `lambda`（requests/s）乘每请求工作量 `E[W_p]`、`E[W_d]`（positions/request），与同 workload 的 positions/s 持续处理率比较；传输用 bytes/request×requests/s 对 bytes/s。明确普通 Prefill 首 token 下 Decode 是 `max(T_o-1,0)`、活跃请求是存量、实际 prefix hit 应扣除；逐瓶颈链路、burst、KV 容量、调度和 P99 仍需另验。这是单位与工作守恒推导，不是声称这些均值式充分证明稳定性或尾时限。
2. Baseline L230–232 将 admitted-error-rule 后的 frontier 命名 exact commit，可能把任意容许误差与原 BF16 等价混淆。流程改为对声明 target model/KV distribution 验证，推进 verified frontier；新增原 source 的 target 边界：Residual 到齐后 `Q_full`、原型说明更高精度 INT8。相对该 target 的分布资格不等于逐字恢复原 BF16，也不由有限任务准确率接近认证 BF16 分布。保留逐层 fidelity/generation、correction/replay、失败与完整传输 fallback，算法条件仍归 Ch48。

## 定点 primary

- [DistServe v3](https://arxiv.org/html/2401.09670)：实际读 §1–2 的 Prefill 产生首 token、后续 Decode、按 TTFT/TPOT 与 workload 共同规划阶段资源的范围。容量式本身是本轮显式单位推导，未冒充该论文给出同式；未扩大旧 benchmark 或部署保证。
- [Lynx exact-v1 §4.2–5](https://arxiv.org/html/2607.01831v1#S4.SS3)：实际读 Anchor/Residual、done 后验证、§4.3 相对 `Q_full` 的声明与 §5 明确更高精度 INT8 的 prototype。其 abstract 的 full-precision/BF16-equivalent accuracy 不升级为字节/任意 BF16 分布证明；不重新审全部 quantizer 算法、图像、实现或实验。

## 保存后实际验证与保全

- 完整 baseline→final diff 已实际读过；容量改区及直接双侧 final L85–137、progressive 改区及直接双侧 L208–257 已实际读回，确认 transfer→capacity→break-even 和 provisional→target verification→typed destination/fallback 衔接仍成立。
- 只有 5 条 baseline 原行替换（容量定义/两条旧式/两条 frontier 行）及局部新增说明，其他 baseline 行保留。16 个完整 fenced blocks 中仅第4（容量式）和第7（progressive流程）按上述理由修正，其余14块逐字相同；围栏数量/配对不变。
- Review notes 后 23857 bytes 逐字不变；65 个 HTML markers 顺序和内容不变；55 次旧 URL 全部保留，新增一个 exact-v1 verification 链接；本地 Markdown 目标无缺失。其他 bytes/transfer 下界、break-even、图示、公式、机制/适用边界和证据均未删除。
- 限定本章 `git diff --check` 通过；本收据另做 no-index 空白检查。没有 stage/commit/push、共享写入、无关 worktree/index 修改或 Research 恢复。

结论仅覆盖本章全文语义复核和两个具体修正，不声称全部旧 primary 已重审、GPU/NPU 实现正确性或生产性能。Ch55 ownership 已释放，等待 root 分配。
