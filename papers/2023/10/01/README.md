# Daily Research — 2023-10-01

**规范：** V3

**窗口：** 2023-09-30 ～ 2023-09-30

**状态：** 完成

**Books：** 纳入本次

**检查时间：** 2026-12-12T10:57:10+08:00

## 1. 结论

本窗的 arXiv 常规公告没有新批次；本窗存档展示的是北京时间 9 月 29 日已发布的旧榜，Qwen Technical Report v1 也在该批，不能因 9 月底的机构索引把它移入本窗。机构历史档案的缺件不算零命中。

按唯一项目家族计，1 个 llama.cpp 家族有 2 项应区分的当窗事件：一条由原始代码支持的 FP16 cuBLAS 路径提案，以及一份针对既有 RoPE API 破坏性变化的下游迁移公告。前者表明相同低比特权重可以走不同的执行精度、临时缓冲和硬件路径；后者明确配置留空和字面覆盖是不同语义。两项已完成相应证据审阅和 Books 判断，现有章节已覆盖并通过独立复核，不需改书。提案不等于上游合并，也不证明所有低比特模型或在线服务更快。

## 2. 来源覆盖

查询、实际列表尾部、日期原字段和排除依据见[发现与筛选记录](../_sources/daily-20231001/DISCOVERY.md)。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [官方 RSS](https://openai.com/news/rss.xml)解析到整份 XML 1,459 个 item；对应条目边界由 [GPT-4V card](https://openai.com/index/gpt-4v-system-card/)和 [DALL·E 3 card](https://openai.com/index/dall-e-3-system-card/)原页确认，RSS 日窗无条目 | 已检查 | 仅覆盖此公告流，不外推未进入 RSS 的渠道 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)现行主题档和[可回溯新闻目录](https://www.anthropic.com/news?subjects=alignment)；新闻日期从 9 月 28 日 Bedrock 公告跨到 11 月 1 日政策发言 | 受阻 | 新闻切片已处理；缺 2023 同期 Research 可枚举目录或带日期技术原件 |
| SRC-GOOGLE-AI | [Google Research 9 月博客档](https://research.google/blog/2023/09/)第一页从 9 月 28 日起、[10 月博客档第 2 页](https://research.google/blog/2023/10/?page=2)止于 10 月 2 日；[DeepMind Publications 第 9 页](https://deepmind.google/research/publications/page/9/)跨过 10 月 2 日至 9 月 23 日 | 受阻 | 上述目录切片无落窗记录；没有恢复 Google Research Publications 的同期日级结果页 |
| SRC-META-AI | [Research](https://ai.meta.com/research/)、[FAIR 具名论文和自家索引](../_sources/daily-20231001/DISCOVERY.md#机构边界与排除)、[Newsroom 改动页与窗内回放](https://web.archive.org/web/20230930120538/https://about.fb.com/news/2023/09/building-generative-ai-features-responsibly/) | 受阻 | Stable Signature / ZeroSeg 均已有更早论文；Newsroom 的四次原档对照已确认只有示意图与空段变化，不纳入技术候选；同期完整 Research 日期切片未恢复 |
| SRC-QWEN | [官方论文选集](https://qwenlm.github.io/publication/)、[迁移前 Blog 第 9 页](https://qwenlm.github.io/blog/page/9/)从 2024 年 1 月跨到 2022 年；Qwen/Qwen-VL 公开仓近窗日志为空，[Qwen v1](https://arxiv.org/abs/2309.16609v1)由 arXiv 历史榜确认属上一批 | 受阻 | 选集和仓库均不覆盖全部 2023 官方技术公告，缺同期可查档 |
| SRC-DEEPSEEK | [研究与动态站](https://www.deepseek.com/news/)及[早期 Coder 仓](https://github.com/deepseek-ai/DeepSeek-Coder)，按 2023-09-29～10-02 做发布和技术线索补检 | 受阻 | 当前官网列表未及 2023 年；缺当时公开日期和正文可核的历史研究目录，不拿后来仓库推出全源零命中 |
| SRC-MOONSHOT | [Kimi 开放平台博客](https://platform.kimi.com/blog)及[组织仓](https://github.com/MoonshotAI)，定点补检首款 Kimi、长文本与 2023 年 9 月原件 | 受阻 | 博客尾部仅到 2024-05-29；未取到可核对当窗的 2023 年目录或原始披露 |
| SRC-TENCENT-HUNYUAN | 按既有用户授权保持暂停 | 受阻 | 用户明确恢复后才检查，不记为零命中 |
| SRC-ZAI | [官方 Research](https://www.zhipuai.cn/zh/research)、[发布说明](https://docs.z.ai/release-notes/new-released)及 [ChatGLM2 主干](https://github.com/zai-org/ChatGLM2-6B/commits/main/?since=2023-09-29&until=2023-10-01)；REST 的限窗提交结果为空 | 受阻 | 全新站页和单仓结果不能代替同期研究公告目录 |
| SRC-BYTEDANCE-SEED | [2023 论文 API](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&count=3&page_token=0&order_desc=true) 美区双向分页到 cursor 9；近窗 09-09 和 10-20 所在页完整，无可见当窗条目。 | 受阻 | 唯一缺位在 11-28 之后的最新页，不妨碍该 API 窄切片；缺同时期独立公开目录。 |
| SRC-BAIDU-ERNIE | [技术站](https://ernie.baidu.com/blog/zh/)与 [ERNIE 主干日期日志](https://github.com/PaddlePaddle/ERNIE/commits/develop/?since=2023-09-29&until=2023-10-01)实际结构为空、无下一页；[百度 ERNIE 4.0 具名公告](https://www.prnewswire.com/news-releases/baidu-launches-ernie-4-0-foundation-model-leading-a-new-wave-of-ai-native-applications-301958681.html)属 10 月 17 日 | 受阻 | 未恢复 2023-09-30 的技术研究档或原公告；不将仓库的空切片当完整机构覆盖 |
| SRC-XIAOMI-MIMO | [MiMo 首批官方仓与技术报告](https://github.com/XiaomiMiMo/MiMo)的公开足迹始于 2025 年 | 不适用 | 仅针对小米 MiMo 这个注册来源，不外推小米其他研究 |
| SRC-MINIMAX | [英文博客](https://www.minimax.io/blog)、[中文博客](https://www.minimaxi.com/blog)、[技术博客](https://agent.minimax.io/docs/techblog)及[组织仓](https://github.com/MiniMax-AI)；以 abab / 2023 年 9 月 / 长上下文及多模态定点找同期原件 | 受阻 | 现行页未覆盖目标日；缺同期可比的技术归档或具名原件 |
| SRC-ARXIV | [2023 适用官方规则](https://raw.githubusercontent.com/arXiv/arxiv-docs/5f9f48f0258fb8d961674381e3e532062b1c6ea4/source/help/availability.md)、[本窗实取 cs/new](https://web.archive.org/web/20230930133330id_/https://arxiv.org/list/cs/new)的 New / Cross-list / Replacement 页头及 [DataCite 补检记录](../_sources/daily-20231001/DISCOVERY.md#arxiv-北京日期与公告批次) | 已检查 | 当日无常规公告批次；非 arXiv 的独立发布不由此排除 |
| SRC-LLAMA-CPP | 量化后端和兼容性有具名触发；[master 日期切片](https://github.com/ggml-org/llama.cpp/commits/master/?since=2023-09-29&until=2023-10-01)末页 7 项、无下一页；对 [#3412](https://github.com/ggml-org/llama.cpp/pull/3412)、[#3401](https://github.com/ggml-org/llama.cpp/pull/3401)、[#3392](https://github.com/ggml-org/llama.cpp/pull/3392)和相邻 [#3206](https://github.com/ggml-org/llama.cpp/pull/3206)核版本与公开事件 | 已检查 | 只处理有设计、兼容性和 correctness 信号的变更，不视为全仓 PR 覆盖；#3412 正式合并不属本窗 |
| SRC-OPENREVIEW | 定点核 [ICLR 2024 CFP](https://iclr.cc/Conferences/2024/CallForPapers)与[会议入口](https://openreview.net/group?id=ICLR.cc/2024/Conference)；已知日期是稿件截止，不是公开批次 | 未触发 | 定点元数据 API 要求挑战验证；没有把投稿日期、加载页或挑战响应视为公开稿或无遗漏证据 |
| SRC-MLCOMMONS | [MLPerf Inference v3.1 原公告](https://mlcommons.org/2023/09/mlperf-results-highlight-growing-importance-of-generative-ai-and-storage/)为 9 月 11 日 | 未触发 | 未见本窗进入新轮次的公告信号 |
| SRC-JAX | [版本记录](https://pypi.org/project/jax/#history)与[项目 changelog](https://docs.jax.dev/en/latest/changelog.html)核到 0.4.16／0.4.17 夹窗 | 未触发 | 只核相邻发行，不把提交当发布 |
| SRC-TENSORRT-LLM | [NVIDIA 技术公告](https://developer.nvidia.com/blog/nvidia-tensorrt-llm-supercharges-large-language-model-inference-on-nvidia-h100-gpus)核初期公告和 10 月 19 日公开说明 | 未触发 | 无本窗公开版本线索，不逐项扫其他期 release |
| SRC-KUBEFLOW | [Kubeflow 1.8 版本档](https://www.kubeflow.org/docs/kubeflow-distribution/releases/kubeflow-1.8/)及 [10 月 23 日发布 Blog](https://blog.kubeflow.org/kubeflow-1.8-release/)核当时版本线索 | 未触发 | 不推断所有组件均无开发提交 |

其余按需源没有观察到本窗的具名正式发布或候选依赖触发。未扫描每周组，未使用 arXiv Catchup。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [llama.cpp：#3412 CUDA 量化权重的 FP16 cuBLAS 提案](https://github.com/ggml-org/llama.cpp/pull/3412#issue-1920208800) | 2023-09-30 | 压缩权重不规定执行位宽；项目把原来只对连续 FP16 权重的 Tensor Core 路径扩展到能反量化的量化权重，使同一 artifact 的执行精度、workload 和 workspace 要分开验收；2 + 2 + 2 = 6。同家族 #3401 兼容性公告另在 §4 核验证据，不重复计分。 | 深入完成 | 已有覆盖：`INFER-TENSORRT-LLM` [Ch49 量化为什么不自动带来加速](../../../../books/part-05-inference-system/49-tensorrt-llm.md#量化为什么不自动带来加速)；#3401 仅报告历史 API 迁移细节 |

## 4. 证据与知识整合

### [llama.cpp：#3412 CUDA 量化权重的 FP16 cuBLAS 提案](https://github.com/ggml-org/llama.cpp/pull/3412#issue-1920208800)

公开提案 `createdTime=2023-09-30T10:35:38Z` 落在本窗。采用当时已在 PR timeline 可见的精确[首个实现 `62832c5`](https://github.com/ggml-org/llama.cpp/commit/62832c57c40f181232ab28a5df01740d3fafa9e1.patch)及[当窗多 GPU 修订说明](https://github.com/ggml-org/llama.cpp/pull/3412#issuecomment-1741789101)、[修订代码 `39ddda2`](https://github.com/ggml-org/llama.cpp/commit/39ddda27f43e487a4c05375003f5bc7acb38a742.patch)。首版 `ggml_cuda_op_mul_mat_cublas` 将既有 FP16 分支扩展到连续存放、转换器支持的量化权重：权重块先在 CUDA pool 的临时缓冲解量化成 half，输入按需要转 half，`cublasGemmEx` 采用 `CUDA_R_16F`、`CUBLAS_COMPUTE_16F` 与 Tensor Op，结果再转换到 FP32。后续当窗修订收紧了行覆盖 guard；维护者说明多 GPU 改回 FP32 cuBLAS 路径，原因是输出转换可能存在同步问题，不能从此断言已证实所有多卡同步条件。计算能力门槛 `700` 的常量之后更名为 `CC_VOLTA`，不能把最初命名误解为物理架构下限 Turing。

[首版 `ggml_cuda_mul_mat` 分派](https://github.com/ggml-org/llama.cpp/blob/62832c57c40f181232ab28a5df01740d3fafa9e1/ggml-cuda.cu#L6859-L6900)保留合适向量形状的专路和启用的 MMQ 分支，不是低比特模型的统一默认执行路径。针对 llama 7B GGUF 多量化档与 `pp 512` 的原主帖上下文是 MMQ 关闭时的新旧 cuBLAS 比较；现行主帖另有 MMQ 启用参考表，但不能从可编辑现页证明本窗已具同形状、配对的 MMQ 对照。[当窗维护者回复](https://github.com/ggml-org/llama.cpp/pull/3412#issuecomment-1741747025)披露多种格式的局部 perplexity 观测，不建立同一量化格式新旧实现的配对精度等价；[关联性能讨论中 A100 数字的更新](https://github.com/ggml-org/llama.cpp/pull/3412#issuecomment-1741800502)发生于北京时间次日，不证明 #3412 主帖当窗已含这些数值。窗口内记录不采倍数，不用 `pp 512` 推断 Decode、端到端 QPS、最大并发、质量等价或 SLO。该 FP16 分支申请 `row_diff * ne00 * sizeof(half)` 的权重转换缓冲，旧量化 cuBLAS 路径也用同类 FP32 临时缓冲，不能把它算成相对旧路径净新增一份同形缓冲；不能用量化文件大小宣称实际峰值 HBM 降幅；未运行本地复现。

`INFER-TENSORRT-LLM` 的 [Ch49 量化成本](../../../../books/part-05-inference-system/49-tensorrt-llm.md#量化为什么不自动带来加速)已经把 artifact、执行位宽、反量化、临时流量和端到端分母分开解释；此处只补一个旧后端实例，不把 llama.cpp 当作 TensorRT-LLM 的实现证据，也无必要新增机制段。

### [llama.cpp：#3401 RoPE 参数迁移公告](https://github.com/ggml-org/llama.cpp/pull/3401)

[上游实际改动 #3301](https://github.com/ggml-org/llama.cpp/commit/16bc66d9479edd5ee12ec734973554d4493c5dfa.patch)已于北京时间 9 月 29 日合并，只有 [#3401 合并的 README 提示及 API 头文件说明](https://github.com/ggml-org/llama.cpp/commit/40e07a60f9ce06e79f3ccd4c903eba300fb31b5e.patch)于 `2023-09-29T16:42:33Z` 即本窗正式写入。#3301 把对模型 metadata 的读取和创建可执行 context 独立开来；两项 RoPE 参数均以 0 继承训练值、非 0 当显式覆盖。#3401 的破坏性迁移说明给出 CodeLlama-7B 反例：调用者如果仍手填旧默认常量 `10000` 和 `1`，可能覆盖模型配置；从 `llama_context_default_params()` 初始化且不覆盖相应字段的不受这次迁移影响。证据是调用路径和静态条件，不是受影响下游的统计或质量基准。仅报告：这是当时版本的 API 约定；[Ch13 的频段与坐标身份](../../../../books/part-02-model/13-position-encoding.md#rope的频段与坐标也可以成为设计变量)已经说明频率应绑定模型和历史 Key，旧库特定 sentinel 不作为长期通用接口写入 Books。

## 5. 缺口与下一步

- **Meta 已处置的版本线索：** [Newsroom #39381](https://about.fb.com/wp-json/wp/v2/posts?slug=building-generative-ai-features-responsibly)与当窗存档均有 `modified_gmt=2023-09-29T16:35:33Z`，更新版可读，但现站的修订列表返回 `401 rest_cannot_read`，独立复核恢复更新前后各两个实播：正文文本、链接与图的含义未有技术变化，仅示意图资源更换及增加空段，不收为修订。机构 Research 历史目录仍无法补齐，定位见[记录](../_sources/daily-20231001/DISCOVERY.md#meta-newsroom-版本信号)。
- **其余同期目录外部保留项：** Anthropic Research、Google Research Publications、Meta Research、Qwen、DeepSeek、Moonshot、智谱、百度和 MiniMax 分别按 §2 的限定范围保留；获得同窗可枚举官方目录或带可核日期的同领域原始正文后，仅定点重开相应来源。Seed 只待同期原始目录或具名材料，不等待定位在 11 月末之后的缺位；混元按用户授权重开。这些终态保留项不用于正面证据、Books 或无遗漏断言，也不提供质量保证。

窗外线索（不阻塞本窗）：llama.cpp [#3412 正式合并](https://github.com/ggml-org/llama.cpp/pull/3412#event-10517610839)落在北京时间 `2023-10-01`；与本窗公开提案分别归属，恢复时仅复核最终实现是否有足以另处理的增量，不重复采用。同仓 #3206 的本次合并发生于北京时间 9 月 29 日；Qwen v1 也是上一日公告，不移归属。

## 6. 复核

复核者：Codex / h23_1001_review

结论：通过

独立复读 1 个项目家族的两条事件、初始 PR 对照版本、边界后合并与旧 API 的迁移说明，并核书稿 Ch49/Ch13 现有论证。复核恢复了四份 Meta 原档，关闭具名非实质改动；Seed 双向分页定位的缺位不在本窗切片。排除控制包括 #3392/#3206、Qwen v1、FAIR 两项旧稿及 OpenAI 相邻公告。没有验证所有历史目录或复现实验；来源余缺与恢复条件见 §5。V3、Markdown 链接和 42 项窗口测试是独立的机械验证。
