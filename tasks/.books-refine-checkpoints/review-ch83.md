# Ch83 第二轮独立语义复核

## 独立上下文与实际读界

- 当前 ROADMAP 唯一 owner 为 `AGENT-MCP`，文件 `books/part-07-agent/83-mcp.md`。启动时完整实际重读当前 AGENTS、ROADMAP、PROJECT_CONTEXT、LEARNING_PHILOSOPHY、WRITING_GUIDE；State 只顶部 Books 授权/路由。不读取旧作者/review 结论，不继承 Ch80 或其他章判断。
- 写前私有完整快照 `/private/tmp/ch83-review-24b6P0/83-before.md`，SHA-256 `cf58cb252acf4c27829eb7cd720f0ca2409423260287d541c1ff93d4fc854cd1`，540 行；初始目标存在 staged 修改，予以保留。
- 连续实际读完原正文 1–455：1–84、85–166、167–242、243–322、323–400、401–455。各批输出完整，无截断欠读。保存后原机制正文对应当前 1–456，真 Review notes 从原 456 移到当前 457；证据尾仅机械保全，不算机制正文审读。
- 必要邻接实际读 Ch82 1726–1729 小结、Ch84 1–25 开篇，仅核连接协议与协作/平台的交接。

## 推理链与必要最小修补

独立检查 M×N 适配成本、Host/Client/Server 分责、data/transport、primitives 与结果双表示、旧 session/新 request 合同、旧部署恢复、调用授权与 server admission、多跳衰减/信息流、MCP 与 A2A 对象及远端任务映射、协议契约分类、SDK/wire/prose 三层、目录发现/描述生命周期、tool program 与 effect 重放边界、跨协议状态组合及 claim/effect receipt。前提、原理、工程费用、旧路径与限制相连；其余有效细节、代码和来源保留，没有为了差额重写。

只修改两处：

1. 原 120–122 / 当前 120–123：原文把 client identity 与 protocol version/client capabilities 并列为每请求必需，且“必需的 server/discover”可能把服务端实现义务读成客户端前置握手。改为版本/能力必需、客户端身份建议；Server 必须实现发现方法，Client 可选择预先调用，不恢复成必先握手。
2. 原 228 / 当前 229：“事件时结果”改为“相关结果”，修正不清楚的编辑性指代，不改变作者结果的有限适用范围。

技术变化只定点实际核对 [MCP 2026-07-28 Specification](https://modelcontextprotocol.io/specification/2026-07-28) 及其 [官方 Key Changes](https://modelcontextprotocol.io/specification/2026-07-28/changelog) Major changes 2–3：客户端身份采用 SHOULD；服务端实现发现采用 MUST；客户端预先调用采用 MAY。这是责任方与规范强度的区别，不改其 stateless/request contract，也不将规范稳定当作 fleet 已迁移。没有扩查全部旧论文/SDK版本。

## 完整差额、真实双侧读回与保全

- 保存后实际输出并完整阅读全文快照到当前的全部 `diff -u`，仅两个 hunk。分别实际读回原 107–150 / 当前 107–151 的完整新旧合同与迁移上下文，以及原 217–230 / 当前 218–231 的授权链/结果边界。
- 精确重放两次唯一文本替换后与当前全文完全相同；这证明两处以外的全部原字节保全，不以行号偏移误报删改。Notes 原 456–540 / 当前 457–541 逐字一致。
- 41 条 HTML markers、26 条 source-family、43 条 URL、16 条围栏逐序一致；8 个代码块逐字一致，围栏成对。
- 4 项 Markdown 本地目标均存在；Ch82 `message-不是-state` 和 Ch81 `resume-的语义必须比有-checkpoint更具体` 两个 fragment 实际对应标题存在。只机械解析证据尾路径，没有读取其旧审阅内容。
- `git show :books/part-07-agent/83-mcp.md` 与初始快照逐字相同，原 staged 内容保全、未 stage。目标章 scoped `git diff --check` 通过，本收据保存后另做限定检查与实际读回。
- 当前全文件 541 行，SHA-256 `e518b6343248afa8bb21c4a98b4a357419c763e294ce304ed1ddad1edc77f254`。

Ch83 全机制正文独立复核完成，释放 ownership 等待分配。只改本章及本独有收据，不写共享 State/todo/index/其他章，不恢复 Research，不 stage/commit/push，不派子 agent，不自动接下一章。
