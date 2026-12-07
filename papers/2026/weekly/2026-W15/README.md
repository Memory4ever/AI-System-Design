# Weekly Research — 2026-W15

**规范：** V3
**窗口：** 2026-04-05 ～ 2026-04-11
**窗口说明：** 按 2026-11-22 授权保留旧档 04-06～04-12 的候选、日期、旧评分与有效证据；新增只用当前七个北京时间自然日，不迁移旧归属。
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-11-22T17:13:26+08:00

## 1. 结论

本周最值得补的一点是：**可查询的参考程序既能给求解过程提供信息，也可作提交后的判据，但两种职责不能混成一个能力分数。** MirrorCode 的公开样例加部分隐藏配对，使被测者知道所测行为、验收仍有保留输入；这与未知需求下的研发不同，人类长任务工期也不是实测。该区别已窄写 Ch66，并经非写入者对读原文和实际书稿。

两个 KV 边界也应分开：Gemma 4 的跨层供给是单次前向计算所需，不随自回归持久 cache 一起关闭；长任务 KV offload 的质量损失可在 Key 表示和取回选择两处发生，移出显存本身不能解释近似读集的损失。另补 FlashInfer cubin 获取纠错及向 SGLang 的传播、WildDet3D 可选深度、PRAISE 同轨迹前缀样本的有限后训练证据。

[冻结原档 31 行及七份独立验收 Daily](./_sources/LEGACY_AND_DAILY.md)不重评；旧 GameWorld 的正文缺口由已验收 Daily 的 exact-v1 具体项覆盖，旧分数、日期及当时 PDF 未取得状态不改。本次 **6 个差额家族**，4 深入、2 标准，其中 1 整合、4 已有覆盖、1 仅报告；SGLang 属已评分旧家族的补充纠错事件，不增加家族数。未重跑 Daily；不将历史目录限制计为零命中，也不声称复现任何实验或运行故障。

## 2. 来源覆盖

[七日报来源与审阅](./_sources/LEGACY_AND_DAILY.md)直接复用；[周频原件、日期检验及排除样本](./_sources/WEEKLY_SCAN.md)给出实际停止位置。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | 七日报 Research 索引与已核 News RSS 相邻记录 | 受阻 | Research 日序历史分页；RSS 不等全部 Research |
| SRC-ANTHROPIC | 七日报 Research `publishedOn` 与具名资料，04-07→04-09T16:34Z→04-14 | 已检查 | 只复用安全、披露与评价边界，不采攻击做法 |
| SRC-GOOGLE-AI | April Blog 9 条，DeepMind 精选 03-22→04-22；原案例早稿去重 | 受阻 | Publications 仍缺当周主题日级目录 |
| SRC-META-AI | 复用 Blog、部分日 Publications 历史页和 Muse Spark 两个具名原件；重辨当前 Safety PDF | 受阻 | 部分日期 Research/Publications 历史页及 Apr08 PDF 原版，May26 修订不替代 |
| SRC-QWEN | 七日报官方动态 40、静态 60 条及既有 release/项目边界；04-02→04-15 | 已检查 | 非机构作者稿全集 |
| SRC-DEEPSEEK | 复用 Research 31 条／News 16 条的已恢复官方切片与各日正式 changelog | 受阻 | 个别日原有 News 历史覆盖未证，不由其他日能读抹掉 |
| SRC-MOONSHOT | 复用 Platform Blog、Kimi CLI 邻接明确发行；04-10 v1.31.0 已按日报处置 | 受阻 | April Research／Platform Blog 目录，CLI 不能替代 |
| SRC-TENCENT-HUNYUAN | 只指向旧日报，既有全源停止；本轮零请求 | 受阻 | 无替代、重试或转交，不由复用授本轮有限核查之外的覆盖 |
| SRC-ZAI | 原 Research 04-29→04-07→04-01 与正式发布说明 | 已检查 | 不把 CMS createdAt 当发布或重评已排除应用 |
| SRC-BYTEDANCE-SEED | 旧 Blog / Papers 类型页面邻段及 Seeduplex；Nexus 具名原 DOI 核 arXiv 事件 | 受阻 | 09258、07026 旧 CMS 线索缺当时正文身份，不按目录回填 |
| SRC-BAIDU-ERNIE | 复用技术 Blog 04-15→02-06 与单个正式 release 证明止点 | 已检查 | 不扫普通提交 |
| SRC-XIAOMI-MIMO | 复用 Paper、正式 release 及 15 张 Blog 无可靠日期卡 | 受阻 | 需当时 dated Blog 或原文，不以 Paper 代理 |
| SRC-MINIMAX | 复用中/英文 Blog、CLI 具名 release 说明及 Tech Blog 可见三卡 | 受阻 | 历史 Agent Tech Blog 切片不以当下卡片或 CLI 替代 |
| SRC-ARXIV | 复用七日报主题与例外；本轮只核 §5 具名日期差额，新增 08426、PRAISE | 受阻 | 07397、03263、02947 和各日报未化解的具名日期/版本矛盾；分类日档无完整停点 |
| SRC-MISTRAL | News 04-27→03-31→03-23 | 已检查 | 限可见正式新闻/技术卡 |
| SRC-AI2 | Papers 年/venue 精选，Latest `o=27` 04-13→04-07 WildDet3D→03-24 | 受阻 | 可见 Latest 已跨窗，Papers 连续主题历史日序仍缺 |
| SRC-BLACK-FOREST-LABS | Research 09-22→03-03；Blog 第 2 页 05-07→02-24 | 已检查 | 公开技术卡和日期范围，不是商业项目全集 |
| SRC-PHYSICAL-INTELLIGENCE | 既有停止，未访问 | 受阻 | 不换入口、不委托、不据此判无事件 |
| SRC-WORLD-LABS | Research & Insights 04-14→03-03 | 已检查 | 只限公共技术目录 |
| SRC-SSI | Updates 三项跨 2025／2026 | 已检查 | 公共 updates，不推测内部成果 |
| SRC-REFLECTION-AI | 独立 Blog 2026-10-05→2025-08-09，Newsroom 未触达 | 受阻 | Blog 不替代明确停止的 Newsroom |
| SRC-AMI-LABS | Updates 单条 03-10 启动说明 | 已检查 | 只限当前公共更新 |
| SRC-THINKING-MACHINES | Connectionism 05-11→2025-10-27；News 05-19→03-19 | 已检查 | 公共相关技术卡，不按新闻推训练效率 |
| SRC-PRIME-INTELLECT | Blog 04-20→04-16→03-30 | 已检查 | 不延伸到日常项目提交 |
| SRC-SAKANA-AI | Blog 04-19→04-07 具名应用→04-02 | 已检查 | 应用公告无可分离系统评估，不因科目相近收录 |
| SRC-RECURSIVE | Recent Stories 05-13/14 机构段；06-11 首可见技术稿 | 已检查 | 限当前公开目录 |
| SRC-MIND-LAB | Updates 04-23→04-20→04-03；不触达受限精确请求 | 已检查 | 公开技术更新，不将归档前置 |
| SRC-SAND-AI | MagiAttention Releases 02-28→05-21；MAGI-1 Releases 明示无 release | 已检查 | 只限公开正式项目发行，不推除普通提交或公开权重 |
| SRC-EVERMIND | Blog 04-17→03-18，最近的其它博客 04-13；EverOS p3 首发 06-06 | 已检查 | 研究跟软件发布分开 |
| SRC-METR | Research、Notes 和 Updates 邻段；04-10 MirrorCode 作者原件 | 已检查 | 初报非正式后版、不报共同人类基线 |
| SRC-PYTORCH | p1 v2.11.0→v2.12.0 | 已检查 | 只用实际 release 日期 |
| SRC-MEGATRON-LM | p2 core_v0.16.1→core_v0.17.0／后置 alpha | 已检查 | 不从包名月份倒推 |
| SRC-DEEPSPEED | p2 0.18.9→0.19.0 | 已检查 | 无重要版本命中，不扫 PR |
| SRC-VERL | p1 v0.7.1→v0.8.0 | 已检查 | 限发行 |
| SRC-VLLM | p3 v0.19.0→v0.19.1 | 已检查 | 不以 CI 变化当 release |
| SRC-SGLANG | p2 v0.5.10→v0.5.10.post1→v0.5.11 | 已检查 | 已评分家族只作依赖纠错，不加新分 |
| SRC-TRITON-LANGUAGE | p1 v3.6.0→v3.7.0 | 已检查 | 仅 kernel compiler |
| SRC-FLASHINFER | PyPI 及确切 GitHub tag／差异；0.6.7.post2→post3→0.6.8rc1 | 已检查 | 仅 release 与具名修正，不查普通 nightly |
| SRC-NCCL | p2 2.29.7-1→2.30.3-1 | 已检查 | 限正式发行 |
| SRC-HF-TRANSFORMERS | GitHub p4 v5.5.0→v5.5.1/2/3→v5.5.4 | 已检查 | GitHub release 不是 HF Papers；只审具名纠错 |
| SRC-KSERVE | p2 v0.17.0→v0.18.0-rc0 | 已检查 | 不由 commit 日期升级为正式版本 |
| SRC-RAY | p2 ray-2.54.1→ray-2.55.0 | 已检查 | 04-11 为签名字段非发布时间 |
| SRC-MCP | p1 2025-11-25→2026-07-28-RC（实际 May29） | 已检查 | 协议与 SDK 分开 |
| SRC-TENSORRT-LLM | 旧 v1.3.0rc11 的具名预发行及有效审阅 | 已检查 | 不转作稳定 GA 或生产保证 |
| SRC-MLCOMMONS | V6.0 结果为 04-01，当前周无同批首发触发 | 未触发 | 既有规则/结果不重列 |
| SRC-OPENREVIEW | ICLR 周期在窗外；只有旧日报具名首发疑问 | 受阻 | 既有精确请求停点不重试、不转交，不能据此归属早稿 |
| SRC-MLSYS | 正式会议批次 05-18 起 | 未触发 | 不把安排日期作论文首公开日期 |
| SRC-USENIX | NSDI 正式会议批次 05-04 起 | 未触发 | 不把安排日期作论文首公开日期 |

## 3. 候选与判断

只列本轮新增或已评分家族的具体差额事件。原档 31 个评分行及其日期和句子保留于 [Git 原对象](./_sources/LEGACY_AND_DAILY.md#冻结原档)。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [FlashInfer v0.6.7.post3](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.6.7.post3) | 2026-04-06 | 多进程共用 JIT cubin 获取时，同一路径检查和发布不能由各 worker 各做一遍；上游固定并发临界区。2 + 2 + 1 = 5 | 深入完成 | 仅报告：具名发行修正，不是一般并发正确或性能保证 |
| [WildDet3D](https://allenai.org/blog/wilddet3d) | 2026-04-07 | RGB-only 的估计路径与同模型可选稀疏或完整深度路径共存，区分实测/预估和 prompt 信息量。2 + 2 + 2 = 6 | 标准完成 | 已有覆盖 — `MULTIMODAL-REPRESENTATION` [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#各路修复共同重构与缺失输入) |
| [PRAISE exact-v1](https://arxiv.org/html/2604.03675v1) | 2026-04-07 | 同条搜索轨迹的 prefix 回答既用于 outcome 监督，也可为相邻步骤提供有条件的奖励增量；共享估值仍受策略和答题能力漂移。2 + 2 + 2 = 6 | 标准完成 | 已有覆盖 — `TRAIN-PPO` [Ch32](../../../../books/part-04-training-system/32-ppo.md)：相邻状态 credit、估值随 continuation policy 变化与因果边界 |
| [SGLang v0.5.10.post1](https://github.com/sgl-project/sglang/releases/tag/v0.5.10.post1) | 2026-04-09 | 旧 SGLang v0.5.10 同家族重要修订：锁定上游 FlashInfer post3，单列发行纠错事件，不重复评分 | 深入完成 | 仅报告：只更新版本证据，不改原设计处置 |
| [Transformers v5.5.2](https://github.com/huggingface/transformers/releases/tag/v5.5.2) | 2026-04-09 | Gemma 4 单次前向的跨层 donor K/V 与跨调用的 persistent cache 去耦合，关闭后者不能改变模型内共享图。2 + 2 + 2 = 6 | 深入完成 | 已有覆盖 — `MODEL-KV-CACHE` [Ch19](../../../../books/part-02-model/19-kv-cache.md#depth-wise-kv-sharing-是-model-contract不是-runtime-eviction) |
| [KV Cache Offloading for Context-Intensive Tasks exact-v1](https://arxiv.org/html/2604.08426v1) | 2026-04-10 | 高证据需求反侧把 Key 表示失真与 landmark 取回遗漏分开；相同选择器字节可以换不同 token 粒度。2 + 2 + 2 = 6 | 深入完成 | 已有覆盖 — `INFER-KV-CACHE` [Ch45](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#从主动-offload-到按需分页的-context-residency) |
| [MirrorCode 初步结果](https://epoch.ai/publications/mirrorcode-preliminary-results) | 2026-04-10 | 区分求解期能查询的可执行参考与提交后独立验收；公开样例配部分隐藏同类输入，不能从有限判据外推开放开发或工时。2 + 2 + 3 = 7 | 深入完成 | 整合 — `PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#compound-artifact-需要-preservation-contract) |

## 4. 证据与知识整合

### [FlashInfer v0.6.7.post3](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.6.7.post3)

核 [compare](https://github.com/flashinfer-ai/flashinfer/compare/v0.6.7.post2...v0.6.7.post3) 与 [具名 `ensure_symlink` 变更](https://github.com/flashinfer-ai/flashinfer/commit/5c2a29c9db2e1ed70bb9336afd8323e4f77d8497) 的 `flashinfer/jit/cubin_loader.py`：把同一路径的检查、必要替换和发布置入互斥段，修并发准备时的竞态。它是特定 cubin/header 获取路径中软件并发正确性修正，不能证明共享文件系统故障恢复、分布式互斥有效、下载均可信或吞吐净提升。运行回归与完整硬件、并发、时延未实测。以 04-06 的 GitHub 正式 tag 与 PyPI 日期单独记上游事件。

### [WildDet3D](https://allenai.org/blog/wilddet3d)

作者博客 04-07 已发布模型机制、评价与产物说明；[精确 v1](https://arxiv.org/html/2604.08626v1) 是后出的同家族证据（arXiv `Submitted=04-09T16:00:10Z`、DOI 04-13 登记，04-07 不是 arXiv 日期），04-21 训练与更新推理代码不倒填。读 §2.1–2.4、T3/T4 与 §7：语义 encoder 与 RGBD 几何 encoder 分开，残差融合；缺真实深度时输入占位，几何仍由 RGB 推断，训练覆盖缺失、稀疏、完整深度。真实点点击、文本或 oracle 2D 框不是相同信息预算。WildDet3D-Bench T3 的完整 GT depth 与 Omni3D T4 的稀疏外部深度不同，报告各自同模型比较，不能合并或推相机无关、任意输入的标签与物理安全。训练数据、预训练 backbone、计算等跨模型同时改变，不能用更少 epoch 认领净训练效率；未运行代码。Ch23 的缺失输入、传感与代理观测、局部融合与独立回归已支撑采用边界，不另写。

### [PRAISE exact-v1](https://arxiv.org/html/2604.03675v1)

由已知旧日日期缺口定点恢复，[精确版本](https://arxiv.org/abs/2604.03675v1)、同 DOI 登记与官方日程联证 04-07；Apr07 DOI 已发号不因后续 Updated/OASES 标题而失效。复用 [原日 exact-v1 §3–4、附录 A 审阅](../../04/_sources/daily-20260407/v3-reopen-notes.md)，再对读 v1 标题与当前实质：相邻可答 prefix 分数产生过程 credit，同时各 prefix 回答作为用结果判分的额外样本，并非增收独立环境转移。主线是 Qwen2.5-7B、verl、E5/Wikipedia 的多跳问答；共享答题器与策略共同变，冻结及不适配估值支路存在退步，不推出真实动作因果或 PPO 普遍胜过 GRPO。Ch32 已覆盖相邻条件估值、估值随策略漂移及有限反事实的责任，本项复用案例，不复制训练 recipe 或另写书。

### [SGLang v0.5.10.post1](https://github.com/sgl-project/sglang/releases/tag/v0.5.10.post1)

维护者说明将 FlashInfer 0.6.7.post2 升至 post3 来修 JIT cubin 获取故障；独立时间点是 04-09，不能拿上游 04-06 代替，反过来也不能说 SGLang v0.5.10 原始 release 已带修正。没有 SGLang kernel 自身机制增量，使用受影响版本及构建路径之外不许外推；不以版本变更证明 GPU 矩阵或线上可用性。旧 SGLang 家族已评分，本次只确认发行的实际纠错及上下游责任。

### [Transformers v5.5.2](https://github.com/huggingface/transformers/releases/tag/v5.5.2)

核 [PR #45312](https://github.com/huggingface/transformers/pull/45312) 及 [changed files](https://api.github.com/repos/huggingface/transformers/pulls/45312/files)：Gemma 4 forward 显式传本次调用的 `shared_kv_states`，由配置指定 donor 提供本次 K/V，独立于自回归持久 cache；有限窗口中的 cache 截断也不能当当前前向的完整 donor 状态。新增回归对相同输入，以 greedy、30 个新 token 比较 `use_cache=True/False` 的生成，不是多设备、所有采样与训练等价证明。本轮未运行测试。v5.5.1 导出与 CI、v5.5.3 自动设备映射另有发布，但不能归作同一原因。Ch19 “Depth-wise KV Sharing” 已明确 sharing 是训练模型的 producer/consumer 函数，非运行时删除许可；精确 Gemma 修补作版本证据。

### [KV Cache Offloading for Context-Intensive Tasks exact-v1](https://arxiv.org/html/2604.08426v1)

精确 04-10 BJT 的公告界限见原始记录，后续 v2–v5 不用于补 v1 的结论。读 §3–5、Figs.1–4 / App.A–B：MultiNeedle 与 Text2JSON 比容易检索负载需要更多来源证据。ShadowKV 低秩 Key 表示会影响实际 Attention；去 SVD 后仍可在块平均 landmark 的阶段选错，两个问题不由同一预算修复。作者在同预算选择器实验比较 BF16/块大小 8、4-bit/大小 2、2-bit/大小 1；精确单 token BF16 全评分只是归因用 oracle，不能作为保持小显存的可部署实现。T2JSON 的结构化检索、MultiNeedle/OOD Loong 和 Qwen3、Llama 的有限模型及评价配置不能认证同吞吐/延迟、所有模型或长期任务的无损；端到端系统融合列未来工作。Ch45 的可寻址历史与物理驻留、近似 selector 的覆盖/费用与失配退回 FullKV 已承载本次采用点。

### [MirrorCode 初步结果](https://epoch.ai/publications/mirrorcode-preliminary-results)

[METR 04-10 同日页](https://metr.org/blog/2026-04-10-mirrorcode-preliminary-results/)链接共同作者 Epoch 初报。读 Methodology、Preliminary Results、Limitations、Discussion 及人类工期脚注；选定 24 个容易做可执行验收的目标，报告详述 4 项。允许查询原程序但不读源码；公开用例定义部分需求，部分再用同概念、换值的隐藏对照检查是否硬记。有限精确输出匹配不是全部行为、可维护性、规约正确或开放开发保证。固定 scaffold、已知测试信息、可能记忆、任务挑选与不同 budgets 都限外推；Pkl 即使在报告设定的 10 亿 token 上限仍未解决。长任务的数周估计来自 4 名估计者，不是配对实测时间，也不能与别的评测 horizon 换算。只采用通用 CLI 黑盒反馈和验收分工。实际完成 Ch66 `SF-2026-METR-EPOCH-MIRRORCODE-20260410` 段；非写入者逐句对读新增及前后 Godel 测试生成、HTTP oracle 变更两段，未混成同一任务或异议范围。

## 5. 缺口与下一步

**本窗终态保留项：** 以下精确版本或目录缺口不用于正面证据、Books 或无遗漏判断，只按原件和明确日期条件定点重开。共有历史限制以 [七份各自 §5](./_sources/LEGACY_AND_DAILY.md#七自然日)和[本轮边界](./_sources/WEEKLY_SCAN.md#3-日级具体差额与证据限制)为准；不展开每日日池。

- **历史目录和停止：** OpenAI Research、Google Publications、Meta Research、Kimi April 目录、MiMo 未带日戳 Blog、MiniMax Agent Tech、Ai2 Papers 日序及表中 DeepSeek 有限子目录仅有实际切片。接受可核当周官方历史快照或确切首次公开原件，只重开受影响日/家族；腾讯混元、Physical Intelligence、Reflection Newsroom 和以前受限的准确 OpenReview/HF 请求保持停止，不作为零，不能重试、绕路或转交。
- **Meta Apr08 Safety PDF：** 当前同 URL 的 160 页 May26 版不是 April 原件；缺发布方精确版本/PDF。未把更晚修订的评价视为本周时点证据。可接受原 April 报告或正式同版本清单；仅复核该报告。
- **精确 arXiv/CMS 例外：** 07397 现只能限 04-09～04-10 两日，03263 仍跨周且 04-11 元数据不足作实质修订；02947 的 April 原首公告仍需能解释 OAI 版本身份冲突的官方原件。Seed 09258 的 arXiv 事件是 04-13，07026 的 arXiv 是 04-09，较早 CMS 对这两个家族仍需实际精确当时正文，不能日期倒灌。保留相邻 Daily 已知中心争议、身份冲突及非同时版本，不拿这些保留项支持新增、Books 或覆盖结论。
- **窗外或已采用：** legacy 04-12 行不改；没有把 04-14 公告批次搬回旧日。GameWorld 与其它已接受日级证据不新评分。ICLR、MLSys、NSDI 活动与 04-01 MLPerf 发行不扩本窗。

## 6. 复核

复核者：`root`（非周报作者）；Ch66 写后复核：`w15_recover`（非书稿写入者）。

结论：通过

实际核七份日窗、31 条旧档冻结、29 个周频及事实触发。六个新增与 SGLang 的无重复计分版本事件逐项核：FlashInfer post3 的实际互斥修正不回填 post1/post2，SGLang 仅继承依赖；Gemma 的单次前向 donor K/V 不由跨调用缓存开关控制；WildDet3D 的作者文章、稍后的 arXiv 版和代码事件分开，深度与提示信息不可混算。PRAISE 与 KV offload 精确 v1 的官方公告/登记联合边界均在单一北京时间自然日，核前缀 credit 责任及低秩近似与选择器的两种失真，未借后版或外推吞吐。

核 MirrorCode 查询权限、隐藏对照与非实测的人类用时；`w15_recover` 独立对读实际 Ch66 写入及相邻段落。负例定点抽检含 Sakana 单一应用、Ray 签名时间、窗外会期与 Meta 同链接后版，保留受限与具名日期缺口；不把抽检写成穷尽。V3 格式与一致性、局部链接及空白检查已单独执行通过，不替代语义验收。
