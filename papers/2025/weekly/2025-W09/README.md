# Weekly Research — 2025-W09

**规范：** V3
**窗口：** 2025-02-23 ～ 2025-03-01
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-08T10:27:38+08:00

## 1. 结论

本周是周日 `03-02` 汇编前结束的七个完整北京时间自然日。已逐份复用 `02-24～03-02` 的七份验收 Daily，未把日报计数相加。`2040758` 的旧稿属于 `02-24～03-02` 来源窗，只用于查漏，旧日期和评审结果不沿用。

DeepSeek 开源周的预告与六天实际交付分离，Day 1–6 都有已验收的日级证据。§3 审完 **8 个家族**，含两项 FAST 正式版新增对照，不重计原论文；共 5 项深入、3 项标准。JAX 已经确版源码复校。Ch45 冷层读集的探测与回退、Ch47 全空 KV 的输出与统计边界都已实际写入并通过独立 POST；原日报实写按回执复用。TensorRT-LLM 开发版有 wheel，但具体重要变化未证。

## 2. 来源覆盖

日源的七日窗口、具名限制、旧稿隔离与独立回执汇总在 [Daily 复用](./_sources/DAILY_REUSE.md)；周源的实际 URL、版本、时戳、分页和筛选依据在 [周源记录](./_sources/WEEKLY_DISCOVERY.md)。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | 七份 Daily 的 Research 源项；[03-01 GPT-4.5](../../03/01/README.md#4-证据与知识整合)发布直播及周源 METR 同核对读 | 已检查 | 03-01 的 RSS 卡片 XML 非独立复取，不扩大已确认模型事件。 |
| SRC-ANTHROPIC | 七日 Research、Engineering、Alignment 分栏；[03-02 作者原件补查](../../03/_sources/daily-20250302/SOURCES_A.md#补查anthropic-alignment-science-blog)用于两项具名日戳 | 已检查 | 日期补查不把历史目录缺证抹掉；层次摘要进入周级初筛，02-12 另一篇窗外。 |
| SRC-GOOGLE-AI | 七份 Daily 的 DeepMind 与 Google Research，含 [03-02 官方年/题检索](../../03/_sources/daily-20250302/SOURCES_A.md#补查google-research-论文目录) 两组各至 p3 | 受阻 | 年粒度主题检索不替代同期日档；指定暂停家族不访问。 |
| SRC-META-AI | 七份 Daily 的 Meta / FAIR 具名及历史入口，含 [03-01 非作者档案](../../03/_sources/daily-20250301/INDEPENDENT_ORG_A.md) | 受阻 | 同期完整旧目录未恢复，不判零。 |
| SRC-QWEN | 复用全部 Daily 官方博客及具名材料边界 | 已检查 | 无新增周级具名缺件。 |
| SRC-DEEPSEEK | [Day 0–6 定位与精确提交](./_sources/DAILY_REUSE.md#旧稿隔离与逐日-deepseek)；核实际发布、工件与审阅 | 已检查 | 预告不计；后续更新不反推首发。 |
| SRC-MOONSHOT | 七份 Daily 的 Kimi Blog、仓库和具名 Moonlight 公布/修订 | 受阻 | 历史切片受限；已确认 02-23 首发，另一 SHA/PDF 公开证据不足。 |
| SRC-TENCENT-HUNYUAN | 复用用户暂停记录 | 受阻 | 暂停全部相关/不可隔离材料；未访问或替代镜像。 |
| SRC-ZAI | 七份 Daily 官方研究目录和具名材料 | 受阻 | 部分目标日历史目录未恢复。 |
| SRC-BYTEDANCE-SEED | 七份 Daily 论文、技术 Blog；定点对读 COMET、SeTok | 受阻 | 早期著录与可读版本的缺件见 §5；不触碰 AI for Science。 |
| SRC-BAIDU-ERNIE | 七份 Daily 官方技术目录与具名记录 | 受阻 | 定点旧目录受限，不判零。 |
| SRC-XIAOMI-MIMO | 七份 Daily 官方历史和公开起点核验 | 不适用 | 日源记录可核的正式公开入口起于本窗后。 |
| SRC-MINIMAX | 七份 Daily 中英文官方技术入口和具名记录 | 受阻 | 部分日期缺完整旧技术切片。 |
| SRC-ARXIV | 复用七份 Daily 的主题切片、版本、日期回执；02-23 与 03-01 非常规公告日 | 已检查 | 具名早稿、重要修订与个别公告原件限制见 §5；未运行 Catchup。 |
| SRC-MISTRAL | 官方 News 的 Saba 02-17 至 OCR 03-06 | 已检查 | 该技术发布切片无当窗入选。 |
| SRC-AI2 | Papers、Research `o=81` 02-11 至 03-26；olmOCR 作者发布和 v1 | 已检查 | 两个事件已获 Daily 审阅，不重列。 |
| SRC-BLACK-FOREST-LABS | Research 旧端 05-29，Blog 01-16/05-29 与 sitemap | 已检查 | 可见索引未命中；不覆盖已迁或撤下的非索引页。 |
| SRC-PHYSICAL-INTELLIGENCE | Research 的 Hi Robot 作者页对读同族原论文 | 已检查 | 02-28 Daily 已审；不按网页日重新拆一项。 |
| SRC-WORLD-LABS | Research & Insights 可见旧档 2024-12-02 至 2025-09-16 | 已检查 | 约束为该官方目录。 |
| SRC-SSI | Updates/主页 2024-09-04 至 2025-07-03 的公开更新序列 | 已检查 | 未见当窗技术成果。 |
| SRC-REFLECTION-AI | Blog 和 News 现行索引，旧主题仅补检 | 受阻 | 未恢复当窗有界官方目录。 |
| SRC-AMI-LABS | Updates/主页 2026-03-10 正式公开启动 | 不适用 | 无同期来源。 |
| SRC-THINKING-MACHINES | Connectionism 最早可见 09-10；News 区分公司公告 | 已检查 | 不用后续技术博客覆盖当窗。 |
| SRC-PRIME-INTELLECT | Blog，SYNTHETIC-1 02-20 至 INTELLECT-2 04-15 | 已检查 | 窗内 02-28 融资/路线说明无新机制。 |
| SRC-SAKANA-AI | 官方 Blog 01-30 TAID→02-25 整理→03-03 纠错，TAID v3/v4 和作者后续说明 | 已检查 | TAID 无机制改动；Sakana CUDA 初稿测量不采用，见 §5。 |
| SRC-RECURSIVE | Recent Stories/主页 2026-05 公开启动 | 不适用 | 无同期来源。 |
| SRC-MIND-LAB | Publications/Updates 可见最早 2026-05 | 受阻 | 无当窗有界旧档，不能据此断言不存在。 |
| SRC-SAND-AI | 组织、MAGI-1、MagiAttention 现存公开工件，自 04 月的可定位发布 | 已检查 | 可见具名制品无当窗技术发布。 |
| SRC-EVERMIND | EverCore 主页及 2025-12-12 EverMemOS 发布 | 受阻 | 未恢复 02 月同源有界档案。 |
| SRC-METR | 官方 Blog 02-14～03-05；02-27 作者报告与 OpenAI System Card §3.4/图 1 | 已检查 | 同份早期 checkpoint 实验与 50% horizon 图，不重复计。 |
| SRC-PYTORCH | releases p2，2.6.0→2.7.0 | 已检查 | 正式发行范围同 [记录](./_sources/WEEKLY_DISCOVERY.md#周源实现与发行)。 |
| SRC-MEGATRON-LM | releases p5，0.11.0rc0→0.11.0 | 已检查 | 未全面扫描未打标提交。 |
| SRC-DEEPSPEED | releases p4，0.16.4→0.16.5 | 已检查 | 无窗内正式版。 |
| SRC-VERL | releases p2，0.2.0.post2→0.3.0.post0 | 已检查 | 无窗内正式版。 |
| SRC-VLLM | releases p7/p6，0.7.3→0.8.0rc1 | 已检查 | 不以 PyPI 日期代替 GitHub 版。 |
| SRC-SGLANG | releases p5，0.4.3→0.4.4，另查 PyPI post2→post3 | 已检查 | 无窗内 tag 或所核范围的 PyPI post。 |
| SRC-TRITON-LANGUAGE | Release 首页未达，回查指定 v3.2.0、v3.3.0 与两版 PyPI | 已检查 | 命名发行边界；不与 Triton Inference Server 混同。 |
| SRC-FLASHINFER | Releases p37/p38，两个固定 tag 与两份 sdist | 已检查 | 同一候选家族内两次事件，需分别审阅。 |
| SRC-NCCL | Releases 可见分页、历史 tag、NVIDIA 同两版 release notes 与 PyPI | 已检查 | Tag、厂商记录、wheel 上传分开，无窗内所核命名版。 |
| SRC-HF-TRANSFORMERS | Releases p11/p12，SigLIP-2→AyaVision，通用 PyPI 4.49.0→4.50.0 | 已检查 | 模型专版不等于通用发行。 |
| SRC-KSERVE | Releases p3，0.15.0-rc0→rc1 | 已检查 | 无窗内发布。 |
| SRC-RAY | Releases p4，2.42.1→2.43.0→2.44.0，精确 PyPI | 已检查 | 两个公布时钟独立、同落北京时间 02-28。 |
| SRC-MCP | 首页协议发行，2024-11-05 至 2025-03-26，加 Python SDK 近邻 | 已检查 | 未见窗内协议变化，SDK 不代替协议。 |
| SRC-JAX | GitHub 0.5.0/0.5.1 的实现、对照测试、0.5.1 固定 CHANGELOG 与 PyPI | 已检查 | 固定版日志没有现代回填的条目；正式发行北京 02-25，静态实现独立支撑缩小后的命题。 |
| SRC-USENIX | FAST’25 官方议程、固定 proceedings 及三个 camera-ready 的早稿对照 | 已检查 | IMPRESS/GeminiFS 已审；另纳 Mooncake/FusionANNS 新对照，不重计初稿；LeapGNN 仍去重。 |
| SRC-TENSORRT-LLM | GH p9 stable 两侧、PyPI 精确 dev sdist、NVIDIA 同版 wheel 索引 | 受阻 | 缺能把真实 dev 构建与当窗重要执行变化绑定的原件。 |
| SRC-OPENREVIEW | 定点 COMET、TAID、Daily 的有关根稿和日期缺口 | 受阻 | 同正文的早期公开权限/时间受阻；不全扫，不访问暂停家族。 |
| SRC-MLSYS | COMET 正式稿与早期 Seed 索引核对 | 受阻 | 正式稿不能补 02-27 可读证据；02-28 arXiv 已由 Daily 审。 |
| SRC-DEEPEP | Day 2 的已验收 Daily 与首发固定实现 | 已检查 | 不把高吞吐内核指标当 decode SLO。 |
| SRC-DEEPGEMM | Day 3 的已验收 Daily 与首发固定实现 | 已检查 | 不由 FP8 核速率推出线上吞吐。 |
| SRC-MLCOMMONS | 实查资料未出现当窗新轮次或规则的触发信号 | 未触发 | 未扩成榜单扫描。 |
| SRC-STANFORD-CRFM | 无 HELM 变更线索 | 未触发 | 不等于证明该机构全无发布。 |
| SRC-LM-EVAL-HARNESS | 无影响复现的具名实现变化线索 | 未触发 | 未扫全部提交。 |
| SRC-LLAMA-CPP | Daily 的历史比较不是本窗新机制线索 | 未触发 | 不扫高频版本。 |
| SRC-TORCHTITAN | 无具名训练参考实现变化线索 | 未触发 | 未扩扫。 |
| SRC-KUBEFLOW | 无生命周期变化的具名线索 | 未触发 | 未扩扫。 |
| SRC-LLM-D | 无当窗具名触发 | 未触发 | 未扩扫。 |
| SRC-GATEWAY-INFERENCE | 无具名 API 路由变化线索 | 未触发 | 未扩扫。 |
| SRC-KUEUE | 无具名准入/配额机制线索 | 未触发 | 未扩扫。 |
| SRC-A2A | 无具名当窗协议线索 | 未触发 | 未扩扫。 |

## 3. 候选与判断

独立准入与作者侧证据按实际进度分开。Daily 已处理事件不入表；FAST 只列同家族当窗新实验，不重复评分。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [FlashInfer 0.2.2 / 0.2.2.post1](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.2.2) | 2025-02-24 | paged MLA 与空 KV 的执行边界；02-27 post1 改 split-K 合并与中间精度；2+2+2=6 | 深入完成 | 整合：`INFER-PAGED-ATTENTION` [Ch47 分页状态消费](../../../../books/part-05-inference-system/47-pagedattention.md#分页状态如何交给其它算子) |
| [JAX 0.5.1](https://github.com/jax-ml/jax/releases/tag/jax-v0.5.1) | 2025-02-25 | 抽象值原有 sharding 开关由默认关变为 NamedSharding 默认参与追踪身份；2+2+2=6 | 深入完成 | 仅报告：固定版本兼容边界，不据此改分布式布局章节。 |
| [IMPRESS](https://www.usenix.org/conference/fast25/presentation/chen-weijian-impress) | 2025-02-25 | 分层 KV 读取：按每层探测头一致性决定是否共享选中的位置；3+2+2=7 | 深入完成 | 整合：`INFER-KV-CACHE` [Ch45 Eviction 与 Offload](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#eviction-与-offload) |
| [GeminiFS](https://www.usenix.org/conference/fast25/presentation/qiu) | 2025-02-25 | GPU 直接文件 I/O 与 host 文件管理分离；2+2+2=6 | 标准完成 | 已有覆盖：`PLATFORM-FOUNDATIONS` [Ch57 快路径与验收分责](../../../../books/part-06-ai-infrastructure/57-what-is-ai-platform.md#control-planedata-plane-与-evidence-plane)。 |
| [Mooncake FAST’25](https://www.usenix.org/conference/fast25/presentation/qin) | 2025-02-25 | 重要修订，不重复评分：[2024 v3](https://arxiv.org/html/2407.00079v3) 后补同每节点容量的本地/全局缓存对照。 | 深入完成 | 仅报告：等节点容量的命中及计算对照，不改跨池时延边界。 |
| [FusionANNS FAST’25](https://www.usenix.org/conference/fast25/presentation/tian-bing) | 2025-02-25 | 重要修订，不重复评分：[2024 v1](https://arxiv.org/html/2409.16576v1) 后补仅加速距离计算的 GPU 基线。 | 深入完成 | 仅报告：具名搬运反例，不改检索、RAG 的整体质量边界。 |
| [Anthropic：Monitoring computer use via hierarchical summarization](https://alignment.anthropic.com/2025/summarization-for-monitoring/) | 2025-02-27 | 将会话摘要的事实准确性和遗漏分开评估；2+2+2=6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66 分开检查支持与覆盖](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#验证没有遗漏必须先建立应出现事实的-inventory)。 |
| [Ray 2.43.0](https://github.com/ray-project/ray/releases/tag/ray-2.43.0) | 2025-02-28 | 批作业执行入口与在线模型路由分层，同一后端不证明共享运行状态；2+2+1=5 | 标准完成 | 仅报告：两条 α API 的选型与兼容性，不改变平台原有责任边界。 |

## 4. 证据与知识整合

### [FlashInfer 0.2.2 / 0.2.2.post1](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.2.2)

分别核 [两个 GitHub release 与两个 sdist 上传](./_sources/WEEKLY_DISCOVERY.md#确版与初筛候选)，后者不是前者的时钟。[0.2.2 #887](https://github.com/flashinfer-ai/flashinfer/pull/887.patch) 是 SM90 的 FA3-style paged MLA 路径；[#868](https://github.com/flashinfer-ai/flashinfer/pull/868.patch) 令空 KV 仍产生一个零跨度计划，从而不丢 query。新零长用例比较输出值，但显式跳过 LSE 对照。02-27 的 [post1](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.2.2.post1) 为 CTA 各定合并范围，改 split 规划；`partial_o` 变为输出 dtype，`partial_lse` 仍是浮点 `float`，不是整个归一化都转半精度。更少 workspace 或局部合并开销不证明误差等价或吞吐；[代码证据](./_sources/EVIDENCE.md#flashinfer空历史与分段中间状态)。[Ch47](../../../../books/part-05-inference-system/47-pagedattention.md#分页状态如何交给其它算子) 已在忽略空段的公式旁补全「全部为空仍须完成 query 输出」，并要求单验空行统计。

### [JAX 0.5.1](https://github.com/jax-ml/jax/releases/tag/jax-v0.5.1)

[0.5.1 固定 CHANGELOG](https://github.com/jax-ml/jax/blob/jax-v0.5.1/CHANGELOG.md#L17-L38) 没有现代 docs 回填的 Breaking changes。结论由[两版源码与测试对照](./_sources/EVIDENCE.md#jax-050--051静态追踪而非现代说明回填)独立支持：两版 `pjit` tracing key 原本已包含 `in_avals`；0.5.0 只有显式打开默认关的 sharding-in-types 才给 `ShapedArray` 带该信息；0.5.1 对 `NamedSharding` 规范化 abstract mesh/spec 后无旧开关，hash/相等比较都包含 sharding。物理上同一设备不保证 trace hit；未复现实际 tracing/unified compile 次数，原有下游 lowering 计数测试不能当新命题的实测。Gloo 变化可确认为 CPU 分布式 client 已初始化且 collectives 未显式给定时的默认选择，旧版可选 Gloo，非新算法，不另占一项。仅报告具体兼容性，不改负责布局/通信的 [Ch37](../../../../books/part-04-training-system/37-tensor-parallel.md)。

### [IMPRESS](https://www.usenix.org/conference/fast25/presentation/chen-weijian-impress)

[固定 PDF §4.3–4.4、图 9/11](https://www.usenix.org/system/files/fast25-chen-weijian-impress.pdf#page=8)：以少数头的真实 Key 和本次 query 探测一致性，相似度过阈值才向其他头推广同一读集；不够时回到逐头选取，为确定读集可加载各头的候选 Key，但最终 attention 仍只消费所选 K/V。另将常用的 KV 重排在同一 I/O chunk 并按重要性管理缓存。图 11 的 PIQA 反侧在保留 25% 下调阈值，加载的键约为原 1/4，准确率 79.1%→77.5%；这是阈值扫幅，不是生产配置保证。[§6.1–6.5/图 15–25](https://www.usenix.org/system/files/fast25-chen-weijian-impress.pdf#page=11)：单 A100、单 SSD、OPT 6.7/13/30B，人工共享 few-shot 前缀；有重新全算、修改过的 AS-like（关闭 scheduler-aware 优化）和加 H2O/LRU 或 LFU 的对照。RTE/OPT-30B p99 TTFT 为 2.95s，对全重算 3.9s、AS+H2O+LFU 5.9s；实际优势随前缀长度/负载变，缩短 30B 前缀避免 OOM，不能做等长度跨模型对比。探测额外读与计算、重复 Key 存储、后台重排都付费。Ch45 保留磁盘驻留、近似读集、完整读取和重算的分责，已在离线索引后补本次 query 的探测成本和逐层回退。

### [GeminiFS](https://www.usenix.org/conference/fast25/presentation/qiu)

[FAST PDF §3.1–3.4](https://www.usenix.org/system/files/fast25-qiu.pdf#page=7) 在文件内维护供 GPU 消费的块映射等元数据，host 管文件管理，GPU 与 CPU 各设 NVMe 队列，GPU 页缓存与持久化的 sync 接口分开；libGemini 不实现完整 POSIX 崩溃语义。[§4.1 / Fig.6](https://www.usenix.org/system/files/fast25-qiu.pdf#page=11) 在同机 EXT4/Optane，禁 GeminiFS cache，比较 4 KB 读随并发的变化，BaM 走 raw 设备并非同等文件抽象。[§4.3 / Fig.11](https://www.usenix.org/system/files/fast25-qiu.pdf#page=13) 只测三步，分激活是否 offload；文中 `GPT2-124M` 同段又称 1.5B，故不采用模型规模或复述为完整训练，未验恢复/写耐久。已有 [Ch57](../../../../books/part-06-ai-infrastructure/57-what-is-ai-platform.md#control-planedata-plane-与-evidence-plane) 的通用文件语义与专用快路径分责，及 [Ch35](../../../../books/part-04-training-system/35-checkpoint.md) 的 checkpoint 完成合同；该原型不改变两章结论。

### [Mooncake FAST’25](https://www.usenix.org/conference/fast25/presentation/qin)

[§5.3.2/Fig.10](https://www.usenix.org/system/files/fast25-qin.pdf#page=12)：十个 prefill 节点、每节点 3M tokens、固定输出 1，对照已做 prefix-aware routing 的本地缓存与允许共享/主动迁移的全局缓存。早期 v3 的真实 trace 拿 PD 集群对 vLLM，不是该对照。图 10 的局部 GPU 时间与命中数据不能证明交付时延；正式稿 §5.4.2/Fig.13 在另一项合成带宽实验中还观察到低带宽 TTFT 反退，不能合并成生产的统一吞吐倍数。现有 Ch45 冷层实际可读、Ch55 跨池搬运和回退规则未因这组工作点改变，只留正式版补充对照。[复核原件](./_sources/EVIDENCE.md#fast25camera-ready-与窗前版本逐篇对读)。

### [FusionANNS FAST’25](https://www.usenix.org/conference/fast25/presentation/tian-bing)

[§5.1/Fig.9](https://www.usenix.org/system/files/fast25-tian-bing.pdf#page=10)在三个十亿级数据集限定 Recall@10=90%，并限制多线程延迟相对单线程涨幅，把仅由 GPU 做距离计算的 SPANN-GPU、DiskANN-GPU 加入对照；两者反不及各自原始实现。比较含数据搬运，比沿用摘要倍率更能区分局部算力和服务吞吐，但没有单独控制 PCIe 归因，也不是检索后 reader 质量或完整 RAG 的净收益。Ch76 已将数据、检索结果和 reader 各自验收；这里只留有限反例。[复核原件](./_sources/EVIDENCE.md#fast25camera-ready-与窗前版本逐篇对读)。

### [Anthropic：Monitoring computer use via hierarchical summarization](https://alignment.anthropic.com/2025/summarization-for-monitoring/)

作者日期只有 02-27，可能时区的区间都在周窗，不补造日级实际时刻。原文 **Ensuring Summary Quality / Fig.3** 用作者团队将单交互摘要对照原始输入输出，区分有无幻觉与有无遗漏；四级量表合并 “Mostly” 及以上，分别为 96% 与 98%。这里是这个样本上的人审汇总，不是独立第三方或监控检出率；作者明说更高层使用摘要较难建立参照，不能沿用单交互读数，更不能以摘要取代证据或授权。[Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#验证没有遗漏必须先建立应出现事实的-inventory) 已要求分别评 support/coverage，[Ch69](../../../../books/part-06-ai-infrastructure/69-trace.md) 仍管原始事件。只采用非操作性防御评价，没有攻击、对抗、规避或流程复现。

### [Ray 2.43.0](https://github.com/ray-project/ray/releases/tag/ray-2.43.0)

[固定 tag 的 `ray/data/llm.py`](https://github.com/ray-project/ray/blob/ray-2.43.0/python/ray/data/llm.py#L159-L238) 已导出 `build_llm_processor`；批作业可自持 vLLM replicas 或走 OpenAI-compatible endpoint，后者的模型生命周期不由批 processor 管。[2.43 同版官方发布说明](https://github.com/ray-project/ray/releases/tag/ray-2.43.0)将 `VLLMService` 的服务 engine 与 `LLMRouter` 入口分开，多模型注册不等同于共享 KV。没有同负载吞吐、故障恢复或 API 稳定性对照。只报告两个 α 入口的版本边界，[Ch57](../../../../books/part-06-ai-infrastructure/57-what-is-ai-platform.md) 的平台责任与 [Ch62](../../../../books/part-06-ai-infrastructure/62-gateway.md) 的路由责任不改。

### 已验收材料的周级综合

1. **开源周的证据从运行部件到服务系统逐步增加，不能倒推。** [FlashMLA](../../02/25/README.md#4-证据与知识整合) 对齐算子形状和精度，[DeepEP](../../02/26/README.md#4-证据与知识整合) 区分通信路径，[DeepGEMM](../../02/27/README.md#4-证据与知识整合) 只提供特定 kernel 读数；[Day 4](../../02/28/README.md#4-证据与知识整合) 的代码、均衡和 trace 证据不同于 V3 已有机制。在 [Day 6](../../03/02/README.md#4-证据与知识整合) 首度获得这轮端到端配置读数时，仍要区分发送侧、接收侧和可用于 SLO 的分母；已有 Ch49/55/56 去处不再写入。
2. **读的接口、负载和结果是三份合同。** [Day 5](../../03/01/README.md#4-证据与知识整合) 的 3FS/FUSE 及原生接口都不是 checkpoint 已提交；聚合读、GraySort 及最忙 KV 客户端峰值来自不同负载。沿用 Ch57 已写下的验收分责；不拿这些结果作 GeminiFS 或 IMPRESS 的控制组，也不补写工程成果。

## 5. 缺口与下一步

**可继续执行：** 无。JAX 确版、两项 FAST 新对照、最终报告及两处 Books 的实际文本已经非作者独立复核；不能用七份 Daily 的通过代替本周终验。

**本窗终态保留项：** [具名日级缺口与重开条件](./_sources/DAILY_REUSE.md#具名缺口的周级定点对读)列出 COMET 早期 Seed 原件、OpenReview 早稿、Moonlight 次要制品 SHA、受限目录等；不重复请求一致的同一原件，不用于正面证据、Books 或无遗漏断言。恢复材料限同期有界官方档案/具名绑定原件，不接收后发同名论文、空搜索或无权限快照；指定暂停仅授权恢复。Reflection、Mind Lab、EverMind 缺带窗边界的历史目录，取得官方可读同期档或具名作品再开各自一行，不声称零。

**开发版与纠错：** [TensorRT-LLM dev2025022500](./_sources/WEEKLY_DISCOVERY.md#代表性排除定点保留与未触发) 要厂商当期 build→SHA/变更清单及公开日期，只有 PyPI 占位或后来的 stable 都不足。[Sakana 作者纠错](https://sakana.ai/ai-cuda-engineer-post-mortem/) 只支持原性能证据不可采；不恢复未纠正方法或复现。若后来出现正式纠正版和同条件独立正确性校验，只回该纠正版真正公开的窗，不将 03-03 当本窗发布。

## 6. 复核

复核者：本次独立 Codex（非 W09 作者、非两处 Books 写入者）。

结论：通过

[独立终验与实际 POST](./_sources/INDEPENDENT_FINAL.md)核七份 Daily 的路径、窗口和独立回执、周源实际停止范围、八项确版证据、两项 FAST 当窗新增差额，以及 Ch45 `SF-2025-USENIX-IMPRESS`、Ch47 `SF-2025-FLASHINFER-868` 的落盘正文、双侧与末注。已查代表排除、重要纠错与具名外部保留，不作全网或未查附件覆盖声明。只做静态读回，未运行模型或 GPU 回归。V3 validator 通过，只证明结构及可判定的一致性。
