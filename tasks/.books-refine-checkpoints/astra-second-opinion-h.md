# Astra 第二意见 H：Ch48 / Ch49 / Ch55 的限定修订

## 结论与权限边界

- **Required：无。** 本次实际检查的五个 diff hunks 未发现需要阻止保留修订的数学、作用域或语义错误。
- **可选：两项术语澄清**，见下文；不是借本次复核扩大 Books 改写范围的要求。
- **无问题：** Ch48 的分布与逐轨迹身份区分、非唯一 exact 路径；Ch49 的归一化算子替换与内部矩阵重结合区分；Ch55 的容量单位、负载边界和 INT8 target 身份。
- 本结论只覆盖下列修订与实际阅读的局部衔接；不授整章、全书、论文实现或 benchmark 通过。不恢复 Research，不改 Books、共享进度或索引，不 stage / commit / push。

## 实际范围与方法

本轮独立重读 AGENTS、ROADMAP、PROJECT_CONTEXT、LEARNING_PHILOSOPHY、WRITING_GUIDE；以 LEARNING_STATE 顶部的 Books 复核授权和 Research 暂停为边界。首次组合读取意外多返回了 State 历史路由，未以其授权研究、分配日期或重开旧论文。记忆只用于确认独立实质复核与内容保全偏好，未用旧结论证明此次正确性。

使用 `code-review-and-quality` 的 Required / Optional 分类与 `karpathy-guidelines` 的最小范围原则；这是机制文本审阅，无应用构建或 GPU runtime 验证。`using-agent-skills` 引用的 `references/definition-of-done.md` 不存在，未据此宣称运行验收或停止可独立完成的文本核验。

独立执行三份 snapshot 到当前文件的 `diff -u`，没有拿 root 或先前 reviewer 的结论代替证据：

| Owner | 当前文件及改区 | 比较快照 | 实读衔接 |
| --- | --- | --- | --- |
| `INFER-SPECULATIVE-DECODING` | Ch48 L157、L1208 | `/private/tmp/books-ch48-independent-Z2SIwI/48-before.md` | acceptance 推导 L100–128、lossless/processor/数值身份 L136–175、target-own-token L773–781、效用仲裁及相邻条件分支 |
| `INFER-TENSORRT-LLM` | Ch49 L3624–3628 | `/private/tmp/ch49-review-e9e9Rb/49-before.md` | L3607–3638 的层间依赖、placement、重结合与原生指令边界 |
| `INFER-PD-DISAGGREGATION` | Ch55 L101–109、L228–238 | `/private/tmp/sem-ch55-20261117-2G7PhM/ch55-baseline.md` | handoff identity、传输下界、capacity/break-even，progressive handoff 的前后格式与回退合同 |

只定点打开两个 primary：RED-PIM v1 §II-A、§III-A/B；Lynx v1 §4.2–5，§4.1仅用于辨认量化/Residual对象。没有重审它们的全论文、历史评分、全部实验或实现。以下反例是独立构造，不是论文实验结论；数值已用工具 JavaScript 计算读回。

## Ch48：分布正确不等于任意数值/RNG 轨迹可重放

**无问题。** L157 删除“关闭 speculation 就是唯一精确 fallback”的过强表述，改为回到固定数值路径、采样及 RNG 身份的 target-only 基线，与相邻 processed target law、processor state、有限精度路径的限制一致。

可复算区分：取每一步 `p=q=(0.5,0.5)`，A 对应 uniform 小于 0.5；同一随机流开头为 `0.1,0.9,0.1,0.7`。普通 target-only 用前两个数取样，得到 `A,B`；一个逐次执行 proposal 并仍消耗 acceptance uniform 的合法实现，以第 1、3 个数产生 proposal，得到 `A,A`，第 2、4 个数仅用于恒为 1 的接受事件。两者都逐步遵守公平 target law，却不是同一 seeded trajectory。这证明“相同分布甚至同 seed”不等于“相同随机数到输出位置的映射”；当前修订没有再作这一推断。该例仅需一种合法消耗策略，未声称所有引擎都如此实现。

L1208 的 exact 路径枚举也成立：经典接受/残余是充分构造，不是唯一构造；target 自己从当前已成立 prefix 的分布采得 token，候选匹配只决定是否继续利用预计算结果，不能把未命中的 target token 丢弃重抽。这样每个最终提交 token 仍来自该 prefix 的 target 条件 law。已读前文 L779 将首次未命中的 target token 留给下一轮，未让效用仲裁取得提交权。逐轨迹重放另外返回 L157 的数值/RNG 限制，与本轮修订一致。

**可选澄清 O1：** L157 可把“RNG 身份”简短展开为“RNG state 与随机数到位置的映射，而不只是 seed”；若是从失败中间点接回，还需恢复对应已提交 prefix、processor/KV 与随机数位置。当前上下文已经解释串行状态恢复，故这是读者防误解增强，不是新发现的 correctness blocker。

## Ch49：RED-PIM 的重结合不跨过标准 Softmax

**无问题。** [RED-PIM v1 §II-A](https://arxiv.org/html/2607.21731v1#S2.SS1) 的标准式是 `softmax(QK^T/sqrt(d))V`；[§III-B](https://arxiv.org/html/2607.21731v1#S3.SS2) 则分别按行归一化 Q 与 K 的转置，并先计算后者与 V 的乘积。当前 L3626 的轴、尺寸与乘法顺序符合该分支，也明确不把它写成标准 softmax attention 的恒等变换。

独立反例：令 `N=2,d=1` 且 `Q=K=V=(0,1)^T`。标准算子输出为 `(0.5,e/(1+e))^T ≈ (0.5,0.73105858)^T`；分别归一化后 `Q_bar=(1,1)^T`、`K_bar=(1/(1+e),e/(1+e))`，所以输出为 `(0.73105858,0.73105858)^T`。第一项不等，已足以否定任意输入的等价性。另一方面，固定 `Q_bar,K_bar,V` 后的内部结合律在实数算术下成立；L3628 保留舍入/数值一致性单独验收，未把它提升为浮点逐 bit 相同。

本段还将通信改善限定在固定宽度、给定 bank 划分模型，而不是向 GPU 或所有 PIM 产品外推；替换后的质量与原算子的数值一致性分开验收。和紧邻的光电分支“在 softmax 之前重结合、不越过 softmax”没有冲突。

## Ch55：容量式与 Progressive Target 身份

### 容量式

**无问题。** `lambda` 是 requests/s，`E[W_p]` 与 `E[W_d]` 是 positions/request，所以两项乘积都是 positions/s；`E[M_h]` 是 bytes/request，乘后是 bytes/s。三项与各自容量的单位匹配，active request 存量不再被直接与处理率比较。

数值检查：每秒 2 请求、每请求实际 Prefill 100 positions、首 token 由 Prefill 产生且输出总数为 10，则普通 Decode 每请求为 9 positions，入池工作分别为 200 和 18 positions/s。若每请求 handoff 1 MiB，则入链路为 2 MiB/s（2097152 bytes/s）。这不是集群性能预测，只是单位与首 token 计数核验。

`W_d=max(T_o-1,0)` 被“普通首 token 由 Prefill 产生时”限定；不应把它外推为包含多位置验证、拒绝重算或重复尝试时的全部实际工作公式。当前上文使用“实际交给两池的工作量”，而且本段将均值不等式明确限制为容量筛查，不声称充分保证稳定或 P99。同模型、长度分布、batch policy 的测量限定与后文 prefix-hit / traffic 改变后重估比例相互一致。

**可选澄清 O2：** L109 首次使用 `T_o` 时补“输出 token 总数”，并可将“普通”写为“普通非推测逐 token decode”。此章此前没有显式定义 `T_o`；邻章约定及本句语境可推知，故为可读性澄清，不影响已修正的单位关系。

### Progressive Handoff

**无问题。** [Lynx v1 §4.3](https://arxiv.org/html/2607.01831v1#S4.SS3) 将验证目标指定为 Residual 到齐后可用的 `Q_full`；[§5](https://arxiv.org/html/2607.01831v1#S5) 明确原型更高精度 KV 是 INT8。L238 将这份 target law 与原 BF16 KV 的逐元素恢复、BF16 生成分布等价分开，符合原文采用对象，且没有以任务准确率接近替代分布证明。

从逻辑上，针对某个量化 target 的精确接受/校正最多恢复该 target 的条件分布；它不能逆转量化前已经丢失的信息。相同任务准确率也不唯一确定逐 token 条件分布。因此将原“admitted error rule / exact commit frontier”改成“声明 target / verified commit frontier”，再将误差容许路径列为独立质量合同，是必要的语义收窄，不是无故撤回原有有效机制。

本次没有独立认证 Lynx 原型完整实现符合 acceptance/residual 条件；只确认当前文本没有由其 INT8 target 推出原 BF16 exactness。前后仍保存 provisional/committed 状态、取消/重试、验证与回滚成本，以及完整到达再执行的回退，不把低比特临时状态静默提升为原模型真值。

## 文件身份与终态

实际审阅时 SHA-256：

- Ch48：`77a8bddd3eb12989871c1c74164be6f89ecf06b1f7ac504c28d128028bbb2d32`
- Ch49：`84d3cf74c34394f8261e8474f4628b7146ae52923e53ad1197941bcfc99622cd`
- Ch55：`1328eb6918f4ef38ea4e71eea2fbf2c4d46a0215a89ad043ef32ec0a8ad321d6`

本 reviewer 唯一新增文件为本报告。既有三章均为 dirty/index+working 变更，未修改其内容或 index；报告交 root 处理，不自行授全书通过。

终存后再次计算的三章 SHA 与上述一致；三章限定 `git diff --check` 和本报告 `git diff --no-index --check /dev/null` 均无空白错误输出。未运行全库检查，不宣称既有 index 或其他并行修改 clean。
