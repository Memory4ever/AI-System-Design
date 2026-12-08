# Weekly Research — 2024-W47

**规范：** V3
**窗口：** 2024-11-17 ～ 2024-11-23
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-08T15:21:54+08:00

## 1. 结论

11-24 周日汇编。七份已验 Daily 只读复用。五项经独立准入并完成作者审阅：Tülu 3 良性任务的可验证奖励对照、SGLang 代理前缀路由，以及 Transformers 末微批、MCP TS 请求超时、MCP Python 返回值三处重要修订。协议、SDK 角色与官发时钟分开；无 Books 写入。BFL 的公告归周仍有外部原件冲突。

## 2. 来源覆盖

从 [七日实际窗口/日报路径](../_sources/DAILY_REUSE.md#2024-w47)、[逐日触发回执](../_sources/DAILY_TRIGGERS.md)只读复用原 §2～6；不重扫原榜或暂停入口。每周源采用[机构实际止点](../_sources/INSTITUTIONS.md#16-家目录实际范围与恢复点)、[Release A 恢复账](../_sources/RELEASES_A.md#正常窗口恢复正式-release-对象清单)、[Release B 对应月份](../_sources/RELEASES_B.md#2024-11)及[首件包记录](../_sources/PYPI.md#2024-w47)；这些是不同的公开时钟，未把共享账户记为本周重拉。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [七日账](../_sources/DAILY_REUSE.md#2024-w47)：7 日已检查 | 已检查 | 限当七日原入口与已存回执 |
| SRC-ANTHROPIC | [七日账](../_sources/DAILY_REUSE.md#2024-w47)：5 日已检查、2 日受阻 | 受阻 | 只以受阻日 §5 指定的同期目录或具名原件恢复 |
| SRC-GOOGLE-AI | [七日账](../_sources/DAILY_REUSE.md#2024-w47)：3 日已检查、4 日受阻 | 受阻 | 只以受阻日 §5 指定的同期目录或具名原件恢复 |
| SRC-META-AI | [七日账](../_sources/DAILY_REUSE.md#2024-w47)：5 日已检查、2 日受阻 | 受阻 | 只以受阻日 §5 指定的同期目录或具名原件恢复 |
| SRC-QWEN | [七日账](../_sources/DAILY_REUSE.md#2024-w47)：7 日已检查 | 已检查 | 限当七日原入口与已存回执 |
| SRC-DEEPSEEK | [七日账](../_sources/DAILY_REUSE.md#2024-w47)：5 日已检查、2 日受阻 | 受阻 | 只以受阻日 §5 指定的同期目录或具名原件恢复 |
| SRC-MOONSHOT | [七日账](../_sources/DAILY_REUSE.md#2024-w47)：5 日已检查、2 日受阻 | 受阻 | 只以受阻日 §5 指定的同期目录或具名原件恢复 |
| SRC-TENCENT-HUNYUAN | 七日已暂停记录；未访问 | 受阻 | 仅用户明示恢复 |
| SRC-ZAI | [七日账](../_sources/DAILY_REUSE.md#2024-w47)：1 日已检查、6 日受阻 | 受阻 | 只以受阻日 §5 指定的同期目录或具名原件恢复 |
| SRC-BYTEDANCE-SEED | [七日账](../_sources/DAILY_REUSE.md#2024-w47)：7 日已检查 | 已检查 | 限当七日原入口与已存回执 |
| SRC-BAIDU-ERNIE | [七日账](../_sources/DAILY_REUSE.md#2024-w47)：5 日已检查、2 日受阻 | 受阻 | 只以受阻日 §5 指定的同期目录或具名原件恢复 |
| SRC-XIAOMI-MIMO | 七日以 2025 起的公开 MiMo 线为界 | 不适用 | 仅限此注册研究线 |
| SRC-MINIMAX | [七日账](../_sources/DAILY_REUSE.md#2024-w47)：1 日已检查、6 日受阻 | 受阻 | 只以受阻日 §5 指定的同期目录或具名原件恢复 |
| SRC-ARXIV | [七日账](../_sources/DAILY_REUSE.md#2024-w47)：7 日已检查 | 已检查 | 只复用已验原榜或公告，未用 Catchup、未重抓 |
| SRC-MISTRAL | 11-18 Pixtral Large 官稿，资产与榜单不当新系统机制 | 已检查 | 只限实得历史官档 |
| SRC-AI2 | 11-21 Tülu 3 技术稿与后到 arXiv 分钟；仅良性训练对照 | 已检查 | 年页收录日期不是首公开 |
| SRC-BLACK-FOREST-LABS | FLUX.1 Tools 的现页日签/URL/仓库时钟矛盾且同期原件受阻 | 受阻 | 需带时区的同期公告或当时公开的精确分发，原 401/403 停点不重试 |
| SRC-PHYSICAL-INTELLIGENCE | 官方 Research 读至 10-31 π₀ 末项 | 受阻 | 需此前同期官方原件，不按目录末尾推精确起点 |
| SRC-WORLD-LABS | Research/News 历史下界；最早技术研究卡 12-02 | 受阻 | 需同期机构技术原件；个人外链不当机构发布 |
| SRC-SSI | Updates 的 09-04 融资卡及前后可见边界 | 受阻 | 需同期带日期官方技术档；融资非技术 |
| SRC-REFLECTION-AI | Blog/Newsroom 已可见条目的历史下界 | 受阻 | 需 2024 同期官方档 |
| SRC-AMI-LABS | 正式公开启动 2026-03-10 | 不适用 | 限该公开项目 |
| SRC-THINKING-MACHINES | Connectionism 与 News 可见的 2025 下界 | 受阻 | 需同期资料或官方可定日的公开起点 |
| SRC-PRIME-INTELLECT | 10-11 开训、11-29 结果夹界，不移窗 | 已检查 | 限可见公开档；时间相邻不等其他条目不存在 |
| SRC-SAKANA-AI | 官方中英同日切片；未将其它月份技术卡移窗 | 已检查 | 只从具名技术入口到原件，不扫描组织仓 |
| SRC-RECURSIVE | 官方研究线 2026 才公开走出 stealth | 不适用 | 限该研究线 |
| SRC-MIND-LAB | 机构公开介绍 2025-12-01 | 不适用 | 限该研究线 |
| SRC-SAND-AI | 官方目录止于 2025-04-21 三卡 | 受阻 | 需同期官方研究或可定公开的发行 |
| SRC-EVERMIND | 官方 Blog 现存下界 2025-11-18 | 受阻 | 缺 2024 自有同期目录/原件 |
| SRC-METR | 11-22 RE-Bench 目录仅留普通评估分母与风险隔离 | 已检查 | 风险任务不进入本稿；不声称无其它公开 |
| SRC-PYTORCH | 共享 Release A 恢复账和首件表皆未记录当窗正式对象或包 | 已检查 | 限恢复账所取正式对象；包钟只证分发 |
| SRC-MEGATRON-LM | 共享 Release A 恢复账和首件表皆未记录当窗正式对象或包 | 已检查 | 限恢复账所取正式对象；包钟只证分发 |
| SRC-DEEPSPEED | 共享 Release A 恢复账和首件表皆未记录当窗正式对象或包 | 已检查 | 限恢复账所取正式对象；包钟只证分发 |
| SRC-VERL | Release A 正式对象从 11-01 RC 起；本窗无新增正式对象 | 已检查 | 限恢复账所取正式对象；包钟只证分发 |
| SRC-VLLM | 共享 Release A 恢复账和首件表皆未记录当窗正式对象或包 | 已检查 | 限恢复账所取正式对象；包钟只证分发 |
| SRC-SGLANG | 0.3.6 正式及包两钟均北京 11-22 | 已检查 | 限恢复账所取正式对象；包钟只证分发 |
| SRC-TRITON-LANGUAGE | 正式 Release 年度账从 2025 起；本窗已核首包表无该项目 | 已检查 | 旧裸 tag 的公开时钟仅凭同期正式原档；不从两个入口外推无其他发布 |
| SRC-FLASHINFER | 共享 Release B 的对应月份完整窗口未列该项目正式对象 | 已检查 | 限实列正式对象及各自确版入口 |
| SRC-NCCL | Release B 的 NCCL 旧档具名查止 | 受阻 | 需精确版本与日期的厂商原件 |
| SRC-HF-TRANSFORMERS | 4.46.3 正式及包同北京 11-19 | 已检查 | 限实列正式对象及各自确版入口 |
| SRC-KSERVE | 共享 Release B 的对应月份完整窗口未列该项目正式对象 | 已检查 | 限实列正式对象及各自确版入口 |
| SRC-RAY | 共享 Release B 的对应月份完整窗口未列该项目正式对象 | 已检查 | 限实列正式对象及各自确版入口 |
| SRC-MCP | TS 0.6.0/.6.1/.7.0 与 Python v0.9.1 分列；不等协议或 Anthropic 公告 | 已检查 | 限实列正式对象及各自确版入口 |
| SRC-OPENREVIEW | [11-19](../../11/19/README.md#2-来源覆盖)、[11-20](../../11/20/README.md#2-来源覆盖)、[11-21](../../11/21/README.md#2-来源覆盖)、[11-22](../../11/22/README.md#2-来源覆盖)的实际触发 | 已检查 | 仅复用已验的审稿范围，不重开 |

## 3. 候选与判断

独立准入的五个技术事件如下。已有家族的重要修订不重复评分，MCP 的 TS 请求侧与 Python 服务端返回处理不混写。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [MCP TypeScript SDK 0.6.0](https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/0.6.0) | 2024-11-17 | 单请求 timeout 触发本地 handler 清理及尝试取消通知；同家族重要修订，不重复评分 | 深入完成 | 已有覆盖：`AGENT-MCP` [Ch83](../../../../books/part-07-agent/83-mcp.md#update-2026-07-29--从连接会话到显式请求契约)已有请求寿命、超时和效果核对分责 |
| [Transformers v4.46.3](https://github.com/huggingface/transformers/releases/tag/v4.46.3) | 2024-11-19 | 把 `no_sync` 恢复到非末微批，末微批采用普通上下文；同家族重要修订，不重复评分 | 深入完成 | 已有覆盖：`TRAIN-DISTRIBUTED-TRAINING` [Ch36](../../../../books/part-04-training-system/36-distributed-training.md#global-batch-与收敛语义)分累积及同步边界，局部条件反转仅留报告 |
| [MCP Python SDK v0.9.1](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v0.9.1) | 2024-11-20 | 处理器把返回 iterable 交给既有内容类型校验，不再逐项重构；同家族重要修订，不重复评分 | 深入完成 | 已有覆盖：`AGENT-MCP` [Ch83](../../../../books/part-07-agent/83-mcp.md#consequential-output-必须携带可独立验证的-claim-receipt)已分消息格式和工具效果；具体 SDK 校验例证不写书 |
| [Tülu 3: The next era in open post-training](https://allenai.org/blog/tulu-3-technical) | 2024-11-21 | 固定的 DPO 起点后加可验证结果奖励，按数学与指令任务分别观察；2+2+2=6 | 标准完成 | 仅报告：8B/70B 的局部对照和选点限制，不重写通用奖励验证协议 |
| [SGLang v0.3.6](https://github.com/sgl-project/sglang/releases/tag/v0.3.6) | 2024-11-22 | 代理前缀匹配率过阈值才取亲和，否则比较路由计数，非 worker 实际 KV；2+2+2=6 | 标准完成 | 已有覆盖：`INFER-SGLANG` [Ch51](../../../../books/part-05-inference-system/51-sglang.md#prefix-tree-怎样节省-work)已有本地前缀与缓存职责，不把代理历史当缓存真值 |

## 4. 证据与知识整合

### [MCP TypeScript SDK 0.6.0](https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/0.6.0)

[#60](https://github.com/modelcontextprotocol/typescript-sdk/pull/60.diff)只新增请求侧 deadline：未传时为 60000 ms，命中时清理本地 response/progress handler 并拒绝本地 promise。确版仍发裸 `cancelled`，只能说尝试通知，不保证 wire 生效、远端确认或业务回滚。[W46](../2024-W46/README.md#4-证据与知识整合)已分别记 TS 结果类型兼容、能力 guard 和取消命名反侧；本周不重审、不重算这些机制。

### [Transformers v4.46.3](https://github.com/huggingface/transformers/releases/tag/v4.46.3)

[#34645](https://github.com/huggingface/transformers/pull/34645.diff)只反转选择 `no_sync` 的 condition：非末微批用它，末微批走 `nullcontext`，不是把 `no_sync` 移到整个 step。随 patch 的回归测试是多加速器 FSDP BERT/GLUE、累积步数 2；未运行，不是任意后端等价或 loss 分母更正。

### [MCP Python SDK v0.9.1](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v0.9.1)

[#56](https://github.com/modelcontextprotocol/python-sdk/pull/56.diff)删除服务端逐项转换，结果以 `list(results)` 交给既有 `CallToolResult.content` 的 text/image/embedded-resource union。非法结果仍可能在构建或验证处失败并落 `isError=True`；不再承诺原 str 被包装成 text。相比 W46 TS 0.4.0 的结果联合类型收窄，本项变化的是 Python adapter 的实际转换规则；和本周 TS deadline 也不是同一调用角色。不声称协议改版、发生的工具效果或任意新类型可通过。

### [Tülu 3: The next era in open post-training](https://allenai.org/blog/tulu-3-technical)

11-21 Ai2 官稿先披露，后来 arXiv exact v1 投稿和公告不重立首发。[v1 §6/Table 22](https://arxiv.org/html/2411.15124v1#S6)显示 DPO 起点加可验证奖励后，8B GSM8K 84.3→87.6、IFEval strict 81.1→82.4；70B GSM8K 93.5 持平。8B checkpoint 用 MATH/IFEval 选点，Figure 19 也未呈现目标奖励与跨任务均分必同向；不能把结果外推为过程正确、普遍泛化或等预算扩大收益。只取良性任务对照，不采用后到 405B。

### [SGLang v0.3.6](https://github.com/sgl-project/sglang/releases/tag/v0.3.6)

[确版 Rust](https://github.com/sgl-project/sglang/blob/v0.3.6/rust/src/router.rs#L97-L191)只在 ApproxTree 分支提取 token IDs，代理树匹配长度除输入 token 数，严格超过阈值才选前缀亲和，未过则按最小路由端计数。计数发送前增；本函数只在非流式收到响应后、读取响应体前减，流式和发送失败没有对应减计，不能叫真实执行负载。它不读 worker KV，不证明 TTFT 下降；也不同于 [W45](../2024-W45/README.md#4-证据与知识整合) 生成进程内部的重分词/grammar 状态合同。Overlap 是另一参数变化，不拿其默认值替路由背书。

**范围与去重：** Pixtral Large 的容量指标、常规排行榜与服务可用不作为新机制。RE-Bench 只限公开聚合的预算/尝试分母，不打开任务方法或测试输入。 [作者首批依据](_sources/FIRST_PASS.md)和[实审及反侧记录](_sources/EVIDENCE.md)保留原件与待校准边界。未运行历史测试、未写 Books。

## 5. 缺口与下一步

**本窗可执行事项：** 已处理，详见 §6。

**本窗终态保留项：** BFL FLUX.1 Tools 只等同期带时区的官方公告、可证当时公开的制品或原始发布信；现页 11-01、slug 11-21、仓库创建仅能分别旁证，原 401/403 停点不重试。NCCL 按具名精确版本和公开日期恢复；日级各受阻按原条件，只定点重开。 这些限制不用于正面证据、Books 或无遗漏断言。

## 6. 复核

复核者：主协调（非作者）
结论：通过

核 11-18～11-24 七份日报、四处 OpenReview 实际触发、A/B/PyPI 的独立时钟。实读 SGLang Rust 代理树的阈值/计数反例、Transformers #34645 末微批、MCP TS 0.6.0 deadline 和确版裸取消名、Python #56 的 list 与类型校验。独查 Ai2 11-21 官稿与 exact v1 良性指标，8B 有改善但 70B GSM8K 持平，选点限制保留。代表排除查 W46 TS 命名、后续 SDK 工件、Pixtral 指标，以及 BFL 日期缺口按原受限处隔离，不将 RE-Bench 高风险材料用于候选。现有 Ch36/51/83 等承载长期机制，不改 Books。V3 校验通过；未运行历史环境。
