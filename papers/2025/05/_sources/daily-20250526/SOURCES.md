# 2025-05-26 Daily：来源与筛选记录

检查于 2026-11-23（北京时间）。窗口为 2025-05-25 这一北京时间自然日，即 UTC `[2025-05-24 16:00, 2025-05-25 16:00)`、美东 EDT `[05-24 12:00, 05-25 12:00)`。不使用旧 Weekly 迁移候选，不纳入周组。

## arXiv 公告与登记

- [2025-01 当时的官方规则与假日表](https://raw.githubusercontent.com/arXiv/arxiv-docs/46793211923f3e84140efe04524a250a93b2577b/source/help/availability.md)和[现行说明](https://info.arxiv.org/help/availability.html)：周五、周六美东没有例行公告；周日 20:00 EDT 是北京周一 05-26 08:00。本窗周六午间至周日午间无例行公告；历史假日表无 05-25 例外。十二个分区 `cs.CL/LG/DC/AI/CV/RO/AR/PL/OS/PF/IR/MA` 的 `/list/<分类>/2025-05-25` 均 HTTP 400，不将错误当空列表。
- 按 [五月登记归档清单](../datacite-arxiv-202505-created/manifest.json)一次聚合 100 份 gzip JSON 的 `data[].attributes.registered`，24,878 个不同 DOI 均有登记字段。北京时间桶：05-23 有 1203 条，05-24/25 各 0 条，05-26 有 1133 条。窗左末条 `2505.17022 @ 2025-05-23T02:12:58Z`；窗右首条 `2505.17023 @ 2025-05-26T01:42:27Z`。这是登记计数，不是候选计数。原 `registered` 字段口径见 [DataCite 日期定义](https://support.datacite.org/docs/what-is-the-difference-between-the-created-and-registered-date-in-the-datacite-rest-api)。
- [GoT-R1 v1](https://arxiv.org/abs/2505.17022v1)提交 `05-22 17:59:58Z`，[DOI](https://api.datacite.org/dois/10.48550/arxiv.2505.17022) 登记 `05-23 02:12:58Z`；按最早公告北京 05-23 08:00 和登记上界，同落 05-23。右侧 [ReMi v1](https://arxiv.org/abs/2505.17023v1)虽于 04-02 提交，[DOI](https://api.datacite.org/dois/10.48550/arxiv.2505.17023)于 05-26 登记，不能拿其久远的提交时间倒推具体公告日；用作实际登记边界证据，不作为项目候选。上述 DOI 均是 `arxiv.content`、`findable`。
- 不限制于语言模型术语：在 05-25 具名日期补检 LLM、MoE、训练/优化、KV/推理、Agent/工具调用、多模态及模型系统相关发布，停止于首批结果。 [UniR v1](https://arxiv.org/abs/2505.19075v1) 于周日 05-25 10:19:10Z **提交**，最早例行公告北京 05-27 08:00，[同 DOI](https://api.datacite.org/dois/10.48550/arxiv.2505.19075) `arxiv.content` / `findable` 的登记上界是 05-27 03:33:42Z，同落 05-27；[作者仓库](https://github.com/hangeol/UniR)当前可见项目不证明当窗存在早稿正文。索引所见 [TRAVER](https://arxiv.org/abs/2502.13311) 最初 v1 于 02-18 提交；05-25 09:45:11Z 是 v3 **提交**，最早也进 05-27 的例行处理，不存在本窗公开修订信号。无本窗例行公告池，不创建 12 个分类的逐篇队列；作者原件仍单独补检。

## 每日来源的停止点

从[日报 §2](../../26/README.md#2-来源覆盖)列明的官方入口开始。结合 `after:2025-05-23 before:2025-05-28` 的官方域限定检索，逐组消费首批，日期边界只定位本窗，不扩大候选窗口；只把原件或可核时间字段用于判断。

| 来源 | 日期、主题和停止点 |
| --- | --- |
| OpenAI / Anthropic | `site:openai.com/index` 的 `model training inference agent release` 与 `site:anthropic.com` 的 `research claude agent evaluations` 同期检索；回读 Codex 05-16、Claude 4 05-22 原公告，没有 05-25 具名原件。 |
| Google / Meta | 双 Google 研究目录与 `site:deepmind.google OR site:research.google` 同期模型、系统、Agent、Gemini 检索，核 05-20 I/O；Meta Research 加 `site:ai.meta.com OR site:about.fb.com` 的 FAIR、Llama、架构和训练切片，核 Llama 4 04-05。不访问指定 Google 原件，也不从当前首页断言历史召回完备。 |
| Qwen / DeepSeek | 官方博客、DeepSeek 公司入口及 API 新闻；Qwen3 04-29 至 Embedding 06-05，DeepSeek V3-0324 至 R1-0528，配合 Qwen3、Qwen-Agent 与 DeepSeek-V3 窗内合并补检。 |
| Moonshot | 平台博客首屏与 `site:platform.kimi.com OR site:github.com/MoonshotAI` 目标日前后模型发布，旧平台 changelog 路径未恢复历史正文；Kimi-Audio 作者 News 04-25 推理/评估、04-27 预训练权重、05-29 微调示例，并核其当窗公开合并。此范围内未见具体发布原件。 |
| 腾讯混元 | 用户停查整源；无访问、搜索或替代查询。 |
| Z.ai | Research “全部”首屏最早 2025-12-09；官域 `zhipuai.cn` / `docs.z.ai` 同期 GLM 模型和发布，加公开 GLM-4 仓库和发布说明补检。没有当窗具名原件；不当作已逐页遍历全年论文。 |
| Seed | Foundation 列表 05-19 Seed-Coder 至 06-25 Seed1.6 技术介绍，查 Public Papers 和同域模型、Agent 线索；[BAGEL News](https://github.com/ByteDance-Seed/Bagel#-news)基座 05-20、社区压缩条目 05-25、ComfyUI 05-26。两种权重的版本历史见下。 |
| ERNIE / MiMo / MiniMax | ERNIE 技术博客及 06-30 开源公告；MiMo Research 与 MiMo-7B 仓库新闻（05-30 更新在窗外）；MiniMax 双语研究/Agent 入口与 MiniMax-01 早期官方资料，定点对照 06-19 Agent 公告。分别用正式域名做当日前后的语言、多模态、RL 和 Agent 补检并核具名仓库，没有本窗原件。 |

## 仓库、产物与筛选

GitHub `GET /search/issues` 固定 `is:pr is:merged merged:2025-05-24T16:00:00Z..2025-05-25T15:59:59Z`、`per_page=100`，下列两个分组均一页、`incomplete_results=false`。这是官方公开 PR 的合并记录，不是 tag 发布时间，也不是未合并 RFC 或所有项目的普查。

1. `QwenLM/Qwen3`、`QwenLM/Qwen-Agent`、`deepseek-ai/DeepSeek-V3`、`MoonshotAI/Kimi-Audio`、`ByteDance-Seed/Seed-Coder`、`XiaomiMiMo/MiMo`、`PaddlePaddle/ERNIE`、`THUDM/GLM-4`、`MiniMax-AI/MiniMax-01`：0 条。
2. 按需具名系统入口 `deepseek-ai/DeepEP`、`deepseek-ai/DeepGEMM`、`NVIDIA/TensorRT-LLM`、`ggml-org/llama.cpp`、`kubeflow/kubeflow`、`kubernetes-sigs/gateway-api-inference-extension`、`kubernetes-sigs/kueue`、`a2aproject/A2A`、`llm-d/llm-d`、`jax-ml/jax`、`pytorch/torchtitan`、`EleutherAI/lm-evaluation-harness`：18 条，落在 llama.cpp 12、TensorRT-LLM 4、JAX 1 及 TorchTitan 1。只展开具体机制与兼容/纠错信号；TorchTitan 的一条文档横幅不触发作者实质审阅。MLSys 会期 05-12～15，卷期目录未出现本窗正式批次信号。

| 入选 PR | 官方搜索 `pull_request.merged_at`（UTC）与公开合并身份 |
| --- | --- |
| llama.cpp [#12379](https://github.com/ggml-org/llama.cpp/pull/12379)、[#13770](https://github.com/ggml-org/llama.cpp/pull/13770) | 05-25 00:48:08、09:45:49；官方 PR 页的 `mergeCommitSha` 为 `f5cd27b71da3ac375a04a41643d14fc779a8057b`，同窗回归修复的 merge timeline 是 `4032ca406632212b075e3c61c2a4476128321410`，同一语义家族。 |
| llama.cpp [#13706](https://github.com/ggml-org/llama.cpp/pull/13706) | 05-25 13:34:37；PR 合并 timeline 的 `de2ef53a4b2c0d703749a309d19fe68fd8f1b9ac`，核 `llama-kv-cells.h`、`llama-cparams.h` 和 diff。 |
| llama.cpp [#13768](https://github.com/ggml-org/llama.cpp/pull/13768) | 05-25 08:29:43；公开 PR 页 “merged commit” 指向 `d785f9c1fd1a1929c6d0e2a0b12cae5db867908b`；[原始差异](https://github.com/ggml-org/llama.cpp/pull/13768.diff)只改 Qwen3 MoE load 分支。 |
| llama.cpp [#13760](https://github.com/ggml-org/llama.cpp/pull/13760) | 05-25 12:06:32；合并 timeline 为 `40aaa8a403df5dcfb515eb2fd7a817fd99779526`；正文和 diff 同看模型、投影和局部质量反例。 |
| llama.cpp [#13752](https://github.com/ggml-org/llama.cpp/pull/13752) | 05-25 07:08:38，`515fdbf7ed839dfe6a24aeb6225936609a7f6d6d`；另在 [GitHub 当时公共事件分片](https://data.gharchive.org/2025-05-25-7.json.gz)查得 event `50112511250`，`public=true`，`created_at=2025-05-25T07:08:39Z`。其它并行分片下载超时，不基于不完整分片作阴性判断；本表以公开 PR 合并及精确 diff 为主。 |
| JAX [#28999](https://github.com/jax-ml/jax/pull/28999) | 05-25 01:12:32；公开 PR 页 “merged commit” 为 `f6b8cb61cb4eddb663d2ae6de246fa25419d11ca`，[原始差异](https://github.com/jax-ml/jax/pull/28999.diff)只在子 Jaxpr DCE 入口重建 abstract mesh。 |

PR 单项 REST 访问 403 限频；上述时间来自已成功返回的官方搜索字段，合并 SHA 来自各个官方网页的 merge timeline 或嵌入的 PR 元数据，另用官方 patch/raw 文件核内容。没有把 `closed_at`、作者提交时间或搜索爬取时间替代 `merged_at`。

DF11： [HF 历史](https://huggingface.co/api/models/DFloat11/BAGEL-7B-MoT-DF11/commits/main) 保留 `createdAt=2025-05-25T02:53:29Z` 对应的初始提交、权重发布记录 `97e2fbf3c565272b44ca48f7c48e4176a3fcb637 @ 02:54:42Z`、精确 README `4dc3e3e18612ba690126a73adcdd2137b95e0ac6 @ 02:57:50Z`，结合 BAGEL 官方 05-25 公告归本窗。依精确卡片，不把后续 05-28 README 当作当日技术原件。

| 明确排除、去重或窗外项目 | 定点理由 |
| --- | --- |
| llama.cpp [#13773](https://github.com/ggml-org/llama.cpp/pull/13773) / [#13541](https://github.com/ggml-org/llama.cpp/pull/13541) | 前者增加 UGM tokenizer 的 nomic-bert-moe 测试词表，未改分词；后者加入 OpenBSD 编译分支，未改目标执行机制。 |
| llama.cpp [#13756](https://github.com/ggml-org/llama.cpp/pull/13756) / [#13763](https://github.com/ggml-org/llama.cpp/pull/13763) | Windows CPU release build 启用 OpenMP、纳入 VC Redistributable 未携带的 LLVM OpenMP 库；修发行构建/依赖，不改变并行模型。 |
| llama.cpp [#13758](https://github.com/ggml-org/llama.cpp/pull/13758) | 支持的 OpenMP 实现中把未设定的 worker block time 置默认 200 ms，以避免无限 spin；只有作者单系统与 active policy 的描述，无负载与功耗/并发边界的新证据；不重讲通用 spin/park。 |
| llama.cpp [#13745](https://github.com/ggml-org/llama.cpp/pull/13745) | 文档补链；具名 community [GGUF 历史](https://huggingface.co/api/models/Hahasb/moondream2-20250414-GGUF/commits/main)已于 05-24 10:10:13Z 上传带 Vicuna 模板权重，作者仍不确定该模板最优。无本窗运行机制或新的有效 artifact。 |
| TensorRT-LLM [#4636](https://github.com/NVIDIA/TensorRT-LLM/pull/4636) / [#4634](https://github.com/NVIDIA/TensorRT-LLM/pull/4634) | 前者 README 引用 05-22 的 NVIDIA Llama 4 性能文章，不发布新测量；后者仅脚手架文档笔误。 |
| TensorRT-LLM [#4602](https://github.com/NVIDIA/TensorRT-LLM/pull/4602) | [受影响 diff](https://github.com/NVIDIA/TensorRT-LLM/pull/4602.diff) 新增限定构建路径的保密扫描与日志产物；异常可标 stage failure 而令 buildResult SUCCESS，不能宣称强制发布阻断、实际有效性或覆盖。没有变更训练/推理或对外安全机制。 |
| TensorRT-LLM [#4559](https://github.com/NVIDIA/TensorRT-LLM/pull/4559) | [受影响 diff](https://github.com/NVIDIA/TensorRT-LLM/pull/4559.diff) 同时将 pybind LoRA 模块字段与 Python 消费方改为 snake_case，C++ 对象成员、adapter pointer 含义或选择条件未改；只作局部名称兼容记录。 |
| TorchTitan [#1220](https://github.com/pytorch/torchtitan/pull/1220) | README 的 Flux 横幅 URL 修正，不改训练。 |
| BAGEL INT8 与 Windows 包被 05-25 叙及 | [INT8 历史](https://huggingface.co/api/models/Gapeleon/bytedance_BAGEL-7B-MoT-INT8/commits/main) 的权重上传 `c6fc62b @ 05-22 00:17:20Z`、README 05-22 与 05-24 调整；05-25 感谢条目不重计首次上传。Windows 容器/包易用性线索无新模型机制。 |
| [simonw/llm 0.26a1](https://github.com/simonw/llm/releases/tag/0.26a1) | 具名搜索中 changelog 日期写 05-25，但 GitHub release 页为 05-26 06:11 UTC；[PyPI](https://pypi.org/pypi/llm/0.26a1/json) wheel 上传 `2025-05-26T06:13:41.307069Z`，一致落北京 05-26。工具分组/状态及异步支持不逆算该版本的公开日。 |

仅处理上述约定窗口和搜索面的命中，不以 GitHub API、第三方归档或任何公开索引证明所有历史原件均可恢复。
