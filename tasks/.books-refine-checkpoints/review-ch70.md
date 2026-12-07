# Ch70 第二轮独立语义复核

唯一 owner 为 `PLATFORM-COST`，仅修改 `books/part-06-ai-infrastructure/70-cost.md`。本章启动时完整重读当前 AGENTS、ROADMAP、PROJECT_CONTEXT、LEARNING_PHILOSOPHY、WRITING_GUIDE，State 仅取 Books 授权与路由；不继承前章或首轮结论，不恢复研究任务。

## 实际读界与判断

完整机制正文按 baseline L1–140、141–270、271–462 连续实读，无跳段；真正 Review notes 从 L463 开始，证据尾只机械保全。必要邻接为 Ch69 L410–414 小结及 Ch71 L1–38 开篇。

本章以资源时间和价格口径为共同底座，依次解释训练家族成本、蒸馏生命周期与边际成本、适配组合、推理历史与缓存、目标结果分母、有效利用率、闲置与控制成本、反弹与环境功能单位，再转向共享成本归因和设施功耗。各分支均返回对象、质量/SLO、失败人口和计价边界；未将便宜 proxy 升格为账单或生产收益。保留全部论文机制、旧路径、例子及限制，只修两处具体问题。

1. 原逐轮表达式把 context work、decode token×KV length 和 tool/network/idle/coordination 秒数直接相加。改为三个独立账本字段，说明先换为同单位 work proxy 或货币成本，重叠 elapsed time 不能相加作端到端时延；乘积主要刻画 full-history Attention 的读取压力，不包含全部投影/FFN，窗口/稀疏/recurrent 要换用实际访问量。没有新增实测或版本结论，原 PTE 系数与硬件/模型条件保留。
2. 原标题“共享 Batch 的成本必须按边际贡献归因”过强，与正文明确允许 token、预约等低成本分摊政策冲突。改为“共享 Batch：边际贡献与分摊政策要分开”，保留所有正文和 Shapley 的受限参考位置，不指定唯一公平政策。

## 写后与保全证据

编辑前私有全文快照：`/private/tmp/books-ch70-independent-mrPNxK/70-before.md`。

- 前 SHA256：`8518c466845bca078364842bb7375a41c5feab3b91c93784744cab115b361f52`
- 后 SHA256：`5a150deb523b5c6ef69abfe94d16638260f6fa24143e5593c2a342fc920222eb`
- 555→556 行，Notes 从 L463→464，Notes 17984 bytes 完全相同。
- 完整私有快照 diff 实际读完；保存后实际读回 L117–155、323–350 的改区及双侧。最终“Token交互计数”字词收紧后再次实际读回 L130–148，不只看补丁。
- 60 个标记、51 个 URL 原序相同；20 个围栏对应 10 个完整块，其中 9 块字节不变，仅上面的量纲错误表达式改成分项账本。其他差额仅该解释和标题，全部范围外内容保全。
- 本章无相对 Markdown 文件链接；围栏成对，限定 `git diff --check` 通过；index 与启动时相同，没有 stage/commit/push。

这是完整机制正文的独立语义复核和局部修补，不是所有旧论文再审、部署测量或全书通过。
