# Ch38 第二轮独立语义复核

## 独立上下文与实际读界

- Owner：`TRAIN-PIPELINE-PARALLEL`。仅写目标 `books/part-04-training-system/38-pipeline-parallel.md` 与本收据，未写共享 State/todo、其他章节或 Research；未 stage、commit、push，未另派 agent。
- 换章完整重读 `AGENTS.md`、`ROADMAP.md`、`docs/PROJECT_CONTEXT.md`、`docs/LEARNING_PHILOSOPHY.md`、`docs/WRITING_GUIDE.md`，State 只读顶部 1–9 的当前授权。不继承 Ch35 或既有审阅的论证结论。
- 目标正文实际连续读完原 1–474：1–152、153–246、247–377、378–474；包括全部机制、自检与总结。真正 `Review notes` 原 475、现 477。邻接只读 Ch37 339–369 末尾交接、Ch39 1–43 开头，未据此授邻章完整通过。
- 写后尾部实读 445–479 时意外包含现 477 的 Review notes 标题和现 479 第一条既有 source note；它不作为语义判断或验收依据，未继续读后续 notes，未读取其他 review/作者收据。完整正文结论在此之前已由连续实读形成。

## 推理链与具体问题

基础主线连续：切层先解决 capacity、单 batch 时间线解释空闲；micro-batch 与有效 global batch/loss 分母先于 bubble；纯 forward 计数及异构固定成本模型明确限定条件；GPipe、1F1B 的 activation lifetime 再引入 virtual stage、重算与 split backward 的状态；异步明确转移成本到版本与 optimizer；边界通信、真实 stage cost、共享参数和多维并行后，再讨论恢复与调度合法性。近似深度求解、局部目标被单列为改变精确目标的替代分支，没有伪装成等价普通 PP。

仅修原 218–228 的有界异步节两段（现 218–230）：

- 区分原论文称 mini-batch 的首次准入单元与本章同步 optimizer step 的 `m`；两份准入不是两次更新。
- 补清累积阈值后的提交不先排空全部已 forward 任务，窗口边缘仍可能跨一次参数更新；不能读成重新获得同步同快照。
- 把原“两步上界”纠正为论文声称的“一次参数更新”mismatch 上界，并限定它依赖完整准入、补空隙与累积协议；变化的拓扑/抖动要求重验协议，而非只凭两份准入保证上界。
- 保留多方向依赖、版本身份、额外队列/恢复成本、同步 fallback 与受限实验边界，补明不认证同一 SGD 轨迹。不改其它有效机制，不为增加 diff 改写全章。

### 定点 primary 与有限算术验证

[AMDP exact-v1 §3.1–3.3、Figures 2–5](https://arxiv.org/html/2605.29664v1#S3)：实际读到首次反向前两份准入、mismatch 的更新次数定义、多方向流水与累积阈值；Figure 5 说明下一窗口首部任务仍可前后向跨更新。此处只依据方法正文纠正数量与提交边界，不审计全章旧论文，不把作者收敛推导当独立复现。

只读玩具计算核对未改基础式：`p=4,m=8/32` 的纯 forward bubble 为 `0.272727.../0.085714...`；固定 stage `[10,10,18,10] ms`、8 份任务的 max-plus 时间递推得到 174 ms，等于 `Στ+(m−1)maxτ`。这些仅是文中受限模型的算术检查，不代表训练 schedule、异步合法性或实际集群性能验证。

## 完整快照、实际差额读回与保全

- 写前完整快照 `/private/tmp/ch38-review-x7svb9/38-before.md`；SHA-256 `136b03f682792de254da193c09db926a5ac49752c204097abbb7b370aa4c8c61`。
- 现章 SHA-256 `cfdafe51e41c07b2e3731033b82477f8bb4d2998ba2e47313c8f39debfb2c3da`；525 → 527 行，真正 Notes 475 → 477。
- 已实际完整阅读快照至现稿 `diff -u`（10 行增、8 行减），并分别实读前稿 209–241、现稿 209–243，核前后连接与整个改动节；另实读现稿总结尾部。语义验收不是由脚本或 diff 数量代替。
- Byte 验证：改动自然节之前的全部前缀、该节 source marker 起的全部后缀原样，Review notes 全尾字节相同。没有删除原始公式、数值例子、有效旧分支、论文条件或失败边界。
- 全部 HTML marker 33、source-family marker 26、HTTP(S) URL 32、代码围栏行 34 的序列全部相同。本章无相对 Markdown 链接待检查。
- scoped `git diff --check` 与 `git diff --cached --check` 通过。开始为既有 staged `M `，现 `MM`；只读 `git show :目标` 与写前完整快照逐字节相同，确认 index 仍保留原值，本次差额只在 unstaged。

## 完成边界

全机制正文已独立实读，无正文未读停点。本次仅修有界异步数量/提交合同，未开展全章来源重审或集群实验。Ch38 ownership 释放，等待 root 实际验收与分配。
