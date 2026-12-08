# Weekly Research — 2024-W03

**规范：** V3
**窗口：** 2024-01-14 ～ 2024-01-20
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-08T13:27:38+08:00

## 1. 结论

本周新增工程证据将三种不同的“够不够”分开：DeepSpeed 0.13.0 的显式 ZeRO-3 leaf 改参数抓取粒度，另一个 ZeRO-1/2 补丁恢复已有的定向 reduce；Ray 2.9.1 的 Serve router 放宽的是副本队列探测单轮期限；SGLang 0.1.5 放宽或收紧的是运行中请求的未来 token 估计，而不改已占 KV。Mistral 01-16 把流式用量回执放到末块，内容已经开始交付不等于客户端拿到完整用量。

七份 Daily 逐日复用，不计入本周新候选。四个周级家族已独立验收（1 深入、3 标准），并逐项比对实际 Books owner，无新增书稿；原日报写后不重签。

## 2. 来源覆盖

逐日原件、证据、Books、具名停点：[W03 日报复用](_sources/DAILY_REUSE.md)。周级索引只复用本窗断点：[机构](../_sources/INSTITUTIONS.md)、[Releases A](../_sources/RELEASES_A.md#1-月先行核查)、[Releases B](../_sources/RELEASES_B.md#1-月交接)、[PyPI](../_sources/PYPI.md#2024-w03)。GitHub 的 `published_at` 与首上传、主线合并、论文公告分别保留。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | 七日 RSS 与实际 Research 档/近邻，01-15 治理、01-16 grants 原件在实际 Daily 已处置 | 已检查 | 限可见官方目录，不由公告推已部署 |
| SRC-ANTHROPIC | 复用七日 Research/News、01-19 近邻原档和具名家族日期判定 | 受阻 | 01-15、01-20 日级目录缺口；网页及 R552 只保非操作限定，不作第二次首发 |
| SRC-GOOGLE-AI | DeepMind 页和月博客、AlphaGeometry/ASPIRE/异步 Local-SGD 的具名处置逐日复用 | 受阻 | 正式 Google Research Publications 无完整逐日原件；GATS/DRaFT 的精确重开见 §5 |
| SRC-META-AI | FAIR p20、工程月档及 Cinder 已验；MAGNeT 父子卡只见元数据 | 受阻 | FAIR/Blog 个别日级档与 MAGNeT checkpoint 公开性缺证 |
| SRC-QWEN | 历史博客、具名项目主线、已验 01-17 Qwen-Agent push 与 VL-Max 开放事实 | 受阻 | 01-17 历史博客与部分具名查询停点，不拿可体验作新技术差额 |
| SRC-DEEPSEEK | 官仓与 MoE 日级定点，复用 scope 内结果 | 受阻 | 官网同期可定日技术档不完整 |
| SRC-MOONSHOT | 01-18 旧站只是壳、平台日志/具名仓日切片 | 受阻 | 缺有日期且有正文的同期技术档 |
| SRC-TENCENT-HUNYUAN | 七日继承用户暂停，未访问 | 受阻 | 只等用户授权 |
| SRC-ZAI | 复用 DevDay 发布、ChatGLM3 主线与 #761 文档处置 | 受阻 | Research 同期原档与具名 SHA 公共时点；不把 #761 当新增 API 实现 |
| SRC-BYTEDANCE-SEED | 七日官网/API 复用，英文论文实见 47/52；Depth Anything 01-19 标签已判 | 受阻 | 未返实体和同期对外原件；不把标签当首公开 |
| SRC-BAIDU-ERNIE | 千帆 01-12/01-19 邻接和 ERNIE 仓日片复用 | 受阻 | 历史技术目录缺，不以千帆产品表代 |
| SRC-XIAOMI-MIMO | 日报同期口径：该注册开源模型为 2025-04 | 不适用 | 不排除其他小米历史研究 |
| SRC-MINIMAX | 旧站、中文接口尾页及日级 abab6 具名排除 | 受阻 | 缺同期有效 Research/技术发布目录 |
| SRC-ARXIV | 七日实录及原榜停止点，01-16 延期、两个周末真实旧榜、不重复旧候选 | 已检查 | 限常规公告与约定主题；原榜不是全文审阅，不用 Catchup |
| SRC-MISTRAL | [官方档](https://docs.mistral.ai/resources/release-notes) 01-11→01-16→02-26，01-16 末块用量原件入 §3–4 | 已检查 | 限该接口公告可见范围，不用现行 schema 补旧版 |
| SRC-AI2 | 共享机构切片、[01-16 Easy-to-Hard 官博](https://allenai.org/blog/the-unreasonable-effectiveness-of-easy-training-data-0a66e2ea6fa7)及原已验 v1 | 已检查 | 官博已去重，限定源账中已查范围 |
| SRC-BLACK-FOREST-LABS | [共享索引](../_sources/INSTITUTIONS.md)已定位 08-01 成立公开与 FLUX.1 | 不适用 | 限该研究入口，晚于本窗 |
| SRC-PHYSICAL-INTELLIGENCE | Research 底项为 10-31 π₀，后邻 2025-01-16 FAST | 受阻 | 首个可见 policy 不证明早期机构公开起点；需同期原件 |
| SRC-WORLD-LABS | Research 底项 12-02 原型，News/个人外链亦未给本窗技术档 | 受阻 | 后续原型不代精确启动时间；需同期官方档 |
| SRC-SSI | Updates 可见 2024-09-04 与 2025-07-03，主页只给启动文案 | 受阻 | 无可定日启动原件或本窗技术目录 |
| SRC-REFLECTION-AI | Blog 9/13 + Load more、Newsroom 所见均为后期 | 受阻 | 未取得 2024 目录；投资方年份不作本窗官方日期 |
| SRC-AMI-LABS | Updates 自载 2026-03-10 Official launch | 不适用 | 限该公开项目，不用成员前身填档 |
| SRC-THINKING-MACHINES | Connectionism 底部 2025-09-10，News 底部 2025-10-01 | 受阻 | 最早实见不证明本窗尚未存在；需同期官档或明确官方起点 |
| SRC-PRIME-INTELLECT | Blog 本批可见范围止于 2024-04-23，之后 2024 共五条 | 受阻 | Q1 未获可定日官方原件，不作零命中 |
| SRC-SAKANA-AI | [01-16 同期官方融资公告](https://sakana.ai/seed-round/)，[技术合并稿](https://sakana.ai/evolutionary-model-merge/)见共享索引的 03-21 | 已检查 | 资金/研究方向非新方法；不倒填后来实验 |
| SRC-RECURSIVE | 官网公开出 stealth 的原文与 Terms 均为 2026，初期技术稿 2026-10-18 | 不适用 | 限该公开发布线；不追注册日或科学应用 |
| SRC-MIND-LAB | Updates 的自我介绍为 2025-12-01，与 Publications 共同定公开线 | 不适用 | 不拿母机构历史填档 |
| SRC-SAND-AI | Research 最早实见 2025-04-21 三卡；About 不给 2024 起点 | 受阻 | 需同期官方技术正文、可定日 release 或公开制品 |
| SRC-EVERMIND | 官方 Blogs 最早可定 2025-11-18，主页为现产品 | 受阻 | 2024 起点与可读同期档均缺 |
| SRC-METR | Research 公开表下界 2023-07-31 → 2024-02-29 Task Standard，限通用评价 | 已检查 | 不打开任务风险细节，不推可见目录之外零发布 |
| SRC-PYTORCH | [Releases A](../_sources/RELEASES_A.md#1-月先行核查) 2.1.2→01-31 v2.2.0，包分发交叉 | 已检查 | 限可见正式 release 与分发，不声称无提交 |
| SRC-MEGATRON-LM | 12-15 core_v0.4.0→03-23 core_v0.5.0；共享本窗包切片无新版本 | 已检查 | 只结算正式对象，非主线逐提交 |
| SRC-DEEPSPEED | [v0.13.0](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.13.0) 北京 01-20，确版 #4966/#4946；FastGen 同稿复用 | 已检查 | 上游 release/分发不是 PR 首次公开；静态范围 |
| SRC-VERL | [Releases A](../_sources/RELEASES_A.md#1-月先行核查) 首个可见正式 11-01 v0.1rc；本窗无可见包 | 已检查 | 限真实 release 列表及分发；不推早期开发活动 |
| SRC-VLLM | 01-04 v0.2.7→01-31 v0.3.0 官方发布、共享包夹界一致 | 已检查 | 均窗外；不取 nightly |
| SRC-SGLANG | 三份确版 wheel、[v0.1.5 Release](https://github.com/sgl-project/sglang/releases/tag/v0.1.5)和 [01-17 LMSYS 作者稿](https://www.lmsys.org/blog/2024-01-17-sglang/) | 已检查 | 无 .3/.4 Release 对象，精确 GitHub compare 两查询限流；实际 wheel 可确认发行内容，不代主线时间 |
| SRC-TRITON-LANGUAGE | 共享 PyPI 2.2.0 首件 01-10 在窗外；GitHub 列表最低在 2025，2.2.0 确切 ref 404 | 受阻 | 有效旧 Release/tag 存档缺，已见包不代表官方 GitHub 侧的日界 |
| SRC-FLASHINFER | 官方列表最低对象 v0.0.1 为北京 02-01，旧 URL 实际跳到 02-02 公告 | 已检查 | 仅结算对象、文档链及共享包切片，非仓库全部主线 |
| SRC-NCCL | [发行源旧档停点](../_sources/RELEASES_B.md#nccl-旧档与受阻)，旧版具名 403；PyPI 给有界分发 | 受阻 | 正式旧发行日界未恢复，不拿 GitHub 最早可见对象否认当期发布 |
| SRC-HF-TRANSFORMERS | 4.36.2→01-22 4.37.0，Release 与 PyPI 邻接 | 已检查 | 4.37.0 出窗，同论点不抢先投影 |
| SRC-KSERVE | v0.12.0-rc0→01-27 rc1，Release 和 PyPI；稳定版更晚 | 已检查 | 仅所查正式/RC release 和分发窗 |
| SRC-RAY | [2.9.1 Release](https://github.com/ray-project/ray/releases/tag/ray-2.9.1) UTC 01-19 00:28:32Z，同日包分发；#42001/#42041 确版 | 已检查 | 限 Serve router；不把 WebSocket 状态修补当调度 |
| SRC-MCP | 共享规范及 Python、TS SDK pagination 到末，最早可见为 10 月 TS | 不适用 | 限本注册协议及 SDK，不能以 MCP 否定早期工具机制 |
| SRC-OPENREVIEW | 仅复用 01-17 与 01-19 日报实际触发：DRaFT/GKD、GET、CodeComplex、MCMI | 受阻 | 两个具名未决材料，原件需求见 §5，不重试验证页、不扩大会议 |
| SRC-LLAMA-CPP | [01-21 日报](../../01/21/README.md#2-来源覆盖)主线日期页及两处固定补丁 | 已检查 | 限已验片段，非整个发布档；不重列 |
| 表外：[俄科学院期刊](https://sciencejournals.ru/view-article/?a=DANMIUp2360166Medyakov&j=danmiup&n=2&v=514&y=2023) | 仅复用 N422/C817 的同核关系及原版出处 | 受阻 | C817 首公开时点未恢复，不扫期刊 |
| 表外：[DeepSpeed FastGen](https://www.deepspeed.ai/2023/11/05/deepspeed-fastgen.html) | 复用 01-19 早稿对照和 01-21 确版公开事件 | 已检查 | 版本披露不证明每项功能均同日首次合入 |
| 表外：[XVERSE](https://github.com/xverse-ai/XVERSE-13B) | 复用 01-17 父子模型卡与正式发布 | 已检查 | 行尾差不作新技术修订 |
| 表外：[DiffClone](https://sites.google.com/view/iitkgp-nips23toto/home) | 复用 01-19 作者挑战稿与对照 | 已检查 | PDF 内部日期不代公开日期 |
| 表外：[GH Archive](https://www.gharchive.org/) | 复用 MCMI、CodeComplex 两个旧具名小时与 01-21 FastGen 的 public 记录 | 已检查 | 事件只证相应具体对象，不给未见正文定日 |
| 表外：[LMSYS SGLang 作者文](https://www.lmsys.org/blog/2024-01-17-sglang/) | 同 SGLang 家族的具名旧/新对照；01-17 官文与 12 月 v1 | 已检查 | 限实际 benchmark，不扫描 LMSYS 其他研究 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [DeepSpeed v0.13.0](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.13.0) | 2024-01-20 | 显式 ZeRO-3 leaf 的递归取参隔离激活顺序；另纠正 ZeRO-1/2 的目标 rank 覆写；3+2+2=7 | 深入完成 | 已有覆盖：`TRAIN-DEEPSPEED` [Ch41](../../../../books/part-04-training-system/41-deepspeed.md#zero-算法为什么还需要-runtime) 的工作集与取参生命周期；纠错留版本史，Ch39 不把梯度 owner 等同组级复制 |
| [Ray 2.9.1](https://github.com/ray-project/ray/releases/tag/ray-2.9.1) | 2024-01-19 | Serve 定义副本队列探测的可配初限、退避和封顶；2+2+2=6 | 标准完成 | 仅报告：`PLATFORM-GATEWAY` [Ch62](../../../../books/part-06-ai-infrastructure/62-gateway.md#gatewayepp-与-engine-scheduler) 的信号/资格分工不变，单版退避不是通用请求时限 |
| [SGLang v0.1.5](https://github.com/sgl-project/sglang/releases/tag/v0.1.5) | 2024-01-18 | 将已有 future-token 预留估算变为参数化，0.1.4 的 attention tile 资格另记；2+1+2=5 | 标准完成 | 已有覆盖：`INFER-SCHEDULING` [Ch56](../../../../books/part-05-inference-system/56-inference-scheduling.md#不确定输出长度下的-future-state-reservation) 的估算、实占与回退 |
| [Mistral 流式用量回执](https://docs.mistral.ai/resources/release-notes/2024-01-16-token-usage-in-streaming-requests) | 2024-01-16 | 公开流式末块用量，分开内容到达与完整 usage；2+2+2=6 | 标准完成 | 已有覆盖：`PLATFORM-COST` [Ch70](../../../../books/part-06-ai-infrastructure/70-cost.md#showbackchargeback-与公平) 的请求生命周期与用量回执；原件不改变账单判断 |

## 4. 证据与知识整合

### [DeepSpeed v0.13.0](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.13.0)

[#4966](https://github.com/deepspeedai/DeepSpeed/pull/4966) 的确版 hook 到显式标记的父 leaf 不再递归安装，协调器却递归枚举该组参数，提交缺失项的 gather，消费前等在途。相容父路径上可不由局部激活专家排列取参，代价是可能抓取不使用参数和抬高峰值；后续 #5008 的反向归约不在此。另一项 [#4946](https://github.com/deepspeedai/DeepSpeed/pull/4946.diff) 不再强行清空 `rank`，`None` 仍做组 all-reduce，有目标才转 global rank 做定向 reduce；多目标合桶保留旧分支。这不是新 collective、任意组写回或 MoE 完整性证明。FastGen 同一披露只复用日报。[固定实现与 Ch41/39 对照](_sources/EVIDENCE.md#deepspeed-v0130)。

### [Ray 2.9.1](https://github.com/ray-project/ray/releases/tag/ray-2.9.1)

2.9.1 的 router 以 `min(initial × 2^round, max(initial, configured_max))` 给并行候选的队列查询一个轮次上限，默认 0.1 s 起、1 s 封顶。到时取消未答探测，在已及时回答且愿意接单的副本中选队列最短；未选中才增加轮次，未答不等 actor 死亡。上游假副本测试只给取消和封顶边界，不证明真实慢网络吞吐。延长探测可找回慢而可用的候选，也会多等；不等候选间 sleep 或端到端请求 deadline。[固定差分、单测与 Ch62 已有规则](_sources/EVIDENCE.md#ray-291)。

### [SGLang v0.1.5](https://github.com/sgl-project/sglang/releases/tag/v0.1.5)

[#32](https://github.com/sgl-project/sglang/pull/32.diff) 在自由池与可驱逐 KV 之和中，以原 heuristic 比率乘默认 1.0 的 `schedule_conservativeness` 估 running 剩余输出，再测试新 fill 是否有余量。更保守会减少可接请求，不更改已驻留页、pool 实际容量或 RadixAttention。确版 0.1.4 在两个 attention 路径按 CUDA compute capability 选块形状，主版本低于 8 用 64、其余保留 128；0.1.5 沿用，不证明所有旧 GPU 兼容或实测提速。LMSYS 01-17 的 Mixtral/8×A10G 对照是相较 12 月 v1 的新条件，不是次日 #32 的消融。[三个工件、博客和 Ch56 比对](_sources/EVIDENCE.md#sglang-013014v015)。

### [Mistral 流式用量回执](https://docs.mistral.ai/resources/release-notes/2024-01-16-token-usage-in-streaming-requests)

01-16 的确切历史条目把 prompt、completion、total 用量送入流的最终 chunk。未收到末块时不能将缺字段当零或用前段文本冒充完整计量；这是消费端必须保留的未知状态，不是厂商承诺补发或独立账单。未使用现在的 SDK／schema 补写当期协议。[官方原件与 Ch70 实际对照](_sources/EVIDENCE.md#mistral-流式用量)。

### 跨日复用

- **调度的成本不止设备算力。** [APAR](../../01/16/README.md#4-证据与知识整合) 已分同请求的 ready 任务和可释放子 KV；[FastGen 固定版](../../01/21/README.md#4-证据与知识整合) 只在已获准的、不跨 KV block 分支减少重复查询。组合起来，状态可复用、物理空间够和 host 容量查询费仍要分别量，不把 Ray 的副本探测等同引擎准入。
- **状态提交和观察时钟分开。** [ExFlow、GMLake 与 AlphaGeometry](../../01/18/README.md#4-证据与知识整合) 的工程和规划证据仍各归其机制；[异步 Local-SGD](../../01/19/README.md#异步-local-sgd-v1)尤其区分参数提交、动量刷新与本地步数，模拟不能替集群实测。[Ai2 Easy-to-Hard 官博](_sources/EVIDENCE.md#ai2-官博去重)沿用 Daily 已核数据，不用同周多次公开计数。

## 5. 缺口与下一步

**本窗终态保留项：** [日报复用的具名恢复界线](_sources/DAILY_REUSE.md#本周复用与具名恢复界线)含 DFU、ChatGLM3、GATS/DRaFT、MAGNeT、C817、MCMI、AboutMe、Qwen-VL Space、Depth Anything 和 R552，以及对应日级档；各项只在取得所列同期确版、公开附件／快照、发布时点或非操作性防御汇总时重开。Physical Intelligence、World Labs、SSI、Reflection、Thinking Machines、Prime Intellect、Sand AI、EverMind 只待同期有日期的官方目录、明确官方起点或具名正式公开原件，不用后来目录倒推。Triton 和 NCCL 旧发行只待所列确版的旧 release/tag 或可定日厂商原件；NCCL/SGLang 限流路径不重试。SGLang 已取得三个实际工件，缺对应 GitHub 精确 compare 不抹掉包差分，也不拿包代主线日界。混元仅获用户授权才重开。上述外部保留不用于正面证据、Books 或无遗漏断言。

**窗外：** Transformers 4.37.0 官方发行 01-22、vLLM 0.3.0 正式发行 01-31。Depth Anything 当前能定位的首公开链是 01-22，不用目录标签倒填本窗。

## 6. 复核

复核者：主协调者（非本周作者）

结论：通过

主协调者实核四家族的公开日和确版：DeepSpeed 递归工作集先取参、#4946 只恢复按目标分桶且传入 rank 的定向 reduce，不归因 ZeRO-3 反向；Ray 单轮探测、取消、封顶与外层请求时限分开；SGLang 三个 wheel、#32 的估计与实占、LMSYS 新测试条件与旧稿不互代；Mistral 末块 `usage` 与断流边界。实读 `TRAIN-DEEPSPEED`、`PLATFORM-GATEWAY`、`INFER-SCHEDULING`、`PLATFORM-COST` 的对应正文，确认无必要写入。

核对七份日报复用、实际触发及 [16 家机构的停止界线](../_sources/INSTITUTIONS.md#16-家目录实际范围与恢复点)，分层检查 Ai2 同核、FastGen 同披露、SGLang 早期 kernel/wheel、Ray WebSocket 与 router 分工、Sakana 融资、BFL 晚出、Depth Anything 目录标签、NCCL 缺正式旧对象八类。涉风险材料只核非操作性隔离，未打开对应风险正文；未重审全部日报条目或宣称无遗漏。独立者实跑 V3 及本地相对链接和锚点，无报错；作者据回执落此节，不代独立签字。
