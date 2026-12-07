# Weekly Research — 2026-W18

**规范：** V3
**窗口：** 2026-04-26 ～ 2026-05-02
**窗口说明：** 2026-11-22 用户授权增量恢复。保留旧 04-27～05-03 候选身份、日期、旧分与证据；本轮差额只按当前北京时间七自然日归属，不迁旧项。
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-11-22T17:32:02+08:00

## 1. 结论

**批量化会改变谁有资格使用同一份状态。** TensorRT-LLM rc13 在触发搬入与分配前先看完整批次，避免先来的部分命中改写叶页、消耗后来完整命中的复用机会；Ch45 已实际吸收这条窄边界。FlashInfer rc1 则显示：旧 kernel 逻辑能跑，不等于读到了正确的 gate 积、用到了当前设备的 SM 维度，或已经接受新的 KV 数据布局。两个 RC 都不是通用性能或兼容保证。

Agent 侧，Macaron-A2UI 将三件事分开评：界面消息能否呈现、该不该呈现、跨轮界面状态是否一致。MCP Tasks 草案则把延迟结果变为可轮询的 handle，并保留普通返回；不把 handle、UI 或展示进度当成动作授权和已完成的业务副作用。

[旧档](./_sources/BASELINE_AND_DAILY_20261122.md#冻结原件)冻结 86 个历史评分行与未评分的 Safety Drift 身份；后者已有[本窗日报的精确证据与 Books 判断](../../04/29/README.md#safety-drift-after-fine-tuning-evidence-from-high-stakes-domains)，不再沿用旧访问阻塞。七份[已验日报](./_sources/BASELINE_AND_DAILY_20261122.md#七份日级原件)覆盖周窗，不相加日报候选数。新增评分 3 个家族，2 个深入、1 个标准；Books 实写 1、仅报告 2。另定点恢复 Macaron-A2UI 早期作者正文，协议与评估命题复用已验同家族，不重复评分；外部限制见 §5。

## 2. 来源覆盖

[日级覆盖、具名身份与原停点](./_sources/BASELINE_AND_DAILY_20261122.md)和[周源发行字段、分页、排除](./_sources/WEEKLY_SCAN_20261122.md)随正文保存。日频仅复用实际窗相关已验结果，不新请求、不重扫；成功读取某个目录不证明机构历年或全站已查。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | 七日报官方 Research、RSS 有界日切；Symphony 同事件复用 | 受阻 | Research 历史分页并未完整恢复，RSS 不替代 |
| SRC-ANTHROPIC | 七日报官方当日范围；Personal Guidance 04-30 16:35Z 属 05-01 BJT | 受阻 | 部分历史列表仍缺，不由具名正文扩展 |
| SRC-GOOGLE-AI | 七日报可见 Research Blog 与 DeepMind 可读作品及日期边界 | 受阻 | Publications 日级历史目录缺段，年份列表不够 |
| SRC-META-AI | 七日报可见研究栏目、Blog 及部分历史切片 | 受阻 | 目标时段研究出版层受限，不把当前混排列表当历史覆盖 |
| SRC-QWEN | 七日报官方 JSON 和相关 repo 日切，FlashQLA 同事件与 Scope 的目录日期差分开 | 已检查 | 只限已验语言、入口与可见范围 |
| SRC-DEEPSEEK | 七日报可见 News/Research，V4 Preview 有既有来源 | 受阻 | 部分目标历史目录不可展开，PDF 页日期不当新事件 |
| SRC-MOONSHOT | 七日报旧 Blog、目标 repo release 与具名技术原件 | 受阻 | 平台 Blog 2026 历史段缺，仓库可见层不替代 |
| SRC-TENCENT-HUNYUAN | 仅复用七份已验日报的既有记录，本轮整源保持停止 | 受阻 | 不请求、重试、替代或委派；待允许的精确官方原件 |
| SRC-ZAI | 七日报研究、发布目录和具名 Scaling Pain | 已检查 | 仅实际入口，不凭时间差给旧机制改期 |
| SRC-BYTEDANCE-SEED | 七日报 Paper/Research/Blog 实际分页；MegaScale-Omni，1654，1637 分开 | 受阻 | 具名正文公开日与 CMS 目录不能互换，见 §5 |
| SRC-BAIDU-ERNIE | 七日报官方技术 Blog 有界记录，04-30 Preview 及相邻 05-09 | 已检查 | 榜单不证明新架构，不扩合并仓全史 |
| SRC-XIAOMI-MIMO | 七日报 Paper 实际切片和 Blog 可见卡 | 受阻 | 部分 Blog 卡无日级日期，不以 Paper 代证 |
| SRC-MINIMAX | 七日报中英文 Blog、Agent Tech 和具名 release | 受阻 | Agent Tech/News 的部分历史段无有效目录，保留语言日期差 |
| SRC-ARXIV | 七日报官方公告规则、主线有界主题及日级原证 | 受阻 | 具体日期隔离复用；04-26/05-02 无常规公告槽不等于所有来源无首发 |
| SRC-MISTRAL | [News](https://mistral.ai/news/) 03-31→04-27 Workflows→05-22；Medium 3.5 对照合规目录、模型页及 changelog | 已检查 | Workflows 同旧；Medium 早期版本事实不嫁接晚公告 |
| SRC-AI2 | [Papers](https://allenai.org/papers)；[Latest o=18](https://allenai.org/research?o=18) 与 o=27 及三条精确作者页 | 受阻 | 04-29 回顾、04-30 AstaBench 有界关闭，05-05 MolmoAct2 窗外；Papers 只精选、年份级 |
| SRC-BLACK-FOREST-LABS | [Research](https://bfl.ai/research) 03-03→09-22 带日研究切片 | 已检查 | 不代 Blog 或无日期出版 |
| SRC-PHYSICAL-INTELLIGENCE | 整源停止 | 受阻 | 不请求、重试、替代或委派 |
| SRC-WORLD-LABS | [Research & Insights](https://www.worldlabs.ai/blog) 04-14→06-03 相邻日期卡 | 已检查 | 只限该栏目 |
| SRC-SSI | [Updates](https://ssi.inc/updates)可见使命/更新入口 | 受阻 | 无周窗历史日期目录，不作零研究断言 |
| SRC-REFLECTION-AI | 独立 [Blog](https://reflection.ai/blog) 2025-08-09→2026-10-05 跨窗 | 受阻 | Newsroom 明确停止；不使用旧快照或替代 |
| SRC-AMI-LABS | [Updates](https://amilabs.xyz/updates)可见 03-10 成立稿 | 受阻 | 无周窗之后的可读历史边界 |
| SRC-THINKING-MACHINES | [Connectionism](https://thinkingmachines.ai/blog/)现目录早端 05-11，News 另核 | 受阻 | News 不是技术 Blog 历史，不认定当窗零 |
| SRC-PRIME-INTELLECT | [Blog](https://www.primeintellect.ai/blog) 04-20 Zapier→05-07 Lab/Ramp | 已检查 | 不扩普通提交 |
| SRC-SAKANA-AI | [Blog](https://sakana.ai/blog/) 04-24→05-09；核 04-26/27/29 三个旧稿身份及 KAME 具名仓 | 已检查 | 学术回顾非新首发；不把 commit 日期当公开成立时间 |
| SRC-RECURSIVE | [Recent Stories](https://www.recursive.com/)最早可见 05-13/14 | 受阻 | 当窗早端原始列表未恢复，非“不适用” |
| SRC-MIND-LAB | [Updates](https://www.mindlab.im/updates) 04-23→04-30 Macaron-A2UI→05-29 | 已检查 | 只采用可读的 04-30 作者正文，独立于五月论文 |
| SRC-SAND-AI | SandAI 官方组织、MAGI-1 空发行层、MagiAttention 02-28→05-21 | 已检查 | 仅公开发行，不代全部仓库变更 |
| SRC-EVERMIND | 官网可见 04-27 memory 教程簇，EverOS 正式发行早端 06-06 | 已检查 | 教程/建议不授新的版本运行或评估结论 |
| SRC-METR | Research 04-10→05-08、Notes 04-21→05-19 相邻 | 已检查 | 正式评估和 exploratory Notes 分开 |
| SRC-PYTORCH | Releases p1 v2.11.0→v2.12.0；旧 AutoSP、LightSeek 原证复用 | 已检查 | 不以 release 限定全工程 Blog |
| SRC-MEGATRON-LM | Releases p2 26.04-alpha.rc1→rc2 | 已检查 | 无本窗中间发行，不扫普通 PR |
| SRC-DEEPSPEED | Releases p2 v0.18.9→v0.19.0 | 已检查 | 范围限实际发行 |
| SRC-VERL | Releases p1 v0.7.1→v0.8.0 | 已检查 | 不由集成工具倒推出本窗自有 release |
| SRC-VLLM | Releases p2/p3 v0.19.1→v0.20.0→v0.20.1；对照 PyPI | 已检查 | v0.20.0 同旧；分发与 release 分账 |
| SRC-SGLANG | Releases p2 0.5.10.post1→0.5.11；对应 PyPI 邻界 | 已检查 | 不混 Gateway 产品 |
| SRC-TRITON-LANGUAGE | Releases 3.6.0→3.7.0 | 已检查 | 非 Triton Inference Server |
| SRC-FLASHINFER | Exact 0.6.9→0.6.10rc1→0.6.10；JSON 首文件及 post 层 | 已检查 | 仅 RC 的具体实现差额，不重复 W14 post2 |
| SRC-NCCL | Releases p1/p2 2.30.4-1→2.30.7-1；nccl4py 0.2.0 精确边界 | 已检查 | nccl4py 04-25 BJT 非当窗 |
| SRC-HF-TRANSFORMERS | Releases p3/p4 5.6.2→5.7.0→5.8.0 | 已检查 | 5.7.0 已审不重列；先前受限 #42894 不请求 |
| SRC-KSERVE | Releases p2 0.18.0-rc1→0.18.0 stable | 已检查 | stable 旧稿原证存在，不重复早 RC |
| SRC-RAY | Releases p1/p2 2.55.1→2.56.0 | 已检查 | 不外推 nightly |
| SRC-MCP | spec tags 与窄 SEP 查询 7 项；精确当窗 #2663 原稿 | 受阻 | §5 的 #2672/#2669/#2668 必要原稿限流停止；不把后定稿倒填 |
| SRC-TENSORRT-LLM | 旧具名发行差额触发；rc12→rc13→rc14，定位 #13029 与固定 tag regression | 已检查 | 限实际受影响的 claim 路径，不审核整套 RC |
| SRC-OPENREVIEW | 旧稿/日报实际触发的具名早稿、版本与发表关系 | 受阻 | 原限制与准确重开按对应 §5，不请求先前受限 exact 论坛 |
| SRC-MLSYS | 仅复用 [05-01 日报 §5](../../05/01/README.md#5-缺口与下一步)实际具名日期/身份 | 受阻 | 不把 proceedings 名义当窗内首次公开或补读整批 |

## 3. 候选与判断

只列本次增量的不同家族。公开时间是本次事件日期；原档的分数及相同家族已审事件不重列。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [TensorRT-LLM v1.3.0rc13](https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v1.3.0rc13) | 2026-04-29 | 先保护同批已匹配状态，再搬入和分配，避免部分命中的局部合法动作毁掉另一请求完整命中；2 + 2 + 2 = 6 | 深入完成 | 整合：`INFER-KV-CACHE` [Ch45 Resident Claim](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#future-reuse-intent-需要变成可验证的-resident-claim)，已写并经非写入者读回 |
| [MCP SEP-2663: Tasks Extension 初稿](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2663) | 2026-04-29 | 把旧 session 下提前阻塞地收结果，改为 server 逐请求选择 handle 或普通响应，在有输入需求时独立提交增量；2 + 2 + 2 = 6 | 标准完成 | 仅报告：初稿 wire/negotiation 不替七月稳定版；Ch83 继续拥有状态句柄、授权、恢复的一般机制 |
| [FlashInfer v0.6.10rc1](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.6.10rc1) | 2026-04-30 | GDN 正确性区分实际 gate 尾坐标和设备 SM 数；特定 attention 入口增加 NVFP4 KV 及其 scale 前置条件；2 + 2 + 2 = 6 | 深入完成 | 仅报告：RC 的具体后端与调用兼容，不泛化所有硬件和布局 |

## 4. 证据与知识整合

### [TensorRT-LLM v1.3.0rc13](https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v1.3.0rc13)

深入限 [#13029](https://github.com/NVIDIA/TensorRT-LLM/pull/13029) 及 exact tag [`claimMatchingBlocks`](https://github.com/NVIDIA/TensorRT-LLM/blob/v1.3.0rc13/cpp/tensorrt_llm/batch_manager/kvCacheManager.cpp#L1500-L1563)、[`addSequenceBatch`](https://github.com/NVIDIA/TensorRT-LLM/blob/v1.3.0rc13/cpp/tensorrt_llm/batch_manager/kvCacheManager.cpp#L1820-L1873)。同一 window manager 用同一 mutex 保护两阶段：先遍历树并 claim 全部请求的匹配页，让原可用页不被同批较早请求的搬入/分配驱逐；跟踪部分叶页的所有权，后来 full match 可将前一 partial claimant 改成 copy。随后逐请求搬入、分配、更新计数；关闭复用时构建 metadata 而不走匹配树。控制的[回归 `BatchAddSequence_LeafPartialThenFull`](https://github.com/NVIDIA/TensorRT-LLM/blob/v1.3.0rc13/cpp/tests/unit_tests/batch_manager/kvCacheManagerTest.cpp#L7892-L7936)使用 4-token 页、beam 1：第一请求对第二页匹配 3/4、第二请求 4/4；断言后者保全原 block ID，前者取得副本。这个测试是代码证据，未执行。代价是同批锁覆盖、claim 状态与复制；非整批原子回滚，不授显存节约、端到端吞吐或生产 SLO。

[Ch45](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#future-reuse-intent-需要变成可验证的-resident-claim)原有单 claim 的 victim exclusion、物化条件及失败回落；Ch47 原有共享尾页 COW。新段只补“同批后续完整命中”的仲裁条件，位置在 `压缩、索引与共享必须提交同一个 KV Identity` 之前，marker `SF-2026-TENSORRT-LLM-RC13-BATCH-KV-CLAIM`。写入者 `/root`；非写入者 `w18_recover` 实读原 tag、回归及书稿新段两肩并回报：将「前半段」校正为「前一部分」（回归 3/4），「测试确认」改为「测试断言」（未运行），最后读回两项修复。原左右论证未被替换，Books 写后核验通过；独立 Report 验收仍单独执行。

### [MCP SEP-2663: Tasks Extension 初稿](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2663)

[原 PR API](https://api.github.com/repos/modelcontextprotocol/modelcontextprotocol/pulls/2663)的 `created_at=2026-04-29T01:07:48Z` 与[第一份原文补丁](https://github.com/modelcontextprotocol/modelcontextprotocol/commit/7715860dc01a4bcb41209f6a55965a27de3457e5)提交 `04-29T01:13:49Z` 是本窗公开 PR 与可核版本的不同字段；文档 `Created: 2026-04-27` 只是草案记录，05-15 合并、后来的 [Final](https://modelcontextprotocol.io/seps/2663-tasks-extension) 又是独立事件。

初稿 Motivation、Polymorphic Results、Task Polling 与 Task Input Requests：旧 `tasks/result` 在 `input_required` 时要预先打开长连接以承接交互；草案允许服务端对支持的调用返回带区分符的 handle 或普通响应，客户端 poll 获取状态，提交 input 和读状态分开，取消请求不提前报告最后结果。读到[窗内最后一版](https://github.com/modelcontextprotocol/modelcontextprotocol/commit/ffca36a6edeab20f8260678bf471824f9a6ac117)的实质变更限状态/恢复及 Multi Round-Trip 交接，不假定初稿 Abstract 与正文的 capability 宣告都已一致，或固定为后来的 per-request 规范。代价是服务端持久状态与有效期、客户端更多往返、重连后的身份/授权/状态确认。没有部署一致性、exactly-once、取消成功或副作用恢复的数据；[Ch83](../../../../books/part-07-agent/83-mcp.md#lifecycle-与-version-contract)已规定显式 handle 与实际运行时分工，因此只记录草案事件。

### [FlashInfer v0.6.10rc1](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.6.10rc1)

精确 RC 的[单 kernel 读出](https://github.com/flashinfer-ai/flashinfer/blob/v0.6.10rc1/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L3336)按实际 cumulative-product 的 line shape 取最后一个槽，修掉 legacy max coordinate 并非实际末槽的误差来源（[#3156](https://github.com/flashinfer-ai/flashinfer/pull/3156)）；[prefill 的固定源码](https://github.com/flashinfer-ai/flashinfer/blob/v0.6.10rc1/flashinfer/gdn_kernels/blackwell/gdn_prefill.py#L159-L174)使用实际设备 SM 数参与 persistent kernel 编译与工作区计算，而不是把旧的 active-cluster 查询当稳定物理 SM 尺寸（[#3155](https://github.com/flashinfer-ai/flashinfer/pull/3155)）。这是 Blackwell 路径具体正确性约束，不外推所有 GDN、不同设备切片或跨版本缓存。

同一 RC 的 [#3097](https://github.com/flashinfer-ai/flashinfer/pull/3097)在 batch attention/prefill 支持 packed NVFP4 KV；[精确 prefill 入口](https://github.com/flashinfer-ai/flashinfer/blob/v0.6.10rc1/flashinfer/prefill.py#L2258-L2320)把每块 K/V scale 与全局 K/V calibration 分开，缺少缩放张量拒绝相应 packed 输入。这里是新路径接受该表示，不是已在 04-04 `post2` 报过的 TRT-LLM paged attention #2844 的 scale stride 修正，也不证明每个引擎均选择新路径、所有 layout/attention 类型受支持或性能更好。未运行 GPU 测试；物理设备、驱动、shape、dtype、scale 与路径必须一起验证。具体兼容表留在周报，不改一般量化或 cache 身份论点。

### [Macaron-A2UI：已审家族的早期发布证据](https://www.mindlab.im/updates/macaron-a2ui-generative-ui-personal-agent)

作者 04-30 版本的 `Corpus`、`A2UI-Bench`、训练消融 Figure 5、Table 3：A2UI v0.8 允许同轮输出文本和声明式 UI 动作，由可信客户端校验/渲染。工具先构造协议训练语料（14,245 assistant turns，部分为作者流水线合成并通过 deterministic 检查）；基准按单轮、依赖既往模型输出的多轮与较广场景分项评价。协议有效、组件匹配意图和交互节奏不是一个分数；视觉评价还需能渲染的界面，不能把这个分母直接解释为全部任务。标准审阅限作者短提示条件中同底模 SFT/GRPO 的比较，与给不同模型完整 schema 的参考不是严格配对。合成标注、同一评估/训练合同及未分离部署栈变化限制归因；不采用“27×”为生产时延，不把晚出 arXiv 的模型/分数混入，也不授 UI 执行动作安全或真实 UX 保证。

现有 [Ch84](../../../../books/part-07-agent/84-agent-platform.md)的「Thread／Turn／Typed Item」与原生流式组件已分开模型编排、展示 runtime、动作授权，并说明部分展示不等于完成或可信；[Ch78](../../../../books/part-07-agent/78-tool-calling.md)的 parse/schema→semantic/authorization 以及[后续论文的已验同家族对照](../../05/27/README.md#260524830-macaron-a2ui-a-model-for-generative-ui-in-personal-agents)说明这不是额外的 effect owner。作者网页提供一个具体的协议学习和评价例，不复制同一结论到两章。

## 5. 缺口与下一步

**本窗终态保留项：** 下列限制不用于正面证据、Books、无遗漏或系统性能/安全保证；只在取得所列材料时定点重开。未扫机构不补造结果。

- 七日报明确隔离的历史切片、具名的公告与时间/修订争议维持既有边界，见[按日索引和原 §5](./_sources/BASELINE_AND_DAILY_20261122.md#定点去重与保留)。精确日期需首次公告原件/实际当时作者稿、可日级复算的同身份约束；[Seed 1654](https://arxiv.org/abs/2605.00503v1) 要可证明 05-01 已可读的同核心全文。不能用提交时间、CMS、更新时刻或报告旧小时窗清除；旧 DV-World、Tuna-2 的冲突只接受可校验的当时原件/勘误，不扩大重扫。
- 腾讯混元整源、Physical Intelligence 整源、Reflection Newsroom、先前受限 exact OpenReview 与 Transformers `#42894` 保持用户停止：不重试、不走其他入口、不转交。只在明确解除且可取得对应原件后定点重开；Reflection Blog 的有界读取不替代 Newsroom。
- Ai2 Papers、SSI Updates、AMI Updates、Thinking Machines 技术 Blog、Recursive 早端：缺本窗带发布日期的官方可复查目录切片或具体同期原始稿；相邻公司资讯、当前首页或年份卡不能代日期。取得能覆盖对应时段的官方日期页/原文才重开该子入口。
- MCP [#2672](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2672)（05-02T15:49:23Z）、[#2669](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2669)（04-30T16:26:32Z，05-01 BJT）、[#2668](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2668)（04-30T11:36:57Z）检索题摘只确认有具名授权、运行期交互、registry 信任提案，精确当窗 commits 请求 HTTP 403/配额 0 后停止；不把搜索正文视作版本固定的规范。在限制解除或收到当时作者原件后，只核 #2672 的精确动作绑定及拒绝/降级合同、#2669 的状态转换与并发失败语义、#2668 的信任证据定义和独立验证；不重试或绕行，不重新扫描 SEP 库。#2652/#2650 现有核心说明已经明确是旧案的类型/章程跟进，#2656 仅依赖升级，不挂为普通待办。

## 6. 复核

复核者：`root`（非周报作者）；Ch45 写后复核：`w18_recover`（非书稿写入者）。

结论：通过

核七份已验日报的七自然日、86 个旧评分行及 Safety Drift 原身份不动、29 个周频及实际触发。逐项复核三个评分对象、一个具名恢复和已审复用：TensorRT-LLM 只证同批匹配仲裁，不是原子批处理；Ch45 实际段落及其左右逻辑在非写入者对照命名测试后通过，测试断言不是本轮运行。FlashInfer 只采用确切 RC 的 gate 末槽、设备 SM 与尺度入口约束，不重复 W14 的尺度步幅修正。MCP 区分 04-29 公开初稿和更早文档元数据、后续 Final；Macaron-A2UI 找回官方原页但主要命题已有 05-27 同家族审阅，不二次评分、不用后版模型结果、不改现有归属。

负侧与遗漏复核定点抽查三个已有正式发行、Sakana 旧稿及 MolmoAct2 邻接日期，另核仅凭目录的局限。MCP 精确初稿请求 403 后未绕行；保留受影响项目和确切重开条件。V3 格式与一致性、局部链接及空白检查通过；校验不替代来源或语义验收。
