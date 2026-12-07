# Weekly Research — 2026-W22

**规范：** V3
**窗口：** 2026-05-24 ～ 2026-05-30
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-11-22T18:04:47+08:00

## 1. 结论

本周最值得保留的变化是：**查到 KV 块不等于能调度它**。vLLM v0.22.0 在次级存储找到块后，先将其异步提升到 CPU 主层；原地重试、明确不可用，以及可以发起 GPU 读取是不同结果。SGLang 的补丁从另一面说明同一问题：完整 KV 页被回收重用后，旧的滑窗映射不得继续宣称对应 SWA 页仍由自己所有。Ch50 已补入前者，并完成非写入者对书稿的读回；后者已有 Ch51 的窗口有效期和双池分责，不再重复写。

本轮补入 11 个不同家族的周级事件：9 个因兼容、正确性、评价纠错或实际 Books 缺口深入，2 个标准审阅。1 项整合、1 项已有覆盖、其余 9 项仅报告。七份已验日报的正面证据与具名限制按[七日复用](./_sources/BASELINE_AND_DAILY_20261122.md#七份日级原件)保留，不相加成未经归并的家族数。冻结[旧档](./_sources/BASELINE_AND_DAILY_20261122.md#冻结原件)的 43 个原评分行、日期、有效证据和未评分身份；旧 Gate 不用作本轮验收，外部限制见 §5。

## 2. 来源覆盖

每日来源只用[七份日报的实取、停止和原 §5–6](./_sources/BASELINE_AND_DAILY_20261122.md#七份日级原件)，对应 05-24～30 七个自然日。不重扫日源；周级的实际入口、边界和代表性筛选见[来源证据](./_sources/SOURCES_20261122.md)。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | 复用各日报 Research、RSS 与具名正文 | 受阻 | 05-24 Research、05-28 RSS 历史片缺；不复核旧双用生物事项 |
| SRC-ANTHROPIC | 复用六主题目录、TC 月度卡及 05-27 社会科学使用调查原证 | 受阻 | 05-27 Engineering、05-30 News 历史段及 TC 月更新精确公开日不补定 |
| SRC-GOOGLE-AI | 复用 Google Research May 月档、DeepMind 有界分页、隐私遥测同事件 | 受阻 | Google Pubs 日级目录及 DeepMind 日级历史缺段沿用原日限制 |
| SRC-META-AI | 复用七日 Research/Publications 实际响应、LuxRemix 和 RADAR 定点边界 | 受阻 | 不以搜索或已恢复具名材料担保历史日目录 |
| SRC-QWEN | 复用旧入口跳转、官方 API 当前 40 项窗口字段及 Qwen-VLA 同源日证 | 受阻 | 05-24 及当前列表外旧历史段 |
| SRC-DEEPSEEK | 复用 Research、News、API 更新日志与日级止点 | 受阻 | 05-27 有日期的 Research 旧历史层未恢复 |
| SRC-MOONSHOT | 复用 Blog/组织与 Kimi Code 具名版本；不同 CLI 身份分开 | 受阻 | 2026 Platform Blog 历史段未回放，建库时刻不是发布 |
| SRC-TENCENT-HUNYUAN | 只指向日报已有 All/zh 等可读原证及其限制；本轮全源停止 | 受阻 | 迁站前 Research 止点缺；不请求、重试、替代或转交 |
| SRC-ZAI | 复用日级 Research 和官方 Release Notes 的窗口片段 | 已检查 | 只限已见发布，不遍历组织仓库 |
| SRC-BYTEDANCE-SEED | 复用论文/Blog 实际分页及 MoA/Scale 定点发现 | 受阻 | 05-27 Blog 可见数与目录 total 相差、05-26 两条当时正文未得 |
| SRC-BAIDU-ERNIE | 复用官方技术 Blog 的逐日邻界 | 已检查 | 不扩大普通修复 |
| SRC-XIAOMI-MIMO | 复用 Paper 列表、实际 Blog 路由及 05-30 推理稿 | 受阻 | 限未标日期 Blog；不否定已核 Paper 或已核文章 |
| SRC-MINIMAX | 复用中英文 Blog 与 Agent Tech 邻段，日期差异按各原件 | 已检查 | 不将不同语言网页作第二个家族 |
| SRC-ARXIV | 复用日级主题、公告/联合界、精确版本与已审家族 | 受阻 | 05-24 相关历史标题、具名日期和争议按原 §5，不宣全分类召回 |
| SRC-MISTRAL | [News](https://mistral.ai/news/) 06-23→05-28→05-22；Vibe、Search Toolkit、Summit 核核心 | 已检查 | 既有模块组合/产品能力不是新机制；物理科学应用暂缓 |
| SRC-AI2 | [Papers](https://allenai.org/papers) 为精选和年，Research/Latest 复对边界 05-13→06 原件 | 受阻 | 未恢复完整、可限定 05-24～30 的官方论文日期片，不作零命中 |
| SRC-BLACK-FOREST-LABS | [Research](https://bfl.ai/research/) 公开列表；[Blog](https://bfl.ai/blog) CMS 日期夹取，定点 VTO 正文 | 已检查 | CMS UTC 与文章展示日属不同口径；产品效益不授模型机制 |
| SRC-PHYSICAL-INTELLIGENCE | 原停止，不请求、不重试、不绕行或转交 | 受阻 | 无本窗可核来源片 |
| SRC-WORLD-LABS | [Research & Insights](https://worldlabs.ai/blog) 06-03→04-14 | 已检查 | 只据有限公开列表 |
| SRC-SSI | [Updates](https://ssi.inc/updates) 2026-07→2025-07 | 已检查 | 不推断未公开研发 |
| SRC-REFLECTION-AI | [独立 Blog](https://reflection.ai/blog) 2026-10→2025-08 邻窗；Newsroom 停止 | 受阻 | Blog 不替 Newsroom；后者不请求或重试 |
| SRC-AMI-LABS | [Updates](https://amilabs.xyz/updates) 可见 03-10 launch | 已检查 | 可见来源限公开卡片 |
| SRC-THINKING-MACHINES | [Connectionism](https://thinkingmachines.ai/blog/) 07-10→05-11→2025-10 | 已检查 | 不移动 Interaction Models 原日期 |
| SRC-PRIME-INTELLECT | [Blog](https://www.primeintellect.ai/blog) 06-04→Hosted Evaluations→05-20；正文核 viewer/Hosted 边界 | 已检查 | 旧缓存与当前 MAY 28/30 展示不同；本项不满足准入，不为日期扩大请求 |
| SRC-SAKANA-AI | [Blog](https://sakana.ai/blog/) 06-01→05-29→05-28→05-11；DiffusionBlocks 回指 `2506.14202` | 已检查 | 同核心旧稿的讲解不是首发，不扫合作伙伴外域 |
| SRC-RECURSIVE | [Updates](https://recursive.com/updates) 06-11 技术稿→05-13/14 company stories | 已检查 | 不推断未披露训练/内核结果 |
| SRC-MIND-LAB | [Updates](https://www.mindlab.im/updates) 06-07→05-29 Cookbook→04-30；读 Cookbook 核心合同 | 已检查 | runnable baseline 与 proxy/final 两段是工程组织示例，无独立对照或新增保证 |
| SRC-SAND-AI | [MagiAttention Releases](https://github.com/SandAI-org/MagiAttention/releases) 05-21 v1.1.1→02-28 v1.1.0 至可见最新；组织/MAGI-1 无具名新正式发行 | 已检查 | 不推断普通提交 |
| SRC-EVERMIND | [EverMind Blog](https://evermind.ai/blogs) 06-08→04-27，repo 06-06 起的稳定 EverOS 不移入五月 | 已检查 | 比较性资讯不转当新机制 |
| SRC-METR | [Research](https://metr.org/)、[Updates](https://metr.org/blog/) 06-26→05-08、Notes 相邻切片 | 已检查 | 分开实证、机构更新和意见 |
| SRC-PYTORCH | [Releases](https://github.com/pytorch/pytorch/releases) v2.12.1 06-18→v2.12.0 05-13 | 已检查 | 发行证不作源码清单 |
| SRC-MEGATRON-LM | [Releases](https://github.com/NVIDIA/Megatron-LM/releases?page=2) core 0.18.0→0.17.1→26.04-alpha.rc2 | 已检查 | 只采正式包中的版本化回移，不重计此前 PR；限定 §5 的可选精确补片 |
| SRC-DEEPSPEED | [Releases](https://github.com/deepspeedai/DeepSpeed/releases) 0.19.2→0.19.1→0.19.0；核 #7916/#8023 的变换接口 | 已检查 | 不运行上游验证，不推任意分片组合 |
| SRC-VERL | [Releases](https://github.com/verl-project/verl/releases) v0.8.0 06-01→0.7.1 03-16 | 已检查 | 不将底层库移作 verl 发行 |
| SRC-VLLM | [Releases 第2页](https://github.com/vllm-project/vllm/releases?page=2) 0.22.1→0.22.0→0.21.0；核精确 tag 对应管理器 | 已检查 | 只采用分层 KV readiness，不推其他功能全配对 |
| SRC-SGLANG | [Releases 第2页](https://github.com/sgl-project/sglang/releases?page=2) 0.5.13→0.5.12.post1→0.5.12，核同号 PyPI | 已检查 | 05-23 wheel 上传在窗外；当前新增的是 GitHub 说明 |
| SRC-TRITON-LANGUAGE | [Releases](https://github.com/triton-lang/triton/releases) 3.7.1 06-18→3.7.0 05-07 | 已检查 | Triton language 非推理服务器 |
| SRC-FLASHINFER | [包历史](https://pypi.org/project/flashinfer-python/#history) 0.6.11.post3→0.6.12rc1/rc2/rc3/稳定→0.6.13rc1；核稳定核心 | 已检查 | 只计一个家族，RC 不授稳定兼容 |
| SRC-NCCL | [Releases](https://github.com/NVIDIA/nccl/releases) v2.30.7-1 06-04→v2.30.4-1 04-22，区分 Python/插件 | 已检查 | 不以 tag 签名时间替发布日期 |
| SRC-HF-TRANSFORMERS | [Releases 第3页](https://github.com/huggingface/transformers/releases?page=3) 5.10.1 06-03→5.9.0 05-20 | 已检查 | 无新目标发行；旧受限 #42894 不请求或绕行 |
| SRC-KSERVE | [Releases](https://github.com/kserve/kserve/releases) 0.19.0→0.19.0-rc0→0.17.1；核 #5433 必要迁移 | 已检查 | rc0 不冒称后发稳定合同 |
| SRC-RAY | [Releases](https://github.com/ray-project/ray/releases) p1 尾 2.56.0 06-29→p2 2.55.1 04-22 | 已检查 | 限正式 Release |
| SRC-MCP | [Releases](https://github.com/modelcontextprotocol/modelcontextprotocol/releases) RC 位于 2025-11-25 stable 和 07-28 GA 间；读冻结 changelog | 已检查 | 不重开既有受限 SEP commit-history，不以动态 Draft 代五月 |
| SRC-TENSORRT-LLM | [RC16](https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v1.3.0rc16) 触发；rc17→rc16→前版，仅核 connector 与多模态资格公告 | 受阻 | #13815 直取 API 403，相关必要实现可验证性隔离；公告仍可独立支持版本事实 |
| SRC-LLM-D | KServe 迁移触发，[Releases](https://github.com/llm-d/llm-d/releases) 0.8.0 06-24→0.7.0 05-12，核迁移的组件身份 | 已检查 | 项目发行、组件版本和 KServe 发版本是不同事件 |
| SRC-GATEWAY-INFERENCE | KServe 迁移触发，[Releases](https://github.com/kubernetes-sigs/gateway-api-inference-extension/releases) 1.6.0 08-17→1.5.0 04-19 | 已检查 | GIE 拒绝旧 flag 只作迁移依赖；不双计 |
| SRC-KUEUE | [v0.18.0](https://github.com/kubernetes-sigs/kueue/releases/tag/v0.18.0) 实际正式发行触发 | 已检查 | 只采具体 quota scope，余非本轮采纳 |
| SRC-A2A | [v1.0.1](https://github.com/a2aproject/A2A/releases/tag/v1.0.1) 正式发行触发，定点绑定纠错 | 已检查 | changelog 显示日不冒当 GitHub release |
| SRC-LLAMA-CPP | 具名 [b9352](https://github.com/ggml-org/llama.cpp/releases/tag/b9352) 打包差额与 [#23771](https://github.com/ggml-org/llama.cpp/issues/23771) | 已检查 | 限定于资产清单，未发现算法/运行语义变化，不遍历日常 build |
| SRC-MLCOMMONS / SRC-STANFORD-CRFM / SRC-LM-EVAL-HARNESS | 旧 STAC-AI 不是 MLPerf；[MLCommons results](https://results.mlcommons.org/) 06-16 Training 6.0；[lm-eval](https://github.com/EleutherAI/lm-evaluation-harness/releases) 0.4.12 05-11→0.4.13 08-31；无具名 HELM 触发 | 未触发 | 不做常规全站发现 |
| SRC-MLSYS / SRC-OPENREVIEW / SRC-USENIX | MLSys [官方会议 05-18～22](https://mlsys.org/Conferences/2026/Dates) 已在前窗；OpenReview 仅复用具名日级限制，ICML author 截止不等正文发布；NSDI 与 OSDI 不在本窗 | 未触发 | 本窗无可证新批次；先前受限 exact、MLSys `/virtual/2026` 不重试，旧缺口不授阴性覆盖 |
| SRC-JAX / SRC-TORCHTITAN / SRC-KUBEFLOW / SRC-DEEPEP / SRC-DEEPGEMM | 具名依赖从本窗发行说明回查相邻首发；JAX 0.10.1→0.10.2、TorchTitan 0.2.2→0.3.0、Kubeflow 04-29 redirect、DeepEP 无本窗正式事件、DeepGEMM dev 05-13→06-02 | 未触发 | 底层依赖修正不代表相邻项目自己另发版本 |
| 表外：[NVIDIA Technical Blog](https://developer.nvidia.com/blog/) | 旧档 Snapshot、DynoSim、STAC-AI 具名原页与版本边界复用 | 已检查 | 05-31 三个旧档事件不进入 V3 自然日窗 |
| 表外：[Liquid AI](https://www.liquid.ai/blog/lfm2-5-8b-a1b) | 05-28 具名作者模型发布，核 tokenizer 比较 | 已检查 | 不开展宽扫；整模型质量不转作词表因果 |
| 表外：[Kwai Keye](https://github.com/Kwai-Keye/Keye) | 作者 News 05-25、当日固定 card 与 06-10 技术报告事件分开 | 已检查 | 卡片多模块组合及不同模型比较未提供可归因的新机制或设计边界，见来源证据 |

## 3. 候选与判断

只列本轮增量；相同已审事件与旧分数不重列。发布项目用已核原始发布事件日期，北京时间换日项见 §4。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [TensorRT-LLM v1.3.0rc16](https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v1.3.0rc16) | 2026-05-26 | 把不相容的 KV connector 组合前移到构造时拒绝；2 + 2 + 1 = 5 | 深入完成 | 仅报告：RC 版本合同，非全部连接器组合实证 |
| [SGLang v0.5.12.post1](https://github.com/sgl-project/sglang/releases/tag/v0.5.12.post1) | 2026-05-27 | 回收完整 KV 页时不能继承过期的滑窗物理页映射；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`INFER-SGLANG`，[Ch51](../../../../books/part-05-inference-system/51-sglang.md#hybrid-swa-的命中还要通过窗口有效性检查) |
| [DeepSpeed v0.19.1](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.19.1) | 2026-05-27 | 支持变换的 autograd entry 仍可能缺批映射规则；2 + 2 + 1 = 5 | 深入完成 | 仅报告：精确 ZeRO3 线性入口的 PyTorch 兼容 |
| [KServe v0.19.0-rc0](https://github.com/kserve/kserve/releases/tag/v0.19.0-rc0) | 2026-05-28 | 依目标组件版本迁移存量调度配置，而非只更换镜像或模板；2 + 2 + 2 = 6 | 深入完成 | 仅报告：具体跨版本迁移，不拓宽 Ch61 现有状态机命题 |
| [A2A v1.0.1](https://github.com/a2aproject/A2A/releases/tag/v1.0.1) | 2026-05-28 | HTTP/JSON binding 的具体 media type 应与协议示例和注册值一致；2 + 2 + 1 = 5 | 深入完成 | 仅报告：binding 建议的纠错，不重定义远端任务 |
| [Liquid AI LFM2.5-8B-A1B](https://www.liquid.ai/blog/lfm2-5-8b-a1b) | 2026-05-28 | 延续 BPE merges 让新 token 可拆回旧子词，提供稳定嵌入初始化；2 + 2 + 2 = 6 | 标准完成 | 仅报告：具体迁移实现与作者压缩表；不扩大长期机制 |
| [Megatron Core 0.17.1](https://github.com/NVIDIA/Megatron-LM/releases/tag/core_v0.17.1) | 2026-05-29 | 稳定训练分支回移 checkpoint 完整性校验与异步恢复兼容；2 + 2 + 1 = 5 | 标准完成 | 仅报告：版本回移，不把标记作信任或无损恢复保证 |
| [vLLM v0.22.0](https://github.com/vllm-project/vllm/releases/tag/v0.22.0) | 2026-05-29 | 把次层块可定位、CPU 主层可读与 GPU 消费分开；2 + 2 + 2 = 6 | 深入完成 | 整合：`INFER-VLLM`，[Ch50](../../../../books/part-05-inference-system/50-vllm.md#kv-cache-从-hbm-分配器演化为分层数据面)，已写并读回 |
| [MCP 2026-07-28-RC](https://github.com/modelcontextprotocol/modelcontextprotocol/releases/tag/2026-07-28-RC) | 2026-05-29 | 发布冻结的逐请求发现与交互兼容基线，修正生成 schema 的数字边界；2 + 2 + 2 = 6 | 深入完成 | 仅报告：RC 和生成物纠错，不把五月草案写入稳定规范 |
| [Kueue v0.18.0](https://github.com/kubernetes-sigs/kueue/releases/tag/v0.18.0) | 2026-05-29 | 队列可只对其声明负责的资源核配额，未声明不再必然由该队列拒绝；2 + 2 + 2 = 6 | 深入完成 | 仅报告：可选策略及其冲突约束，非默认资源放行 |
| [FlashInfer v0.6.12](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.6.12) | 2026-05-30 | GDN 池索引的物理步幅乘积决定所需位宽，MoE 测量区分调优与计时；2 + 2 + 2 = 6 | 深入完成 | 仅报告：此后端版本/基准改动，不新增通用性能主张 |

## 4. 证据与知识整合

### [TensorRT-LLM v1.3.0rc16](https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v1.3.0rc16)

GitHub `released this` 为 05-26 08:08:12Z。只深入其 *KV Cache* 中与初始化边界相关的发布事实：新增构造时拒绝不相容的连接器配置（#13577），避免在未通过配置验证时把迁移路径当可用。原说明还同时列出 exact multimodal KV block hashing／reuse probe（#13815/#14333）；它们不是同一保证，拒绝配置不证明运行中载入可用，观察命中不证明输入语义等价。后者的精确代码、真实合成 workload、对照和加速均未获可采用证据，具体限制见 §5；本条只保留精确 RC 的公布范围，不写 Books。

### [SGLang v0.5.12.post1](https://github.com/sgl-project/sglang/releases/tag/v0.5.12.post1)

同号 [PyPI wheel](https://pypi.org/pypi/sglang/0.5.12.post1/json) 最早 05-23 11:23:39Z（窗外），本窗是 GitHub 的稳定补丁说明 05-26 23:58:17Z。只采 [#25805](https://github.com/sgl-project/sglang/pull/25805) 的防御性修正：在分离式 Decode 中，完整页可重用、但窗口尾覆盖不同；新状态必须清掉失效映射，不能让新的回收操作消费上一代页地址。作者给出自家回归对照而非随机/生产并发或安全证明，不保留触发配置和数字。[Ch51 的窗口有效性及 Full/SWA 双池段](../../../../books/part-05-inference-system/51-sglang.md#hybrid-swa-的命中还要通过窗口有效性检查)已明确命中要核当前映射、尾窗与物理存活，回退截断命中或重算。

### [DeepSpeed v0.19.1](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.19.1)

05-27 13:19:47Z。只深入 Release 的 [#8023](https://github.com/deepspeedai/DeepSpeed/pull/8023) 与其 #7916 关系。前项增加 ZeRO3 自定义线性 autograd Function 的自动 batch rule；此前的 `setup_context` 将部分自动微分变换接通，不等于 `vmap` 能自动通过该原语。作者明确指一个局部线性测试，不在本轮运行，也不把泛型反传、任意 shard/量化/编译组合视为已验。SDMA、bf16 optimizer offload 等只是原发行其他命题，不和本次采用的接口合并。

### [KServe v0.19.0-rc0](https://github.com/kserve/kserve/releases/tag/v0.19.0-rc0)

05-28 02:19:27Z。只深入 [#5433](https://github.com/kserve/kserve/pull/5433) 的 *EPP Scheduler Migrations* 和 *Template & Default Updates*：旧的 EPP 配置键/指标 flags 若原样交给新 binary 会被拒；controller 按 pod template 上的目标版本，在一次 YAML 解码/编码中重写存量配置；新部署从新模板启动无需该改写。Routing sidecar 的 flag 迁移由自身兼容逻辑承接，与 EPP 的硬拒绝不是一回事。需保留 old/new 组件和配置、回滚/回归成本；不宣所有上游混合版本、安全更新、存量重配或 rollout 未中断。Ch61 已解释 desired/applied/observed 独立，本条只报这个 RC 的迁移实例。

### [A2A v1.0.1](https://github.com/a2aproject/A2A/releases/tag/v1.0.1)

GitHub 发布 05-28 11:34:36Z，不用 changelog 内标题 05-26 替换。精确 [#1753](https://github.com/a2aproject/A2A/pull/1753) 将 HTTP+JSON/REST 的 request/response 建议统一为注册的 `application/a2a+json`（SHOULD，不是 MUST）；[tag 的绑定及例子](https://github.com/a2aproject/A2A/blob/v1.0.1/docs/specification.md)与此一致。#1627 调整部分 transcoding 映射，不能仅因同为 JSON 就假定 HTTP、gRPC、JSON-RPC 的错误类型完全可投影。版本纠错只调整 wire 表示和 parser/interop 判断，不改变任务状态的 ownership；未运行 SDK 矩阵或 fallback。

### [Liquid AI LFM2.5-8B-A1B](https://www.liquid.ai/blog/lfm2-5-8b-a1b)

作者 05-28 的 *Tokenizer expansion*：65K→128K 并不是重训一份完全独立 BPE；继续学习追加 merges，保留大部分旧 token ID，新 token 可按旧子词分解，复制共享 embedding 行、以旧子词均值起步，先训练 embedding 再共同续训。作者同表比较 16 种语言的 chars/token，Thai/Hindi 改善大于 English；这是输入表示效率，非吞吐或质量因果。整模型还改上下文训练及后训练，缺单因素 matched 控制，不能由整套指标给词表策略授收益。Ch11 已拥有 tokenizer/checkpoint 联合迁移及回归，发行实例仅报告。

### [Megatron Core 0.17.1](https://github.com/NVIDIA/Megatron-LM/releases/tag/core_v0.17.1)

`released this` 为 05-28 20:31:44Z，即 05-29 BJT。正式 Core 分支汇总对 NVRx async checkpoint 兼容、checkpoint 完整性验证和加载边界的回移。这里的增量是原训练分支升级时需要独立确认“文件完整、loader 可解释、设备/并行状态可恢复”；release 侧事实不证明签名、可信来源或重启后的首个 optimizer update 等价。标准采用仅限精确稳定补丁宣告与相邻 Core/alpha 区别；#4556 的 GitHub API 403，此项不依赖该端点证明算法或强纠错。

### [vLLM v0.22.0](https://github.com/vllm-project/vllm/releases/tag/v0.22.0)

05-29 10:28:13Z。[#40020](https://github.com/vllm-project/vllm/pull/40020) 与 [tag 管理器](https://github.com/vllm-project/vllm/blob/v0.22.0/vllm/v1/kv_offload/tiering/manager.py#L183-L293) 给出三个返回：主层就绪（仍需后续 GPU 读取）、稍后再查（含在途提升/次层忙）、本次不可用（也可能是主层无空间）；提升预占避免同轮重复启动。异步向多次层写出时，[每次 fanout 持自己的主层 read 引用](https://github.com/vllm-project/vllm/blob/v0.22.0/vllm/v1/kv_offload/tiering/manager.py#L417-L464)，收取对应结果才释放，不得驱逐在读块。代价包括次层排队、临时占位、重复传输与额外元数据；单层和重算仍可作为边界。未运行代码/压测，不采用吞吐或隔离数字。

[Ch50「KV Cache 从 HBM 分配器演化为分层数据面」](../../../../books/part-05-inference-system/50-vllm.md#kv-cache-从-hbm-分配器演化为分层数据面)原段已有 tier owner、layout/evidence 与装载问题，但没有区分次层可定位、主层可读与 GPU 真可消费；实际书稿只加该状态分工、容量反侧和读引用。写入者 `/root`；非写入者 `/root/w22_recover` 已实读新增段、完整左右关系及精确 tag 193–293、418–464，确认未合并其他版本行为；标记 `SF-2026-VLLM-0-22-0-TIERED-KV-READINESS`，写后检查通过。

### [MCP 2026-07-28-RC](https://github.com/modelcontextprotocol/modelcontextprotocol/releases/tag/2026-07-28-RC)

05-29 12:51:22Z；[冻结到 9d700ed 的 changelog](https://raw.githubusercontent.com/modelcontextprotocol/modelcontextprotocol/9d700ed62dcf86cb77475c9b81930611a9182f46/docs/specification/draft/changelog.mdx)才是此次证据，网站当前 `draft` 已指向以后版本。此 RC 固化逐请求 metadata / `server/discover` 与显式跨调用 handle 的候选交付；相容性双方仍须协商，旧 session 客户端不因 RC 发布而升级。另 [#2710 精确提交](https://github.com/modelcontextprotocol/modelcontextprotocol/commit/9d700ed62dcf86cb77475c9b81930611a9182f46) 修正 JSON schema 生成器误写为 `integer` 的 `minimum`、`maximum`、`default`，应与 TypeScript 的 number 一致；不代表返回值约束全部放宽或客户端已经更新。既有 SEP 不重提新分；Ch83 的真实 07-28 稳定语义不被五月 RC 反写，未运行 SDK 测试。

### [Kueue v0.18.0](https://github.com/kubernetes-sigs/kueue/releases/tag/v0.18.0)

05-29 15:14:30Z。深入一处：[#9808](https://github.com/kubernetes-sigs/kueue/pull/9808) 与 [tag v1beta2 配置](https://github.com/kubernetes-sigs/kueue/blob/v0.18.0/apis/config/v1beta2/configuration_types.go#L512-L534)。`BlockUndeclared` 检查 workload 的资源（有全局排除前缀例外）；`IgnoreUndeclared` 只查 ClusterQueue 声明的 covered resources，不能再组合排除前缀。控制面可为某些维度选择不担任 quota owner，但不因此增加物理设备、绕过调度/节点可行性或授予租户权限。Ch63 负责硬约束与队列策略分层；这个具体可选开关及限制只报版本，不另写机制。未运行实际 admission 或公平评测。

### [FlashInfer v0.6.12](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.6.12)

GitHub 05-29 23:36:59Z，首批稳定 wheel 23:45:13Z，均是 05-30 BJT；此前 RC 仅是同家族发布链。[#3230](https://github.com/flashinfer-ai/flashinfer/pull/3230) 的采用域是 GDN pool 索引与实际 stride 相乘时的整数位宽，在乘法处扩宽，不把“索引能装进 32 位”误作“元素偏移安全”。MoE [#3292](https://github.com/flashinfer-ai/flashinfer/pull/3292) 与 release 的 #3301 修正用正式配置预热/完成搜索再计时的比较资格；保 warmup、作用域、设备和输入选择会改变数字，不用新 benchmark 证明生产加速或通用 kernel 质量。未运行设备路径，不采可操作的异常触发条件。

## 5. 缺口与下一步

**本窗终态保留项：** 以下不用于正面证据、Books、无遗漏断言或性能/安全保证；只在取得相应材料时定点重开：

- 日级缺口按[七份日报各自 §5](./_sources/BASELINE_AND_DAILY_20261122.md#七份日级原件)：目标官方历史片／同源正式快照，种子两篇 05-26 同期正文，TC May-update 初公开日，arXiv 具名 announcement 或无冲突联合界；中心争议须按原日的具体反例取得修订或匹配对照，不能把相关段的正面结论用于隔离命题。不得重跑七份日报。
- 三个明确停止范围为腾讯混元全源、Physical Intelligence 全源、Reflection Newsroom；独立 Reflection Blog 已实查但不替 Newsroom。旧 exact OpenReview（含 W02 `M9SgtgvF7l`）、HF/Transformers #42894、W18 MCP #2672/#2669/#2668/#2652/#2650 commit-history API 与 W21 MLSys `/virtual/2026` 同样不停重试、不走镜像、不委派。只有获得合法原件或明确解除后只核对应身份/切片；不作为整个来源已全覆盖。
- Ai2 Papers 是精选且缺日字段，Latest 与具名官方原文不认证完整历史日区间；获得官方有日期区段或具名窗内首正文后，仅补对应命中。
- TensorRT-LLM rc16 #13815 必要补片 API 403，定点关联 #14333 页面超时；仅发行说明的存在性已采用，不凭公告采用多模态精确 hash 的字段、实现及性能。Megatron #4556 API 403，包内回移事实已限定，不宣具体验证算法。取得上述固定实现或项目提供的等价原件时，仅恢复该命题，已拒路径不重试、不绕行。

窗外线索：AIREP 的 spec v0.1 与 Zenodo artifact 均为 05-31 BJT，本窗止于 05-30；论文 v1 的 05-31 UTC 提交已是 06-01 BJT，八月注册不证公开日，见[精确日期依据](./_sources/BASELINE_AND_DAILY_20261122.md#去重与归属边界)。原 05-31 候选身份和分数保持在冻结档，不将在旧报出现等同 V3 归属。

## 6. 复核

复核者：`root`（非周报作者）；Ch50 写后复核：`w22_recover`（非书稿写入者）。

结论：通过

核七份日报、43 条冻结旧档、29 项实际周频和具名触发。11 个增量逐项对读，MCP 的 05-29 是 RC 实发、并非 tag 名所示 GA；A2A 只证建议 media type；公开 KServe 与 Kueue 分别是配置兼容、队列所管资源变化。vLLM 三态与异步读引用已写 Ch50、由非写入者以实际 tag 对照两侧；SGLang 保同号 wheel 窗外与说明窗内，采用窗口映射防御边界、不保留操作条件。TensorRT-LLM、DeepSpeed、Megatron 和 FlashInfer 各限确切说明或针对性实现，Liquid 的分词表示对照不是整模型因果。

抽检 Keye 的已取到的 05-25 固定卡片不足以证明机制或隔离效果、AIREP 窗外、Prime 两个目录显示不一致但排除不依赖其日期、Mistral 产品和检索组合没有所需系统增量。API 明确 403 的词条仅隔离未可证命题，不让公开 release 代理补片。未重跑日频，不改既有候选日期；V3、局部链接、空白检查通过，不替代独立研究核对。
