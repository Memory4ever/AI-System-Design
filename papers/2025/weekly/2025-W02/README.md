# Weekly Research — 2025-W02

**规范：** V3
**窗口：** 2025-01-05 ～ 2025-01-11
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-08T09:48:32+08:00

## 1. 结论

本周的三项新增工程证据都要求把**组件自身的行为**和**系统实际生效的配置**分开验收。Transformers v4.48.0 调整了候选输入的设备边界和 Attention 后端适配入口，不改变 Attention 数学语义。SGLang 两个 `0.4.1` post 版把 EAGLE 接入服务，但在所查的发布包里，启用它同时关闭了三条常用的调度路径。NCCL 2.24.3 则把“无合法 collective 算法怎么办”与“运行中如何观察停滞”变成独立问题：配置拒绝不是故障观测，观测也不是恢复。

正式窗口为周日 01-12 汇编前的七个北京时间自然日，逐份复用 [7 份已验收 Daily](./_sources/DISCOVERY.md#daily-复用与裁决)，不重复报告其候选、证据或 Books 写入。Git `2040758` 旧稿的周一至周日窗口、评分和完成声明不继承。本周新增 **3 个材料家族**，独立复核通过：1 项标准审阅、2 项定点深入；2 项已有覆盖、1 项整合 Ch68。受阻的历史目录和具名日期不作为本周的正面证据或无遗漏断言。

## 2. 来源覆盖

[来源底稿](./_sources/DISCOVERY.md)保存七份日报的逐日标题、窗口、原始记录、独立身份、Git 旧稿隔离、周级入口及各自的分页和日期字段。日报原件中的可判定限制继续有效；不重新抓全组，不用 arXiv Catchup，不查暂停来源或家族。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | 七份 Daily §2 的 Research 记录与实际日界 | 已检查 | 只覆盖原日报枚举切片。 |
| SRC-ANTHROPIC | 七份 Daily 的 Research/News，保留 [01-06 作者 SWE-bench 事件](../../01/07/README.md#claude-swe-bench-performance) | 已检查 | 发布卡与限条件作者成绩不作独立生产证据。 |
| SRC-GOOGLE-AI | Daily 的 DeepMind 和 Google Research Pubs/Blog 日期段逐日复用 | 受阻 | Google Research Pubs 历史日级目录缺段，用户暂停的单一家族不搜索、不改道。 |
| SRC-META-AI | Daily 的 Meta Blog/FAIR、作者稿入口 | 受阻 | [01-10 来源窗](../../01/11/README.md#2-来源覆盖)的 FAIR 目录不由作者稿或现行博客补齐。 |
| SRC-QWEN | 七份 Daily Blog，复用已审报告和 Qwen2.5 v2 的归因差额 | 已检查 | v2 公开日仍不定，按 §5 隔离，不用后版发布日期。 |
| SRC-DEEPSEEK | 七份 Daily 官方发布/技术页与同家族记录 | 已检查 | 只覆盖原日报实际范围。 |
| SRC-MOONSHOT | 七份 Daily 作者平台 Blog 与 MoonshotAI 仓库定点 | 已检查 | 不以现行目录反证未刊的旧稿。 |
| SRC-TENCENT-HUNYUAN | 只读 Daily 已保留的停止指令；无新访问 | 受阻 | 整源暂停；仅获明确新授权才定点重开。 |
| SRC-ZAI | 七份 Daily Research、release notes、官方 repo；复用 MotionBench 和 01-08 CogVideoX 证据 | 受阻 | 已确认的具名事件不补齐当时的 Research 日目录。 |
| SRC-BYTEDANCE-SEED | 七份 Daily 的论文/技术目录和已明确的活动触发 | 已检查 | 征稿并非正式论文批次，不扫会议。 |
| SRC-BAIDU-ERNIE | 七份 Daily 技术博客、发布与 ERNIE 仓库，保留原日级边界 | 受阻 | [01-06 来源窗](../../01/07/README.md#2-来源覆盖)缺文心研究目录；千帆平台日志不能代替。 |
| SRC-XIAOMI-MIMO | Daily 核目标周早于 MiMo 当前研究入口的公开起点 | 不适用 | 不纳入其他组织或作者此前的独立研究。 |
| SRC-MINIMAX | 七份 Daily 的研究/技术、Agent 目录和具名相邻作者公告 | 受阻 | 01-05～07、01-09 缺覆盖目标日的原始研究目录；相邻产品公告只证明其自身。 |
| SRC-ARXIV | 复用七份主题切片、去重、原版本和日期联合界；具名缺口按 [§5](#5-缺口与下一步) 定点复查 | 受阻 | 部分精确公告、修订或更早正文不可取得；不把周内日期范围截成某一天。 |
| SRC-MISTRAL | [Research 分类](https://mistral.ai/news/?category=Research)与[官方发布日志](https://docs.mistral.ai/resources/release-notes)跨 2024-11-18／2025-01-13 | 已检查 | 已查范围无本窗条目，01-13 Codestral 不入窗。 |
| SRC-AI2 | [Papers](https://allenai.org/papers)精选目录；[Latest `o=81`](https://allenai.org/research?o=81)跨 2024-12-10／2025-01-21；核 1 月通讯、OLMo 2 原发布、精确 v1 DOI | 受阻 | Latest 可见目录无窗内条目，OLMo 2 技术报告的登记上界 01-03；精选论文目录不能替代同期日级档。 |
| SRC-BLACK-FOREST-LABS | [Research](https://bfl.ai/research)目录至 05-29；[Blog](https://bfl.ai/blog)内嵌 `publishedAt` 日期跨 01-02／01-16 | 已检查 | 当前目录在相邻两日间无列出的帖子；不外推未归档页面。 |
| SRC-PHYSICAL-INTELLIGENCE | [Research](https://www.pi.website/blog)相邻 FAST 2025-01-16 与 π0 2024-10-31 | 已检查 | 无当窗目录条目，不把后续 artifact 当本周首次公开。 |
| SRC-WORLD-LABS | [Research & Insights](https://worldlabs.ai/blog)研究、News 两栏均跨过周窗 | 已检查 | 可见研究条目相邻为 2024-12-02／2025-09-16。 |
| SRC-SSI | [Updates](https://ssi.inc/updates)三块至 2024-09-04，与 2025-07-03 相邻 | 已检查 | 无当窗公开目录项，不从融资推断技术。 |
| SRC-REFLECTION-AI | [Blog](https://reflection.ai/blog)、[Newsroom](https://reflection.ai/newsroom)，有界检索定位窗后 Asimov 发布 | 受阻 | 现行可见数据晚于周窗；需要同期公开技术目录或具名原文。 |
| SRC-AMI-LABS | [官方 Updates](https://amilabs.xyz/updates)标 2026-03-10 公开启动 | 不适用 | 不将团队成员公开启动前的独立工作归到该源。 |
| SRC-THINKING-MACHINES | [Connectionism](https://thinkingmachines.ai/blog/)、[News](https://thinkingmachines.ai/news/)到末页；机构公开亮相为 2025-02-18 | 不适用 | 核的是该机构公开来源，不是筹建期活动。 |
| SRC-PRIME-INTELLECT | [官方 Blog](https://www.primeintellect.ai/blog)跨 2024-11-29／2025-01-06／01-21 | 已检查 | 01-06 唯一窗内技术条目为暂缓的 AI for Science，仅据题名排除。 |
| SRC-SAKANA-AI | [Blog](https://sakana.ai/blog/)跨 2024-12-24／2025-01-15，核官方 org 与 Transformer² 当期公告 | 已检查 | 作者公告在窗后，精确 arXiv 日期跨周边界仍另行隔离。 |
| SRC-RECURSIVE | [Updates](https://recursive.com/updates)最早为 2026-05 机构公开消息，第一个所见技术结果为 06-11 | 不适用 | 目标周早于公开机构来源。 |
| SRC-MIND-LAB | [Publications](https://www.mindlab.im/publications)、[Updates](https://www.mindlab.im/updates)早端；机构介绍为 2025-12-01 | 不适用 | 目标周早于公开机构来源。 |
| SRC-SAND-AI | [官方 Research](https://sand.ai/research/)、MAGI-1 Releases 空、MagiAttention Releases p2 五条至 2025-04-21 | 不适用 | 两个登记项目的公开起点在窗后；不推整个团队无更早工作。 |
| SRC-EVERMIND | [Blogs](https://evermind.ai/blogs)可见早端为 2025-09-30，核当前 EverCore 入口 | 受阻 | 未恢复同期研究目录，不能从目录早端推断窗内无事件。 |
| SRC-METR | [Research](https://metr.org/research/)跨 2024-11-22／2025-01-31；[Updates](https://metr.org/blog/)跨 2024-10-11／2025-01-17 | 已检查 | 限于已读研究与更新目录日期段；无窗口技术候选。 |
| SRC-PYTORCH | [Releases p2](https://github.com/pytorch/pytorch/releases?page=2)十条跨 v2.5.1／v2.6.0 | 已检查 | 无窗内可见正式 release。 |
| SRC-MEGATRON-LM | [Releases p5](https://github.com/NVIDIA/Megatron-LM/releases?page=5)十条跨 core_r0.9.0／core_r0.10.0，p6 空 | 已检查 | 限 GitHub release，包元数据全表首次请求超时。 |
| SRC-DEEPSPEED | [Releases p4](https://github.com/deepspeedai/DeepSpeed/releases?page=4)跨 v0.16.2／v0.16.3，p5 均早；PyPI 交叉核对 | 已检查 | 无窗内 release 或包事件。 |
| SRC-VERL | [Releases p2](https://github.com/verl-project/verl/releases?page=2)七条跨 v0.1／v0.2，PyPI 同邻界 | 已检查 | 无窗内 release 或包事件。 |
| SRC-VLLM | [Releases p7](https://github.com/vllm-project/vllm/releases?page=7)跨 v0.6.6.post1／v0.7.0；p8 更早；核 01-10 官方年度回顾 | 已检查 | 回顾不是 V1 机制的当窗实现或可比评测，不准入。 |
| SRC-SGLANG | [Releases p5](https://github.com/sgl-project/sglang/releases?page=5)跨 v0.4.1／v0.4.3；PyPI 两窗内 post 与相邻 tag/diff | 已检查 | 一个家族的两个包事件；不把代码断言当实际执行。 |
| SRC-TRITON-LANGUAGE | [Releases](https://github.com/triton-lang/triton/releases)p2 空；PyPI 3.1.0／3.2.0 跨窗 | 已检查 | 只证指定 Triton 语言分发史，无窗内 artifact。 |
| SRC-FLASHINFER | [Releases p38](https://github.com/flashinfer-ai/flashinfer/releases?page=38)十条；post1 在 2024-12-23 Release，2025-01-09 PyPI 同版本分发 | 已检查 | 既有后端判定修复的分发事件，不作本周新 kernel。 |
| SRC-NCCL | [Releases p2](https://github.com/NVIDIA/nccl/releases?page=2)止于 2025-10、p3 空；官方 wheel 与精确版本说明定点 | 已检查 | 01-07 是 wheel 事件日；不由 Git tag 或 PDF 页眉猜日期。 |
| SRC-HF-TRANSFORMERS | [Releases p12](https://github.com/huggingface/transformers/releases?page=12)跨 4.47.1／4.48.1，仅 4.48.0；p13 全更早 | 已检查 | 4.48.1 的 GitHub UTC 日期为 01-20，北京日期为 01-21，不属于本周。 |
| SRC-KSERVE | [Releases p3](https://github.com/kserve/kserve/releases?page=3)跨 v0.14.1／v0.15.0-rc0，p4 均早，PyPI 同邻界 | 已检查 | 无窗内 release 或包事件。 |
| SRC-RAY | [Releases p4](https://github.com/ray-project/ray/releases?page=4)、[p5](https://github.com/ray-project/ray/releases?page=5)各 10 条，跨 2.40.0／2.41.0 | 已检查 | 限正式 release；PyPI 全表首次请求超时。 |
| SRC-MCP | [规范 Releases](https://github.com/modelcontextprotocol/modelcontextprotocol/releases?page=1)九条，另核 Python MCP 分发 1.2.0／1.2.1 | 已检查 | 无窗内规范或这一路 SDK 事件，不把后补 GitHub Release 当协议原生日。 |
| SRC-OPENREVIEW | 日报已触发的 AgentRefine、SaLoRA、Grokking 仅具名复用；暂停的唯一家族不查 | 受阻 | 相应首公开日期及匿名稿访问限制见 §5；无整场会议扫描。 |
| SRC-LLAMA-CPP | 复用 01-12 日报的 CUDA 三值路径提案，只查原 PR 和对应路径 | 已检查 | 不重入 §3；旧稿的 `llama-cpp-python` 是另一项目。 |
| SRC-JAX | [Releases p3](https://github.com/jax-ml/jax/releases?page=3)十条，0.4.38／0.5.0 跨窗，PyPI 同邻界 | 已检查 | 限旧稿线索的编译/训练发布检查。 |
| SRC-TENSORRT-LLM | [Releases p9](https://github.com/NVIDIA/TensorRT-LLM/releases?page=9)跨 v0.16.0／v0.17.0，p10 更早、p11 空；PyPI 同版本 | 已检查 | 仅正式 release/包，无当窗变更需要采用。 |
| SRC-LM-EVAL-HARNESS | [Release](https://github.com/EleutherAI/lm-evaluation-harness/releases)和 PyPI 跨 v0.4.7／v0.4.8 | 已检查 | 没有当窗发行事件，不能推断普通提交无变化。 |
| 表外：[llama-cpp-python](https://github.com/abetlen/llama-cpp-python/releases/tag/v0.3.6) | 只对旧稿给出的 v0.3.6 核 tag 时间与 changelog，BJT 01-09 | 已检查 | 修复特定 streaming lock 及更新 pin；无额外可推广运行时机制。 |
| 表外：[NVIDIA](https://nvidianews.nvidia.com/news/nvidia-launches-cosmos-world-foundation-model-platform-to-accelerate-physical-ai-development) | 复用报告日 01-07／09 的 CES 和 Cosmos 查证，区分 keynote、模型发布与 arXiv 正文 | 已检查 | 早期附件首公开无额外结论。 |
| 表外：[Stability AI](https://stability.ai/news-updates/stable-point-aware-3d) | 复用报告日 01-10 的 SPAR3D 版本、官方 `datePublished` 与 CES 边界 | 已检查 | 只授具名发布，不扫机构其他项目。 |
| 表外：[Data-Juicer](https://datajuicer.github.io/data-juicer/en/v1.4.4/index.html#news) | 复用报告日 01-12 的作者预览与同期历史 README | 已检查 | 只授具名项目日期，不把后续 arXiv 当同日。 |
| 表外：[NeurIPS 2024](https://proceedings.neurips.cc/paper_files/paper/2024/hash/3f9bf45ea04c98ad7cb857f951f499e2-Abstract-Conference.html) | 复用报告日 01-09 对 `2405.13226v2` 的同核心数字旧证据查证 | 已检查 | 个案去重，不扫会议。 |
| 表外：[ICML 2024](https://proceedings.mlr.press/v235/fei24a.html) | 复用报告日 01-09 对 `2501.03230` 同核正文已在 2024 公布的查证 | 已检查 | 个案去重，不扫会议。 |
| 表外：[AAAI](https://ojs.aaai.org/index.php/AAAI/article/view/34605) | 复用报告日 01-09 仅作具名论文的出版日期边界 | 已检查 | 仅授窗后出版日期，不用于攻击复现或回填 v1 公告。 |
| 表外：[Transformer 设计导读](https://rohitbandaru.github.io/blog/Transformer-Design-Guide-Pt2/) | 复用报告日 01-12 归纳既有机制的排除 | 已检查 | 无改变设计判断的新证据，不另外追时区。 |
| 补检：[HF Daily Papers](https://huggingface.co/papers?date=2025-01-09) | 复用报告日 01-10 保存的单日发现与 ID 筛选 | 已检查 | 推荐和提交日期不是公开日期，不扩周月。 |

## 3. 候选与判断

已在 Daily 处理的同一事件一律不列。状态描述作者本轮的证据审阅，不代替 §6。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [SGLang v0.4.1.post4 与 post5](https://pypi.org/project/sglang/0.4.1.post4/) | 2025-01-06 | 接入 EAGLE 时实际收紧 cache、prefill 和 scheduler 的共存条件，使无草稿基线不能只测同一个算子；2 + 2 + 2 = 6。01-11 后续包属同一家族，精确差额见 §4。 | 深入完成 | 已有覆盖：`INFER-SPECULATIVE-DECODING` [Ch48](../../../../books/part-05-inference-system/48-speculative-decoding.md#从-accepted-progress-到真实成本) 的净费与正确性分账，`INFER-SGLANG` [Ch51](../../../../books/part-05-inference-system/51-sglang.md#framework-到-engine-的配置适配不能静默丢弃参数) 的实际生效配置；历史版本只作案例。 |
| [NCCL 2.24.3](https://docs.nvidia.com/deeplearning/nccl/archives/nccl_2243/release-notes/rel_2-24-3.html) | 2025-01-07 | 不可用的算法选择显式失败，运行中另有不依赖故障 collective 的状态观察；改变升级验证及排障顺序；2 + 2 + 2 = 6。 | 深入完成 | 整合：`PLATFORM-LOGGING` [Ch68](../../../../books/part-06-ai-infrastructure/68-logging.md#collective-timeout-需要冻结-participant-local-history)，在线健康读数与冻结历史分责；严格配置已有 `TRAIN-DISTRIBUTED-TRAINING` [Ch36](../../../../books/part-04-training-system/36-distributed-training.md#从静态通信配置到受验证的-collective-policy) 覆盖。 |
| [Transformers v4.48.0](https://github.com/huggingface/transformers/releases/tag/v4.48.0) | 2025-01-10 | 将辅助候选放到目标模型输入设备，并明确 Attention wrapper/adapter 的选择入口，需要把模型与执行路径分开确认；2 + 2 + 2 = 6。 | 标准完成 | 已有覆盖：`INFER-SPECULATIVE-DECODING` [Ch48](../../../../books/part-05-inference-system/48-speculative-decoding.md#从-accepted-progress-到真实成本) 的候选与验证分责、跨设备状态计费和正确性口径；适配接口只作版本证据。 |

## 4. 证据与知识整合

### [SGLang v0.4.1.post4 与 post5](https://pypi.org/project/sglang/0.4.1.post4/)

同一发布家族：PyPI 先后上传 [post4](https://pypi.org/project/sglang/0.4.1.post4/)（BJT 01-06）与 [post5](https://pypi.org/project/sglang/0.4.1.post5/)（BJT 01-11）。[post3→post4 diff](https://github.com/sgl-project/sglang/compare/v0.4.1.post3...v0.4.1.post4.diff) 新增 `EAGLEWorker` 和服务生成路径，`ServerArgs` 启用 EAGLE 时关闭 RadixCache、chunked prefill 和 overlap scheduler，且 prefill 限单请求、禁用 CUDA graph padding。读取两个已发布 sdist 的 `server_args.py`，确认这些条件都在，不把后续主分支的组合能力写回旧版本。

[post4→post5 diff](https://github.com/sgl-project/sglang/compare/v0.4.1.post4...v0.4.1.post5.diff) 是本窗第二个事件，不重复评分：重排 `eagle_worker.py` 的接受长度传递，补充停止/服务端请求测试。`test_eagle_accuracy` 只定义单段 Llama-2-7B-chat、greedy、8 token 的文本相等断言，另测 EOS 边界；不能代指随机采样分布、全部并发、CUDA 配置或尾延迟。`Session` 控制器在同一包新引入按请求节点 append/replace 的 token 历史管理，这是独立的会话状态变化，不等于物理 KV 永远复用或取消正确。未运行测试或 benchmark，硬件、生产并发与 SLO 不作断言。

需比较的不是“EAGLE 开/关只差一次 draft”：对相同模型、相同有效配置做开关对照，再将开启 EAGLE 的完整 profile 与允许 cache、chunking 和 overlap 的 AR 基线对照，分别看无共享前缀和高前缀复用时的全请求成本。单次接受更多 token 并不能支付被禁用路径的机会成本。Ch48 已将 draft、verify、额外状态/调度和有效提交 token 合并结算，Ch51 已要求记录实际生效配置。保留版本案例，不重写两章，也不外推到其他 SGLang 版本。

### [NCCL 2.24.3](https://docs.nvidia.com/deeplearning/nccl/archives/nccl_2243/release-notes/rel_2-24-3.html)

[NVIDIA 的 2.24.3 CUDA 12 wheel](https://pypi.org/project/nvidia-nccl-cu12/2.24.3/) 于 `2025-01-07T00:30:07.253608Z` 起分发；该日期只授作者 artifact，不是首个内部实现日。官方 release 说明支持的 CUDA 12.2/12.4/12.6 不是对任意网络、拓扑或训练配置的兼容承诺。

**严格选择。** [2.24.3 环境变量文档](https://docs.nvidia.com/deeplearning/nccl/archives/nccl_2243/user-guide/docs/env.html#nccl-algo)说明 `NCCL_ALGO` 支持按 collective 指定可用算法，未知 token 告警并失败；当 `ring` 不是允许值且没有合法算法时，不再隐式回退到 ring，改为失败。`NCCL_PROTO` 也扩成可细分到函数的选择，具体配置和后端适用性必须核对，不把所有失败说成配置一定无效。它把带错值而继续运行换成可见的配置失败，代价是过去依赖隐式回退的部署可能无法直接升级。Ch36 的 Collective Policy 已要求记录可用集合、最终决定与实际设备/拓扑，旧默认策略在无明确限制时仍合理；不再另增一条配置原则。

**运行期健康观察。** [同版 RAS 文档](https://docs.nvidia.com/deeplearning/nccl/archives/nccl_2243/user-guide/docs/troubleshooting/ras.html)的 Principle of Operation、RAS Queries、Sample Output 分别支持每进程线程、经 bootstrap 带外通道聚合状态，以及查询的实际读数边界。此通道不依靠数据面的同一个 collective 完成，但仍依赖进程、带外通信和回复时间；大作业或故障时查询可以延迟或不完整。示例中的一次 collective 计数 `MISMATCH` 可能只是各 rank 采样不同步，只有重复读数持续不前进才值得调查；即便如此也不是根因、设备安全或恢复成功证明。不使用文档的“轻量”描述担保开销或性能，未运行受控训练/挂起实验。

Ch68 已覆盖 watchdog、冻结 rank-local 有界历史、独立 dump 和按 group/sequence 合并；本次在原小节末说明「运行中是否在推进」与「超时前发生了什么」的分责，保留原快照与诊断回退。[写前与读回记录](./_sources/BOOKS_PRE.md)保留了采用边界，不将 RAS 写成 root cause 或恢复证明。

**同版其他约束。** 精确 [2.24.3 类型表](https://docs.nvidia.com/deeplearning/nccl/archives/nccl_2243/user-guide/docs/api/types.html#nccldatatype-t)对 E4M3/E5M2 标明类型条件（CUDA >= 11.8、SM >= 90；另须与 2.24.3 自己的受支持发行栈相交），不是封装层写出 FP8 就能安全缩减梯度、或所有拓扑/算子支持相同精度的证据。Release notes 将用户缓冲注册扩到 ring/tree 的节点间拷贝；同版[分配器和注册说明](https://docs.nvidia.com/deeplearning/nccl/archives/nccl_2243/user-guide/docs/usage/bufferreg.html)与 [NCCL_LEGACY_CUDA_REGISTER](https://docs.nvidia.com/deeplearning/nccl/archives/nccl_2243/user-guide/docs/env.html#nccl-legacy-cuda-register)证明必须核真实注册路径，2.24 默认禁用 legacy 分配器的注册以避免隐式同步，不能把减少一次拷贝直接折算成吞吐。同版手册标双口逻辑合并选项自 2.20 存在，故 2.24.3 的 NIC fusion 发行说明不证明多 NIC 聚合概念由此首创。这些为适配约束与验证提示，不采缺少实际操作、网卡拓扑和质量对照的性能归因。

### [Transformers v4.48.0](https://github.com/huggingface/transformers/releases/tag/v4.48.0)

只采用官方 v4.48.0 release 与相关 PR 的精确行为。`2025-01-10T12:14:21Z` 是 GitHub release 发布字段，不把更早的 PR merge 写成本周首创。[#35116 patch](https://github.com/huggingface/transformers/pull/35116.patch) 在 `_assisted_decoding` 的 `get_candidates` 后把 candidate IDs 移至目标 `self.device`，沿用 candidate logits 的目标端搬运；并不是在这一步迁移模型或验证任意设备分片。作者讨论指出，草稿和目标输入若跨设备，候选和接纳后前缀的往返有实耗，因而部署选择不能从“支持 multi-GPU”推出更快。

[#35342 patch](https://github.com/huggingface/transformers/pull/35342.patch) 的最终落点是 `_autoset_attn_implementation` 的 adapter 选择及 FlashAttention、FlexAttention、SDPA wrappers 的参数/布局处理，不是新的 Attention 算法。Patch 中早期尝试的版本条件后来撤回，不能把中间提交当最终版本。v4.48.0 的[设备测试](https://github.com/huggingface/transformers/blob/v4.48.0/tests/generation/test_utils.py#L3769-L3815)分别把 tiny-random-Mistral 的目标/草稿置于两张 GPU 或 GPU/CPU，只断言输出长度落在输入长度至其后 20 token 的范围，不证明样本逐 token 等价，也不是函数库支持任意 `device_map`、mask、dtype 或 backend 的矩阵；本周未运行测试或测性能。Ch48 已分开 target law、有限精度轨迹与任务级结果，跨设备成本也须按完整 draft/verify 验收。这里的版本证据不新增长期机制，不把 4.48.1 后续纠错带回本窗。

### 已验收 Daily 的跨日综合

**何时检索与什么算证据是两件事。** [Search-o1](../../01/11/README.md#search-o1-agentic-search-enhanced-large-reasoning-models)在推理遇到缺口时再查并提炼文档；[MTRAG](../../01/09/README.md#mtrag-a-multi-turn-conversational-benchmark-for-evaluating-retrieval-augmented-generation-systems)通过回合轨迹、金证据与实际 top-k 切片分离检索和生成失效；[RAG-Check](../../01/09/README.md#rag-check-evaluating-multimodal-retrieval-augmented-generation-performance)把检索相关与原子断言的视觉支持分开打分。作者各自的评价协议不同；无论多跳收益如何，提炼后的文字不接管原文来源权。`AGENT-RAG` [Ch76 的 Evidence Gap](../../../../books/part-07-agent/76-rag.md#多跳检索的停止条件应由-evidence-gap-驱动)仍是落点。

**过程监督不能替代终验，也不等同于推理遥测。** [rStar-Math](../../01/10/README.md#rstar-math)用代码可执行性筛步和相对过程分数选搜索分支，仍需终答证据并分别结算大型模型自举与测试 rollout。[PRMBench](../../01/08/README.md#prmbench-a-fine-grained-and-challenging-benchmark-for-process-level-reward-models)反映过程评分在正确/错误步骤上可能高度不对称；其方向性诊断不能兑换成训练或服务收益。[Meta-CoT](../../01/10/README.md#meta-chain-of-thought)讨论探索状态，不是对闭源推理内部的可观测执行记录。不合并这些作者分数；`TRAIN-RLHF` [Ch31 的有限过程证据](../../../../books/part-04-training-system/31-rlhf.md#process-reward-必须携带有限证据强度)按原日报处置。

## 5. 缺口与下一步

**本窗终态保留项。** 以下不用于正面证据、Books 或无遗漏断言；满足对应重开条件后只定点复核相关事件/目录，不重跑日报：

- **授权限制。** 腾讯混元整源与日报指定 Google/OpenReview 家族持续暂停。不浏览、不找替代入口、不出候选或 Books，只在收到明确的范围变更后重开相应对象。
- **机构目录缺段。** [逐日复用表与原停点](./_sources/DISCOVERY.md#daily-复用与裁决)保留 Google Research、Z.ai、Meta/FAIR 01-10、ERNIE 01-06 和 MiniMax 01-05～07/09 的限制。周级 Ai2 Papers 仍缺按日可核的原档，Reflection 和 EverMind 的当前目录止于窗后。接受同期官方页/带日期原快照或确切原发布，恢复对应机构、日期和主题；不因具名事件闭合宣称整源零命中。
- **跨日公告与重要版本缺日期。** 01-06 窗的 `2501.01478/01473/01470/01457/01880` 及 01-07 窗的 FrameFusion 等存在越周首包络；01-08 窗的六个家族虽可能界全在本周，但仍没有可列 §3 的单一日期。TREAD、FlexCache 等和 01-07/08 的精确修订及 Qwen2.5 v2 归因更正，按[逐份停点](./_sources/DISCOVERY.md#按需触发和补检停点)恢复。接受带原 ID、精确版本、日期的 arXiv 当期公告/邮件或保原字段的完整快照，或可直接定日的同核心作者发布；不以提交、DOI 创建、推荐或更新字段代替。仅重开有新原件的家族或修订。
- **较早正文。** AgentRefine、SaLoRA、Grokking 需要可定日的同核心公开论坛或作者正文。FuSe 需确定早期同核心 PDF 当时的对外可见性。EMMA 的作者页发布公告与 dataset/arXiv 可用性均不能证明较早内容未曾成功上线；已对原最早 deployment 状态作定点请求，返回 403 后停止。接受同内容的早期成功公开部署原迹、同期公开快照，或保日期的同核心原文。细节和替代原件见 [底稿](./_sources/DISCOVERY.md#按需触发和补检停点)。

**窗外线索。** Sakana Transformer² 的官方发布是 01-15，arXiv 的可能区间跨越 01-11/12 周界，不用 Git 旧稿的日期定 W02。OLMo 2 技术报告 v1 的 arXiv 公告上界已在 01-03，不属于本窗。这里只处理边界，不创建、不派发其他周或日报。

## 6. 复核

复核者：本批主执行者（独立于本周作者 Erdos 及 Ch68 正文写入者 Raman）。

结论：通过

实际核七份 Daily 的路径、日期窗、接受状态及来源复用；查周级入口、Release 页段、分发与原始时区、具名补查停止点。逐一复核 3 个家族：SGLang 两个补丁的相邻 diff 和分发 UTC 字段；NCCL 发行、wheel、配置及 RAS 状态读数；Transformers 固定 Release 及 #35116/#35342 patch。4.48.1 首发明确分 UTC/北京时间，既有候选未改时间。分层抽核四例：vLLM 回顾不等实施、Codestral 01-13 窗外、FlashInfer post1 分发已有源版本、Search-o1 同事件已经日审；未逐一重读整套旧周稿。复查授权暂停和早稿保留不进入正面判断。

Books 写前核 RAS 原件与 Ch68 小节，Raman 写入；实际读回新正文、冻结历史的前后论证和末注，确认重复读数只是调查线索。其余两个家族按已承载的具体原则保留。机器校验与空白检查另行执行，仅验证可判定一致性。
