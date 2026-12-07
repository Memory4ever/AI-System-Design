# Ch62 第二轮独立语义复核

唯一范围为 `PLATFORM-GATEWAY` 的正文及本收据。启动时完整实读当前 AGENTS、ROADMAP、PROJECT_CONTEXT、LEARNING_PHILOSOPHY、WRITING_GUIDE；State 只取顶部 Books 授权和路由。不继承上一章或旧作者结论，不恢复 Research。

## 实际连续审读与判断

正文按 1–145、146–289 连续读至真正 `## Review notes`（290）；Notes 仅机械保全。相邻 Ch61 的195–209和Ch63的1–44只核 service desired state→外部请求策略→设备 placement 的交接。主线从 Service 的不足，经资源分责、预算/重试、入口状态、观测、学习式路由到跨域权限，内部顺序成立。

逐项核了 API 增量前处理与 KV 不同 owner、WebRTC soft mapping 与密钥硬状态、协议转换与 effect 权限、MCP 目录与 session、队列外部性与完整费用、离线标签与真实收益、oracle 的调用/选择权、顺序测量与一般生成的反馈人口。局部研究没有被扩大为通用生产收益；旧直连/固定路由/显式恢复及 failure 条件保留。不为累积论文段落强行重写所有例子。

具名问题只有第42行：原“双方 reference policy”把 Route→Gateway 附着和跨 namespace backend 引用混为一谈。改为 `parentRefs` 与 listener `allowedRoutes` 的双向关系，再区分目标 namespace 的 `ReferenceGrant`。这解释了路由附着成功为什么不批准任意后端访问，保住下一节 Gateway/EPP/engine 的职责递进。

## Primary 与实际读回

定点实读官方 [Cross-Namespace routing](https://gateway-api.sigs.k8s.io/guides/user-guides/multiple-ns/) 的 Route attachment 与 listener selector，以及 [ReferenceGrant](https://gateway-api.sigs.k8s.io/reference/api-types/referencegrant/) 的目标 namespace 许可和 Route→Gateway 例外。最初旧文档路径返回404，未将其当证据；由官方现入口恢复。未运行集群、未重审所有旧论文/版本，不授 runtime 或全书通过。

完整 snapshot→当前 `diff -u` 已实际读；保存后实际顺读30–60行，包括资源表、完整新段和下一节调度图。另读回90–145与274–289，核授权/重试及本章收束，非只看格式。

## 保全和限定校验

- 私有快照：`/private/tmp/books-ch62-independent-EN8muM/62-before.md`。
- Before SHA：`a961ca719b88ad62c114d211e9aeee01aa0a67f21767ad83a0514333c99a642b`；After SHA：`7fbfd33144b465292a3bf0dd828a711c8b435e24e78abfc4606327f28a879f3b`。
- 369行不变，47617→48120 bytes。仅第42行替换，其余原字节完全相同；Notes12371 bytes逐字相同，35 markers、10围栏及全部原代码/引用保留，27旧URL加2官方来源。无相对Markdown链接待解析。
- 本章 index 与写前快照相同，未stage/commit/push。限定 `git diff --check` 通过。只写本章及本收据，共享进度由root另行更新。

结论仅覆盖本章完整机制正文、这一处许可分责修订及必要交接，不认证所有历史证据或前轮缺失基线。
