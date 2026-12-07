# 2025-06-22 Daily：来源与筛选定位

检查日期：2026-11-23（北京时间）。仅处理北京时间 2025-06-21（`2025-06-20T16:00:00Z` 至 `2025-06-21T16:00:00Z`，右端不含）。从原始来源独立重建，没有用旧报告/Weekly 的候选发现材料。仅在窗口两侧读取发布定位，不扩张候选池。

## arXiv：排期与实际边界旁证

- [2025-06-17 arXiv 官方节假日说明](https://blog.arxiv.org/2025/06/17/attention-authors-temporary-changes-to-announcement-schedule-due-to-upcoming-holidays/)：网页检索工具返回 429；直连正文可读。Juneteenth 美东周四 06-19 无公告；美东周三 06-18 14:00 起至周五 06-20 14:00 前收到且获准的稿件挪到美东周日 06-22。按[适用时点的正常公告规则](https://raw.githubusercontent.com/arXiv/arxiv-docs/46793211923f3e84140efe04524a250a93b2577b/source/help/availability.md)：周三、周日的 20:00 EDT 分别为北京时间 06-19、06-23 08:00；美东周五、周六都无排定公告，目标自然日落在这两个美东日期内。此处时钟是规则，不是为单篇虚构发布时间。
- 在 [cs.CL 官方月档](https://arxiv.org/list/cs.CL/2025-06?skip=0&show=2000) 核 `2506.15553`，在 [cs.RO 官方月档](https://arxiv.org/list/cs.RO/2025-06?skip=0&show=2000) 核 `2506.16652`；只核日期锚点，不扫描月档候选。前项 [精确 v1](https://arxiv.org/abs/2506.15553v1) / [arxiv.content 登记](https://api.datacite.org/dois/10.48550/arXiv.2506.15553) `registered=2025-06-19T01:47:23.000Z`；后一项 [精确 v1](https://arxiv.org/abs/2506.16652v1) / [arxiv.content 登记](https://api.datacite.org/dois/10.48550/arXiv.2506.16652) `registered=2025-06-23T02:36:36.000Z`，均 `findable`。由排期、唯一 v1 提交记录及登记上界分别核北京时间 06-19、06-23，均不是本窗。
- [DataCite 窗内 UTC `registered` 对照查询](https://api.datacite.org/dois?query=prefix%3A10.48550%20AND%20registered%3A%5B2025-06-20T16%3A00%3A00Z%20TO%202025-06-21T15%3A59%3A59Z%5D&page%5Bsize%5D=1) 返回 `total=0`；[后一批 UTC 06-23 旁证](https://api.datacite.org/dois?query=prefix%3A10.48550%20AND%20registered%3A%5B2025-06-23T00%3A00%3A00Z%20TO%202025-06-23T15%3A59%3A59Z%5D&page%5Bsize%5D=1) 返回 `total=1538`（全类登记，不是项目命中数）。这只旁证公告空窗，不拿登记结果单独证明无公共事件或追踪修订。公告空窗共同覆盖 `cs.CL/LG/DC/AI/CV/RO/AR/PL/OS/PF/IR/MA`；没有当日公告标题池，不把假日期间的提交时间当本窗，也不改扫邻日摘要。

## 机构发布与有界补检

入口实际切片见[报告 §2](../../22/README.md#2-来源覆盖)。机构检索用官网原始目录及围绕 `2025-06-21` 的站点定点查找，核附近 06-18～06-25 结果的原件日期，关注模型/训练/多模态、推理及 Agent 系统；不是全站逐条审阅。源没有带日期的稳定历史快照时，保留目录/检索限制，不声称站外或未索引内容为零。下列作为易误收的具名检查：

- **OpenAI** [官方 Cookbook](https://developers.openai.com/cookbook/examples/codex/jira-github)（06-21）核心是用 Jira 标签触发既有 GitHub Actions/Codex CLI、生成 PR 并回写工单；是既有工具的工作流配方，未改变 Agent 执行、权限或正确性机制，没有对照，不入选。
- **Anthropic** [Agentic misalignment](https://www.anthropic.com/research/agentic-misalignment) 官方 `Published`/`publishedOn` 为 06-20，`article:published_time=2025-06-20T00:00:00.000Z` 符合日期占位格式，不拿它当真实首发时分。无相反的当窗发布锚，按官方 06-20；未追读模拟操作材料。日期不是贡献判决。
- **Moonshot** [官方研究目录](https://www.kimi.com/en/blog/) 和 [作者项目页](https://moonshotai.github.io/Kimi-Researcher/) 都将 Kimi-Researcher 公开技术说明列为 06-20；与 06-21 的 Kimi-VL-2506 独立，不因新权重日期移动前者。
- **MiniMax** [Japan Meetup](https://www.minimax.io/news/minimax-meetup-in-japan)（06-21）是社区展演，回顾 M1、Hailuo02、Agent、Audio，不提供新模型机制/受控对照；[Hailuo Video Agent beta](https://www.minimax.io/news/video-agent) 官方 06-20，流程和案例也不足以把展演当作 06-21 新技术发布。
- **小米** [MiMo-VL](https://github.com/XiaomiMiMo/MiMo-VL) 原列开源节点 05-29，后有 `2508` 权重；现有官网为新版本，不能据其更新时间改归 06-21。**Seed** [Seedance 技术报告原件](https://seed.bytedance.com/en/blog/tech-report-of-seedance-1-0-is-now-publicly-available) 为 06-11，[Seed1.6 原件](https://seed.bytedance.com/zh/seed1_6) 为 06-25；核目录邻窗不移动这两项。
- 腾讯混元按用户范围停查官方及全部替代端点。Google 范围内用户已点名停查的原件不访问、恢复或找替代；其余合规入口独立查。停查对象不作正面证据，也不补作零命中。

## 定点工程与版本核验

- **发现入口**：[llama.cpp 公共主分支 06-20～22](https://github.com/ggml-org/llama.cpp/commits/master/?since=2025-06-20&until=2025-06-22)。从当窗的 CPU 后端注册、GPU、GGUF 兼容线索定点进入变更，读取主分支提交标题及有意义的具名差异；执行半开 UTC 窗筛选，未读取无关 PR 文件或扩到每周项目组。GitHub merge/主分支提交是工程事件，不把 PR 打开、评论或其他 fork 提交当成 merge/挂牌版本。
- **进入报告**：Metal [#14300](https://github.com/ggml-org/llama.cpp/pull/14300)（`67ae531`，05:04:18Z 主分支及 merge）、成对模板 [#14312](https://github.com/ggml-org/llama.cpp/pull/14312)（05:33:21Z 主分支及 merge）、Llama 4 视觉投影权重 [#14311](https://github.com/ggml-org/llama.cpp/pull/14311)（`b23fa0b`，04:32:01Z 主分支、04:32:02Z merge）；均 UTC 06-21。日期另见各 PR 合并时间线，机制见报告所链接差异。三个是独立合并事件/变更，不与 Kimi 权重合为一项。
- **代表性处置**：[GGML CPU 注册 #14302](https://github.com/ggml-org/llama.cpp/issues/14302) 打开时间 `06-20T13:52:48Z`（窗外），窗内维护者解释动态后端构建需显式加载，问题关闭为环境/API 使用澄清，不是上游修复。[Windows RPC #14307](https://github.com/ggml-org/llama.cpp/issues/14307) 窗内评论只确认本地缓存目录 workaround，没有窗内发布改动。[Vulkan #13792](https://github.com/ggml-org/llama.cpp/pull/13792.diff) 支持 `VK_EXT_debug_utils` 时可选加 GPU 对象/队列/命令标签；无执行或数值语义改变、无新的归因实验。[memory #14296](https://github.com/ggml-org/llama.cpp/pull/14296.diff) 重命名内部 memory context，检查 `init_*`、apply、graph reserve 仍同流，不满足实际机制变化。同步 `ggml_roll` 只是通用张量循环移位，未见与大模型路径相关的新设计。以上不推广至所有平台；无需把相邻普通 PR 变成待审队列。
- **窗外边界**：[Qwen3-Embedding EOS #14314](https://github.com/ggml-org/llama.cpp/pull/14314) 合并 `06-21T16:12:05Z`，即北京时间 06-22 00:12，不列本日；仅记录真实接手线索，不写入下一天。[TensorRT-LLM v0.20.0](https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v0.20.0) release `06-19T04:19:55Z`，非当窗。[JAX 0.6.2](https://docs.jax.dev/en/latest/changelog.html#jax-0-6-2-june-17-2025) 官方 06-17，未因周末时间检索命中而入选。[vLLM 0.9.1](https://github.com/vllm-project/vllm/releases/tag/v0.9.1) 发布时间 `06-10T18:30:42Z`，此处仅为 June Kimi 作者配方的有名 artifact 上下文，不是本日新增发布，也不触发每周扫描。[RTX 5080 支持线索](https://github.com/vllm-project/vllm/issues/19906) 打开 `06-20T12:41:40Z`，窗内评论 `06-20T16:36:33Z` 只是引用先前 Docker 用法，无新机制或修复物。

- **JAX 触发与时间口径**：从上述 compiler/collective 名称进入 [JAX main 06-20～22](https://github.com/jax-ml/jax/commits/main/?since=2025-06-20&until=2025-06-22)，检查实际影响编译变换/低精度 layout/启动约束的具名主分支差异，不扫所有 PR 或另写次日。以下为官方 public main 档 `committedDate`，仅作当窗代码事件依据，不是 PyPI release 或对所有提交推具体上线时刻；re-land 还核原 PR 合并时间线。

  | 当窗 main 原件 | 档案原始字段（PDT，`−07:00`） | 处置 |
  | --- | --- | --- |
  | [#29421 scan re-land](https://github.com/jax-ml/jax/pull/29421) `64736c9b` | `2025-06-20T10:42:41-07:00` | 处理重合入的纠错，不重列被撤回的旧侧支 |
  | [TPU ext / trunc](https://github.com/jax-ml/jax/commit/2958740b42565ff0b2fb7607e9e00597525dcf9b) | `2025-06-20T11:35:50-07:00` | 标准审 layout 对称性和拒绝条件 |
  | [SMEM aliasing](https://github.com/jax-ml/jax/commit/25c72d1f8650ef3498e95ecbd70f4afedeaf6ea4) | `2025-06-20T12:30:42-07:00` | 深入核 affected dtype/tiling 和针对性测试 |
  | [GPU REG](https://github.com/jax-ml/jax/commit/5f0b64e370e764bc9aad2fd6a97f23f2a9391102) | `2025-06-20T12:46:19-07:00` | 标题似新类型，实际只导出 `REGS` 对现有 enum 的别名与改注释，不入选 |
  | [Pallas Fuser custom VJP](https://github.com/jax-ml/jax/commit/0320c354117d8d7e03dcac93c513adc66cec2dde) | `2025-06-20T12:51:49-07:00` | 标准审子图规则与 consts 限制 |
  | [Pallas Fuser partial evaluation](https://github.com/jax-ml/jax/commit/636691bba40b936b8b64a4792c1d2158296e9dd4) | `2025-06-20T13:13:06-07:00` | 同一 Fuser 家族的另一代码事件，审核依赖判定，不重复计一家族 |
  | [CPU collective 拓扑](https://github.com/jax-ml/jax/commit/f141c3652a2588cfb721570e4589ff15197c3114) | `2025-06-20T16:17:17-07:00` | 审配置、失效与初始化边界，不等实测集群恢复 |

  与当窗同系列但不归本窗的定位包括 [GB300 cuDNN SDPA #29565](https://github.com/jax-ml/jax/pull/29565)（主分支 `2025-06-21T17:08:27-07:00`，北京时间 06-22）和 [symbolic zero linear solve #29629](https://github.com/jax-ml/jax/pull/29629)（主分支 `2025-06-21T17:00:08-07:00`，北京时间 06-22）；只传实际日期线索。

## Kimi-VL-2506 精确原件

- 作者 [GitHub release 行](https://github.com/MoonshotAI/Kimi-VL#news) 与 [技术说明](https://huggingface.co/blog/moonshotai/kimi-vl-a3b-thinking-2506) 皆标 06-21。 [作者权重仓 API](https://huggingface.co/api/models/moonshotai/Kimi-VL-A3B-Thinking-2506) `createdAt=2025-06-21T09:40:28.000Z`；[提交 API](https://huggingface.co/api/models/moonshotai/Kimi-VL-A3B-Thinking-2506/commits/main) `b706c1af5780de316d03abdf8056e2476498281e` 标题 `Update for release`、`date=2025-06-21T09:46:20.000Z`。精确 revision 的文件清单已有权重分片；仓库创建/提交时间只是身份旁证，日期采用作者当日发布。与旧版 `acec364d90fd148542272309e0219b42e4db87a0`（`2025-06-18T03:58:43Z`）区分，旧版只用于受影响配置对照。
- 看初版模型卡 §1 Overview、§2 Performance、作者 Blog 开头和 Get Started；架构字段抽核只支持相同已比较字段，不认定所有参数或训练保持不变。未做 GPU、CPU、程序执行或基准复现。正文保留具体比较条件与不可采用的外推。
