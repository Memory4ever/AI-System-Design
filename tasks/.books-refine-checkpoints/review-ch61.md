# Ch61 第二轮独立语义复核

## Ownership 与连续读界

本次仅负责 `books/part-06-ai-infrastructure/61-kserve.md`（`PLATFORM-KSERVE`）及本收据。重新完整实读当前 AGENTS、ROADMAP、PROJECT_CONTEXT、LEARNING_PHILOSOPHY、WRITING_GUIDE；State 仅实际读 1–9 行 Books 授权/路由。不继承前章或旧作者/审读结论，不读旧收据，不写共享 State/todo/plan，不恢复 Research，不 stage/commit/push，不再派 agent。

本章机制正文实际按 1–64、65–145、146–209 连续读完，未跳段或依赖截断输出。全文 232 行，真正 `Review notes` 起点 210；210–232 证据尾仅机械保全，不算语义审读。必要邻接实际读 Ch60 的 226–229 小结、Ch62 的 1–43 开篇与入口策略，核有终态训练→持续服务→外部入口的交接；没有扩审其他章。

## 独立语义判断：正文保持原样

未发现需要具体最小修补的概念前置、机制原理或自然衔接缺口，不为差额重写正文。

- 20–64 从“容器运行”不能说明模型身份、兼容性和服务生命周期，引出服务意图、Runtime 模板与底层资源。自动选择模板仍须冻结执行身份；controller 健康、服务可达、行为回归是三层证据，没有让控制面接管 kernel 或逐 token 调度。
- 65–112 的 readiness 链逐步区分挂载、所需字节、模型加载、warmup 与代表性 datapath，允许声明范围内的延迟读取预算而不要求无限预热。Slurm 桥接将作业提交、注册和路由资格拆开。Lazy delivery 没有被写成消灭传输，cache owner 与回收 actuator 也分开；缓存写失败与必要 fetch 失败保留不同语义，水位和索引不是任意并发硬界或全路径健康证明。
- 114–145 的 desired/applied/observed ledger 用 v1/v2 例子解释 generation 身份，单一 Ready 不能跨 revision 推断。显式版本证据不冒充所有 runtime/Gateway/failure path 的统一生产 SLO。终止清理绕开无关 peer 的 terminal 配置错误，并另核 retryable 清理失败；局部 route 修复未被夸大为所有 finalizer 或用户规则都已收敛。
- 146–165 将发布落到 model/runtime revision、同时驻留容量、回滚搬运与协议兼容。多模型图不只是模型清单，字段 join、转换和部分失败有独立 owner；离线 sample identity/分块提交与在线 deadline/cancellation 不能混成一个执行合同，保留同进程小图和持久跑批分支。
- 167–209 没有把 `LLMInferenceService` 写成通用 API 的全面替代，owner 边界清楚。小结与 Ch62 开篇一致：controller 协调可接流量的 revision，Gateway 执行外部请求身份、协议与策略，不越权拥有 token/KV 执行状态。

本次未新增或改动技术断言，没有扩大为全部历史论文、发布版本或产品实现的重新审计，亦未进行运行时/benchmark 验证；结论限于本章完整机制正文与必要交接。

## 私有快照与保全证据

写入前已完整私有快照：`/private/tmp/ch61-review-OLqGjQ/61-before.md`。修改前后 SHA-256 均为：

`3dfd83fc725a6f7680d234772e461b640fe9b1182096da82b48e6124332252eb`

完整实际查看快照 `diff -u` 与本章 working-tree `git diff`，均为空；没有正文改段。仍实际双侧读回快照/当前 114–145（ledger、版本与退出清理）和 185–209（知识树、自检、小结），验证机制和交接。

整章及 `Review notes` 后缀逐字节相同，所有代码、有效细节与范围外内容完整保留。HTML/source-family markers 均 3、URL 序列 12、代码围栏 12，序列与快照相同且围栏成对；唯一相对 Markdown 链接 `../part-07-agent/81-workflow.md` 存在。Git index 仍与快照逐字节一致，本章原有 staged `M ` 未变。

Scoped working-tree/cached `git diff --check` 均通过。本次唯一写入为新增本收据，未写其他章节/共享文件。完成后释放本章 ownership，等待 root 分配。
