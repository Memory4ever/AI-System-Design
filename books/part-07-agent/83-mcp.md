# 第83章 MCP

**Knowledge Tree:** Part VII Agent：从回答问题到执行任务
**Stable Knowledge Node ID:** `AGENT-MCP`
**Legacy Chapter:** Ch79
**Status:** 本版定稿

**Roadmap Intent:** 模型与工具、数据源、上下文之间的标准连接层。

## 本章要回答的问题

MCP 标准化了什么，又没有标准化什么？Host、Client、Server 为什么要分开？接入一个 MCP Server 是否意味着其 tools/resources 已经可信并获得授权？

前一章已经区分角色、消息与协作状态；即使分工明确，各参与者仍可能使用不同的数据接口和工具协议。本章接手的是连接与解释边界：先让双方知道“向谁、用什么格式、在什么生命周期下请求什么”，再检查这些声明能否进入真实执行。协议统一不能倒推出协作策略相同，也不能代替第78章的动作授权。

本章的核心判断是：**MCP 标准化 AI host 与能力提供方之间的发现、消息、生命周期和协商接口；它降低 M×N 集成成本，但不替代 tool semantics、authorization policy、workflow reliability 或 server trust assessment。**

> 版本边界：本章对照 MCP [`2025-11-25` 的会话合同](https://modelcontextprotocol.io/specification/2025-11-25/basic/lifecycle)与 [`2026-07-28` 的逐请求合同](https://modelcontextprotocol.io/specification/2026-07-28)。版本写法固定在这次对照；实际部署仍须核对 SDK 与 server 支持的 revision。

## 为什么需要协议层

若每个 Agent application 为每个 data/tool provider 编写专用 adapter，连接数量近似：

```text
integration_count ≈ applications × capability_providers
```

共同协议把双方约束到稳定 primitives 和 lifecycle，使 host 与 servers 可以相对独立演进。它类似“连接层标准化”，不是把所有业务 API 统一成同一种语义。

例如3个应用各接4个能力提供方，逐对适配要维护12条连接关系；若每个应用和提供方各实现一个公共协议接口，协议侧约为3+4个适配入口。这里减少的是重复的发现、编码与生命周期处理，不是消灭12种实际业务关系：字段含义、权限和错误恢复仍须双方约定，公共协议的版本升级也会带来新的兼容成本。

## Host、Client、Server

MCP 使用 client-host-server architecture：

```text
Host application
├─ MCP Client A ↔ MCP Server A
├─ MCP Client B ↔ MCP Server B
└─ Model / Agent Runtime
```

**Host** 负责用户体验、模型集成、connection permission、consent 与 security policy。

**Client** 代表 Host 与一个 Server 交互，处理 capability negotiation 和协议消息；
是否存在协议级 session 取决于 revision。

**Server** 暴露 focused capabilities，可为 local process 或 remote service。

一个 client-server interaction 不应自动获得其他 servers 的 Context。Host 是 aggregation 与 isolation 边界。

## Data Layer 与 Transport Layer

MCP data layer 基于 JSON-RPC 2.0，包含：

- lifecycle 与 version negotiation；
- capability negotiation；
- requests/responses/notifications；
- server/client primitives；
- progress、cancellation、logging 等 utilities。

Transport 负责 framing 与连接。当前常见：

- `stdio`：同机 child process；
- Streamable HTTP：远程 HTTP，可结合 streaming。

Transport 加密或 OAuth 只回答连接身份的一部分，不证明 tool action 符合当前用户业务授权。

对接历史实现时，先核传输代际，再核协议协商。[2024-11-05](https://modelcontextprotocol.io/specification/2024-11-05/basic/transports#http-with-sse) 的 HTTP+SSE 分开接收服务端消息的 SSE 地址和发送消息的 POST 地址；[2025-03-26](https://modelcontextprotocol.io/specification/2025-03-26/basic/transports#streamable-http) 改为单一 MCP endpoint。客户端要能处理 POST 请求返回 JSON 或 SSE；对同一地址的 GET，服务端可开 SSE，也可用 405 表示不提供常驻流。传输断开不应视为取消业务请求；要取消，应显式发送协议通知。续传是可选的消息恢复能力，不保证工具副作用恰好一次。这些是对应 revision 的契约：传输支持、已协商的能力和实际业务授权仍要分别核对，不能只看 SDK 版本或连接成功。<!-- source-family:SF-2025-MCP-2025-03-26 -->

## Server Primitives

当前规范的 server features：

| Primitive | 主要用途 | 典型控制方 |
| --- | --- | --- |
| Resources | 可读取的 context/data | application/host |
| Prompts | 可复用模板/messages | user/application |
| Tools | 可调用 action/function | model proposes, host executes |

`2025-11-25` 客户端还可暴露 sampling、roots、elicitation 等能力，并以 initialization
声明 capabilities；`2026-07-28` 则把 capability contract 放入 request metadata 与
`server/discover`，并将 Roots、Sampling、Logging 放入 deprecated lifecycle。双方都不应
在未协商时猜测能力存在。

Primitive 类型不是安全等级。Resource 可能泄密，Prompt 可能包含恶意指令，Tool 可能执行任意代码。

当 Resource 承载可交互页面时，还应区分资源可读、页面仍驻留与业务结果已保存。短时页面随隐藏销毁可减少资源占用；长任务编辑器可向特定 Host 显式请求后台保留，但空长轮询不应被当作业务进展无限续期。[ZCode 的固定实现](https://github.com/zai-org/zcode-plugins/commit/d33f6c0ce7b011147410e3141329e2d865ec6a22)用资源 `_meta.ui.backgroundRetention` 声明和仅取得实际任务时回传的 `_meta["zcode/activity"]` 更新活性；这些是 host-specific 扩展，不是 MCP 标准或任意 client 都识别的保证。回收会丢失未保存页面内存，因此驻留许可不等于 durable storage，也不证明工具副作用已提交；无法协商时应保存/重建状态或使用前台简单路径。metadata/contract test 只证明该声明与任务标记，host 回收及跨平台安全另需验证。<!-- source-family:SF-2026-ZCODE-BOUNDED-BACKGROUND-RETENTION -->

### Human-readable 与 Structured Result 不能互相替代

发现接口后，还要确认“结果交给谁消费”。给人看的摘要帮助判断，供程序读取的字段参与后续计算；二者可以表达同一次调用，却不一定包含相同信息。比如摘要只有“找到一行”，下游计算真正需要的可能是这一行的数值、单位和来源。

协议 adapter 常把 tool result 的短摘要当成完整结果，这在 tool 只返回一种表示时足够；当同一响应同时包含
`content` 与 `structuredContent`，摘要中的“找到一行”不等于那一行的字段、类型和 provenance 已送达模型。
adapter 应默认保留两种表示，只有完整文本能解析为与结构化值规范等价的 JSON 时才去重，并把未内联的结构化
payload 纳入同一 spill/recovery 路径。保守保留会增加 context 与重复信息，精确 canonicalization 又有数字表示、
字段顺序和转义边界；因此不能用语义相似或解析后的浮点近似证明等价。只有 schema 明确、单一表示完备时，较轻的
单通道路径仍合理。

<!-- source-family:SF-2026-KIMI-CODE-3654 -->

## Lifecycle 与 Version Contract

在使用 `2025-11-25` 规范及相应 SDK 的部署中，基本 session 流程是：

```text
connect
→ initialize(protocol version, capabilities, implementation info)
→ initialized
→ list/read/get/call operations
→ notifications / progress / cancellation
→ shutdown/close
```

Client 与 Server 必须处理不支持的 version/capability，而不是猜测兼容。Tool/resource identity 还需要 server identity 与 version，否则同名工具在不同 server 上可能有完全不同语义。

### Update 2026-07-29 — 从连接会话到显式请求契约

`2026-07-28` 已成为正式稳定规范。它移除了协议级 session、`Mcp-Session-Id` 和
`initialize` / `initialized` 握手，要求每个请求通过 `_meta` 携带 protocol version 与
client capabilities，并建议携带 client identity。Server 必须实现 `server/discover`，
供 Client 发现支持的版本、capabilities 和 identity；Client 可选择预先调用，
而非必须先完成一次发现握手。跨调用状态不再隐含在连接里，而由 server
创建的显式 handle 作为普通 tool argument 传递。

这不是“无状态 server 不再需要状态”。它把状态的归属从 transport session
移到可命名、可传递、可审计的 application-level object：

```text
2025-11-25: connection/session + initialization
→ 2026-07-28: request metadata + discovery + explicit state handle
→ platform concern: handle identity, expiry, authorization, recovery
```

这一变化降低了长期连接、横向扩缩容和代理转发对协议状态的耦合，同时把
version/capability contract 提到每个请求。代价是每次调用都有元数据开销，
server 必须显式设计 handle 的 ownership、TTL、撤销和幂等性；断开的响应流
会失去 in-flight request，重发时必须使用新的 request ID，也不能把网络失败
误当成工具副作用未提交。对 Agent Platform 而言，这加强了本书既有
边界：MCP 可以协商连接能力，却仍不替代 workflow 的 durable state、重试策略
和 side-effect recovery。

断流后重发与“服务端明确还不能完成”是两种情况。[正式规范的多轮请求](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr)只允许工具调用、资源读取和提示词获取返回 `input_required`。客户端若决定继续，用新的请求 ID 发同一操作；如果服务端请求了补充输入，就先在自己的授权边界内取得输入，再带上对应的 `inputResponses`。若服务端给了 `requestState`，只能原样回传，不能自行解释。新版普通结果标为 `complete`，旧协议响应缺 `resultType` 时也按 `complete` 兼容，不能误入等待输入。这样用额外往返换取不依赖连接的显式续接；协议状态不是业务状态句柄，也不能代替执行授权、重试幂等或副作用验收。

<!-- source-family:SF-2026-MCP-2026-07-28-MRTR -->

`subscriptions/listen`、trace context、cache hints 与移入官方 extension 的 tasks
说明协议正在把长时交互、可观测性和缓存建议从隐式连接行为改写为显式契约。
Roots、Sampling、Logging 和 HTTP+SSE 则进入 feature lifecycle 的 deprecated
阶段。这里的“稳定”只描述 specification revision；它不表示 SDK/server fleet
已经同步迁移。官方 TypeScript SDK 迁移指南仍要求显式 opt-in，旧实现也可能继续
使用 2025-era handshake，因此生产部署必须按目标 SDK 与 server 的实际 revision
做 capability probe、兼容测试和分阶段迁移。

### 兼容旧会话实现时的就绪与恢复

会话已建立，也不代表多个 server 的工具目录同时完整就绪。启动时等待所有连接 settle，使首轮发现基于全部连接尝试的终态，失败的 server 仍不能提供工具；在集合小且首轮必须确认全部能力时很合理，最慢 server 却会阻塞整个首 turn。另一分支在后台建立连接，只为首轮发现提供有界等待，让模型先消费 ready subset。此时缺少工具可能仅表示“这次视图尚未就绪”，不能直接解释为 server 不存在或永久没有该能力；后续发现与连接管理必须分别记录完成条件，部分就绪更不能授予调用权限。

[MiMo-Code 的固定实现](https://github.com/XiaomiMiMo/MiMo-Code/pull/2657)只把 startup Deferred 的等待限制为3秒，其后的 host refresh 仍可能同步建立连接，所以这不是 `tools()` 的端到端3秒 SLO。通常管理访问等待全 settle，`clients(context)` 则可返回捕获的 turn 视图，不能概括成所有 accessor 一律等待。它以视图变化、重试及取消清理的成本换较早开始，localhost 手动释放慢连接的 fixture 只验证子集到后续完整视图，不证明公网时延或完整生命周期无泄漏。首轮必须用齐目录、或后续重发现无法确认时，应保留全 settle 或明确 defer，避免把早期缺项固化成模型的能力判断。<!-- source-family:SF-2026-GITHUB-MIMO-CODE-PR2657 -->

在仍使用旧session式SDK的部署中，还须把“响应流断了”与“能力会话已经失效”分开。[一个固定连接管理实现](https://github.com/MoonshotAI/kimi-code/pull/4283)将SSE重连耗尽作为weak evidence，先以有界ping探测；stdio子进程退出则直接进入失败恢复。首次连接失败时工具从未注册，不能指望只有调用工具才触发的healing补救，因此需要独立的连接恢复入口。新旧连接、探测、关闭及OAuth失效处理按server串行或join，并用attempt身份丢弃旧回调，才不会由迟到失败覆盖新连接。这增加退避等待和生命周期状态；配置/协议/静态凭据错误不应无限重试，需重新授权的连接先停用。该实现只对workspace baseline启用自动恢复，局部HTTP回归不证明任意server可用性；重连成功也不证明先前工具副作用没有提交，动作协调仍回第78章。<!-- source-family:SF-2026-KIMI-CODE-OCT27 -->


## MCP 不等于 Tool Authorization

第 78 章的执行边界仍然成立：

```text
MCP discovery/result
→ host trust policy
→ principal authorization
→ schema + semantic validation
→ consent/approval
→ call
→ result filtering/audit
```

Server 自述的 tool annotations 和 descriptions 不能作为唯一信任依据。Host 应限制 server 可见 roots/data、credentials、network 和 sampling content。

### Gateway 必须显式区分用户与服务身份

设用户只允许读取项目A，而gateway持有可读A、B的服务凭据。gateway能连接B只说明服务账号有能力，不能把B的数据作为该用户请求的合法结果；判断应同时满足用户委托范围和服务执行范围，而不是把其中较大的权限集传给模型。

MCP 或其他 Agent gateway 不能把连接成功当作统一授权。每次调用应同时绑定 user persona、service persona、credential owner、delegation scope、审计主体与 offboarding 生命周期；服务凭据只能代表被授权的服务能力，不能自动继承用户全部权限。身份分层增加凭据管理和撤销复杂度，却让跨工具调用、人员离职与服务替换仍可追责；身份信息不足以授权当前操作时应拒绝；只有另有可核授权的只读操作，才可在该范围内继续。
<!-- source-family: arxiv:2608.10760v1; semantic-body-binding: gateway-user-service-persona-and-credential-ownership -->

无人值守任务没有当前用户可委托时，也不必把同一个高权限服务账号交给所有 Agent。可以由受信运行平台为具体 workload 出具短期身份声明，目标资源的授权服务核对平台与该主体，再按自身策略决定是否签发窄权限 token；平台声明了想要的 scope，不等那个资源已批准。[WAG 草案 `-02`](https://datatracker.ietf.org/doc/html/draft-carleton-workload-authz-grant-02)与[厂商 beta 的连接约定](https://platform.claude.com/docs/en/managed-agents/workload-authorization-grants)给出具体边界：共享目标凭据配置不等共享 Agent 身份，但该 beta 同一 Agent 与凭据下的多个 session 可共用 access token，不能把 session 日志当独立主体。认证之后仍须单独检查动作权限和实际副作用；没有受信 issuer、资源端不支持或兑换失败时，工具不获得权限。固定服务账号在低风险、主体稳定又不需细分撤销时仍较简单，beta 不证明所有 MCP 服务可互操作。<!-- source-family:SF-2026-ANTHROPIC-WAG-BETA -->

协议可连接，不代表 application 已实现安全调用。MCP app 还要分别拥有 configuration、SDK/transport、enable/disable、credential、logging、blocking approval 与 effect commit；使用常见 SDK 或记录调用日志，只能证明连接与观测存在，不能推出执行前有人类监督。Host 负责 principal 与 policy，app/runtime 负责把 approval 放在不可逆 effect 之前，server 只执行收到的已授权调用。

Blocking approval 能缩小误操作，却增加交互延迟、疲劳和无人值守任务的停顿；低风险只读工具可以由 policy 预授权，高风险或跨域写操作在 approval 缺失时必须 fail closed。对公开 GitHub MCPApps 的快照研究只支持 configuration、SDK/client communication、enable/disable、logging 与 blocking approval 这些观察维度经常分离，不代表全部生产生态的采用比例，也不能把 taxonomy 当安全认证；credential 与 effect commit 的责任边界来自本章既有 Host 和执行边界推导，而不是该研究的实证结论。

<!-- source-family:SF-2026-ARXIV-2607-25635 -->

审批发生在调用前，还不保证用户批准的就是下游实际读取的描述：同一metadata中的不可见字符可被显示层省掉，却仍留在序列化字符串里。[受限MCP线缆与显示对照](https://arxiv.org/html/2607.05744v1)只验证指定harness的载荷保留、简单sanitizer和参考render，不证明任意模型会解码服从或所有客户端受影响。Host应把server/tool来源、schema与描述版本、规范化/转义规则及实际送模表示共同绑定到审批；显示不了的内容须显式可见或拒绝，不能把空白视图、合法UTF8或签名有效当作已获同意。定义更新后的重批与原定义的显示忠实是两道检查，单补一个不能替另一个；这是采用该接口所需的host义务，不冒论文已交付完整生产防护。完整载荷比对、显示治理、变更重批及独立调用回归会增加费用与疲劳；表示或来源无法对账时，保固定已验目录、拒绝未知metadata与调用前授权，不由工具名、一次批准或未报关键词批准隐藏指令和真实effect。<!-- source-family:SF-2026-ARXIV-2607-05744 -->

HTTP authorization 解决 client 代表 resource owner 访问 server 的协议流程，但最终 scope design、token storage、confused-deputy defense 与 business authorization 仍由实现负责。Local stdio server 同样是可执行代码，需要 package provenance 和 sandbox。

### Authorization 之前还需要可验证的 Server Admission

在 server 数量少、由同一团队静态安装时，固定 allowlist、TLS endpoint 与 package review 足以建立初始信任；开放 catalog 或第三方 MCP server 动态加入后，连接成功和 OAuth scope 只能证明通信/委托成立，不能证明眼前 server identity、tool set、sensitivity 声明和受审 artifact 与批准对象相同。Host admission plane 应在注册时验证 server identity、tool allowlist、sensitivity metadata、attestation root 与 conformance vector，并把验证结果绑定到 protocol/version；effect-time authorization 仍按 principal、参数和业务 policy 独立执行。

这种两阶段边界把“谁可以加入能力目录”与“谁可以调用某次动作”分开，收益是阻止未知或变更后的 server 仅凭自述进入 trusted path；代价是 key/root 生命周期、revocation、metadata 漂移、false rejection 和生态兼容成本。Attestation root 被攻破、server 更新后未重验或 sensitivity 欠报时，admission 也会给出错误信心。封闭部署可继续使用 pinned package digest 与人工 allowlist；无法验证时回退 sandbox、只读最小能力或拒绝注册。`arXiv:2605.24248v1` 的 §3 与 §5 支持作者 wire format、verification 与受测安全合同，§6 不证明任意 MCP implementation、供应链或 attestation root 都可信，也不替代调用时授权。

<!-- source-family:SF-2026-ARXIV-2605-24248 -->

即使名称、schema与version pin未变，服务端的响应行为仍可能漂移。可在受信准入时保存schema-valid探针的参考输出，使用前比较当前响应，并将绝对偏差与候选间差额分别设门；[这种行为核验分支](https://arxiv.org/html/2610.33633v1)只证明在给定探针分布下与reference可分辨，不是密码学身份或完整工具安全。样本界要求受信reference、随机抽样及足够分离度，“决定且判错”的联合界不等于所有已接受请求的条件风险；有状态前置条件或未覆盖的嵌套参数可令两个实现对全部探针相同，加大预算也无效。探针本身会执行工具，应只用隔离、只读或可重置环境；reference采集、每候选调用、重校准与bank维护均计费，反复暴露同一bank还会给自适应对手学习机会。无法区分时应abstain并回到固定已验包、sandbox或人工核对，不凭一次task success替响应真实性签字，实际调用的授权与effect仍走原gate。<!-- source-family:SF-2026-ARXIV-2610-33633 -->

固定 schema 与静态 adapter 易审计；只有多方确实需要运行时演化词汇时，解释规则自身才成为新的 admission 对象。接收者应持有独立 dialect registry，以 name/content identity 分派和拒绝冲突；安装时检查 core 不可重定义、template dependency 无环与声明资源界限，每次展开仍执行 depth、size、fuel 和 timeout，耗尽即拒绝。安装合法与这次请求可完成是两道门，生成的业务请求随后仍走原 principal/参数/authorization/effect gate，dialect 声明不能给自己授权。

受限规则换来可拒绝的解释过程，却付出表达能力上限、安装/版本/命名冲突和 registry churn 成本。Parser termination 不证明跨实现 semantic agreement、tool backend 正确或调用无副作用，Unicode/编码与 key revocation 仍需独立治理。现有 Lean/Rust 与 M4 微测、fully-connected gossip 是作者有限证据，本章未复跑，并非 MCP 新规范或生产 Agent 安全保证；需递归、聚合或跨消息语义时交应用层，无法核验 dialect 身份/界限时回退静态 adapter 或拒绝未知规则。

<!-- semantic-body-binding:SF-2026-ARXIV-2604-14512 -->

Server admission 解决“谁可以进入能力目录”，跨 Agent delegation 还要解决“权限怎样沿调用链收窄并可被事后
验证”。单一 bearer token 在单 hop、同一信任域里简单有效；经过 MCP、A2A 或代理转发后，转交完整 token 会让
下游获得原 principal 的全部权限，也无法证明中间节点实际委托了什么。更强的链路把短期 session identity 与
可衰减 authorization chain 分开：每个 holder 只能追加限制，最终 invocation 与可选的 holder-signed completion
claim 共同绑定
principal、scope、resource、deadline 与调用上下文。

```text
authenticated principal
→ session identity token
→ attenuable multi-hop delegation chain
→ effect-time authorization for canonical action
→ optional self-reported signed completion block
```

协议证明的是 identity、delegation provenance 与约束没有被中间 holder 放大，不证明 tool 本身安全或结果真实。
签名只证明该 holder 对 completion claim 的作者身份与上下文绑定，不构成独立执行证明，更不等价于 failure
receipt。它增加 key lifecycle、clock/revocation、policy evaluation 和跨实现兼容成本；密钥泄漏、撤销未传播或
self-reported completion 未绑定真实 side effect 时仍会失败。单 hop 内部服务可以继续使用短期 scoped token，
高权限或跨信任域链路则应要求可验证衰减，并由外部 observer、deterministic verifier 或人工确认生成独立 effect
receipt。相关结果只覆盖作者的实现、攻击集和 transport 组合，不能外推为所有
MCP/A2A deployment 的安全证明。<!-- source-family:SF-2026-ARXIV-2603-24775 -->

### 从单工具扫描到组合级 Admission

逐个检查工具描述或在单一工具内扫描明文 payload，在攻击局限于单点污染时仍然合理。新的约束是恶意信息可以拆成 threshold secret shares，分别藏在多个看似无害的工具描述中，只在特定组合、trigger 或 update 后重构；此时单工具结论不能代表组合安全。MCP 控制面因此要持有 tool-set identity、share/trigger 组合风险、server/update version 与 effect-time authorization，并把 group-level admission 置于工具调用之前。论文只在四类多工具场景、主流 LLM 与两个 MCP client 上报告平均攻击成功率超过 90%，不证明任意 client/trigger 都可攻破，也不证明组合防御不可能。组合状态未知或更新后证据失效时应 deny/quarantine，并交给独立 reference monitor 逐次授权；原有单工具扫描仍作为第一层共存。

### Browser Tool 的 Semantic Quarantine 不能早于 Effect-time Gate 提交

Web tool discovery 可以先由无执行权组件检查 metadata/output，再让 privileged executor 调用；这减少恶意描述直接接触高权限路径，却不能让检查结果自动成为 capability。tool identity、registering principal 与 credential 必须绑定，quarantine 只产生 proposal，effect-time authorizer 才能提交。若恶意 tool name 在检查前触发调用，说明 call timing 本身也是协议状态。分层增加 latency 与 false reject；小型静态 catalog 可用较简单 allow-list。`arXiv:2608.24017v1` 的 WebMCP-Phalanx 与适应性攻击只支持作者 browser environment，不证明 semantic filtering 可替代 Ch72 的 reference monitor。

<!-- source-family:SF-2026-ARXIV-2608-24017 -->

### 多 Server 组合把 Permission 变成 Information-flow 问题

单个 MCP server 的 read 或 write 权限都可能合法，但跨 server workflow 可以把一个域的数据写入另一个域。安全对象因此不是独立 tool permission，而是带 principal、server identity 与 taint 的端到端 flow。Canary/taint 需要跨 tool-call edge 保留，并在 effect-time authorizer 前汇合；synthetic canary 和已枚举 server 不能证明完整 non-interference，信息流证据不全时应隔离组合或要求人工授权。

<!-- source-family:SF-2026-ARXIV-2604-27819 -->

### Server Security 需要 Runtime Corpus Audit，不只需要 Spec Scanner

只检查 manifest、schema 与静态配置成本低，却看不到运行中 server 的动态 capability、wrapper、依赖与实际 effect。MCP admission 应组合 spec-level scanner、受限 sandbox invocation、行为/effect observation 与人工 adjudication，并分别报告 coverage 和 false positive；scanner 只能产生风险证据，不能自己扩大或撤销授权。

动态审计更接近真实行为，也可能触发副作用、受环境漂移影响且无法穷举。高风险 server 应使用隔离 principal、只读或模拟 endpoint、预算和 effect receipts；静态审计仍作为所有 server 的廉价基线。公开 server corpus 只支持论文采样时点和攻击分类，不证明生态总体安全率。

<!-- source-family:SF-2026-ARXIV-2607-11086 -->

## Sampling、Elicitation 与递归能力

在 `2025-11-25` implementation 或仍提供相应 extension 的系统中，Server 请求 client
sampling 或用户 elicitation 会反转调用方向并扩大数据流。`2026-07-28` 对 Sampling 的
deprecation 不会让既有部署的信任边界自动消失。Host 仍需要决定：

- 是否允许 sampling；
- 哪个模型与 budget；
- 哪些 Context 可发送；
- Server 可看到哪些结果；
- 是否需要用户 consent；
- recursion/step 限制。

否则一个看似数据 server 可以诱导额外模型调用或收集敏感 prompt。

迁移既有部署时，握手宣告与 Host 实际能处理的请求要分开测。[Python SDK 1.3.0](https://github.com/modelcontextprotocol/python-sdk/blob/v1.3.0/src/mcp/client/session.py#L27-L97) 即使未显式配置 sampling 或 roots 回调，也会装入缺省拒绝处理器；初始化因此仍可宣告相应 capability，到收到请求才返回不支持。这个行为只指该 SDK 确版。分别检查有回调和无回调的行为，并让 Host 单独做业务授权；不能从握手字段推断处理一定能成功或本次已获授权。<!-- source-family:SF-2025-MCP-PYTHON-SDK-1-3-0 -->

## 物理能力不能被压平成同一种 Tool

当 MCP 连接的不是普通软件 API，而是具有时序、噪声、校准和安全包络的异构物理神经设备时，`name + input schema` 不足以表达可执行契约。控制面需要额外声明 capability、观测/执行时钟、精度与漂移、资源占用、校准版本、允许动作和紧急停止路径；调度器才能区分“可调用”与“此刻安全可提交”。统一协议提升发现与组合能力，却不能抹平设备差异，抽象泄漏或 stale calibration 都可能造成物理错误；无法满足 typed contract 时应隔离为人工审批的专用 adapter。[受限证据：arXiv:2605.04256v1]

<!-- source-family:SF-2026-ARXIV-2605-04256 -->

## MCP 与 Workflow/Multi-Agent 的边界

MCP 可以承载 tool/resource connection，却不定义：

- task decomposition；
- agent coordination；
- durable state；
- retry/idempotency；
- approval/compensation；
- task success；
- memory retention。

这些分别由第 77～82 章的信息、工具与执行机制，以及[第 84 章的平台控制](84-agent-platform.md)负责。协议互操作不等于行为互操作。

接收方已声明相应能力且该请求允许任务扩展时，[MCP 2025-11-25 的实验性 Tasks](https://modelcontextprotocol.io/specification/2025-11-25/basic/utilities/tasks)让一次长调用先返回任务身份，再分别轮询状态和取得原调用的最终结果。取结果可阻塞，状态变更通知是可选的，接收方可覆盖请求的保留期，期满后可释放任务及结果。取消成功时，协议对象进入不可逆的 `cancelled`，接收方仍只是尝试停止执行，底层工作甚至可能继续到完成。调用方应分别保存任务身份、观察到的状态与可验收的结果，确认真实副作用再决定是否重试或补偿；请求预算和重放权限仍由实际执行层掌握。该版本的任务扩展不改变下文的 A2A 委派边界。 <!-- source-family:SF-MCP-2025-11-25-TASKS -->

### 从调用能力到委派远端任务

当对端只是读取文档或执行一个明确操作时，tool contract 已足够；若对端拥有自己的规划、工具和长程执行状态，调用方不应假装能通过一个函数返回值控制其内部 workflow。Agent-to-agent 协议因此不是 MCP 的下一代替代品，而是另一层边界：MCP 连接可调用能力，A2A 则交换独立 Agent 的消息、任务状态与产物；远端 Agent 内部仍可使用 MCP。

本节以核验时的 [A2A 1.0 规范](https://a2a-protocol.org/latest/specification/)为接口案例，不把 SDK 或远端服务的版本视为已同步升级。Agent Card 声明接口、protocol version、能力与认证要求，声明本身不构成能力质量或业务授权证明。简单交互可以只返回 `Message`，需要跟踪的工作才形成 `Task`；`contextId` 关联交互上下文，task ID 标识具体工作，`Artifact` 承载产物而不是状态消息。等待补充输入或认证是可继续的中断状态，不应当作失败；完成、失败、取消或拒绝等终态也不能混成一个“HTTP 成功”。[任务生命周期说明](https://a2a-protocol.org/latest/topics/life-of-a-task/)保留了这些区别。

工单 T-42 的两条路径有不同交付：Host 若只要读某份资料，可以从 MCP Server 读取有权访问的资源，或调用已声明的检索工具，再由本地工作流判断来源、版本和适用范围。若需要远端核验者自行比对几个版本，并跨等待返回证据包，则可把“核实现行条款”委派为 A2A 任务。假如对端报告 `completed`，本地仍须检查收到的产物是否完整、来源是否可复核，再决定是否接纳这份核验证据。两条路径都不包含工单写权限，也都不产生工单已更新的回执。

跨 Agent 消息还需选择保留原生模态还是传递转码摘要。接收接口已声明可消费音频或图像时，保留原载荷能避免先把声音、空间细节压成文字；文本路径在载荷预算紧、接收方只需要摘要或原媒体不可授权时仍合理。路由声明、实际 decoder 与最终决策消费者分别验收：中间 Agent 收到原始媒体不证明末端已经读取或正确使用其中的信息，转码文本也只是派生视图，须保留原内容、转换和接收接口身份。<!-- source-family:SF-2026-ARXIV-2604-12213 -->

[MMA2A 的有限配对实验](https://arxiv.org/html/2604.12213v1)利用既有 A2A 载荷与能力声明，没有新增协议 schema；同底模的原生与文本路由在建议动作标签上有差额，换成关键词决策后差额消失，但这不是所有任务都必须采用原生模态的定理，也未验真实业务副作用。原生处理增加模型调用延迟与敏感媒体暴露，局部路由成功仍可能导致过度动作；因此任务质量、转换损失、完整调用费用和权限分验。消费者不会使用额外信号、文本已足够或预算/授权不合格时，保留文本接口、显式转码限制与独立行为检查，不从“可接收此模态”批准正确性或安全。下面的 runtime 映射继续保存对象关联与状态，委派策略与最终提交仍分别由第82章和第81章负责，而不是路由器。

要判断差额出在哪里，可以让两条路传同一张工单截图。图中两行的编号相近，只有第二行带“已撤销”的标记。若转写只保留“有一行已撤销”，末端就无从知道标记属于哪一行；接收原图的成员也只有在辨认并传回正确绑定时才有帮助。反过来，若最终动作只检查有没有出现“已撤销”这个标记，两条路就可能给出相同结果。此时差额消失是因为决策规则根本没问行号，不足以说明转写没有丢信息。

协议对象进入本地持久执行时，还需要显式映射。下面是本书的 runtime 接口要求，不是 A2A 已替应用实现的保证：

| 远端可见对象或事件 | 本地应保存的关联 | 不能据此推断 |
| --- | --- | --- |
| Agent Card 与所选接口 | 对端身份、接口/协议版本、授权范围 | 可发现即可信，或可继承调用方全部权限 |
| Message 与 Task | 本地 run/node/attempt 到对端 task/context 的映射 | 同一个 context 就是同一个任务或共享内存权限 |
| Task 状态更新 | 可复核的 observed remote state 与本地等待状态 | 对端完成即本地目标验收通过 |
| Artifact 或产物分块 | 对端 + task + artifact identity、完整性与验证结果 | 一段文本或最后一个分块已经证明业务成功 |
| 断连、超时或取消请求 | 未决 outcome、后续查询与 effect reconciliation | 网络失败代表未执行，取消代表已回滚 |

Streaming 和 push notification 必须先核对对端声明的 capability，不能默认存在；不支持时可在预算内查询任务状态。A2A 的 Send Message 幂等性是可选保证，单有 `messageId` 不足以证明重发不会重复工作。已知 task ID 时，应先恢复观察和对账；首次提交结果不明、又没有对端明确的去重契约时，不能盲目重发带副作用的委派。产物读取、通知去重和状态恢复增加存储与协调成本，短小无状态调用继续保留原 tool 路径。

换成另一次明确获准写入的委派。远端任务显示已取消，稍后却收到一条“成功”。先查成功指什么：消息已送达，只能更新传输记录；工单服务确认原操作已提交，才更新业务结果。写入可能早于取消，回执却晚到，两条记录并不矛盾。若回执无法绑定同一操作，保留未决并阻止重发；若读权也已撤销，转交另有权限的一方核验。

当远端需要原生工具链直接操作多文件环境时，还可把委派对象扩展为临时workspace投影，而不是把目录内容反复序列化进消息。先协商task、资源路径、read-only/read-write与TTL，再把绝对到期和transport handle绑定到delegation identity；control消息只管理生命周期，live mount、archive、object storage或Git adapter各自承担数据访问与回传。任务状态、传输可用与产物验收仍是不同对象，不能从START或DONE推出文件effect安全或目标已完成。<!-- source-family:SF-2026-ARXIV-2602-20493 -->

[有限协议原型](https://arxiv.org/html/2602.20493v1#S4.SS2)还暴露effect时点差异：snapshot transport可先staged再申请本地采用，live同步则文件操作已回写，不能靠事后review补出同一道提交门。应按transport能力选择隔离副本/只读或明确事前授权，并保存lease、快照identity、失败和清理回执；投影、状态恢复与detach/release均需预算。细粒度ACL/审计和多方冲突处理在原型中仍未闭合；权限、同步或恢复不能确认时回退原消息/只读artifact交换，由Ch81继续负责重试、补偿与最终提交，不把临时mount当隔离保证。

加密会话还不能自动限制一次委派能发送多少任务消息：用户可以签署绑定session的hash-chain终值，每发送一个task-msg消耗一个可验证前像，再以Merkle根承诺多个子session的预算分配；发现服务核联系ACL，接收端另核消息顺序与时钟预算。这把传输认证、联系授权和可核销额度分开，不让新连接重置同一session总额。[受限协议设计](https://arxiv.org/html/2605.06933v1)依赖受信用户软件/密钥状态、CA、同步时钟、可用provider及至少一诚实执行端，不能约束双方恶意、证明消息内容安全或防DoS。签名预计算、证明、状态与每次验收仍付费，one-to-many还需显式分配而非复制总额度；身份、时钟或余额不能确认时拒绝该session并回到显式小额度/本地许可，不以PQ-TLS成功替业务授权或最终effect验收签字。<!-- source-family:SF-2026-ARXIV-2605-06933 -->

因此，本章只拥有连接与对象映射；是否委派、交付什么证据归 [Ch82 Multi-Agent](82-multi-agent.md#message-不是-state)，[Ch81 Workflow](81-workflow.md#resume-的语义必须比有-checkpoint更具体)负责核验批准、安排重试或补偿，并根据业务端的证据提交本地终态。远端 task 的终态是输入证据，不是可以越过本地 policy 与验收的命令。

## 协议比较必须拆开五类契约

用 transport 或产品名称给 Agent protocol 分类，会把不同层的问题混在一起。[协议分类研究 §5.2](https://arxiv.org/html/2606.19135v1)提供了五个比较维度：通信对象（counterparty）、载荷（payload）、交互是否保留状态（interaction state）、发现机制（discovery mechanism）和消息结构可调整的程度（schema flexibility）。落实到接口，还要沿请求、流式返回和回调检查状态怎样推进，核对双方能否按同一份 schema 解释数据与错误。认证、交付、顺序、背压和副作用语义仍需分别约定，不能从“同属一种协议”推导互操作。

把这五个维度用到 T-42，本书还要区分接口和执行责任。协议适配器负责五维映射与版本协商，会话和运行时负责交付、顺序与背压。策略层决定**是否允许提交**；即使授权通过，工单也可能因版本冲突而拒绝更新。**是否已经提交**，要由实际执行写入的工单系统按原操作号确认。

在单进程 Agent 中，配置、连接和动作执行往往由同一应用持有，这种实现简单且便于排障。嵌入 IDE 或接入外部客户端后，则应分别确认配置来源、MCP 连接执行者与动作执行者。客户端传来 URL、headers 或 stdio command，只说明配置从哪里来，不证明连接或工具调用已转移到客户端；保留同一个 tool name/schema 而更换 backend，也只保留参数接口，不保证工作环境、权限和生命周期等价。

评估把同一能力从 shell 换到 MCP 时，也要把配置归属与实际执行归属分开：固定模型、运行框架、任务和可用能力，记录每次真正走过的调用路径；混用、不调用与失败分别入账，最终完成以外部可核的状态为准，不以 Agent 自报或“已分配给 MCP”归类。[一项受限配对](https://arxiv.org/pdf/2608.08654v1)中，同一框架下成本比可朝两方向变化，重复仅覆盖本地模型，成功率相近也可有不同的失败费用。这支持按实际路径、完成与成本建对照，不是 MCP 或 CLI 的固有价格结论。完整记录、失败运行、重复与状态终验都计费；不能核对实际调用或同等任务时，保留已验收路径与分项报账，不按协议名称批准迁移。 <!-- source-family:SF-2026-ARXIV-2608-08654 -->

同一 Session 内改变 MCP 选择，还要把 requested settings、实际连接与 catalog 投影分开版本化：保留原 AgentDefinition、Skills 和审批 policy，显式配置命令只推进 Session-local revision，并沿原 Runtime 对账。[Qwen Code 的固定管理合同](https://github.com/QwenLM/qwen-code/blob/4ee2bb4e4744c2f688401eb4f00cf5791bd1e9eb/docs/design/2026-10-22-managed-session-mcp-management.md)要求 restart 先取得旧连接 release receipt，再取得新 configuration receipt；refresh catalog 不能代替这两项证据。unknown 原命令保留 identity、阻塞冲突变更，read-only 管理查询也不应隐式唤醒 cold Session。额外 revision、receipt 和 owner 绑定增加维护成本；简单固定目录仍可保留，无法核对原操作时拒绝变更，而不是在另一 daemon 或 Runtime 重做。该合同不证明任意客户端、执行环境或已在途 tool 的安全热切换。<!-- source-family:SF-2026-QWEN-CODE-MCP-MANAGEMENT -->

[Kimi CLI 0.68 的固定实现](https://github.com/MoonshotAI/kimi-cli/tree/d5ae5b809d19086db2d823ca6f1997bd68c3db2d/src/kimi_cli/acp)展示了这两条不同路径：ACP 客户端提供的 MCP 配置由 CLI 转换并建立 FastMCP 连接；Shell 则只在 local 模式、客户端声明 terminal 能力时改由客户端终端执行，执行前仍请求原 runtime approval。委托执行增加了 session/terminal handle 关联、输出截断、超时和清理责任；timeout 中显式 kill 与 finally 中 release 不是同一件事，取消后释放 handle 也不能自动证明进程已停止。无法确认执行状态时应走第81章的恢复/协调路径，而不是仅凭客户端能力声明重复提交。该静态实现只支持所述分支，不证明任意客户端的隔离、终止或生产可靠性；协议版本、执行环境或 backend 改变后仍须重新验证。<!-- source-family:SF-2025-MOONSHOT-KIMI-CLI-0-68 -->

这套 taxonomy 适合定位缺失契约，却不是新标准。实际接入仍需逐协议验证版本协商、session/handle 生命周期、失败重试和授权边界；映射不完整时应使用 adapter 或拒绝连接，而不是猜测相等语义。

<!-- semantic-body-binding:SF-2026-ARXIV-2606.19135 -->

<!-- semantic-body-binding:SF-2026-ARXIV-2605-22733:start -->
分别手写 HTTP/SSE/OpenAPI 与 MCP 适配器，在接口很少时最透明；规模扩大后，两套参数、返回值和错误 schema 容易漂移。[HarnessAPI 的做法](https://arxiv.org/html/2605.22733v1)是以同一 typed skill definition 生成两类 adapter，让 schema identity 共享唯一来源。生成层只拥有类型与接口一致性，transport runtime 仍拥有 streaming、cancellation 和 lifecycle，执行前仍须按策略核验授权。两种接口即使返回同样格式的结果，也要核对业务端的提交证据，不能从类型一致推出动作已经生效。

共享生成器减少 boilerplate，却增加 generator revision、最低公分母抽象和 transport 特性泄漏风险。exact-v1 只验证作者框架的 boilerplate、feature parity 与有限 compatibility，不证明生产授权或完整生命周期语义。某一 transport 的 streaming、capability 或 failure contract 无法安全表达时，应保留独立 adapter，并用 contract tests 和 schema diff 防漂移，而不是强制共用实现。
<!-- semantic-body-binding:SF-2026-ARXIV-2605-22733:end -->

类型定义来自同一源，也不证明SDK保住原始wire约束：parse后对象总有某字段，可能只是default填充，而原协议要求发送方显式提供；基础类型仍在，也可能丢了range/format。结构约束还应与prose里的能力、角色和生命周期义务分责，合法JSON本身不能证明合法交互。以2025-11-25规范和固定旧Python/TypeScript SDK的[受限诊断](https://arxiv.org/html/2611.03662v1)为例，schema与typedmodel的逐约束比较、prose到有限函数slice的LLM判断都只产生候选；必须核责任方、合法前置状态和完整执行上下文，不能把投票或局部“没看到guard”当finding。

同一候选在局部slice像遗漏，真实endpoint却可能由outer session拦截；反过来，endpoint的标准正向场景全过也不证明共享SDK对负例逐约束合规。这两层oracle互补，不是黑盒原理上无法发现问题或某工具全面胜出。原wire、parse后状态、SDKrevision与应用外层validation应分别保witness，区分confirmed/rejected/unverified；旧SDK观察不迁移为新request协议或所有server现状。约束对齐、完整调用核验、隔离动态裁决与endpoint回归均付费；缺slice、无法建立合法前置条件或未证下游危害时保Unknown、独立validation与原兼容测试，不把accepted格式值或可达lookup升级成真实授权绕过和生态漏洞率。<!-- source-family:SF-2026-ARXIV-2611-03662 -->

## Tool Catalog 扩大后，Discovery 与 Execution 必须分离

把所有 tool schemas 在会话开始时注入 Context，目录小且稳定时最简单；当一个 gateway 聚合数百个 servers、数千个 tools 后，它会同时消耗上下文、放大 selection noise，并让用户无法知道能力位于哪个 server。Prompt caching 只能减少重复 prefill，不能释放逻辑 context，也不能改善 discoverability。

一种可扩展分支是只暴露 discovery 与 execution 两个 meta-tools：

```text
user-scoped catalog
→ hybrid sparse/dense tool search
→ return top-k schemas + server identity + provenance
→ model proposes exact discovered tool
→ gateway rechecks authorization and routes execution
```

Catalog/index owner 负责 schema version、refresh 与 deletion ordering；authorization filter 必须在 retrieval 前后都守住 tenant scope；executor 只接受 discovery 返回的精确 identity，不能让模型猜 tool/server 名。Search confidence 也不是授权，低 recall、描述质量差、index staleness 和 workflow-step confusion 都可能让正确工具缺席。

全量注入在工具少、context 富余或 discovery 服务不可用时仍是清晰 fallback。Selective discovery 用额外检索 latency、index lifecycle、embedding dependency 与 observability 换 context 容量；生产 claim 必须绑定 catalog size、query set、top-k、latency 分布、fallback rate 与 client revisions，不能把单个企业目录的 token reduction 写成 MCP 协议常数。

跨组织发现还须单列名字解析之后的依赖：endpoint、capability、协议与证书绑定若分散在不同registry，少一次主查询并不等完成整条发现链。一个[DNS条件预算算例](https://arxiv.org/html/2606.02314v1#S4)用API endpoint和静态MCP tool名称近似metadata，提示应把内容、签名、证书关联和后续lookup一起预算；独立P90相乘不是联合分位数，少数可解析server也不代表全生态。字节能装入UDP不证明实际wire完整、毫秒SLO、可信agent或业务授权，签名/格式与额外registry变化都须重测。解析、验证、刷新和fallback均计费；元数据不完整、包预算不足或依赖不可用时，保留显式registry/HTTPS发现及已批准端点，不让名字可解析替执行权限签字。<!-- source-family:SF-2026-ARXIV-2606-02314 -->

### Tool Availability 本身会改变模型控制流

Host 把工具加入可调用集合，并不是中性的接口扩展：即使 instruction 已内嵌足够数据，模型也可能因工具存在而优先调用它。工具目录、placement 与 availability 因而属于实验和运行时 identity，必须用 matched no-tool control 区分“需要外部信息”与“被接口诱导调用”；首次调用率不等于最终任务正确或 effect 合法。更丰富工具提高能力覆盖，却增加无谓调用、成本与授权面；低风险、证据已在 Context 中的任务可禁用工具或要求明确 trigger，所有外部 effect 仍由 host policy 与 receipt 验收。

<!-- source-family: arxiv:2608.08467v1; daily-trace: papers/2026/08/11/README.md; semantic-body-binding: tool-availability-changes-model-control-flow -->

### Tool Description 是可执行的 Discovery Interface

工具少、名称唯一且操作者熟悉目录时，description 只是帮助文本；一旦模型根据自然语言 description 决定是否发现和调用工具，遗漏用途、参数约束、前置条件、side effect 或相近工具差异就会直接改变控制流。Catalog owner 应把 description、input schema、server/tool identity 与版本视为同一发布 artifact，并在 admission 时执行 smell lint、schema 一致性检查以及冻结 query set 上的 selection-effect test；retriever 只返回候选，authorization 与 executor 仍在 effect time 复核权限和精确 identity。

更完整的描述能提高可发现性，却消耗 context、暴露能力信息，也可能被关键词堆砌或 prompt injection 操纵；lint 通过只说明已知缺陷未出现，不证明工具正确或安全。目录很小或描述质量不足时，可以回退 allowlisted full schema 与人工选择；任何 description 更新都应使 discovery evidence 失效并重测，而不能沿用旧命中率。

能力目录还可以用实际执行结果校准，而不只相信card文字：先从agent文档构造任务query，对候选执行，再把任务反馈作为检索/重排标签。这样的标签绑定任务、agent接口版本、工具权限与评判器，不是publisher声称的通用能力；只从文档生成query又会留下目录之外需求的盲区。[AgentSearch的受限对照](https://arxiv.org/html/2604.22436v1)还筛掉全成功和全失败样本，对成功却未在文档中声明对应能力的候选打折只是标注先验，不是可靠性真值。给定候选集上的oracle重排上界不等端到端召回，多子任务各找到一个可用agent也不证明已协作完成。执行探测、弱label生成、评价、刷新与在线检索均计费；接口变化、标签或召回失配时，保留原card/allowlisted目录、受预算的真实能力probe和人工选择，调用时权限与effect验收仍独立，不由检索排名批准可执行或可信。<!-- source-family:SF-2026-ARXIV-2604-22436 -->

把检索和重排拆开测。假设十项任务都存在合格服务，第一阶段却只在六项任务的候选中找到了至少一个。即使有个知道每次执行结果的理想重排器，也至多为这六项选对；若实际只选对四项，余下两项才有机会单靠重排救回。若只保留候选中既有成功又有失败的题，适合检查模型会不会在有选择时挑对，却把那四次全落空从分母中抹去了。目录覆盖、候选召回和给定候选的选择质量因而要各留一份计数。

<!-- SF-2026-ARXIV-2602-18914 -->

工具publisher提供schema与能力说明，在目录较小且受信时可直接供选择；多server目录中则可把真正用于检索的描述作为operator另行维护的artifact。Operator将server/tool身份、自己审定的summary、schema hash和生成版本签入card，index只从该版本文本派生embedding；签名认证“谁批准了这份文本”，不认证工具实现安全或描述为真。Publisher文字仍可能通过生成器hint影响新描述，向量与card又是不同对象，不能把不复制原copy、签名有效或可重建index当作无污染/正确排名证明。

[受限federated discovery机制](https://arxiv.org/html/2609.30293v1)先用server centroid选域，再在选中域中选tool；后一层再精细也补不回第一层漏掉的server。少量top-k只降低披露给Agent的context，并不使全检索计算变O(k)。局部更新为更丰富的LLM描述可能使未更新域的召回反退，所以description/schema/embedding/candidate域须在同catalog queryset上共同重测，而非仅看新card各自文本不同。离线cluster/margin和签名验证都有成本，heuristic风险标签不是安全准入；单operator/stdio小样本不证明跨组织PKI或业务SLO。域选择、生成描述或派生身份失配时展开更宽候选、回退allowlisted full schema/人工选择，effect-time授权仍独立执行。<!-- source-family:SF-2026-ARXIV-2609-30293 -->


## 从静态 Endpoint 到受限 Tool Program

单步 endpoint 在副作用边界清楚、调用链短时最容易授权和重试；复杂服务若要求 Agent 往返选择多个 endpoint，会把中间数据不断带回模型，也让 partially committed effects、顺序与补偿散落在自然语言控制流里。把多步意图表达成可组合 program，可以让服务端一次看到依赖、effect type 与资源上界，但这不等于允许模型提交任意代码。

<!-- semantic-body-binding:SF-2026-ARXIV-2606-19992:start -->
Host/Agent只提出program；受信服务端检查type/effect、sandbox与budget，不能由生成程序自报READ/WRITE决定权限。一条[受限重放协议](https://arxiv.org/html/2606.19992v1#S3)在同一intent内记录已经完成的有序WRITE，重执行遇到最早尚未匹配的同endpoint/args时复用结果，而READ重做；repair若改变已提交WRITE前缀的参数或相对次序，就不能沿用该history。其at-most-once结论只覆盖已完成且已入日志的dynamic call，先Emit后append没有解决外部提交与本地日志之间崩溃、超时未知结果的原子性；不能升级为整个workflow的exactly-once transaction。Snapshot、continuation与补偿仍是平台另外实现和验收的恢复需求，fallback也不会撤销已发生的外部effect。Program合成/编译、未选候选与RTT画像全计费，受测低RTT下逐步调用仍可更快；无可靠effect日志、endpoint幂等支持或结果未知时，保留诊断、显式单步调用与人工确认，不盲目重放。
<!-- semantic-body-binding:SF-2026-ARXIV-2606-19992:end -->

该分支减少模型往返和 Context 搬运，却增加验证器复杂度、组合状态空间、资源耗尽与代码注入面；静态分析也不能证明外部服务语义正确。调用很少、权限敏感、补偿不完备或 broker 无法给出确定资源界限时，显式单步调用仍是更安全的基线。MCP 可以运输 program/schema 与结果，但 program 的业务语义和 effect authority 仍由服务与平台拥有。

## 跨协议组合需要检查状态转换，而不只是字段兼容

字段能翻译，只解决消息可解析；如果MCP返回的外部文本经过bridge变成远端Agent的任务输入，原先属于“数据”的内容可能在下一跳被误当成授权。组合验证因而要同时表示各协议的状态、桥接动作以及桥能读取和行使的能力，检查一次转换是否越过既有权限边界。

沿用远端核验的例子，把桥接前的状态写成“已读取资料、未获写入批准”。转发资料可以让远端任务变为“待核验”，却不能把本地工单变为“可写”。即使对端后来返回了格式完整的核验产物，本地也只多了一份候选证据。测试时要同时检查消息能否解析，以及每次转换后本地的写入资格是否仍未改变；仅把字段翻译前后的值逐一比对，会漏掉后一个错误。

<!-- semantic-body-binding:SF-2026-ARXIV-2606-28690:start -->
把每个 agent protocol lowering 为带 source/type evidence 的有限状态 IR，先做 pairwise composition 与 trace replay，再把 counterexample 编译成可执行回归；未知组合保持隔离。

[AgentThread的方法](https://arxiv.org/html/2606.28690v1#S4)把原始条款、状态转换和责任分别关联起来：先接受有来源的IR，再作有界模型检查；只有存在可执行映射的反例才通过adapter在SDK上重放。模型反例不自动等于实现缺陷，缺少强制条款也不能冒充违反标准。模型抽象、bridge范围及人工adapter都可能遗漏真实路径；因此这种验证补充而不替代部署测试与调用时授权，不对未建模组合提供普遍安全证明。
<!-- semantic-body-binding:SF-2026-ARXIV-2606-28690:end -->

## Observability

前面区分了连接、发现、授权、执行和远端任务；观测也必须能沿这些边界还原同一次操作。request ID用来关联消息，task/handle用来跟踪应用对象，effect receipt用来说明实际发生的动作，三者不能互相代替。先保存这条关联链，再判断某个输出是否足以触发后续行动。

### Consequential Output 必须携带可独立验证的 Claim Receipt

协议只保证消息格式与传输，不保证工具输出真实。对会触发外部行动的 response，host 应要求 claim、来源、验证方法与结果组成 receipt，再由独立 verifier 决定是否提交；收益是把事实 authority 从生成文本移出，代价是额外调用、延迟和 verifier 缺口。低风险只读调用可降级记录而非阻塞。<!-- source-family:SF-2026-ARXIV-2605-20312 --> exact-v1 §2–3 支持其 claim protocol，§5–6 的 pilot/properties 与 §8 不证明开放 MCP 生态已安全。

Receipt也须区分可信attester证明了什么、接收方要求什么，以及是否真的授权本次effect。[PCM0.1的受限接口](https://arxiv.org/html/2610.39109v1#S3)由独立signer/executor/observer出日志证据，agent不能用自己的声明自证；typed claims和strict required-claim schema采用三值结果，transport签名只验消息身份，匹配attested event也不等世界当前为真。批准链还须绑定request/decision与实际intent，typed caveat逐字段保守收窄，不因同参数便允许任意重复；测试命令grammar亦不保证非vacuous suite。Bounded replay floor只提供所配置key/agent的accept-at-most-once，不是effect exactly-once，参考实现per-process，replica另需一致路由/共享状态。作者构造消息/同机spec-model比较仍有十个stale误接纳与两项404诚实拒绝，不能用部分scope零误报批准freshness；0.2后续格式/收紧是未来，A2A转发仍draft非已验MCP默认能力。全部checkpoint生产/crypto信任、bytes/隐私披露/日志存储与clock费用计入，缺可信signer、freshness或授权链时保Unknown/拒绝、原typed policy和独立执行器，不从Merkle、验签或毫秒验证批准普遍安全。<!-- source-family:SF-2026-ARXIV-2610-39109 -->

Trace 应跨：

```text
Agent workflow
→ Host
→ MCP Client
→ MCP Server
→ downstream API
```

记录 server/tool/resource identity、latency、result size、policy decision、error/cancel，同时默认排除 credentials 和敏感 content。MCP 版本、capabilities 和 server trust level 也应进入 evidence。


## 本章在知识树中的位置

MCP 与 A2A 说明了能力和远端任务怎样接入同一条链，却不负责链上所有对象的治理。工单例还缺最后一层：如何跨运行关联身份、策略、证据、成本与真实结果，以及如何安全换版。[最后一章 Agent Platform](84-agent-platform.md)在 Part VI 的平台基座上接手这些责任。

## 从机制演进到系统设计

MCP 把工具和资源发现标准化后，新的压力从“能否连接”转向“组合后是否仍满足身份、权限和数据约束”。单个 server/schema 通过检查不代表工具链安全；host需要对来源、capability、Data Facts、side-effect class 和跨 server 组合做 admission。

统一协议降低集成成本，却扩大 supply-chain、confused-deputy 和组合权限风险。协议层只传递声明与结构，Platform/Security 才拥有信任和执行决策；缺少 provenance、版本或可撤销性时，应限制为只读、隔离会话或拒绝连接。专用直连接口在边界更窄时仍可共存。

## 自检问题

1. MCP 如何降低 M×N 集成成本？
2. Host、Client、Server 分别拥有什么职责？
3. Resources、Prompts、Tools 为什么不是安全等级？
4. Capability negotiation 解决什么问题？
5. MCP authorization 为什么不等于业务授权？
6. Legacy sampling 或同类 extension 为什么扩大信任边界？
7. MCP 为什么不能替代 Workflow？
8. 远端 Task 完成、产物接收和本地 Workflow 提交为什么是三个不同状态？


## 小结

MCP 提供可演进的连接协议，让 AI host 以统一方式发现和调用外部能力。它标准化接口，不授予信任。最后一章讨论平台如何在这些连接之上治理完整 Agent lifecycle。

## Review notes

- `SF-2026-ARXIV-2608-08654` — Daily 2026-08-12 补窗 08-11，exact v1。§2、§4、§7–8；仅受测实际调用、终态验证、失败预算与重复分开；任务和重复覆盖有限，不采用协议成本排名。见[日报证据](../../papers/2026/08/12/README.md#4-证据与知识整合)；未核实现或复现，2026-11-21 由父任务独立审阅者实读正文、相邻交接与本注，写后通过。

- `SF-2026-ARXIV-2610-39109` — Daily2026-10-31/Oct30，2+2+2=6；root R59实际读exact-v1采用核心/评价/直接反侧，currentnotice/Fri30及当窗v1核；作者复用有效必要，仅actualowner具体差额深入。正文保权限/数值/人口与全费，不授通用安全、完整实现或生产SLO；未核代码/复现。root窄授后真实SAVE，作者完整新增/直接双侧/本人note自读后一次actualPOST，不预完成。 最终层：root实际POST已通过；上述SAVE时待POST文案仅历史过程，日级以2026-10-31 REVIEW为准。

- `SF-2026-ARXIV-2606-19992` — Jun20补Jun19；v1 §2–4/Alg1/Prop3.1、A.1–3/B.2–4/C必要见独核§144，原2+2+2=6，旧采用依赖深入。只受限程序/有序WRITE replay条件；保Emit→append非原子、READ重读/repair-prefix、低RTT反侧与完整build费用，不授snapshot/补偿已实现或全workflow exactly-once。未核代码/复现，PRE/SAVE/POST以后到为准。

- `SF-2026-ARXIV-2610-33633` — `live1028_china`，Daily2026-10-28/Oct27首公告，2+2+2=6，安全受影响域深入；[exact-v1](https://arxiv.org/html/2610.33633v1)§3/Alg1/§4、§5.1–5.5/6与AppP817–868必要域，唯一reader已独核相关域及actual owner/整段PRE。仅trusted behavioral reference的可分辨域，不采用.956强制选择为安全率、joint界为conditional风险、CPU/GPU时间混比或生态malice率。保两零margin工具、固定bank暴露、16任务/同源agent-judge、135111 probe调用与setup额外成本；未运行artifact或复现。实际SAVE/POST见本日ARXIV_AGENT/REVIEW，不由本注预签。

- `SF-2026-KIMI-CODE-OCT27` — `live1028_china`，同家族Oct27实施事件[#4283](https://github.com/MoonshotAI/kimi-code/pull/4283)，精确`4be3f0b741e13677f441c84eee40795ccc1df1db`；2+2+2=6。仅旧session式SDK weak/hard活性、operation/attempt隔离；manager389–448/580–752及HTTP healthy/dead弱证据测试1288–1418已读。退避名义基值/上限带0.5–1倍jitter，workspace-only、不授任意重试安全/生产可用性，未运行。必要/实际owner/整体PRE已独核；SAVE/POST以本日CHINA/REVIEW后到为准。

- `SF-2026-ARXIV-2606-02314`：exact-v1 §3–5；2+2+1=5。仅条件metadata/lookup预算，保静态parser/21.7%、P90与完整wire、无实测时延反侧；未核实现或复现。 Source/逐字PRE经独立复核通过，root已实际保存；非writer真实完整写后复核已通过（SUP_RESUME_REVIEW_20261024 R12）。

- `SF-2026-QWEN-CODE-MCP-MANAGEMENT` — Daily2026-10-23，Qwen家族2+2+2=6；固定68行contract全部必要域，requested/physical/catalog分离、原Runtime/Session revision及release→configure证据，不授任意tool热切换/生产安全。独立reader Source/actualowner/PRE通过，root已存段，独立reader实际POST已通过，未运行。

- `SF-2026-ZCODE-BOUNDED-BACKGROUND-RETENTION` — Daily2026-10-23，Oct22精确d33f6c0 commit的server/automation、retention测试与craft-ui-validation说明。1+2+2=5，只采host-specific驻留声明及真实task活性资格，非MCP标准。测试无空poll负例或host回收实现，120秒为保持的文档约束；九页metadata不等九编辑器视觉/跨平台验证，未运行测试或复现。独立reader必要Source/实际owner/精确PRE通过；root已保存本单段，独立reader实际POST已通过。

- `SF-2026-ARXIV-2605-06933` — [MAGIQ exact-v1](https://arxiv.org/html/2605.06933v1)，Daily2026-05-12补充。2+2+3=7；双方必要§2.3/3、4.1、5 theorem/sketch、6.1–2/6.8，作者另§4.2–4.4/6.3–6.7；未核完整F proof或实现/复现。只采session-bound可核销task-msg预算、Merkle子额/ACL/clock分责；保static-corruption及CA/受信user/provider/至少一honest端条件、不授语义安全/DoS、36s签名预计算/异框架成本与6.8数值冲突。reader Source/实际owner/逐字PRE通过、root指定窄授权后保存，reader R13已实际完整新增/两侧/本人注非writer POST通过，root接纳整合并释放指定窄位；仅同步既成事实。

- `SF-2026-ARXIV-2604-22436` — Daily2026-04-28补Apr27；2+1+2=5，v1§3～5/AppA/B必要；execution产弱label校准检索评价，成功未docdeclared折扣仅标注先验；oracleTop20非端到端/COMP非协作成功，外部接口/费用与标签人口近文。reader必要Source/date/实际owner与修后逐字PRE通过，root授指定单段+本人注窄lease；作者已保存并顺读完整邻接，reader实际非writer正文/完整两侧/本人注POST已通过，root接纳释放指定窄lease；作者仅行政同步本注并实际读回。未核实现/复现，不授DAY。

- `SF-2026-GITHUB-MIMO-CODE-PR2657` — Daily2026-10-14；[精确 merge MCP index.ts](https://github.com/XiaomiMiMo/MiMo-Code/blob/b258d28f436446bb1c9768fe0134693219be7cdc/packages/cli/src/mcp/index.ts)与[first-turn fixture](https://github.com/XiaomiMiMo/MiMo-Code/blob/b258d28f436446bb1c9768fe0134693219be7cdc/packages/cli/test/mcp/first-turn-wait.test.ts)。startup await、refreshHost 与 captured view 分责；未运行测试，不授完整 tools SLO 或生产连接安全。

- `SF-2026-ARXIV-2602-20493` — Daily `2026-02-26`；[exact-v1](https://arxiv.org/html/2602.20493v1) §3/4/5/6。2+2+2=6，workspaceprojection/control-data与live/snapshot effect边界差额深入；两demo非matched性能/安全/恢复一致性证明，细粒度ACL/RBAC/audit与多方CRDT future、全投影/清理费用近正文。root实际必要源/owner PRE通过并授自身两段+末注窄锁；作者正文/完整邻接已顺读，root非作者实际正文259/261、完整251～270与自身末注410 POST通过，窄锁已释放；未核代码/复现，非日级Gate。

- `SF-2026-ARXIV-2604-14512`：采用 exact-v1 §III-B–D/IV-A–G/V–VI/VII-D–E；复用 ORIGINAL_GAP §14512 有效非作者必要源审及 root 当前 owner 反向采用核。仅增解释规则安装/registry 与每次展开执法，保留原业务授权；未复现，root已实际顺读正文及两侧交接，写后PASS。

- `SF-2026-ARXIV-2602-18914`（Status: Experimental）：exact-v1 的 §3、§3.1～3.4 从文献与公开 server metadata 构造 description-smell taxonomy，§4 描述观察研究，§5.1～5.2 测试 component contribution 与 compliant descriptions，§7.2～7.3 明确限制与 validity threats；结果不证明 taxonomy 完备、任意模型/client 的因果收益或 description 可替代授权。https://arxiv.org/html/2602.18914v1

本章区分仍广泛部署的 `2025-11-25` session lifecycle 与 `2026-07-28` 最新稳定
request contract。协议字段只写稳定抽象；SDK 默认行为与 fleet adoption 仍作为
版本化实现事实处理。

官方入口：

- MCP specification 2025-11-25: https://modelcontextprotocol.io/specification/2025-11-25
- MCP architecture: https://modelcontextprotocol.io/specification/2025-11-25/architecture
- MCP authorization: https://modelcontextprotocol.io/specification/2025-11-25/basic/authorization
- MCP 2026-07-28 stable release:
  https://github.com/modelcontextprotocol/modelcontextprotocol/releases/tag/2026-07-28
- MCP specification 2026-07-28: https://modelcontextprotocol.io/specification/2026-07-28
- MCP 2026-07-28 changelog: https://modelcontextprotocol.io/specification/2026-07-28/changelog
- MCP TypeScript SDK migration guide:
  https://github.com/modelcontextprotocol/typescript-sdk/blob/main/docs/migration/support-2026-07-28.md
- A2A specification 1.0（2026-09-29 核验）：https://a2a-protocol.org/latest/specification/ ，重点为 §3.3.1 幂等性、§3.4 task/context identity、§3.6 版本、§4 对象模型与 Appendix B 的 MCP 边界；官方任务说明：https://a2a-protocol.org/latest/topics/life-of-a-task/ 。本地 run/attempt 映射与 effect reconciliation 是本章设计推导，不声明协议提供 exactly-once 或业务验收保证。

### 2026-06-26 source-specific Review notes

- `SF-2026-ARXIV-2606-27027` — ShareLock: A Stealthy Multi-Tool Threshold Poisoning Attack Against MCP; primary=`arXiv:2606.27027v1`; Method=`arXiv:2606.27027v1 — §4. ShareLock: a Multi-Tool Threshold Poisoning Attack Framework; §D.1. System Prompt for Zero-Shot Detection`; Evaluation=`arXiv:2606.27027v1 — §5. Evaluation; §5.1. Experimental Setup; §Appendix D Experimental details of Safety Classification Task`; counterevidence/non-proof locator=`arXiv:2606.27027v1 — §3.3. Threat Model; §6. Discussion and Limitations; §7. Conclusion`; claim boundary=证据限于四类多工具场景、论文测试的主流 LLM 和两个 MCP client；平均攻击成功率超过 90% 不证明任意 client/trigger 都可攻破，也不证明 group-level 防御不可能。; fallback=组合身份或授权证据不完整时 deny/quarantine，并交给独立 reference monitor。

### Daily integration evidence trace

#### Source-specific exact-v1 Review notes

- SF-2026-ARXIV-2606-28690 — primary arXiv:2606.28690v1; exact-v1 URL=https://arxiv.org/html/2606.28690v1; Method=https://arxiv.org/html/2606.28690v1 — §4. The AgentThread Framework; 4.5. Composition Methodology; Evaluation=https://arxiv.org/html/2606.28690v1 — §Formal Security Analysis of Agent Protocol Composition; 6. Evaluation; 6.1. Evaluation Setup; Non-proof=https://arxiv.org/html/2606.28690v1 — §6.4. RQ3: Composition Failures; 7. Discussion; 9. Threats to Validity；该 exact-v1 只证明论文所述 workload、model/runtime 与 evaluator 范围内的结果，未证明跨模型族、硬件、数据分布、未测 failure mode 或生产 SLO 的普遍成立。。

#### 2026-06-25 source-specific Review notes

- **SF-2026-ARXIV-2606-26211**：Primary `arXiv:2606.26211v1`；Method `https://arxiv.org/html/2606.26211v1 — §Data Facts metadata schema; provenance, semantics, constraints and exchange contract`；Evaluation `https://arxiv.org/html/2606.26211v1 — §NANDini multi-agent exchange examples and schema coverage`；未证明边界 `https://arxiv.org/html/2606.26211v1 — §Single ecosystem prototype; no proof of cross-vendor enforcement or semantic completeness`；Artifact `Not Disclosed — exact-v1 does not disclose a repository or release artifact used by this review`。

### Daily Books delta trace（2026-06—08）

<!-- daily-books-trace:SF-2026-ARXIV-2606-19992:start -->
- `SF-2026-ARXIV-2606-19992` — Daily `2026-06-19`；primary `arXiv:2606.19992v1`；Books review `books-review:SF-2026-ARXIV-2606-19992`。

  **已吸收的语义增量：** typed program可减少工具回合；仅复用同intent内已完成入日志且WRITE前缀兼容的调用结果，READ重做；不证明崩溃/未知结果exactly-once，snapshot/continuation/compensation另属平台工程要求。完整build/profile和外部effect均计费，条件不足回逐步调用/诊断。
<!-- daily-books-trace:SF-2026-ARXIV-2606-19992:end -->

<!-- daily-books-trace:SF-2026-MCP-TOOL-DISCOVERY:start -->
- `SF-2026-MCP-TOOL-DISCOVERY` — Daily `2026-08-26`；primary `arXiv:2608.23992v1`；Books review `books-review:SF-2026-MCP-TOOL-DISCOVERY`。

  **已吸收的语义增量：** 新增 discovery/execution 分离、双重 tenant authorization、index lifecycle 与全量注入 fallback。
<!-- daily-books-trace:SF-2026-MCP-TOOL-DISCOVERY:end -->

<!-- daily-books-trace:SF-2026-ARXIV-2607-25635:start -->
- `SF-2026-ARXIV-2607-25635` — Daily `2026-07-29`；primary `arXiv:2607.25635v1`；正文锚点“协议可连接，不代表 application 已实现安全调用”。
  证据限 1,723 个公开 GitHub MCPApps 的分类快照；常见 SDK 或日志不能推出 blocking approval，也不代表全部生产生态。
<!-- daily-books-trace:SF-2026-ARXIV-2607-25635:end -->

- `SF-2025-MOONSHOT-KIMI-CLI-0-68`：Daily `2025-12-25`；官方 release `published_at=2025-12-24T12:40:22Z`；固定 commit `d5ae5b809d19086db2d823ca6f1997bd68c3db2d`。实际静态核验 `acp/mcp.py` 配置转换、`soul/toolset.py` 连接队列及 `acp/tools.py` 的 `replace_tools` / `Terminal.__call__`；采用配置/连接/执行分责及 approval、timeout/handle 边界，不把 OAuth 本地缓存清除称服务端 revoke。未部署、未跑 ACP/OAuth/cancellation 测试，不能推出通用终止或性能保证；必要源审、日期及Mill实际写后复核通过的依据见[本日记录](../../papers/2025/12/_sources/daily-20251225/ROOT_ADMISSION_REVIEW.md)。

- `SF-2026-ARXIV-2604-12213` — Daily2026-04-16补Apr15，supp_apr16_author；[exact-v1](https://arxiv.org/html/2604.12213v1)§3–6，2+1+2=5，具体payload选择接口差额深入。仅原生/转码路径与声明/decoder/最终consumer分责，不采A2A新schema或协议兼容保证。保50paired同底模推荐action标签、keyword反侧/过度动作、API延迟/全费用与媒体privacy，不授真实effect/普适收益或SLO；未核artifact/复现。reader R3必要Source/R9 date/R11 finalPRE实际通过；作者按root窄锁实际写入，reader R12实读两段/完整局部邻接/本人注POST通过，作者仅同步本注并实际读回；不授DAY。

- `SF-2026-ARXIV-2611-03662` — Daily2026-11-05窗Nov04，2+2+2=6；消费nov05_source_slice exactv1 III–VI/I–II首次必要及S24实际owner/完整PRE。只旧2025-11-25 spec/Python1.26/TS1.29的wire-default/schema-prose/outerguard与SDK负例互补；不替新request协议或当前fleet签判断。保83候选→32 SDK-specific records、server两metadata路径/active多数reject与lookup非危害、成本recall/维护者补丁确认ND，全部裁决/回归费用保；无攻击recipe/实现复现。solePRE基础类型措辞收窄后窄SAVE，自读/actualPOST以后到真实记录为准。

- `SF-2026-ARXIV-2607-05744` — Daily2026-07-09补Jul08；2+3+2=7，exact-v1 III–X及A必要深入，仅approvalview-v精确consumer表示的对象差额。保model-free wire定义、8目录/25手写benign/共享harness三library非独立ASR、条件renderer与未核shippingclient/spec全费；不采通用TAG解码/攻击成功或协议缺陷率，未执行payload/外部代码/复现。PRE/root窄位/SAVE/actualPOST以后到真实层为准。

- `SF-2025-MCP-2025-03-26` — [W13](../../papers/2025/weekly/2025-W13/README.md#4-证据与知识整合)；[旧 Transport](https://modelcontextprotocol.io/specification/2024-11-05/basic/transports)、[2025-03-26 Transport](https://modelcontextprotocol.io/specification/2025-03-26/basic/transports) 与 [Lifecycle](https://modelcontextprotocol.io/specification/2025-03-26/basic/lifecycle)。固定两代 endpoint、GET 405、断连与通知取消、可选恢复；不授副作用幂等或业务授权，不以 SDK 1.6.0 倒证支持。未实测互通；独立写后待查。
