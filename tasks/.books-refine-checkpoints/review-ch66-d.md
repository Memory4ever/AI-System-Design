# Ch66 第二轮独立语义复核：D 段

- Owner：`PLATFORM-EVALUATION-SYSTEM`；仅本章本段及本收据。不代表全章完成。
- 本段开始重新完整读取实际 `AGENTS.md`、`ROADMAP.md`、`docs/PROJECT_CONTEXT.md`、`docs/LEARNING_PHILOSOPHY.md`、`docs/WRITING_GUIDE.md`；State 仅顶部 Books 授权路由 L1–7。不读取旧收据作为语义结论。
- 私有全文快照：`/private/tmp/ch66-d-review-Y376xOFw/baseline.md`，10595 行，SHA256 `0b5aa10aa472c4c824bd93a48e4dca4e5ee2cce39fe0947a324180eca5fc4748`；基线 Review notes 从 L7681 开始。
- 连续实际实读基线 L3037–4040，前接缝 L3029–3036，后接缝 L4041–4048。输出分为 3029–3138、3139–3251、3252–3362、3363–3483、3484–3602、3603–3714、3715–3822、3823–3924、3925–4048；均完整返回，无截断或跳段。未将接缝计入下一段通过。

## 判断与最小修改

Rater 预算、rubric 执行/修订、局部 pair 与全局排名、参考锚、异质偏好、统计推断、采样单位与不确定性已有明确递进，保留原有效细节，不重排。

唯一修改在基线 L3932–3940：标题原将“相关采样”写成抬高 coverage 的原因，易混淆增加样本数、相关性、众数选择及 benchmark 均值精度。改为增加采样不保证 selection 改善，并补独立与完全共成败的两个边界构造；再明确错误众数不要求同题依赖、题间难度相关属于另一估计对象。保留原文所有机制正文及限制，仅标题替换，新增四行。

定点核 primary `https://arxiv.org/html/2606.28661v1` §2/2.1、§4.1–4.2：独立 coverage 公式、完全共成败边界、相关性对 coverage 的限制与独立 categorical 抽样下的 modal selection 分开。此为原理澄清和代数构造，不是新增模型实验、全文论文审计或 Research 续跑。

## 保存后验收

- 完整实际读取相对此段私有基线的单 hunk diff；保存后实际读回当前 L3918–3963，覆盖改区双侧、前后机制及 marker。
- `cmp` 验证当前 L1–3036 与基线相同；基线 L4041–末尾与当前 L4045–末尾逐字节相同；基线 Notes L7681–末尾与当前 L7685–末尾逐字节相同。
- 代码/fenced 内容、source-family/semantic-body-binding markers、旧 URL 多重集、脚注标识保全；本段无本地相对链接。未变动共享 State/todo、其他章或 Reports。
- scoped working/cached `git diff --check` 均通过；index 仍为 `100644 8cd9414f91c1c23fcfc560e3d9d35d27d913027d 0`，未 stage/commit/push。
- 当前本章 10599 行，SHA256 `084057d8d9ec35bc5a1e50a08fd0afec63a57c9aa9d3adafcff5788076c80dd1`。D 已审覆盖映射为当前 L3037–4044。
- 下一精确起点：当前 **L4045 `## 评估对象有四个层次`**。当前机制正文终点 L7684、Notes L7685；余下正文尚未复核，按父任务继续独立 E 段，不宣称全章完成。
