# Ch56 第二轮独立语义复核

## 范围与连续实读

仅负责 `INFER-SCHEDULING` 的 `books/part-05-inference-system/56-inference-scheduling.md` 及本收据。开始本章时完整重读当前 AGENTS、ROADMAP、PROJECT_CONTEXT、LEARNING_PHILOSOPHY、WRITING_GUIDE；State 仅顶部 Books 授权与路由。没有继承邻章或旧作者的通过结论，也未恢复 Research。

写前完整私有快照 `/private/tmp/books-ch56-independent-1Tab7j/56-before.md`。机制正文实际连续读取 1–145、146–285、286–420、421–540、541–660、661–785、786–910、911–1035、1036–1160、1161–1285、1286–1420、1421–1550、1551–1685、1686–1810、1811–1930；上述输出完整可见，没有跳过正文。真正 `## Review notes` 在1931行，证据尾不作机制审读，最后批次仅顺带显示其开头。邻接实际读 Ch55 的610–646与 Ch57 的1–50，分别核两池成本向调度、执行域向平台的交接。

## 独立语义判断：不强造正文修改

本章从 request 的剩余工作/已承诺状态出发，先区别 admission、iteration、routing/placement、autoscaling，再扩展预算、稀疏 working set、复合流程、连续消费者、配置搜索和功率/热控制。逐段检查概念前置、机制消费入口与原方案成立条件；未发现本轮必须修补的具体推导或衔接问题，因此保持正文原样。

- Deadline例中 A剩700ms、B剩180ms，新算prompt分别400/200；远端恢复仍需单独计费。绝对截止、当前时刻、剩余关键路径和余量在slack式中分开；非负预测不冒硬保证。
- KV峰值式区分整个预算与入口剩余量，共享页计一次、迁移双副本均计、预期释放不先作为物理余量。长度点估计/分布/在线sensor与实际已占页和终止事件的控制权没有合并。
- Iteration从ready work与预算开始，chunk、operator安全点、driver暂停、通信payload分块和并行布局切换各有不同恢复边界；provisional验证工作不撤销已交付token。
- Routing比较新增请求后的成本，弱目录只是hint、endpoint仍可拒绝；模型切换明确改变生成分布，跨模型KV不因共同文本就可移植。Confidence、可解性、追加计算价值与真实正确性分别说明，检查和校准本身计费。
- MoE部分区分request placement、逻辑expert选择、物理副本和权重驻留；已ready与预测lookahead、pin容量、head复制/通信重建和generation恢复各自回到执行资格。动态并行不从局部速度推成任意SLO。
- Workflow先区分eligible/released/completed，后串起DAG关键路径、共享prefix、工具等待与KV释放。统计pipeline不冒真实执行图，conversation pinning不冒无容量估计，结果复用保留身份/权限与副作用边界。
- 连续消费者的source time、buffer horizon与低层安全控制分责；配置搜索先校准与可实现域，再短名单实机验收。Host、网络、冷启动、功率和热惯性进入完整费用，不让平均吞吐或模型误差代签尾部服务与安全承诺。
- 章末具体交给 Ch57 的是资产/租户/服务身份与跨系统治理，而不是把毫秒级token调度放入一个全局平台队列。与实际相邻开尾一致。

本次没有变更技术断言，不新增近期事实，不重审所有旧论文、产品版本或benchmark，也没有执行运行时/性能复现。审读结论不等于全旧来源在线核验或全部假设成立。

## 实际差额与内容保全

完整 `diff -u` 实际查看为空；快照与当前章SHA均为 `f91252c0467101177926f6e0881985e1059f25897b9db2106ee2b3008c9276f6`，全文2512行、416236字节。无正文编辑，所有机制、公式、代码、引用、标记和Review notes自然逐字节保留。另实际读回快照95–163及1904–1930，并与先前实际当前章阅读核对基础预算和最终交接，不用空diff代替语义判断。

只读字节与本地链接/围栏检查、限定本章及共享进度文件 `git diff --check` 通过；这些只证明可判定的一致性，不替代上述逐段实读。唯一新增本章收据，未stage、commit、push或修改index；既有工作树内容保留。Ch56机制正文独立复核完成。
