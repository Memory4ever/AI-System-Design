# Weekly Research — 2026-W51

**规范：** V3
**窗口：** 2026-12-13 ～ 2026-12-19
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-20T11:31:22+08:00

## 1. 结论

本周的共同问题是：当一条路径要跳过计算、跨层并行或在失败后重放时，**原本由谁保管的状态和证据还必须在？** 同步与异步不是越多越好；数值状态、执行者、请求侧状态，以及已提交结果必须分别核对。

复用六份已验收日报，覆盖 12-13 与 12-15～19；12-14 缺窗从原始来源定点补，不把缺失的日报当作已验收。周频和缺窗新增审阅了 63 个材料家族（25 项定点深入、38 项标准；其中 4 项同家族重要修订不重复评分）。六份日报的候选不相加、不为版本或跨源重复另计。3 项已写入 Ch21、Ch38、Ch50；8 项已有具体章节承载，52 项仅报告。来源/日期保留项和重开条件见 §5。

## 2. 来源覆盖

复用日报：[12-14](../../12/14/README.md)、[12-16](../../12/16/README.md)、[12-17](../../12/17/README.md)、[12-18](../../12/18/README.md)、[12-19](../../12/19/README.md)、[12-20](../../12/20/README.md)。未有 `papers/2026/12/15/README.md`；它的目标窗是北京 12-14，而不是 12-15。周报只补这一缺口，不重跑已验收日报，也不补造第七份链接。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | 复用六份日报；12-14 [Research](https://openai.com/research/)／[RSS](https://openai.com/news/rss.xml)核理解研究和 00Z 案例，Skydive 18Z 越右界；[Codex](https://github.com/openai/codex/releases?page=2)跨 12-12 20:04Z→12-14 17:36Z。 | 已检查 | 理解研究是议程，案例未形成可核系统比较；相邻发行不补造中间事件。 |
| SRC-ANTHROPIC | 复用六份日报；12-14 核[新闻](https://www.anthropic.com/news)、[Claude Code](https://github.com/anthropics/claude-code/releases) .346→.347 和 changelog：Plugins GA 12-14T20:16Z 已属北京时间次日，date-only feed 分组不另计。 | 已检查 | 相邻发布不移日期。 |
| SRC-GOOGLE-AI | 复用六份日报；12-14 [DeepMind 博客](https://deepmind.google/blog/)相邻 12-11→12-15、[Research RSS](https://research.google/blog/rss/)无 12-14 研究稿，[AI Studio](https://aistudio.google.com/docs/changelog)相邻 12-11→12-15。 | 受阻 | Google Pubs 为年级目录；Google Play 更新标签不证当窗首次发布，相关区域公告 12-15T09Z。 |
| SRC-META-AI | 复用六份日报，12-14 [Code Proof](https://research.meta.ai/blog/code-proof-for-everybody)和 [arXiv 同族稿](https://arxiv.org/html/2612.19763v1)分开归属，博客 12-14、论文 12-15。 | 受阻 | 具名研究与确版可核，FAIR 本周非日期级编年不能证明全目录覆盖。 |
| SRC-QWEN | 复用六份日报；12-14 补[两种语言正式 RSS](https://qwen.ai/research/rss?language=zh-CN)近端 Qwen-SVG 12-09T16Z，无目标窗新闻；[Qwen Code 0.30.0](https://github.com/QwenLM/qwen-code/releases/tag/v0.30.0)核相邻 .29.10、.30.1 与 CLI/SDK/Desktop。 | 已检查 | 动态目录用日期可读官馈补偿，不记工程多包为多家族。 |
| SRC-DEEPSEEK | 复用六份日报；补[官方 12-14 发布](https://api-docs.deepseek.com/news/news261214/)和 [API 更新](https://api-docs.deepseek.com/zh-cn/updates/)核 V4.1-Flash-1214。 | 已检查 | 模型别名与确版分开；没有可复核独立调度对照。 |
| SRC-MOONSHOT | 复用六份日报；12-14 [Kimi Code](https://github.com/MoonshotAI/kimi-code/releases)查 Desktop 发布 03:43Z 与 CLI 02:18Z／06:59Z、确版比较，研究与平台新闻留原有范围。 | 已检查 | 本缺窗 canary 主要是交互、呈现和测试修订，不证新的状态合同或 CDN 已上线。 |
| SRC-TENCENT-HUNYUAN | 复用已记录的持续暂停；不访问，也不用替代搜索。 | 受阻 | 用户明确解除后只补真实缺窗。 |
| SRC-ZAI | 复用六份日报；补窗[官方 Research](https://www.zhipuai.cn/zh/research/)日期列表 11-22→08-26，核近邻版本。 | 已检查 | 未出现北京 12-14 可采原件。 |
| SRC-BYTEDANCE-SEED | 复用六份日报；补窗 [2026 官方博客接口](https://seed.bytedance.com/api/get_article_list_v2?article_type=2&publish_year=2026&page_token=0&count=20&order_desc=true)17 项无 More，Seed3D 12-14→Audio 11-30；论文列表顶部 11-14 至页尾 09-25，VeOmni 至 12-09。 | 已检查 | Seed3D 计一族，同步中英稿不另计。 |
| SRC-BAIDU-ERNIE | 复用六份日报；12-14 用[研究日期列表](https://ernie.baidu.com/zh/research/)11-11→11-09→11-05和前后产品发布检查。 | 已检查 | 不用博客导航壳代证；具名补窗无命中。 |
| SRC-XIAOMI-MIMO | 复用六份日报，与 12-20 一样核[官网](https://mimo.xiaomi.com/)博客 #01–08 加 More #09–15 的静态实际末项，具名 MiMo-Code 11-27。 | 已检查 | 本缺窗未见研究发布；只证明公开列表和指定工件。 |
| SRC-MINIMAX | 复用六份日报；补窗核 [OAC](https://github.com/MiniMax-AI/OpenAgentCore/releases) beta.1 12-14T15:21Z，后续 beta.2 18:04Z、稳定 20:35Z 为后窗；官方新闻近邻 12-16→12-07，产品更新 12-15→12-11。 | 已检查 | 本缺窗 beta.1 仅见安装/镜像阐述；后来的机制不回填到 beta。 |
| SRC-ARXIV | 六份日报的公告复用；[12-14 补窗回执](../_sources/weekly-2026-W51/DEC14.md)列 12 类官方 New+Cross 的当日段、实际停止位置、主题筛选、原始 OAI 修订与去重。 | 受阻 | New/Cross 主题切片已补；具名重要修订公告日与较早全文缺件见 §5，不把 OAI datestamp 当确版公告日。 |
| SRC-MISTRAL | [News](https://mistral.ai/news/) 12-17 Mistral 5→12-03，核 Nano/Flash 作者确版卡。 | 已检查 | 两制品为同次预览，不计模型内未披露机制。 |
| SRC-AI2 | [Papers](https://allenai.org/papers)精选年级目录；[最近研究](https://allenai.org/research)12-17 Molmo serving→12-10 Olmo。 | 受阻 | 12-17 具名作者工程文已得，缺完整日期筛选的论文目录。 |
| SRC-BLACK-FOREST-LABS | [Research](https://bfl.ai/research)12-03→09-22，[Blog](https://bfl.ai/blog)12-10 mimic→12-09 FLUX Video→12-03。 | 已检查 | 可见本周入口未有正式研究更新。 |
| SRC-PHYSICAL-INTELLIGENCE | [Blog](https://www.pi.website/blog)12-16 π1→10-13 Pi API，网页与作者核心技术数据已取得。 | 受阻 | 机构精选研究目录非日期级；完整技术 PDF 恢复受限，不采用不可核的 PDF-only 结论。 |
| SRC-WORLD-LABS | [Blog](https://www.worldlabs.ai/blog)最近 Atlas 技术报告 12-08，与 11-12 发布已在 W50 分开核。 | 已检查 | 已查目录未出现本窗新稿，不把早稿再次计入。 |
| SRC-SSI | [Updates](https://ssi.inc/updates)最新合作 07-26，向前至 2025-07-03，查主页使命。 | 已检查 | 无本周相关公开机制。 |
| SRC-REFLECTION-AI | [Blog](https://reflection.ai/blog)12-14 Beam/Ray→12-08 Beam 2，[Newsroom](https://reflection.ai/newsroom)12-09→12-07。 | 已检查 | Beam 2 在 W50；本次只核 Beam 1.x 的实际恢复差额。 |
| SRC-AMI-LABS | [Updates](https://amilabs.xyz/updates)与主页可见首项 03-10 机构发布。 | 已检查 | 无本周新研究。 |
| SRC-THINKING-MACHINES | [Connectionism](https://thinkingmachines.ai/blog/)11-13→07-31；[News](https://thinkingmachines.ai/news/)12-18 TinkerBench→12-17 Inkling→12-14 KL0→12-11。 | 已检查 | 三个确版主题；不以动态首页替代新闻编年。 |
| SRC-PRIME-INTELLECT | [Blog](https://www.primeintellect.ai/blog)12-18 INTELLECT-4→12-07→12-01，核原技术报告。 | 已检查 | 模型和 harness 的同一次作者发行不重复计。 |
| SRC-SAKANA-AI | [Blog](https://sakana.ai/blog/)12-15 Sakana Code→12-11；作者包 0.2.1 和组织项目有限补检。 | 已检查 | 产品包与同次技术博文同族，未安装或验证运行。 |
| SRC-RECURSIVE | [Updates](https://www.recursive.com/updates)最新第一方 Flint 10-21→Eureka 06-11；12-08 外部媒体条目不当一手技术证据。 | 已检查 | 无本周相关研究发布。 |
| SRC-MIND-LAB | [Publications](https://www.mindlab.im/publications)七张官方卡 10-16→05-12，Updates 11-26→11-05。 | 已检查 | 无本周相关公开新稿。 |
| SRC-SAND-AI | [MAGI-1](https://github.com/SandAI-org/MAGI-1)无发行；[MagiAttention](https://github.com/SandAI-org/MagiAttention)正式 1.1.9 12-09，12-16 日常 CI／docs；MagiCompiler 核 12-13～15 五个[合并原件](https://github.com/SandAI-org/MagiCompiler/pull/139)。 | 已检查 | MagiCompiler 为 W50 同族技术修订；VidMuse 只见技能同步。 |
| SRC-EVERMIND | [Blogs](https://evermind.ai/blogs)12-18 企业客服记忆→12-10→11-19；主页两个论文卡与既有机制对照。 | 已检查 | 新文章为部署介绍，不新增机制或对照。 |
| SRC-METR | [Research](https://metr.org/research/)12-15→11-20，Notes 12-19→12-11，Updates 12-17 Hawk→11-24；只核 Hawk 评价执行公开合同。 | 已检查 | 其余主题不作为本项目新机制采用。 |
| SRC-PYTORCH | [正式发行页](https://github.com/pytorch/pytorch/releases)2.16.0 12-17T17:10Z → 2.15.0 10-28T17:09Z；[PyPI](https://pypi.org/pypi/torch/2.16.0/json)已在 12-17T15:29Z 开始确版上传；另核[流水线 DevLog](https://docs.pytorch.org/devlogs/distributed/2026-12-14-weight-and-gradient-dtypes-fsdp2-pp/)。 | 已检查 | Atom 首屏是 CI tags，不能用它否定正式发行。 |
| SRC-MEGATRON-LM | [正式发行](https://github.com/NVIDIA/Megatron-LM/releases/tag/core_v0.21.0)12-17T18:59Z、[PyPI](https://pypi.org/pypi/megatron-core/0.21.0/json)同日 18:55Z，前版 0.20.1 在 11 月。 | 已检查 | 不把 later Atom 更新和 docs tag 当公开日或机制首发。 |
| SRC-DEEPSPEED | [Release Atom](https://github.com/deepspeedai/DeepSpeed/releases.atom)12-18 nightly→v0.20.3 12-11→0.20.2；两个 last-green 流动标签不充当确版新合同。 | 已检查 | 本窗未发现需新审的正式发行。 |
| SRC-VERL | [Release Atom](https://github.com/verl-project/verl/releases.atom)头项 v0.10.0 12-03→0.9.1 09-20。 | 已检查 | 未跨扫日常提交。 |
| SRC-VLLM | [Release Atom](https://github.com/vllm-project/vllm/releases.atom)核 0.36.0rc0/1 和 proto-v0.7.0；上一稳定版 0.35.0 为 12-08。 | 已检查 | Engine 预览和协议 crate 的兼容性分别核；不取预览为一般稳定承诺。 |
| SRC-SGLANG | [发行/标签](https://github.com/sgl-project/sglang/releases/tag/v1.0.1)12-19 00:26Z，[PyPI](https://pypi.org/pypi/sglang/1.0.1/json)03:00Z 首个工件，前版 12-05 BJT；[标签 commit](https://github.com/sgl-project/sglang/commit/48602b700b00aab999a28a1925c8012bec4c604a)及 [#57432](https://github.com/sgl-project/sglang/pull/57432)完成局部正确性核对。 | 已检查 | 对公开确版和具名变化收口；全 diff 路径超时不替代所核原片段，也不宣称全 PR 审过。 |
| SRC-TRITON-LANGUAGE | [Release Atom](https://github.com/triton-lang/triton/releases.atom)v3.9.0 10-28 BJT→教程 tags。 | 已检查 | 不混同 NVIDIA 同名推理服务器。 |
| SRC-FLASHINFER | [Release Atom](https://github.com/flashinfer-ai/flashinfer/releases.atom)v0.7.8rc4／rc5 和 0.7.8 稳定版落窗，rc3 12-12 窗外；确版 GitHub 发布 12-16 19:04Z。 | 已检查 | 不以 Atom 条目更新时间代替 release 时间；确版同族。 |
| SRC-NCCL | [Release Atom](https://github.com/NVIDIA/nccl/releases.atom)core v2.32.7-1 11-24、NCCL4Py v0.7.0 12-03 BJT，再前为 11 月。 | 已检查 | 不重计在 PyTorch 内消费的已发行上游版本。 |
| SRC-HF-TRANSFORMERS | [Release Atom](https://github.com/huggingface/transformers/releases.atom)v5.27.1 12-11→v5.27.0→v5.26.0。 | 已检查 | 日常提交未触发本周补扫。 |
| SRC-KSERVE | [Release Atom](https://github.com/kserve/kserve/releases.atom)v0.22.0-rc1 12-10 BJT→rc0 11-28。 | 已检查 | 窗外，不重计先前 RC。 |
| SRC-RAY | [Release Atom](https://github.com/ray-project/ray/releases.atom)ray-2.61.0 12-05；维护版也早于周窗。 | 已检查 | 下游工程文不当 Ray 上游发行。 |
| SRC-MCP | [Release Atom](https://github.com/modelcontextprotocol/modelcontextprotocol/releases.atom)当前规范仍为 2026-07-28；复制 12-20 日报的具名 Skills 扩展追溯。 | 已检查 | 早期 SEP 不重计为本周规范发布。 |
| SRC-OPENREVIEW | 只定点检查已触发的同题稿：[ADMIT](https://openreview.net/forum?id=4sP52RCwde)及六份日报的具名材料回执，不扫整站或会议列表。 | 受阻 | ADMIT 更早公开全文与论坛发表时钟未证，其他复用项仍以各日报 §5 为准。 |

## 3. 候选与判断

仅列周频新增和缺失覆盖窗内恢复的家族；已归档的重复事件不重列，不重评已验收日报。不同事件保留原日期。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Meta Code Proof](https://research.meta.ai/blog/code-proof-for-everybody) | 2026-12-14 | 把自然语言/模型提出的程序与独立检查器分开，并用更细执行语义暴露弱规格盲点；3+2+2=7 | 深入完成 | 已有覆盖：`AGENT-WORKFLOW` [Ch81 可核验规格](../../../../books/part-07-agent/81-workflow.md#在搜索候选之前先把问题编译成可执行-contract) |
| [Qwen Code v0.30.0](https://github.com/QwenLM/qwen-code/releases/tag/v0.30.0) | 2026-12-14 | 按会话分片与健康度调度子进程，区分单 child 的软容量、全局准入和已有会话亲和；2+2+2=6 | 深入完成 | 仅报告：Ch84，所证为 ACP 版本机制及容量边界 |
| [DeepSeek V4.1-Flash-1214](https://api-docs.deepseek.com/news/news261214/) | 2026-12-14 | 同一模型路由别名内更换真实服务工件，旧工具调用测试不能代替新行为回归；2+2+1=5 | 标准完成 | 仅报告：Ch78/84，确版和厂商披露，不写新 scheduler |
| [Seed3D 3.0](https://seed.bytedance.com/en/blog/introducing-seed3d-3-0-finer-detail-more-control) | 2026-12-14 | 把局部部件返工与整件重生成分成不同资产合同，耗费预算可控；2+2+2=6 | 标准完成 | 仅报告：Ch24，局部生成约束的作者发布，不外推几何正确性 |
| [Mistral 5 Nano / Flash Preview](https://mistral.ai/news/mistral-5/) | 2026-12-17 | 同一架构族的活跃与总参数、运行后端和最大上下文分开验收；2+2+1=5 | 标准完成 | 仅报告：Ch22／Ch49，预览工件和配置范围 |
| [Molmo 3 in vLLM](https://allenai.org/blog/molmo3-vllm) | 2026-12-17 | 多模态定位输出由文本令牌、请求级坐标及视觉状态共同恢复；Molmo 3 家族重要修订，不重复评分 | 深入完成 | 整合：`INFER-VLLM` [Ch50 请求与侧状态](../../../../books/part-05-inference-system/50-vllm.md#一个-request-的-engine-流) |
| [π1](https://www.pi.website/blog/pi1) | 2026-12-16 | 将动作频率与任务/动作推理分开，并用实际闭环和同机器人专家时长评价；3+2+2=7 | 深入完成 | 仅报告：Ch26，作者受限闭环对照，不重复现有异步控制主线 |
| [Reflection Beam 1.0 / Ray](https://reflection.ai/blog/scaling-beam-RL-infra-ray) | 2026-12-14 | 把批计划与 rank 取数分开，并在恢复后观察样本组成偏差；同 Beam 1.x 家族重要修订，不重复评分 | 深入完成 | 仅报告：Ch36／Ch31；故障时组成偏移是运行观察，不泛化为新优化规则 |
| [Zero Train-Inference Mismatch on Tinker](https://thinkingmachines.ai/news/zero-train-inference-mismatch/) | 2026-12-14 | 以固定输入与权重的相同 logp 作为运行正确性正控，和实际策略陈旧分验；3+2+2=7 | 深入完成 | 已有覆盖：`TRAIN-RLHF` [Ch31 数值执行身份](../../../../books/part-04-training-system/31-rlhf.md#traininginference-mismatch-也可能来自-numerical-execution-identity) |
| [Inkling Interaction](https://thinkingmachines.ai/news/inkling-interaction/) | 2026-12-17 | 并行维护实时媒体 state 和可触发的阻塞后端请求，不能用后端吞吐代证前端 turn；2+3+2=7 | 深入完成 | 仅报告：Ch23／Ch81，作者展示流式与后端分工，未证新通用接入合同 |
| [TinkerBench](https://thinkingmachines.ai/news/tinkerbench/) | 2026-12-18 | 训练代理须在受控额度内提交可由隐藏评价评分的模型制品，和只上传答案分开；2+2+2=6 | 标准完成 | 仅报告：Ch66；任务、费用和评价固定是本地比较合同 |
| [INTELLECT-4](https://www.primeintellect.ai/blog/intellect-4) | 2026-12-18 | 异步 rollout 需区分派发年龄、数值和 expert route；换 harness 的收益须在同权重对照；2+3+2=7 | 深入完成 | 已有覆盖：`AGENT-PLATFORM` [Ch84 model 与数据生成 harness](../../../../books/part-07-agent/84-agent-platform.md#model-与-data-generating-harness-是共同演进的配对-artifact) |
| [Sakana Code](https://sakana.ai/sakana-code-release/) | 2026-12-15 | 同权重更换 coding harness 重排质量/费用相对关系；2+2+2=6 | 标准完成 | 仅报告：Ch84，受限 scaffold 比较，已有原则 |
| [METR Hawk](https://metr.org/blog/2026-12-17-hawk/) | 2026-12-17 | 可重放任务定义、长程执行、观察和凭据权分开；2+2+2=6 | 标准完成 | 仅报告：Ch66，评价平台声明不是评价有效性证明 |
| [PyTorch DevLog: Weight and Gradient Dtypes in FSDP2 and Pipeline Parallelism](https://docs.pytorch.org/devlogs/distributed/2026-12-14-weight-and-gradient-dtypes-fsdp2-pp/) | 2026-12-14 | 在途 micro-batch 的梯度精度与累加写者分开；分出的 weight-only backward 不能默认复用原地累加协议；3+2+2=7 | 深入完成 | 整合：`TRAIN-PIPELINE-PARALLEL` [Ch38 split-backward 执行合同](../../../../books/part-04-training-system/38-pipeline-parallel.md#split-backward-与低精度状态schedule-之外还有执行合同) |
| [PyTorch 2.16.0](https://github.com/pytorch/pytorch/releases/tag/v2.16.0) | 2026-12-17 | 把预编译缓存当部署工件，明确不允许在线编译时的缺件失败与 shape 资格；2+2+2=6 | 深入完成 | 仅报告：Ch49／Ch36，正式兼容性与原理已有，不扩成通用行为 |
| [Megatron Core 0.21.0](https://github.com/NVIDIA/Megatron-LM/releases/tag/core_v0.21.0) | 2026-12-18 | 执行临时复制专家，仍由唯一持久参数 owner 维护梯度/优化器/checkpoint；2+2+2=6 | 深入完成 | 已有覆盖：`TRAIN-DISTRIBUTED-TRAINING` [Ch36 动态 Token + Weight Spill](../../../../books/part-04-training-system/36-distributed-training.md#expert-parallel-从静态放置到动态-token--weight-spill) |
| [vllm-proto 0.7.0](https://github.com/vllm-project/vllm/releases/tag/proto-v0.7.0) | 2026-12-16 | 版本化 schema crate、wire/Rust caller 兼容和实际 engine revision 是不同验收对象；2+2+2=6 | 深入完成 | 仅报告：Ch50，实际发布兼容边界，不改通用恢复语义 |
| [FlashInfer 0.7.8](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.7.8) | 2026-12-17 | 低比特数值和 batch-invariant 的合同要一起绑定实际量化策略与已支持 backend；2+2+1=5 | 标准完成 | 已有覆盖：`INFER-TENSORRT-LLM` [Ch49 数值参考与可重放](../../../../books/part-05-inference-system/49-tensorrt-llm.md#先声明数值参考合法输出与可重放要求) |
| [InferGen v1](https://arxiv.org/html/2612.18018v1) | 2026-12-14 | 编译端从状态生产者和逻辑坐标推导可恢复共同前缀，而非将通用执行路径的状态手工等同 KV；3+2+2=7 | 深入完成 | 仅报告：Ch49 已覆盖通用恢复边界，不另写受限的编译器实现 |
| [Premix v1](https://arxiv.org/html/2612.17776v1) | 2026-12-14 | 一份可恢复前缀要同时满足状态依赖，并为被逐出的复用机会计边际回放代价；3+2+2=7 | 深入完成 | 仅报告：Ch45/51，动态驱逐策略与已有恢复原理分开 |
| [BudgetSpec v1](https://arxiv.org/html/2612.17739v1) | 2026-12-14 | 先给可验证前缀分预算，再用实际验证分布收正 proposal；2+2+3=7 | 深入完成 | 仅报告：Ch48，既有精确验证合同的图约束案例 |
| [FitKV v1](https://arxiv.org/html/2612.17470v1) | 2026-12-14 | 名义最小 KV 保留额相同不等实际字节数相同，适应性排名须与匹配的固定分配对照；2+2+2=6 | 标准完成 | 仅报告：Ch45, 负对照收窄解释，不宣布统一阈值 |
| [Downshift v1](https://arxiv.org/html/2612.18060v1) | 2026-12-14 | 请求不驱逐也能按页丢低位平面，但物理收回取决于布局、压力与校验退路；3+2+2=7 | 深入完成 | 仅报告：Ch45／Ch56，低位平面布局是量化缓存的替代分支 |
| [Unison: CXL Shared State v1](https://arxiv.org/html/2612.18092v1) | 2026-12-14 | 以共享权重身份替换逐 rollout 点对点传输，训练端优化器流量需重新选边；3+2+2=7 | 深入完成 | 仅报告：Ch36／Ch31；共享内存拓扑的替代分支 |
| [LoRA Rank Allocation v1](https://arxiv.org/html/2612.18087v1) | 2026-12-14 | 匹配参数和 Q/V 作用位后，移除搜索收益的另一种解释；2+1+2=5 | 标准完成 | 仅报告：Ch30，有限负结果不是 rank 规划无意义 |
| [DECODE v1](https://arxiv.org/html/2612.18615v1) | 2026-12-14 | 自蒸馏中把长期 student 偏移与不可预测的高频内容分开；2+2+2=6 | 标准完成 | 仅报告：Ch24，采用受限训练对照，不推出动作保真 |
| [AGLET v1](https://arxiv.org/html/2612.18476v1) | 2026-12-14 | 扩大候选池可能造成浅层真实证据被替换，锚点与扩展的目的分离；2+2+2=6 | 标准完成 | 仅报告：Ch76，检索排序层的对照 |
| [Disentangling Answer Correctness and Evidence Provenance v1](https://arxiv.org/html/2612.17422v1) | 2026-12-14 | 同答案质量不代表支持链保持，用配对输入分审正确性与引用可追溯；2+2+2=6 | 标准完成 | 仅报告：Ch76／Ch66，有条件复用测量协议 |
| [Starved by Attention: Silent Expert Death v1](https://arxiv.org/html/2612.17604v1) | 2026-12-14 | 早层 routed experts 的任务贡献不能由 load proxy 推出；先做受限功能消融，再判上游监督；3+2+2=7 | 深入完成 | 整合：`MODEL-MOE` [Ch21 功能贡献与负载](../../../../books/part-02-model/21-moe.md#global-balance局部负载与训练动态分别观测) |

| [MagiCompiler 12-13～15](https://github.com/SandAI-org/MagiCompiler/pull/177) | 2026-12-14 | 在执行图配置、搬运时机与 AOT replay 之间区分可复用编译工件及实际本地槽；W50 同家族重要修订，不重复评分 | 深入完成 | 已有覆盖：`INFER-GPU-MEMORY` [Ch54 物理搬运](../../../../books/part-05-inference-system/54-gpu-memory.md#装得下之后还要检查搬得动) |
| [PromptCrash v1](https://arxiv.org/html/2612.18011v1) | 2026-12-14 | 工具回合可恢复和文件系统最终状态一致应分别测量；2+2+2=6 | 标准完成 | 已有覆盖：`AGENT-WORKFLOW` [Ch81 上下文与环境恢复点](../../../../books/part-07-agent/81-workflow.md#context-与-environment-必须在同一恢复点对齐) |
| [Millrace v1](https://arxiv.org/html/2612.17468v1) | 2026-12-14 | 预知记录身份可以计划引用次数，但还不能假定实测生成长度及物理输入布局；2+2+2=6 | 标准完成 | 仅报告：Ch36，采样身份的流水线实例 |
| [KCert v1](https://arxiv.org/html/2612.18795v1) | 2026-12-14 | 验证编译变换可跨多个 kernel 复用，但证明对象、结构和后端测量必须分开；2+2+2=6 | 标准完成 | 仅报告：Ch49，已知编译/数值与证明边界 |
| [DADR v1](https://arxiv.org/html/2612.18366v1) | 2026-12-14 | 把生成位置提交顺序与后续状态修订拆开，在等步数下分别看质量和多样性；2+2+2=6 | 标准完成 | 仅报告：Ch24，保留反侧与评价边界 |
| [MTP Winner / Gain / SLO v1](https://arxiv.org/html/2612.18125v1) | 2026-12-14 | 能选对是否开 MTP 不等于能估计收益、也不同于换 SLO 后仍选对；2+2+2=6 | 标准完成 | 仅报告：Ch48，局部校准反证 |
| [Recipient Maturity and RL Transfer v1](https://arxiv.org/html/2612.17722v1) | 2026-12-14 | 固定更新作用到不同训练阶段的同系模型时可变号，技能迁移不能只看供体；2+2+2=6 | 标准完成 | 仅报告：Ch31，定点模型族／训练阶段条件 |
| [BRACE v1](https://arxiv.org/html/2612.17590v1) | 2026-12-14 | 跨 Agent KV 的采用对象是每个读者与每条消息，不是发件人的状态就能直接共享；2+2+2=6 | 标准完成 | 仅报告：Ch82；跨上下文近似不等同于 Ch45 的同前缀命中 |
| [BIRCH v1](https://arxiv.org/html/2612.18616v1) | 2026-12-14 | 重要叶精确保留、远处状态用摘要近似，将丢弃与压缩的不确定性分开；2+2+2=6 | 标准完成 | 仅报告：Ch45，质量/延迟基线不能拼成同一因果比较 |
| [Draft Tree Oracle v1](https://arxiv.org/html/2612.18604v1) | 2026-12-14 | 验证选择要把本轮实际产出与完整设备环路时间一起算，不能只批更高接受率；2+2+2=6 | 标准完成 | 仅报告：Ch48，区分 hindsight 边界与可实现近似 |
| [LightSpec v1](https://arxiv.org/html/2612.17465v1) | 2026-12-14 | 当前验证长度与下一轮起草预算有两个读写时点，图预规划不拥有最终请求状态；2+2+2=6 | 标准完成 | 仅报告：Ch48，已知动态验证调度的局部实现 |
| [Echo-RoboWorld v1](https://arxiv.org/html/2612.18985v1) | 2026-12-14 | 机器人视频样本的原始指令与合成状态不提供已验证执行；3+2+2=7 | 深入完成 | 仅报告：Ch25／26，有界生成证据不能代成真实动作 |
| [StreamODA v1](https://arxiv.org/html/2612.18710v1) | 2026-12-14 | 分别控制看得多快与何时输出，离线标帧不授运行时未来观测；2+2+2=6 | 标准完成 | 仅报告：Ch23，采样/发言政策的受限评估 |
| [TailKeep v1](https://arxiv.org/html/2612.18394v1) | 2026-12-14 | 同一视觉文档前缀要对还未知的问题复用，可在问题到来前按保留价值决定 KV；2+2+2=6 | 标准完成 | 仅报告：Ch45，针对视觉文档的局部质量边界 |
| [WorldTriage v1](https://arxiv.org/html/2612.18338v1) | 2026-12-14 | 状态修复若不能建立有界因果和来源，保留严格身份路径而不是刷新所有历史；2+2+2=6 | 标准完成 | 仅报告：Ch25，受限合成轨迹与回退反面 |
| [RAS-WAM v1](https://arxiv.org/html/2612.18449v1) | 2026-12-14 | 在固定模型的训练中，控制相关区域与画面好看贡献不同，不能只优化总体重构；2+2+2=6 | 标准完成 | 仅报告：Ch26，作者仿真实验支持边界不支撑真实控制 |
| [Looking Without Seeing v1](https://arxiv.org/html/2612.18988v1) | 2026-12-14 | 以阶段配对屏蔽区分 prompt 侧取证和生成期重读，保留 caption 反例；3+2+2=7 | 深入完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION` [Ch23 视觉写入与语言读取](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#object-hallucination-需要分开视觉写入与语言读取) |
| [VTA v1](https://arxiv.org/html/2612.19032v1) | 2026-12-14 | 想象的视觉计划作为只读条件，实际输出由快速反馈控制器接管；2+3+2=7 | 深入完成 | 仅报告：Ch26，视觉目标与真实执行解绑已有正文原则 |
| [Lento v1](https://arxiv.org/html/2612.18627v1) | 2026-12-14 | 动作接口的最小可表达性可减少无关维度，但观察与停止授权并非由动作空间获得；2+3+2=7 | 深入完成 | 仅报告：Ch26，设备与控制对象有限 |
| [WorldMemory v1](https://arxiv.org/html/2612.18403v1) | 2026-12-14 | 用过去视觉召回给固定压缩状态监督，状态更大可出现退步；2+2+2=6 | 标准完成 | 仅报告：Ch25，固定状态与可恢复历史的受限对照 |
| [σ-Shift v1](https://arxiv.org/html/2612.18007v1) | 2026-12-14 | 单步采样不必从纯终点噪声开始，可以按动作部位与前轮信息保不同先验；2+2+2=6 | 标准完成 | 仅报告：Ch26，冻结 action expert 的仿真分支 |
| [PivotDraft v1](https://arxiv.org/html/2612.18073v1) | 2026-12-14 | 预览候选可以在 FP8 路径重写，但正式提交必须由同参考 BF16 验证；2+2+2=6 | 标准完成 | 仅报告：Ch48，受限精确提交通道 |
| [PrismCache v1](https://arxiv.org/html/2612.18227v1) | 2026-12-14 | 复用权重给出的静态相关估计不等精确 KV，在线 residual 和缓存预算仍代价独立；2+2+2=6 | 标准完成 | 仅报告：Ch45，固定低比特缓存的替代设计 |
| [Gordian v1](https://arxiv.org/html/2612.18111v1) | 2026-12-14 | 将 Attention/RoPE 上采样替到 recurrent 状态时，训练进度与长窗失效分开；2+2+2=6 | 标准完成 | 仅报告：Ch22，转换日程不是原生架构普适排序 |
| [Restricted Teacher Guidance v1](https://arxiv.org/html/2612.17933v1) | 2026-12-14 | 匹配额外提示上下文后，区分定点纠错线索与多给内容带来的改进；2+2+2=6 | 标准完成 | 仅报告：Ch29／31，不从局部指导反推通用监督采样 |
| [GGCA v1](https://arxiv.org/html/2612.17813v1) | 2026-12-14 | 同样秩预算下输出可达子空间与输入覆盖变化是不同适配自由度；2+2+2=6 | 标准完成 | 仅报告：Ch30，与固定输出基取舍不同而非无限 rank |
| [Natural vs Mediated Routes v1](https://arxiv.org/html/2612.17960v1) | 2026-12-14 | 固定实际输出中介后重验差额，不能用可读隐藏状态直接宣布模型本来走该回路；2+2+2=6 | 标准完成 | 仅报告：Ch18，受限自然/可干预路径区别 |
| [CoWISE v1](https://arxiv.org/html/2612.18226v1) | 2026-12-14 | 世界模型的预测目标可以服务任务回报，但预测有用不保证还原真实后继状态；2+2+2=6 | 标准完成 | 仅报告：Ch25，文本环境里的目标与行动耦合 |
| [MVP-LAM v2 publication v1](https://arxiv.org/html/2612.18079v1) | 2026-12-14 | 条件化消除视角干扰，把多个同步观察变成共同 latent action 而非逐视图目标；2+2+2=6 | 标准完成 | 仅报告：Ch26，离线预测和小范围仿真控制 |
| [HybridOP v1](https://arxiv.org/html/2612.17900v1) | 2026-12-14 | 异构流水线中把阶段分工从相同反传改为一阶与零阶混合，把慢反传折换为多次前向；2+2+2=6 | 标准完成 | 仅报告：Ch38，端侧设备和训练配方限定 |
| [Decision Span v1](https://arxiv.org/html/2612.17436v1) | 2026-12-14 | 把已提交动作的依赖路径 token 深度与全部 work 分开计，不让并行或后台工作假装串行；2+2+2=6 | 标准完成 | 仅报告：Ch82/Ch66，代理指标不证明真实时延或独立证据 |
| [SGLang v1.0.1](https://github.com/sgl-project/sglang/releases/tag/v1.0.1) | 2026-12-19 | 图捕获准入必须知道下游 KV 写入是否有对应池和地址标识，拒绝不适用的 auxiliary graph；2+2+2=6 | 深入完成 | 仅报告：Ch51/48，最新版局部正确性修复 |
| [Qwen-Image-2.1 技术报告 v1](https://arxiv.org/html/2612.18943v1) | 2026-12-14 | 已发布模型新增 RGB↔RGBA codec 互换和蒸馏 anchor 的反侧；同 09-20 家族重要修订，不重复评分 | 深入完成 | 仅报告：Ch24，具体训练管线和联合消融，不重复原缓存机制 |

## 4. 证据与知识整合

周级交接以各日已经审过的证据为输入；涉及同家族新差额才重开受影响命题。

**决定重用前，先找共同可恢复点。** 同一请求独占一条状态链时，保最近前缀或重走 token 已足够简单。混合模型和落盘副本给了不同状态不同生命周期，[Interlace](../../12/16/README.md#4-证据与知识整合)把请求结束拆为“可退役”和“已经释放”，本周补窗的 Premix/InferGen 把判断推进为共同检查点与可重算区间；Molmo 则给出不属于常规 K/V 的位置身份反例。低位面的丢弃可以减压，但只有布局允许才真释放物理块；[副本失稳分析](../../12/19/README.md#4-证据与知识整合)又说明保住某一份 KV 不代表冷 prefill 来得及。低压力可仍用简单回放和静态放置；容量紧时要把记录、重新获取、重算和拒绝准入一起定价。

**并行不是把原写者的职责复制给更多设备。** 训练流水把 dI/dW 拆开后，谁做累加和什么时候读取数值合同改变了；Megatron 的临时 expert slot 则说明执行者可以变化而 optimizer／checkpoint 的 owner 不变。Tinker 的同权重同输入 logp 正控与 [IsoExec](../../12/19/README.md#4-证据与知识整合) 共享可验证数值规则，是该原则在采样边界上的两种不同证据；通过一致性不证明异步策略没有滞后。局部均衡达标也可能掩盖专家功能缺席，故同时保留本周 Ch21 的干预诊断和原负载控制，各对不同失败模式。

**测出来的是哪个阶段，不等于另一个阶段也可批准。** [稀疏 prefill 问题位置反例](../../12/19/README.md#4-证据与知识整合)改变读证据的机会；此周视觉遮蔽配对表明生成期重读的重要性也随指标而变，不能以短多选读数批准长描述的裁剪。Helium 的静态/Agent 视频路由和 π1 的专家时标则要求先固定取证路径和评价对象。Task progress、完成、墙钟以及真实控制安全仍是不同判据；没有匹配条件就保留旧验证方法或回退，不拼合不同作者的数字。

### [Meta Code Proof](https://research.meta.ai/blog/code-proof-for-everybody)

作者博客的 `datePublished` 为 `12-14T00:00Z`，这是当日公开系统说明；[同族 arXiv v1](https://arxiv.org/html/2612.19763v1)在官方 cs.PL 12-15 公告，既不倒填到 12-14，也不多计一族。Cert、Flight、Breeze 分别以受限 C、编译/运行符合性与特定程序细化、较直接的中间形式化为边界。只看普通功能正确性：更细粒度语义能发现较粗模型里的证明没有排除的错误，检查器验证的是形式规格与所选语义，不能替人确认规格覆盖用户意图或证明实现之外的行为。已有 Ch81 的规格、环境与独立检查原则，不采用一般代码正确性或通用安全承诺。

### [Qwen Code v0.30.0](https://github.com/QwenLM/qwen-code/releases/tag/v0.30.0)

GitHub `12-13T18:52:48Z`，npm CLI `19:15:04Z` 当窗同族，SDK/Desktop 不另计，[前一日报](../../12/14/README.md#5-缺口与下一步)已标窗外。#19983 的可用最轻载 child 可接新/恢复会话；全局限制不允许创建时允许健康 fallback，故配置的每 child 会话数不是不可逾越上限。已有活跃会话的亲和与空 child 回收分开；另有 per-hook session 故障隔离。仅为当版产品合同、本地作者测试，不外推跨机隔离、绝对 RSS 上限或 production SLO。

### [DeepSeek V4.1-Flash-1214](https://api-docs.deepseek.com/news/news261214/)

官方日序更新及同族模型说明核 `deepseek-flash` 使用新工件，别名本身没有区分部署前后。作者称并行工具流程减少等待，但未隔离模型决策与宿主调度，也未提供适用硬件、并发和端到端 SLO，不能归因给新 scheduler。保留变更后的工作流回归需要，不报倍率、不改书。

### [Seed3D 3.0](https://seed.bytedance.com/en/blog/introducing-seed3d-3-0-finer-detail-more-control)

[官方目录](https://seed.bytedance.com/api/get_article_list_v2?article_type=2&publish_year=2026&page_token=0&count=20&order_desc=true)刊日字段落北京 12-14。参考图、生成预算与保留未选部件/相对位置分别约束行为；不能由产品说明推出不同模型内部机制或物理有效性。作者对照使用各模型高精模式，非统一费用预算；计划的 API 尚不能当已上线，现有资产结构主线不另立分支。

### [Mistral 5 Nano / Flash Preview](https://mistral.ai/news/mistral-5/)

[Nano](https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview)与 [Flash](https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview)确版卡：共享与路由专家、线性注意力混合、预训练 MTP 决定不同路径，参数与支持规格不能证明最大上下文下某个批量或端到端 SLO，更无单组件因果消融。仅确认预览许可/硬件要求与材料披露，未实跑，避免泛化约束。

### [Molmo 3 in vLLM](https://allenai.org/blog/molmo3-vllm)

复用 [W49](../2026-W49/README.md) 的 Molmo 3 家族，区别 12-17 的落地说明。请求的非文本输出不能从文本 logits 补推；pointing/segmentation head 使用 hidden states，位置映射和图像状态随请求保存。抢占后的完整重放须携带已生成位置 ID，从而恢复生成器看到的同一输入，不是拿渲染后的文本逆推状态。作者也说明图像 token 的切块边界；该移植明确不支持 FULL/FULL_AND_PIECEWISE、prefix caching、PP、推测解码和 beam search。只把每请求侧状态和可复现输入的必要性写入 Ch50，不外推 runtime 多后端、所有输出的生存期或完整性能。

### [π1](https://www.pi.website/blog/pi1)

理解分支加联合动作/视频 flow 和价值条件，任务/运动推理不阻塞每次低层动作更新。作者以同机器人专家完成时长标定任务，拟合到设定进展阈值的尺度不是机器人自主运行的墙钟，也不证明任意任务成功。替换 backbone、去推理、去 RL 或视频分支是在同作者训练配方下的局部对照，既不独立认证 action-native 预训练，也不保证指标跨机器人和工作台。

### [Reflection Beam 1.0 / Ray](https://reflection.ai/blog/scaling-beam-RL-infra-ray)

[W41 原 Beam 1.x](../2026-W41/README.md)已计策略身份，本周只取实际数据/故障域差额；W50 Beam 2 不混算。计划共享对象引用、长度、奖励与版本，消费 rank 从就近对象层取所需输入；Ray 的对象层与云备份不具同样持久性，背压和恢复均增加复杂度。rollout worker 更换后从提示重跑未完成样本，通信耦合的一组 rank 则一起换并重验权重；协调器仍可能迫使全作业恢复。冷启动短样本先返回可能令平均奖励回升，不是学习进步；没有同条件隔离其效率收益或支持单 rollout 中段恢复。

### [Zero Train-Inference Mismatch on Tinker](https://thinkingmachines.ai/news/zero-train-inference-mismatch/)

定点比较作者支持的 sampler／trainer 路径：相同权重和输入先训采一致，再将滑窗配置、checkpoint 精度或执行环境的非零偏差归为待排查信号。滚动更新、重启可造成暂时不一致；“零”不是旧轨迹没有策略滞后，不是任意 RL 算法或任意硬件保证。和 [IsoExec 日报](../../12/19/README.md#4-证据与知识整合)是同一判断的独立实现与解释，不合并实验。

### [Inkling Interaction](https://thinkingmachines.ai/news/inkling-interaction/)

在实时音视频流中保持帧身份；非流式扩展使用实时 prefix 作为参考，单独运行工具/后端任务，再接回实时会话。须分开无后端和带后端的质量/等待，不能把其中一路的结果、展示版 UI 或订阅供应推广为完整调度可行性、无干扰或所有 API 可用。底层流的语义 owner 不接管外部 effect。

### [TinkerBench](https://thinkingmachines.ai/news/tinkerbench/)

作者 20 项任务含原数据、训练/选择和持有隐藏目标的 checkpoint 评估，首发仅 10 项公开。固定预算的三次运行与四项预算扫描衡量的是该平台、该数据和配套 evaluator；不能把观测轨迹写成单一能力因果，或将其代为同 rank 的跨平台全面评价。

### [INTELLECT-4](https://www.primeintellect.ai/blog/intellect-4)

[技术报告](https://www.primeintellect.ai/papers/intellect-4.pdf) §2.1、3.4 使用派发年龄 cap 和 token 级路由回放，但同时改了数值与采样支持；局部训练统计不单独识别路由回放或任意可用滞后阈值。表6的主要横比含不同 harness；§4.5 图14固定权重的 harness 对照才提供有限的正确性/按缓存价估算费用读数，仍不证单模块贡献、其它基准或训练预算。Ch84 现有配对 artifact 判断不变。

### [Sakana Code](https://sakana.ai/sakana-code-release/)

作者比较表固定 Fugu 权重，但推理档与 harness、工具和预算仍依任务变化，有任务单项别的 harness 更好；不同联网条件的 SWE-Poly 不混对照。费用不是完整训练/评审成本；作者介绍递归共演并不等于测到多轮训练收益。

### [METR Hawk](https://metr.org/blog/2026-12-17-hawk/)

官方平台声明记录任务、长程 job、配置和人类接入 transcript；访问控制与任务运行/凭据代理仍有不同责任。可比较性需要固定 evaluator 和实际环境，日志覆盖不证明结果有效、全面隔离或安全。仅保留可再用的测量实施边界，未验所有功能或效能。

### [PyTorch DevLog: Weight and Gradient Dtypes in FSDP2 and Pipeline Parallelism](https://docs.pytorch.org/devlogs/distributed/2026-12-14-weight-and-gradient-dtypes-fsdp2-pp/)

作者 12-14 DevLog §§4–5 是当窗机制说明，不重定更早的实现 PR。多个微批共享未分片参数，fused WGRAD 要保存 forward 所读的 `grad_dtype`；`None` 是延后扩大精度的约定。weight-only 通过 `autograd.grad` 返回 dW，绕过 `AccumulateGrad` 并由流水线再加；若仍让 custom backward 清掉 `.grad`、等累加器接回，旧和可能丢失。TorchTitan 对含该动作的调度关闭原地融合，不否定非原地 split 或拥有原写者的完整反向。基于该独立决策差额已加 Ch38，不声称运行验证或收益倍率。

### [PyTorch 2.16.0](https://github.com/pytorch/pytorch/releases/tag/v2.16.0)

同确版 PyPI 首件 `12-17T15:29Z`（北京 12-17）；GitHub 正式发行 `17:10Z` 为北京 12-18，同家族事件不相加。[发布博客](https://pytorch.org/blog/pytorch-2-16-release-blog/)和 [2.16 文档](https://docs.pytorch.org/docs/2.16/jit_language_reference_v2.html)说明标为不稳定的 Dynamo precompile 可跨多次受控 call，预冻结捕获到的 kernels，禁止在线编译时不靠临时编译弥补不兼容输入；原 TorchScript 入口移除不是所有 legacy 工件自动迁移。functional collectives 的 per-call 配置在支持版本的框架路径传播，不表示任意后端等价。按发布兼容定点深入，无跨硬件、任意 shape 或净速度结论。

### [Megatron Core 0.21.0](https://github.com/NVIDIA/Megatron-LM/releases/tag/core_v0.21.0)

PyPI 与 GitHub `12-17T18:55/18:59Z` 同窗。[#7450](https://github.com/NVIDIA/Megatron-LM/pull/7450)和[确版实现](https://github.com/NVIDIA/Megatron-LM/blob/core_v0.21.0/megatron/core/transformer/moe/virtual_expert_load_balancer.py)让 native expert 保持参数所有权，运行时 slot 不能进 optimizer/state_dict，梯度归并回 owner；[全局分批分位平衡](https://github.com/NVIDIA/Megatron-LM/pull/7394)是改变路由偏置的另一机制，两个早 PR 不作为本周首发。FSDP/GPU graph/精度组合有明确限制，受限 parity 测试不保证任意形状、拓扑和正式性能。

### [vllm-proto 0.7.0](https://github.com/vllm-project/vllm/releases/tag/proto-v0.7.0)

标签 `12-16T07:44Z`，已读[发行的 crates.io 包](https://crates.io/crates/vllm-proto/0.7.0)内 `README.md` 与 `.proto` 确认包版本独立、wire compatible 仍可能改 Rust 呼叫，测试仅绑定 `main@1735c38a4de` 与当次 gRPC 用例。KV 事件流仅 live，序号缺口不提供补发，不能把订阅接通当已缓存全历史。0.36.0rc0/1 是 engine 预览，未由相近版本号代证相互组合通过；未实跑。

### [FlashInfer 0.7.8](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.7.8)

稳定版 GitHub `12-16T19:04Z`；同族前 RC 不另计。Release 说明把 NVFP4 4over6 给到 per-token／per-tensor 的 batch-invariant 类别，并限定适用的预量化 expert backend 和设备架构。不能据此证明任意配置逐位一致、任意 GPU 可运行，或局部 kernel 结果代表端到端 SLO。本项只读明确的机制/升级限制，未扩大到整包实现或测试。

### [InferGen v1](https://arxiv.org/html/2612.18018v1)

§§5–7、8.1、9：联合可恢复位置是各持久状态允许位置的交集；在共同快照恢复并回放，静态规则不能证明的动态流或变形状态回退 Replay。非 prefix-stable 计算（如某些双向或序列统计）不能套用；不透明 fused 算子需显式规则/分解，给定 TP/PP/EP 没有进入统一搜索。实际实现是 compiler-derived contract 的例子，不等任意模型可自动编译。

### [Premix v1](https://arxiv.org/html/2612.17776v1)

§§2.3、3、6.1–6.2：RadixGraph 的 `requires` 形成可恢复组合，`derives` 表示重算代价。对一个候选 segment，价格不是它单独的体积而是驱逐后共同可恢复前缀损失。作者固定若干拓扑/预算，在三种混合模型 B200 部署重放具有到达关系的合成 token；证明和测量均为特定假设，不当作真实租户 SLO 或任意 cache 拓扑最优。

### [BudgetSpec v1](https://arxiv.org/html/2612.17739v1)

§§3–6：提案采样前由全局预算和旧置信决定稀疏起草长度，当前新置信仍决定实际验证宽度；仅打包 vocab projection/采样，不跳过已计算的 backbone；终止/EOS 仍按验证器合同处置。将 CUDA graph 大小成本与 packed projection 是否划算分开。作者条件为 Qwen3-8B/DSpark、BF16、A100 80GB TP1、非思考、封存配对负载；收益主要来自可用 bucket，不等动态稀疏计算或任意生产图都更快。

### [FitKV v1](https://arxiv.org/html/2612.17470v1)

§§4–6、表3/5：后 prefill 的选择在实际保留量上有差别；固定较大预算已接近自适应结果，观察到的 rank 相关有限。Qwen2.5 小模型与 Llama3.1-8B、英文/greedy/长输入不是统一 SLA；没有匹配更高固定内存的完整对照和运行时成本，不将排序或比例当性能归因。

### [Downshift v1](https://arxiv.org/html/2612.18060v1)

§§3–4、6：把可释放位平面集中到块，而不是 token 各处逐一降低精度；页描述更新不必重捕同图。输出验证只针对确定的 INT8 基准，不是 BF16 保持；持续压力仍退抢占，host KV 与验证分支不可任意并用。作者 RTX PRO 6000 Max-Q / H100 / H200 有指定模型和基线，无任意布局可回收或任意 SLO 保证。

### [Unison: CXL Shared State v1](https://arxiv.org/html/2612.18092v1)

§§3–5：CXL pool 存规范版本，rollout 按 shard 或 changed bytes 读取，逻辑连续和物理条带不同，错峰分摊 competing reads；训练 CPU optimizer 仍经池链接，移到 GPU 可流式处理。作者 4 台主机、单交换和特定 CXL／RDMA 条件，不支持普遍 CXL 优于 RDMA，也不由局部更新通过推断执行互相不干扰。

### [LoRA Rank Allocation v1](https://arxiv.org/html/2612.18087v1)

§§5、7/表6：小 decoder、八项常识任务、多 seed 的同尺寸 Q/V 比较未建立搜索优于均匀；节省参数来自只修改 Q/V，而非证明搜索能减少必要秩。rank 也改变缩放，单预算/架构的静态分级不外推生成、encoder 或运行性能。

### [DECODE v1](https://arxiv.org/html/2612.18615v1)

§§3.2–5：按 clean-video latent 与 student 漂移拆信号，低频目标由 teacher 侧承担，高频保留 student 目标，首块用 anchor。消融局限训练历史与视频协议，画面稳定不能等同动作正确、不外推控制/交互安全。

### [AGLET v1](https://arxiv.org/html/2612.18476v1)

在同类 RAG／memory 数据集对候选深度作受限对照；部分扩展会把原有支持证据挤走，对浅入选证据作 anchor 再评估扩展。长对话样本、小模型窗口及 ImplexConv 的失败均限制结论。不将证据排序提高解释成生成答对或生产延迟改善。

### [Disentangling Answer Correctness and Evidence Provenance v1](https://arxiv.org/html/2612.17422v1)

§§3–5、8：同一证据的作者配对中，历史适配 Qwen3-14B 的准确率与原模型接近，但引用从来源解析到端到端追踪的读数明显不同。作者使用冻结的 100 条企业 QA，输入证据不公开；公开 demo 为合成例子，resolver 也不验证引文为真，不外推训练会破坏所有 RAG。

### [Starved by Attention: Silent Expert Death v1](https://arxiv.org/html/2612.17604v1)

§§2–6、附录 A/D/G：遮掉 routed 专家产物、保留 shared expert 及残差时，受测 60B 浅层在 MMLU/MMLU-Pro 的作用很小、更深层仍有贡献；180B 基线是另一设定。作者早期用同一 LM head 加 next-token 监督，缩短补梯度路径；只让这项梯度进 Attention 的对照仍改善，不能归因给直接增加专家梯度。这个新诊断及有界干预写入 Ch21；不以拟合训练预算外推生产速度。

### [MagiCompiler 12-13～15](https://github.com/SandAI-org/MagiCompiler/pull/177)

核公开合并 [#139](https://github.com/SandAI-org/MagiCompiler/pull/139) 12-13、[#171](https://github.com/SandAI-org/MagiCompiler/pull/171)/[#177](https://github.com/SandAI-org/MagiCompiler/pull/177)/[#176](https://github.com/SandAI-org/MagiCompiler/pull/176) 12-14、[#182](https://github.com/SandAI-org/MagiCompiler/pull/182) 12-15 的实际事件；表日期是 AOT 回放约束的主证据。共享 planner 的 eager/Inductor 有各自 graph view，按支持的 graph 粒度决定拷贝；capture 保存来源图，replay 必须绑定当前进程的 host slots。一次序列化探测未证竞争下带宽，局部作者测试不是稳定版、硬件或端到端复现。

### [PromptCrash v1](https://arxiv.org/html/2612.18011v1)

§§3/4/6：工具边界绑定文件系统持久 trace，并先用参考回放对账工作树，再观察恢复任务是否正确；冷重启和抽象 ext4 模型只覆盖指定对象/写法，未见该模型覆盖的 mmap 等动作不能宣称一致。只采用防御性持久语义和评价分离，不包含故障复现手法。

### [Millrace v1](https://arxiv.org/html/2612.17468v1)

§§4/6：重放已种子的 sampler 预知 record 身份与用途，真正消费仍等完成生成后的长度；Relay 共享区和生产者 buffer 由各自 ready/retire 事件管理。16 设备基线与不同划分表不等到线上系统成本，备选布局/切换成本与 OOM 条件不能忽略。

### [KCert v1](https://arxiv.org/html/2612.18795v1)

§§3/5、表3：在结构化 GPU MLIR 程序和所定义语义上证明可复用的 pass，不是在每个生成 kernel 上重做完整证书；匹配 TF32 的 A100/GH200 对照不推广到全部舍入、指令/后端或网格。未复现。

### [DADR v1](https://arxiv.org/html/2612.18366v1)

§§4–6：成对依赖代价先在未提交位置中选本轮写入，间隔重掩码可改写先前 token。LLaDA-8B-Base 的开放生成在固定 96 pass 下有作者评审支持，但多样性标准未满足、自动指标与评审有分歧；DiffuMamba-290M 另只做 Gen PPL/MAUVE 比较，不把两者混成同一个人评或 AR 等价证明。

### [MTP Winner / Gain / SLO v1](https://arxiv.org/html/2612.18125v1)

§II-B、表 I/II、§IV-B/VI：作者 RTX PRO 6000 单卡、BF16 计算/FP8 模型，512 请求/C8、16、24 配对，固定负载评价下总开 MTP 和预测排序的优胜者相同，收益估计却偏；更紧/松 SLO 下有追溯平票或未观测配对。不能把导入曲线当完整现网容量预测。

### [Recipient Maturity and RL Transfer v1](https://arxiv.org/html/2612.17722v1)

§§3/6/7、附录G：分开供体增量、受体已获得能力和训练数据顺序，直接叠加的结果随受体成熟改变；匹配 recipe 的小规模 Qwen3 作控制，代码/数学延伸和 4B 反例不是同一实验。不能外推模型合并普遍可行或生成质量。

### [BRACE v1](https://arxiv.org/html/2612.17590v1)

§§2–3、附录 E：在同权重和 tokenizer 下，按读者上下文签名、代价和失真预测选文字、原样或局部修补；无可用 KV 的外部工具输出仍传文字。Qwen3-32B 的 80 项任务、593 个持有的接收侧提示准确率，不与 A100 pool 上 Llama-3.1-8B 的 serving goodput 合并，预测门不是准确保证。

### [BIRCH v1](https://arxiv.org/html/2612.18616v1)

§§4–5/图2：匹配实际读取的 KV 字节（不是峰值已分配驻留）比较密集与稀疏注意力，以及去摘要消融；Quest PyTorch 对照只测质量，墙钟取优化 cuDNN 作另一个参照。RTX5090 与 H100 NVL 的单层测量不能当作端到端；§5.2 另列 RTX5090 上 BF16、batch=1 的整模型评估，不能外推 H100 的整服务结果或所有远距语义保留。

### [Draft Tree Oracle v1](https://arxiv.org/html/2612.18604v1)

§§3–6（尤其 §4.2–4.3）：固定生成器排序与可执行树，在设备环路按接受加 bonus 对时间排序；事后 oracle 是离线可比界，近似并列会使标签不稳。另在分离样本上验证一棵固定可重用树，不能把 oracle 读数当在线可达或任意平台优胜。

### [LightSpec v1](https://arxiv.org/html/2612.17465v1)

§§3.2–3.4、4：batch 级估计分配当前验证 token，候选相应绑定到预规划图；下一轮预算另选，起草计算有时增加而 target 验证减少。H200/CUDA13 条件下的作者消融不证明 min-tail、所有图形或完整 SLO。

### [Echo-RoboWorld v1](https://arxiv.org/html/2612.18985v1)

§§3–5 区分条件中的动作意图与验证执行，合成样本按 provenance/对齐级别打标签，不携真实成功标签。固定训练步和分离父轨迹的 heldout 仅比较域内 proxy；混合/替换头部图像时中等与高比例结果反向，仿真上保留手腕/目标对照不能代真实闭环。

### [StreamODA v1](https://arxiv.org/html/2612.18710v1)

§§2/4/5：感知帧率与发言/等待是独立动作，训练的完整视频只生标签，实际测试维持因果输入。小模型频繁取高速率、另一回溯条件被排除，有限在线任务用不同服务器代码，不足以隔离端到端增益。

### [TailKeep v1](https://arxiv.org/html/2612.18394v1)

§§3–5：保留整行的 K/V 给未来未知 query，使用预先可得的多样性证据；一个 Qwen2.5-VL-7B/100 页在部分等 token 预算优于作者对照，但最宽的 50% 逐出预算和末位图像注意力未统计分离，更紧的 75%／85% 逐出预算却出现优势。弱方向是相关性，Metal 单项时间未覆盖后续 compaction、decode 或服务 SLO。

### [WorldTriage v1](https://arxiv.org/html/2612.18338v1)

核心 Typed Repair/Belief Replay 从受影响事件位置重算，缺 anchor 或校验不通过保原输入。冻结模型/校准分割只选局部代价与覆盖，测试仍有 clean 退步或 identity 退化，不能扩为逐样本保护、不降效保证或实时控制。

### [RAS-WAM v1](https://arxiv.org/html/2612.18449v1)

§§3–5：用机器人/目标区域代理，按区域归一并避开不确定抠图，改变 future-velocity 训练权重而非实时控制器。匹配架构与仿真对照检验行动相关性；ROI 不完美，外推到真实危险环境或视觉逼真度没有据。

### [Looking Without Seeing v1](https://arxiv.org/html/2612.18988v1)

按阶段做 mask/同问题状态干预，效果随短项多选与长描述分化：文本生成时变盲对部分任务影响小，caption 幻觉却上升。作者小模型、greedy、图在问题前的条件不同于视频或交错输入，不由人工屏蔽支持可无损驱逐 KV。

### [VTA v1](https://arxiv.org/html/2612.19032v1)

§§III、V–VI：逆动力学将完整 imagined event 编入条件，低层根据真实观测更新且只执行分块前缀；模拟中能跟随视频不等能做正确动作，局部实机适配与个别失败不能证明可靠泛化或安全。

### [Lento v1](https://arxiv.org/html/2612.18627v1)

§§2–6：对照缩窄的 ARI、较宽码和低表达子集，结合 observer/prefix 执行维护真实反馈。多 seed 仿真、Franka 桌面和额外演示不能外推灵巧力控制，报告每动作时延不含网络，不证明硬实时。

### [WorldMemory v1](https://arxiv.org/html/2612.18403v1)

§§3–4：静态首帧加因果门控记忆，联合未来、动作与过去召回，过去重建仅训练时用。逐步加入 recall 的结果不等所有变量恒定的全面证明，128 与 256 槽相近、512 退步，任务/实体有限，不支持单调扩容或真实环境普适。

### [σ-Shift v1](https://arxiv.org/html/2612.18007v1)

§§3–4：中间噪声起步与纯终端分开，对连续手臂保预测先验、夹爪转移用中性选择；双噪层在一次冻结调用内配对，首次仍用无历史基线。仿真动作调用与完整机器人回路成本不同，单峰集中假设不覆盖夹爪多模态，未做实机结论。

### [PivotDraft v1](https://arxiv.org/html/2612.18073v1)

§§3–6与附录：共享已确认 BF16 KV，暂态 FP8 提案可改，树 mask 只见祖先；匹配位置的作者 greedy/Gumbel 对照不等 FP8 logits 等价或所有采样保持。两种小模型、单请求、不完整的硬件标注不外推高批量或通用速度。

### [PrismCache v1](https://arxiv.org/html/2612.18227v1)

§§3–5/附录：闭式 weight-only 项加分块在线 affine residual，再量化 residual，递归重建以避免编解码偏差；实装是近似，不借无压缩分解宣布精确。匹配 KV bytes 对照与诊断校准是不同实验；免前置统计不证 decode 更快。

### [Gordian v1](https://arxiv.org/html/2612.18111v1)

§§3–5：匹配 RoPE twins 与数据日程，较早随机削减和较晚替换成本不同；超窗口的局部头缩短与温度调整有效性有限，全局 memory floor 不支持长度延伸。原生模型和不同数据需隔离，不宣称通用替代。

### [Restricted Teacher Guidance v1](https://arxiv.org/html/2612.17933v1)

§§3.3/4.1、附录：teacher 定位较早失败并给受限提示，配同题 placebo；student-self-teacher 用两种提示下 logit 差作为另一信号。小 Qwen3 改善比某较大模型更明显，多次失败筛选、强制答案、单 seed 及 teacher 双角色限制外推。

### [GGCA v1](https://arxiv.org/html/2612.17813v1)

§4、定理B.3与等参数比较：固定输入 rowspace，行增益移动输出可达空间但不是任意 rank-r；核心负责坐标耦合，不能扩输入范围。与 VeRA 的预算分配不同且任务结果混合，没有部署性能依据。

### [Natural vs Mediated Routes v1](https://arxiv.org/html/2612.17960v1)

§§2–3/7、附录：先固定显式的中间文章选择，再测名词判断，残差 patch 支持某种可用能力，不识别自然轨迹中所有替代路径。职业提示与有限 Gemma/Qwen、BF16 范围不等通用 latent planning 结论。

### [CoWISE v1](https://arxiv.org/html/2612.18226v1)

§§4–5／局限：同系 backbone 先以重写目标做 cold start，再用共享 Agent/WM 训练，让候选预测和实际轨迹结果分别进入反馈；作者消融区分目标形式、奖励和共享方式。四类文本模拟不能代现实工具或闭环物理。

### [MVP-LAM v2 publication v1](https://arxiv.org/html/2612.18079v1)

§§3、5.4、附录C：共享 target 汇聚可变视图，解码分支另持每视图干扰；robot-only action pretrain 未超过 scratch，补 latent supervision 才在该流程恢复，后续人类数据扩展同时改覆盖与标注。§5.3另有在两种机器人上的任务进展，不与仿真训练消融混算；它们均不足以验证真实执行安全或普遍泛化。

### [HybridOP v1](https://arxiv.org/html/2612.17900v1)

§III–V：端侧 NPU 的慢 backward 换成重复扰动前向估计，GPU 段保留一阶更新，估计与配置要分别为常规前/反传、扰动阶段、通信和驻留计费。4 台 e-NPU、6 台 e-GPU 的适配对照里局部提前退出能减达到目标的用时，却未提高全模型样本吞吐；不是通常的训练等价、硬件选型或隐私保证，未复现。

### [Decision Span v1](https://arxiv.org/html/2612.17436v1)

§§2–5：给 generation DAG 只通向已提交动作的最长路径按 output token 加权，其他分支仍算 work，时间上的排队、工具与输出速率由别的指标负责。MATH-500 与 fan-out 工作负载的固定模型比较，显示预算改变时串行加深和并行采样的顺序可能不同；SPRT 的有界独立增量假设不适合直接描述普通 token。不用指标替代真实墙钟、质量或效率归因。

### [SGLang v1.0.1](https://github.com/sgl-project/sglang/releases/tag/v1.0.1)

GitHub 标签与 PyPI 确版均为北京时间 12-19，tag head [48602b7](https://github.com/sgl-project/sglang/commit/48602b700b00aab999a28a1925c8012bec4c604a)含 [#57432](https://github.com/sgl-project/sglang/pull/57432)差额。旧运行路径在滑窗写入时已用 eager append，但预热的 DFlash auxiliary graph 不具相应滑窗池写入标识，所以该版仅在 draft 有这种池时跳过 auxiliary capture，保原 eager 和其余图分支。这是启动资格与实际写入资格一致的修复，未关掉全 CUDA Graph、推测解码或证明任意设备可用；原件为定点测试和修复代码，未复跑。

### [Qwen-Image-2.1 技术报告 v1](https://arxiv.org/html/2612.18943v1)

确版 §§3.1、4.2、5.4 披露了[旧发布](../../09/21/README.md#4-证据与知识整合)未采用的训练步骤：先做栅格 RGB 与现成 reward，再经语义对齐的 RGBA codec 处理透明任务，最后通过含 RGBA 锚教师的 on-policy distillation 合并。交换 encoder／decoder 的 RGB 重建有轻微退步；去掉透明锚教师，部分栅格分不降却显著损害透明结果。因此要为可复用底座另验透明侧任务，不能从 latent 相近推出无损互换或单个监督普遍奏效。现有 Ch24 含 RGB/透明边界，不把品牌配方写成一般结论，不重复采用此前 prefix KV 判断。

## 5. 缺口与下一步

- 本窗终态保留项：北京 12-14 已按可恢复来源补主题覆盖；缺失的 12-15 Daily 不另生成，也不记作日报验收。若取得更完整的 [12 类当日 replacement](../_sources/weekly-2026-W51/DEC14.md#修订恢复点)或同期邮件可绑定确版及北京公开日，仅重开具名修订；OAI 修改戳、当前可取 PDF 和提交时刻不能分别替代这个条件。Lento 的后续 v2 是同周评价差额，缺直接公告亦不回填 v1；视觉遮蔽 v2 在所核表格及适用结论未产生需重评分差额。
- [ADMIT](https://arxiv.org/pdf/2612.18217v1)：官方 12-14 公告已核，但 [12-09 同题海报](https://neurips.cc/virtual/2026/poster/155533)与 [OpenReview](https://openreview.net/forum?id=4sP52RCwde)可能已公开同核心，原论坛/PDF 定点恢复未成功。取得带日期的早期全文或能够证实 v1 独立差额的版本才重开；不将暂答/写入的作者结果作为本周正面结论。[Qwen4/H100](https://arxiv.org/html/2612.17856v1) 同样隔离：已核[12-10 UTC 的原仓库推送活动](https://github.com/divakar-yadav/qwen4-h100-serving/activity)及[同核心早稿](https://github.com/divakar-yadav/qwen4-h100-serving/tree/090831fc3bf2838afd7a044f12756db5bf522c08/paper)，但没有历史公开可见性的直接证据。只凭更早提交不挪日期，仅在取到同期公开存档或识别新稿独立差额时重开。
- 机构保留项：Google Research、FAIR、Ai2 和 Physical Intelligence 的全量日或周编年不足；PI 完整报告 PDF 限流，已采用机制仅取官方 HTML 可见部分。补对应带日期官方列表、确版原文或 PI 完整版本时定点重开。不用于正面证据、不进入 Books、不支持全周或全网无遗漏判断。混元在用户解除暂停前不访问，其他日报的原件限制按各日 §5 的具名条件处理，不因汇总隐去。

## 6. 复核

复核者：`daily20_audit`；`daily20_system` 独立复核 Ch21 写后正文。

结论：通过

核对六份日报的窗口、缺窗补查、63 个家族的去重与处置统计，并定点对照确版原件、修订增量、时间锚点及保留条件。核实 Ch21、Ch38、Ch50 的实际写入及限定边界；无报告外的 Books 改动归入本周。没有把补查当作日报验收，也未运行发行代码或复现实验；机械通过不代替上述复核。
