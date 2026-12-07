# Ch71 第二轮独立语义复核

## Ownership 与实际连续读界

本次仅负责 `books/part-06-ai-infrastructure/71-multi-tenant.md`（`PLATFORM-MULTI-TENANT`）及本收据。重新完整实读当前 AGENTS、ROADMAP、PROJECT_CONTEXT、LEARNING_PHILOSOPHY、WRITING_GUIDE；State 仅实际读顶部 1–9 行 Books 授权/路由。未继承前章、旧作者或旧审读结论，不读旧收据，不恢复 Research，不子委派，不写共享 State/todo/plan 或 index，不 stage/commit/push。

全文 205 行，机制正文按 1–88、89–159、160–182 连续实际读完，无跳段或截断；真正 `Review notes` 起点 183。183–205 证据尾仅机械保全，不作机制审读。必要邻接实际读 Ch70 的 458–462 小结、Ch72 的 1–44 开篇，核成本归属→租户边界→边界内信任转换的交接；没有扩审其他章。

## 唯一具体问题与最小修补

原 115 行说复用上游 key 时可以“在本地禁用跨 principal 的状态复用，或向上游申请可验证的独立 namespace”。这个二选一把本地和 provider 的 cache owner 混成一个执行域：关闭 gateway 本地复用，不能阻止共享凭据继续落入同一个 provider cache domain。若照此配置，平台可能错误声明跨租户 cache 已隔离。

只替换该一行段落：明确本地开关不足，上游最终每次 cache lookup/write 必须进入实际隔离的 principal domain，或执行可信身份派生的 namespace，retry/fallback/嵌套路径也要保持；不同 key 字符串不自动证明 domain 独立。原有 credential/organization evidence、密钥治理、fragmentation 成本与敏感路由 fallback 全保留，后者明确为已核独立 endpoint、真正 cache owner 关闭复用，否则拒绝敏感路由，不以本地开关代替上游合同。

技术变化定点 primary：实际读取 [KeyPooling v1 §VII-A–C](https://arxiv.org/html/2608.17485v1#S7) 的 guarantee hierarchy、final lookup/write contract 与 gateway/upstream validation，核 namespace 必须最终执行、转发不得丢失，以及不同 credential 仍可能同属 provider organization 的限制；正文新增该来源链接。另打开 [CacheProbe v1](https://arxiv.org/html/2605.30613v1) 的 gateway/shared-credential threat model 确认相邻段背景，未扩审其全部结果或做新 provider 测量。新增合同是隔离要求，不声称所有 provider 目前已提供该 namespace primitive。

## 其余机制独立判断

- 18–73 从租户信任级别、主体和权限开始，可信控制面负责 identity translation，不能以用户可写 label 授权。Control/data/resource/evidence 分层后，Namespace 的 cluster-scoped、外部服务、共享 runtime 与观测缺口都回到同一身份链。
- 75–88 把上限、最低承诺、竞争份额分开，16 GPU、12 上限、4 承诺、8+8 的例子明确是说明性政策；借用回收仍受不可拆 gang 与释放边界约束，不由配额数字自动变成可用容量。
- 89–133 除上述唯一修补外，内容兼容与授权资格分开，cache 字符串与可信 identity 不混代。Admission debt 保留跨请求责任而不取消 work-conserving sharing；VLA 共享 immutable base/兼容 forward，不共享 optimizer、policy version 或私有 rollout，并保留隔离复杂度、tail 与恢复边界。
- 134–159 Noisy neighbor 从 API/网络/存储一路延伸到物理供电域，各有明确 owner 与预算。设备独占不冒充供电故障域独立；OS per-tool domain 传播 tenant/run/call/attempt，却不外推 CPU/memory prototype 已支持任意 GPU/工具和生产安全。
- 160–182 小结回到身份、资源、执行与证据的跨系统一致性，效率优化不反证隔离；不兼容时保留独立 batch/process/GPU。与下一章“租户正确仍须检查数据/代码/工具信任转换”的开篇衔接自然。

本次是完整机制正文的独立语义复核，不是全部旧论文重审、部署验证或 benchmark。

## 快照、完整差额与保存后实际读回

实质编辑前完整私有快照：`/private/tmp/ch71-review-lppdwZ/71-before.md`。

- 修改前 SHA-256：`f69a007a502398ac798e20d1c6b3de1ec3b04c9e35c8ef32ef2267735e9f2a2c`
- 修改后 SHA-256：`3935323d4eb85f4fe005df25fa3d061c85aa91d33b09e019f43820780e52de8a`

完整实际查看私有快照 `diff -u` 及本章 working-tree `git diff`，唯一差额为 115 行替换。保存后实际双侧读回快照/当前 89–133，覆盖 cache 共享风险、provider 身份合同、全部变化、admission responsibility 与 VLA 承接；没有只读补丁。

逐行字节验证除第 115 行外所有行完全相同；Notes 后缀逐字节相同。HTML markers 7、source-family markers 4 原序相同；代码围栏 6 成对，全部 fenced code 内容逐字节相同。原 URL 序列 6 个全部原序保留，新增一个 primary 链接后共 7 个；本章无本地 Markdown 文件链接（0 个）。Git index 仍与运行前快照逐字节相同，已有 staged 修改被保护，本次只形成 unstaged 本章差额与新收据。

Scoped working-tree/cached `git diff --check` 均通过。没有修改共享文件或其他章节。完成后释放 ownership，等待 root 分配。
