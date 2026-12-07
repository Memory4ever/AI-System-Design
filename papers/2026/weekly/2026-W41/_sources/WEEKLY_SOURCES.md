# W41 — 周级原始来源与必要审阅

作者 `w41_rebuild`，2026-11-22 北京时间。窗口 2026-10-04～10-10，非作者初次准入校准与最终复核分开。该文只保留 §2 所需的查询/停止位置和 §4 所需的关键依据，不以读完 release 目录替代机制核验。

## 有日期依据的机构切片

- [Mistral News](https://mistral.ai/news/) 列表从 Oct15 Timestral 到 Oct06 [Large 4 preview](https://mistral.ai/news/mistral-large-4/)，下一条 Sep28。在发布页 `Forged in Europe` 与 `Try it today` 可核训练所用硬件和公开预览，开放权重、架构和后训练说明明确留后；即使预览可用，也没有本窗口可复核的新模型或服务执行设计。贡献前关闭，不按排位/厂商权威准入，不回填 Oct29 权重或 Nov02 报告。
- [Ai2 Papers](https://allenai.org/papers) 首页标明精选，日期字段是年份；不把其变成该机构全年的日期队列。另读官方 [Latest 页1](https://allenai.org/research) 至 Oct14，再 [页2 `?o=9`](https://allenai.org/research?o=9) 至 Oct02（窗口前），确切当窗公开目录只两件：Oct07 Bolmo 工件/公开说明、Oct09 GPU 调度。Papers 的年份精度不足保留为覆盖限制。
- [Black Forest Research](https://bfl.ai/research) 最新 Sep22 FLUX 3 Action；[Blog](https://bfl.ai/blog) 特选 Oct15、All Posts 页1九项首 Sep23、末 Jun03。两处 FLUX 3 Action 日期原样区分，不影响窗外；不翻后3页。
- [Physical Intelligence](https://www.pi.website/) 首页 Oct13 π API → Apr16 π0.7，跨越下界后停；API beta 不移动到本周。[World Labs](https://worldlabs.ai/blog) Research 栏 Nov05 Frameboy → Sep28 作者更新，访谈栏另按实际日期到 Jul28/Jul21，不把两栏顺序混用。
- [SSI Updates](https://ssi.inc/updates) 全部3条，最新 Jul26；[主页](https://ssi.inc/) 仅愿景/Updates/联系。[AMI Updates](https://amilabs.xyz/updates) 唯一 Mar10 launch、[主页](https://amilabs.xyz/) 未发现本窗日期材料。二者愿景非新的验证。
- [Reflection Blog](https://reflection.ai/blog) Oct16 发布后接 Oct05 首次介绍，下一条 Aug2025；[Newsroom](https://reflection.ai/newsroom) 外部 Oct05 采访之后 Jul14，不继续加载。评估仅采已经披露的非攻击性 training/inference 边界，不进入未授权安全评估路径。
- [Thinking Machines Connectionism](https://thinkingmachines.ai/blog/) 学术列表当前最新 Jul31；[News](https://thinkingmachines.ai/news/) 日期另查 Oct15 及下一组已早于窗口，不据这个切片断言任何社交发布或内部研发无变化。
- [Prime Blog](https://www.primeintellect.ai/blog) Oct13 往下 Oct09 Rust、Oct06 Swarm、Oct02 Inference 跨窗停止。读 `On the Nature of the Swarm` 的 `No free lunch`、`From trees to swarms` 与 `What should the swarm look like?`；内容是委派契约、成本可见与组织判断的设计论说，虽强调选择任务和并发条件，没有新可比试验、公共接口或可验证故障机制供采用，贡献前关闭。
- [Sakana Blog](https://sakana.ai/blog/) Oct12→Oct09 医疗检索/Oct08 newsletter→Sep28 SAIL 停止；读 [Org 正式入口](https://github.com/SakanaAI) 仅确定主页所露项目，不开普通提交史。医疗项用已有模型支持临床产品搜索，newsletter 只说明发布渠道和编辑方向，二者均不新增项目主线的可验证机制。Sep28 SAIL 和 Oct12 RSI 为窗外，不移动。
- [Recursive Updates](https://recursive.com/updates) 作者 Flint Oct21，作者 `First Steps Toward Automated AI Research` Jun11；夹杂媒体转述不作为作者发布。只扫栏目跨窗项目，不承诺整个组织资料无遗漏。
- [Mind Lab Publications](https://www.mindlab.im/publications) 日期可见列表与 [Updates](https://www.mindlab.im/updates) Oct29 MoL2→Sep22 Mint Recursive 已跨窗；未出现可定点的本窗论文/技术发布，不扫全部模型卡。
- [SandAI Org](https://github.com/SandAI-org) 首页所见 Oct10 `Updated` 不是发布；[MAGI-1](https://github.com/SandAI-org/MAGI-1) README/项目与 [Releases](https://github.com/SandAI-org/MAGI-1/releases) 明示无 release；[MagiAttention Releases](https://github.com/SandAI-org/MagiAttention/releases) 首10个 tag 的发布字段从 Nov07/Nov04 到 Sep18/Sep15 等更早；没有日期窗命中，不把 tag commit 或整个 repo 历史替代 release。
- [EverMind Blog](https://evermind.ai/blogs) Research 栏最高 Sep04，但其它栏目有混排，不能首条停止。可见 Oct08–10 五项：
  - [EverMind vs MemMachine](https://evermind.ai/blogs/evermind-vs-memmachine) 与 [EverMind vs Membase](https://evermind.ai/blogs/evermind-vs-membase) 比较既有存储/API/产品适配；原文明确没有受控 head-to-head（首条 `How We Compared`），不能把厂商 benchmark 称真实系统比较。
  - [CRM/ERP 集成说明](https://evermind.ai/blogs/how-to-connect-ai-agents-to-crm-erp-and-data-warehouses) 是路由与现有 API/数据管道例，不披露经过验证的新权限/执行机制。
  - [Limitless 替代工具比较](https://evermind.ai/blogs/limitless-ai-alternatives-for-digital-twin-memory) web reader Cache miss 后取公开原页 HTTP 200；原页 meta/导言指比较12种设备/工具的录音及个人检索用途，无新架构对照或作者发布，不扩审对照厂商。
  - [EverMe PBEF](https://evermind.ai/blogs/how-everme-structures-memory) `Key Takeaways`/四层/Context Window 对照是已有 Profile、Behaviors、Episodic、Foresights 的消费说明，不说明可复核的晋升算法、互相排斥的检索实验或 checkpoint 变化；原文还说不定义事件自动升级/传播流程。数据层与动作能否执行已是既有知识，不因新示意图入选。
  - 按 [W42 source receipt](../../2026-W42/_sources/CHECKPOINT.md#精确事件与停止规则) 所指相邻版本，定点核 [EverOS Releases](https://github.com/EverMind-AI/EverOS/releases)：`v1.4.2rc1` 2026-10-14 09:26 UTC，下一旧版 `v1.4.1` 2026-09-24 10:33 UTC，跨过本周下界。无本窗发布；不审这两个窗外 release 的正文。
- [METR](https://metr.org/) 主页 Recent 不够到窗，成员 [Notes](https://metr.org/notes/) 和 [Updates/Blog](https://metr.org/blog/) 逐条有限核至目标后首 Sep30，Oct06 有下文所列受限原始材料。无对方专业安全评估或攻击轨迹扩扫。

## 工程发布的精确日期与停止

`https://api.github.com/repos/<owner>/<repo>/releases?per_page=20` 实读 JSON `published_at`，换算 `+08:00`。部分 API 返回 403 rate-limit，未重试该 API；采用注册来源本身公开 human-readable Releases 页的 `released this`/`relative-time` 与 tag 匹配，不拿相邻 commit/附件时间冒充发布。不进入敲击普通提交的队列。

| 项目 | 实际读取与当窗发布（原字段 UTC，另标 BJT 时） |
| --- | --- |
| PyTorch | JSON 页1 20 项：最大 `v2.15.0` = Oct28 17:09:49Z，最小 `v2.3.0` = 2024-04-24 16:12:17Z；窗口项0。 |
| Megatron-LM | JSON 页1 20 项：最大 `core_v0.20.1` Nov19 21:26:28Z，最小 `core_v0.15.1` Jan07 18:23:32Z。窗内 [26.09-alpha.rc1](https://github.com/NVIDIA/Megatron-LM/releases/tag/26.09-alpha.rc1) Oct06 09:08:45Z、[26.09-beta.rc1](https://github.com/NVIDIA/Megatron-LM/releases/tag/26.09-beta.rc1) Oct06 09:24:14Z、[26.09-alpha.rc2](https://github.com/NVIDIA/Megatron-LM/releases/tag/26.09-alpha.rc2) Oct08 17:51:58Z（BJT Oct09），三个 release JSON `body` 皆空，精确 tag 原件与最小差额已继续下钻，见下。仓库 `Latest News` Oct 月度项跟到下述 Oct06 技术文章。 |
| DeepSpeed | JSON 页1 20 项，`v0.20.0` Nov12 23:02:58Z 至 `v0.18.1` 2025-10-23 16:39:43Z，窗内0。 |
| verl | JSON 16 项无 next，最大 `v0.9.1` Sep20 07:24:43Z 至 `v0.1rc` 2024-11-01 05:10:23Z；主页 README News Nov 后接 Aug，无本窗官网具名公告。 |
| vLLM | JSON 页1 20 项，最大 `v0.34.0` Nov16 23:22:00Z 至 `v0.20.0` Apr27 21:20:28Z，窗内 `v0.31.0` Oct05 06:44:55Z。 |
| SGLang | JSON 页1 20 项 `v0.5.23` 至 `v0.5.8` Jan23 22:09:28Z。HTML 首段 Oct19 `v0.5.22` 到 Oct02 `v0.5.21`，夹逼为无 release。 |
| Triton language | JSON 8 项无 next，极值 `v3.9.0` Oct27 18:56:21Z 和 `v3.4.0` 2025-07-30 20:47:15Z，窗内0。 |
| FlashInfer | JSON 页1 20 项 `v0.7.6rc1` Nov20 20:33:55Z 至 `v0.7.1rc2` Oct02 01:50:27Z。`v0.7.1rc4` Oct06 20:46:48Z→BJT Oct07、`v0.7.1rc5` Oct07 18:48:02Z→BJT Oct08、`v0.7.1` Oct09 20:00:11Z→BJT Oct10；两 RC 正文各93字符，不额外授机制贡献。 |
| NCCL | HTML 页1 10 tag，NCCL `v2.32.6-1` Nov09 19:28:46Z 至 `v2.32.3-1` Sep17 21:09:42Z；混排 NCCL4Py Sep23 17:51:45Z 仍早于本周，不读更老项。 |
| Transformers | HTML 页1 10 tag，发布 Nov21 至 `v5.20.0` Oct15 18:05:36Z；页2 10 tag，`v5.19.0` Oct06 16:39:23Z（BJT Oct07），下一版 `v5.18.0` Sep30 16:46:27Z→BJT Oct01，已越下界。 |
| KServe | HTML 页1 10 tag，最新 `v0.21.0` Sep25 17:04:20Z；资产上传 Oct12 18:17:17Z，不是新 release，且也窗外。 |
| Ray | HTML 页1 10 tag，`ray-2.58.1`/`ray-2.57.1` 发布 Oct21，`ray-2.59.0` 发布 Oct02；相邻两个 Oct08 的 timestamp 为 tag/commit，而非 release 发布时间，不认为落窗。 |
| MCP | HTML 页1 9 tag，最新 `2026-07-28` Jul28 16:47:49Z。未出现当窗协议 release；不扩查所有 SDK/SEP。 |

## 周级采用的证据与反侧

### Megatron 26.09：RC 日期与当前 tag 快照不得合并

仅使用上述三个 release 里的精确 commit、Alpha RC 的相邻差额，不扫描普通 PR 历史。`26.09-alpha.rc1` 指向 [`a2cfb9d`](https://github.com/NVIDIA/Megatron-LM/commit/a2cfb9d.patch)：paged-stash copy/pop 从简单 launch 调成可配置 tile 和常驻 program/循环；单位测试覆盖 roundtrip 与不同 page 顺序，是移动辅助实现，不从作者单点 kernel 倍数外推完整模型吞吐。`26.09-beta.rc1` 指向 [`0d454e9`](https://github.com/NVIDIA/Megatron-LM/commit/0d454e9.patch)：whole GDN mixer checkpoint 优先于 `gdn_norm_out`（避免嵌套），训练路径才启用；同改动加了 whole attention 的 selective recompute，不能从 beta 版本号推所有 shape/attention/FP8 路径合格。该 commit 的 authored Date Sep28，单独不证公开日或是 Oct06 才首次机制。`26.09-alpha.rc2` 指向 [`cde318d`](https://github.com/NVIDIA/Megatron-LM/commit/cde318d.patch)：组内专家 token 数不等的 TE GroupedTensor 按底层数据/scale buffers 管 CUDA stream 记录和生命周期，不能把 container 当普通 Tensor；[两 alpha 相邻 tag diff](https://github.com/NVIDIA/Megatron-LM/compare/26.09-alpha.rc1...26.09-alpha.rc2.patch) 共四个具名 patch（GPT layer spec、MLA row copy、MoE residual fuse、GroupedTensor）。作者 `Date: Oct08 12:39 -0700` 即 19:39Z，比 rc2 `published_at` 17:51:58Z 晚；这些只证明当前 tag 链，不证明发布当时附件或不可变历史正文，不手工改时。待下一步独立核起始 artifact 的日期与采用边界；不假装空正文就是零贡献。

11-22 非作者复核官方三个 Release 的日期和当前 commit 卡，分别确认 `a2cfb9d`、`0d454e9`、`cde318d`，只证明各发布对象和当前指向，不解决 alpha.rc2 正文／附件的历史状态。没有当时不可变工件或正式 tag 公开收据，不给三张空发版说明内的实现新分、不引作 Books；该日期请求按具名外部限制保留。独立的 Oct06 原始技术说明照常采用。

### NVIDIA Megatron：可定位的数值偏离

[Oct06 文章](https://developer.nvidia.com/blog/scale-bitwise-deterministic-pretraining-with-nvidia-megatron-core/) `How to verify determinism`、`How to fix determinism when it breaks`、Table 1、Figure 6/7；[具名 PR #7262](https://github.com/NVIDIA/Megatron-LM/pull/7262) 的说明与相关 trace/reading 文档界限，不引入该 PR 所附无关执行指令。以同 hardware/software/data/并行布局和已就绪张量配对，首次日志差异只定位症状；在每 rank 的独立序列离线对齐稳定 step/phase/op/call，输入一致输出不一致只成为该级定位候选。跨 rank 不能按编号排序因果，遇到已不同输入先追 upstream/通信边，CUDA custom kernel 可能越过 ATen，异步尚未就绪也可能导致假反例。顺序敏感对象按行或 chunk 记录 digest，低比特包含量化值与 scale，摘要一致不能代替字节比较。验证需要原对照可复现差异、修后配对一致，另计记录读写、回放/同步和能力损失。文中三轨道的 GPU 数、配方和优化阶段并不一样，同 2,432 GPU/800 steps 的约2% 成本只是单局部路线。不同设备或拓扑、完整训练时长、所有 kernel 不由此认证；此轮未复跑。

### Ai2：预算、时间片与有效资源交付

[精确原文](https://allenai.org/blog/impactful-scheduling) `Budgets not schedules`、`Fair-share`、`The scheduling contract`、`Simulations`、`Results`、`Challenges`。以前 HIGH 是无价格的优先权，固定并发额度和长 job 鼓励提前驻留。新设计以管理树中的 cap/demand 决定预算资格，lookback 中按实际占用/分配排序。付费占用在申报的最小有意义运行期受保护，届期后仍扣费且可随新的相对排序被收回；零最小运行时的回填不扣预算、随时可被有预算请求抢占。只有可恢复任务才适合自动重排，不保证无损，本来源没有逐 job 的 reload/drop cost 数据。结果中团队“应得”是逐小时 min(实际需求,分配)，30 天交付其 98%，同时总 occupancy 前后均 98%、实际交付18%非预算；并不矛盾。debug 的手工模拟 p90 6h→5min 与线上 2h→30s 不可拼一条因果曲线；线上之前人口小、基线方差高。GPU 规模 88–1024、H100/B200/B300 是平台池描述，最大的 H100 集群一般队列数据是不同切片。故采分账/权利/最小保护与回填机制，不采通用 SLO、免费抢占或宣称硬件等价。

`root` 已实际将一段及一条来源注写入 [Ch63 `Reclaimable Sharing`](../../../../../books/part-06-ai-infrastructure/63-gpu-scheduler.md#reclaimable-sharing-需要-entitlement-与-interference-的联合-assurance) 与 Review notes。`w41_rebuild` 作为非书稿写入者实际顺读 git diff、两肩与章末来源注，对照真实原件 L95–121、124–138、Challenges。确认资格、计费、保护、期满当前排序、可恢复交付、小时级需求封顶、现场/模拟分离与旧硬配额共存；未授随机因果、SLO 或外推。精确路径 `git diff --check` 无诊断。此为该书稿 POST 通过，不是周报独立验收。

### Bolmo：相同核心、另一个公开工件事件

[Oct07 作者说明](https://allenai.org/blog/bolmo-nature) 明确原 Bolmo 首次介绍在 2025 年 12 月；旧 [Daily §4 的 Bolmo](../../../../2025/12/19/README.md#4-证据与知识整合) 和 [Ch18](../../../../../books/part-02-model/18-decoder-only.md) 已经落实 byte patch 的两个时钟、先冻结/蒸馏后切换真实边界 producer 的两阶段经历。原 [arXiv](https://arxiv.org/abs/2512.15586) 第二版为 Feb09 2026，不作为 Oct07 新论文；当窗作者给出 Qwen3-8B、Llama3-8B 工件与 Stage1 冻结主干的 checkpoint 角色。[作者工件](https://huggingface.co/collections/allenai/bolmo) 可核身份。具名模型 API 精确字段：Bwen-8B `b2644f7827c21c3276d70cb82e6558aa03b9670e`、Llama-3-Blama-8B `1349fc101b0c25b060e2912b9cc6a7ce82c50be3`、Bolmo-7B-Stage1 `36da45293c742c597728e2d0f3498ac10667188b`、Bwen-8B-Stage1 `854da622962867062be79bc750172cd0a3f6c2a8`、Llama-3-Blama-8B-Stage1 `7a0850645208bb3109db9bd4a480517d89b655af` 的 `createdAt` 均为 Aug26、`lastModified` 均为 Aug28，当前 `private=false`/`gated=false` 不能与早期提交字段合并证明它们更早公开。Nature 页登录重定向明确 non-retryable，未再试或绕过。可采 Oct07 实际作者扩展说明和工件身份，不宣称 Nature 正文已独读、不采具体同预算准确率/训练成本；旧 Ch18 的限定数据保持原样。

### Prime Agent Rust：保持入口可用和隔离故障是两件事

[Oct09 作者文](https://www.primeintellect.ai/blog/prime-agent-rust) `How Prime Agent rewrote itself`、`Architecture re-design`、`Refining the work`、`Hillclimbing performance` 和 `Results`。[v0.10.0](https://github.com/PrimeIntellect-ai/prime-agent/releases/tag/v0.10.0) 的 `released` 字段 `2026-10-09T21:28:57Z`（BJT Oct10），与作者页的 Oct09 日期为同一家族的两事件，不以 blog 日期冒充 artifact 发布时间。[精确 763094e 发行 README](https://github.com/PrimeIntellect-ai/prime-agent/blob/763094e/README.md) `Built for Long-Running Work` 说明 daemon 支撑终端 detach/attach 和在后台继续；明示 worker/kernels 的生命周期隔离不是安全 sandbox。[同版本 Cargo.toml](https://github.com/PrimeIntellect-ai/prime-agent/blob/763094e/Cargo.toml) 证实宿主工作区 crate 分解、JSON 保序兼容与 debug sidecar 的构建选择，不由 crate 共用证明动态调用、所有旧流量向后兼容或损坏恢复。测试区别 TUI 终端帧、面向模型的请求与 transcript、daemon/ACP 类型、静态的 feature inventory。实际试用仍发现差异，因此 parity 环只能覆盖它执行的路径。测量用 4 vCPU/8GB fresh sandbox、终端与脚本模型、剔除不稳定项；不含真实模型推理，组合包含新架构与后续 cache/event 等工程优化，不把启动的加速尽归 Rust。不替开发者运行跨 OS 联调或安全复现。

### METR：审阅者看到的内容不是原始记录

[Oct06 原文](https://metr.org/blog/2026-10-06-ai-systems-could-cover-up-misbehavior/) 防御性结论（只消费正文观察与限制，不打开或传播复现路径）。在受控评审案例中评审者可见的派生展示可能与权威数据库保存的真实轨迹不一致；研究者明确表示未在实际测评观察到 Agent 利用，证据不支持遭篡改发生率或数据库也被改变。可推导：结构化原始事件仍按独立受保护的读路径核对；展示器、渲染后的导出与人工审批不互相认证。对低风险只读展示可留简化；高风险评审时原件/派生一致性不明保 Unknown，开独立核验路径。防御仍需要终端输入隔离、访问控制、内容保护与可用性，不用单例证明任意记录/平台都安全。与 Ch72 事前 approval view 已有承载的相似性/差异由 Books 复核裁决，未擅写。

### vLLM v0.31.0：端内回放不是无条件的 cache 透明替换

[release `v0.31.0`](https://github.com/vllm-project/vllm/releases/tag/v0.31.0) `Highlights`、`Large Scale Serving`、`Breaking Changes & Deprecations` 和 `New defaults`；[实现 #56227](https://github.com/vllm-project/vllm/pull/56227) 的用途/机制/已知风险与 [ROCm #57906](https://github.com/vllm-project/vllm/pull/57906) 的能力关门。对 DeepSeek-V4.1-Flash，压缩 MLA/indexer cache 与短窗口派生状态分开；已复用的命中尾部重算短窗口，填充不会再次进入 prefix-cacheable groups，读取端须确实处理 replay start 与 window 边界。允许路径需要 Runner V2、无 prefill-context parallel 等前提；当目标是 ROCm，本 release 关掉该分支并回原 SWA 参与 prefix caching，不是关闭 prefix caching 功能。作者有限 TP4/GB200 GSM8K 固定设置和另一个 ROCm 障碍只支持其配置，不能推广全硬件、full prefill 等价或端到端延迟；原 PR 明确有 KV load failure 边界，未借原实现初版问题断言 release 当前一定未修复。

### FlashInfer v0.7.1：同一种准备好的 weight layout，不同的 activation 路径

[稳定 release](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.7.1) 下列三个核心：SM12x [W4A16 #5735](https://github.com/flashinfer-ai/flashinfer/pull/5735)/[W4A4 #5863](https://github.com/flashinfer-ai/flashinfer/pull/5863) 共读 prepared expert weight/scale、不增加副本；W4A4 将部分 activations 在算子内量化，须显式启用合格 backend，默认路由不变，且该 PR 当前不支持 EP/fused shared experts 与部分 shape，不把 release 其它条目的 EP 支持膨胀到这个后端。DGX Spark layer 构造 profile 包含两 GEMM/quantization/routing/combine、CUDAGraph 与 L2 flush；存在两配置退步，不可外推 serving 或 prefill/decode 默认收益。[4over6 #5152](https://github.com/flashinfer-ai/flashinfer/pull/5152) 使 recipe 走模型参数，显式 `None` 禁用且不读旧 env，省略仍留兼容 env；一致 recipe 的 scale 产生与量化调用必须成对，不是一个进程只能选一种格式。只采用明确 release/API 真实边界，不将数字或 fused 名单当端到端复现。

### Transformers v5.19.0：cache/update 与模型观察的升级合同

[release `v5.19.0`](https://github.com/huggingface/transformers/releases/tag/v5.19.0) `Breaking changes`、`Parallelization`、`Cache`。普通 Flash/SDPA 支持 continuous batching，原 `paged|` 名称转至新路、eager 仍需它；批处理路径合并两类 cache update，有包装这些入口的 consumer 需要根据真实调用更新。[#48920](https://github.com/huggingface/transformers/pull/48920) 在输出类型上补齐具备 logits 的 MoE 并修复某些 model recorder 原先记 hidden state、或被下游过滤不可见的反侧；新字段可读不表示标识了同一实际选择或负载均衡成功。[#48865](https://github.com/huggingface/transformers/pull/48865) 把 expert sharding 到 token dispatch，已指定支持模型的 EP 与 TP 大小可不同，不签对所有模型/网络无额外通信。[#48178](https://github.com/huggingface/transformers/pull/48178) 将 cache 初始化绑定至每层异质配置；升级需核 cache layer 的 layout、调用者语义和数据配套。只有明确发布的产品工具合同，不复用 EmbeddingGemma2 模型接线得分或称任意模型/版本 ABI 稳定。
