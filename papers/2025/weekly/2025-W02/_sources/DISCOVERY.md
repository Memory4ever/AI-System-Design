# 2025-W02 来源底稿与恢复停点

检查起于 2026-12-08 09:33 +08:00。汇编日 2025-01-12，来源窗 `2025-01-05 ～ 2025-01-11`（北京时间，首尾含）；机器时间谓词为 `[2025-01-04T16:00:00Z, 2025-01-11T16:00:00Z)`。当前是作者来源底稿，未签署周级准入或独立复核。未重跑日报来源，未使用 arXiv Catchup，不访问或绕行日报明确停查的来源及家族。

## Daily 复用与裁决

本轮逐份核对标题、窗口、状态 `完成`、§6 独立通过及 `validate_research.py --report`（7/7 V3 结构通过）。表中原件保留每天的来源、停止边界、精确版本、Books 处置与独立记录，周报不改每份日报日期和验收结果。

| 公开窗 | Daily | 原件与停止位置 | §6 记录 |
| --- | --- | --- | --- |
| 01-05 | [01-06](../../../01/06/README.md) | [Discovery](../../../01/_sources/daily-20250106/DISCOVERY.md)；日报 §5 机构目录、非常规公告 | `/root/jan06_independent` |
| 01-06 | [01-07](../../../01/07/README.md) | [Discovery](../../../01/_sources/daily-20250107/DISCOVERY.md)；85 条主题题名，OAI 281 条末页；日报 §5 列具名跨日、两个早稿、一个修订 | `/root`、`/root/jan07_independent` |
| 01-07 | [01-08](../../../01/08/README.md) | [Discovery](../../../01/_sources/daily-20250108/DISCOVERY.md)；月目 ID 段 `01958–03229`，35 个具名题摘的独立分流；日报 §5 日期、修订、身份与授权 | `/root`、`/root/jan08_independent` |
| 01-08 | [01-09](../../../01/09/README.md) | [Discovery](../../../01/_sources/daily-20250109/DISCOVERY.md)；8 页 DOI 登记，日报 §5 的 6 个跨日家族和 1 个修订未定 | `jan09_pre`、`/root/jan09_independent` |
| 01-09 | [01-10](../../../01/10/README.md) | [Discovery](../../../01/_sources/daily-20250110/DISCOVERY.md)；695 登记、12 类月目具名切片，日报 §5 的 5 个跨日、FuSe 与 Grokking 早稿 | `/root`、`/root/jan10_independent` |
| 01-10 | [01-11](../../../01/11/README.md) | [Discovery](../../../01/_sources/daily-20250111/DISCOVERY.md)；日报 §5 精确 EMMA/TREAD、FAIR 和智谱目录 | `/root` |
| 01-11 | [01-12](../../../01/12/README.md) | [Discovery](../../../01/_sources/daily-20250112/DISCOVERY.md)；日报 §5 有暂停、目录、异常公告，与 `2501.06663v1` 窗外分离 | `/root`（不同于 `/root/jan12_delta_author`） |

日报行的聚合（以下用**来源日期**）：Google Research 的论文目录不全，指定家族持续暂停；Meta/Fair `01-10` 历史目录缺段；智谱全周无法恢复当期官方日序列；文心/ERNIE `01-06` 缺论文/技术目录；MiniMax `01-05–01-07、01-09` 不能以相邻产品公告替代完整研究日段；其他已查切片维持原结论。混元全周停查；任何旁路或镜像均不请求。arXiv 只复用原主题边界与具名档，不把日期模糊当重复/零命中；§5 原件所列精确版本及恢复条件仍适用。

对七份 §3 主链接提取 `arxiv.org/abs|html|pdf` 的 ID，得到 143 个不同 ID、无重复 ID 表行。另五条主链接按原事件分辨：Claude SWE-bench 作者结果、CogVideoX LoRA 工程发布、SPAR3D artifact、llama.cpp CUDA PR、Data-Juicer 2.0 作者预览。它们不是新候选；有正式论文/配套 artifact 的按同家族不同事件理解。这里的数量是链接归并读数，不是各站原始命中数，也不声称已独立重新验收七份日报。

正文复用的两条关系，限原日报已审的具体证据：

- [Search-o1](../../../01/11/README.md#search-o1-agentic-search-enhanced-large-reasoning-models)改变何时检索和如何提炼文档；[MTRAG](../../../01/09/README.md#mtrag-a-multi-turn-conversational-benchmark-for-evaluating-retrieval-augmented-generation-systems)把已有回合依赖、原始证据与实际检索分开测，[RAG-Check](../../../01/09/README.md#rag-check-evaluating-multimodal-retrieval-augmented-generation-performance)再把检索相关性与答案逐事实支持分开。这三者说明运行输入、证据资格与失效归因要分开，不提供同协议横向优劣；Ch76 的证据权与停止条件已覆盖。
- [rStar-Math](../../../01/10/README.md#rstar-math)把代码可执行筛步、树搜索相对过程偏好和终答分成三个信号，首轮大型模型自举及测试 rollout 仍分别付费；[PRMBench](../../../01/08/README.md#prmbench-a-fine-grained-and-challenging-benchmark-for-process-level-reward-models)保留对/错步骤评价方向，不能将一个聚合分认作搜索或 RL 收益；[Meta-CoT](../../../01/10/README.md#meta-chain-of-thought)的探索状态是设计假说，不是闭源内部执行遥测。Ch31 的过程信用、终答独立验收和 policy 人口变化后复验已承载这些作用域。

### Git 旧稿隔离

检查 `git ls-tree -r --name-only 2040758 papers/2025/weekly/2025-W02`（旧目录仅 `README.md`）与 `git show 2040758:papers/2025/weekly/2025-W02/README.md`。旧窗 `2025-01-06～2025-01-12` 是周一到周日；46 项、旧评分及完成声明全部不继承。旧稿只路由四个确切例子：

- [Search-o1](../../../01/11/README.md#search-o1-agentic-search-enhanced-large-reasoning-models) 的 01-10、[rStar-Math](../../../01/10/README.md#rstar-math) 的 01-09、[Cosmos](../../../01/09/README.md#cosmos-world-foundation-model-platform-for-physical-ai) 的 01-08 取自当期 Daily 的修正日期，非旧稿提交日期；它们不进周级新候选。
- Transformers 和 vLLM 年度回顾仅从旧稿取身份，回官方原件重判；`llama-cpp-python v0.3.6` 和注册表的 `llama.cpp` 不是同一发行版，前者独立记录。
- [Transformer² 作者正文](https://sakana.ai/transformer-squared/) 标 01-15；[日报 DOI 边界](../../../01/_sources/daily-20250110/DISCOVERY.md#处置缺口与负例) 的 arXiv 联合区间 01-10～01-14，跨周末，不拿 01-09 的提交数据或 01-15 的作者公告倒填 arXiv 首公日。
- `2501.04693v1` FuSe、`2501.03271v1` DPO-Kernels 不采用旧稿给定日期。FuSe 有较早同核心 PDF 对象，DPO-Kernels 有 01-07/08 两日的联合包络；复用各 [01-10](../../../01/10/README.md#5-缺口与下一步)、[01-09](../../../01/09/README.md#5-缺口与下一步) 的保留条件。

## 周级机构查询

| ID | 浏览范围、停止点与初筛处置 |
| --- | --- |
| SRC-MISTRAL | [News 的 Research 分类](https://mistral.ai/news/?category=Research)跨 [2025-01-13 Codestral 25.01](https://mistral.ai/news/codestral-2501/) 到 2024-11-18 Pixtral Large；[官方 Release Notes](https://docs.mistral.ai/resources/release-notes)同样跨 01-13 到 11-18。域名限定 2024-12-15～2025-01-18 的模型/架构检索定位以上相邻事件，目录内无当窗研究。 |
| SRC-AI2 | [Papers](https://allenai.org/papers)为精选，首页为 2026 年材料，不能按日期闭合 2025-01-05～11。[Latest](https://allenai.org/research)窗口附近 `o=72` 九个日期至 2025-04-15，[`o=81`](https://allenai.org/research?o=81)九个日期，01-21 到 2024-12-10 越窗；`o=90` 及更后返回均早，其中 `o=117/126` 没有日期卡；没有逐页筛选窗外材料。定点核 [1 月 newsletter](https://allenai.org/newsletters/2025-01-newsletter)、[OLMo 2 模型原发布](https://allenai.org/blog/olmo2)和[精确技术报告 v1](https://arxiv.org/abs/2501.00656v1)。模型发布 2024-11-26；[精确 DOI](https://api.datacite.org/dois/10.48550/arxiv.2501.00656) 的 v1 提交 `2024-12-31T21:55:10Z`，`arxiv.content` / `findable` / `registered=2025-01-03T03:41:17.000Z` 为 arXiv 公告最晚界，早于窗首，不需要为排除而补造精确公告日。newsletter 的月标签不改变归属。v2 提交 01-15，晚于周末。具名家族与 Latest 日期段均处理，精选 Papers 机构日目录仍不完备。 |
| SRC-BLACK-FOREST-LABS | [Research](https://bfl.ai/research)可见条目到 2025-05-29 FLUX.1 Kontext；[Blog](https://bfl.ai/blog/)初始可见卡片未跨本窗，定点读 HTML 内嵌的 `publishedAt` 序列后，窗前邻项为 FLUX/NVIDIA 宣布合作 `2025-01-02T14:56:00.000Z`（slug `25-01-03-nvidia` 不是发布字段），窗后为 [FLUX Pro Finetuning API，2025-01-16](https://bfl.ai/blog/25-01-16-finetuning)。边界间无公布日期；只授当前可见目录。 |
| SRC-PHYSICAL-INTELLIGENCE | [官网](https://www.pi.website/)与[研究目录](https://www.pi.website/blog)到最后两张相邻卡：FAST（2025-01-16）和 π0（2024-10-31）。范围仅公开目录，不借展示或模型卡追认当周正文。 |
| SRC-WORLD-LABS | [Research & Insights](https://worldlabs.ai/blog)研究栏跨 2025-09-16 至 2024-12-02；News 跨 2025-10-28 至 2024-09-20。两个栏目均至越窗相邻条目，无窗内卡。 |
| SRC-SSI | [Updates](https://ssi.inc/updates)三块 2026-07-26、2025-07-03、2024-09-04，目录到末，无当窗公开研究。 |
| SRC-REFLECTION-AI | [Blog](https://reflection.ai/blog)与[News 重定向](https://reflection.ai/newsroom)可见首页均止于窗后；有界检索落到 2025-07-16 [投资方转发的 Asimov 发布](https://sequoiacap.com/article/reflection-ai-asimov)，不据此声称更早历史目录已闭。 |
| SRC-AMI-LABS | [Updates](https://amilabs.xyz/updates)机构公开 launch 为 2026-03-10，早期成员的独立成果不计该机构源，目标周不适用。 |
| SRC-THINKING-MACHINES | [Connectionism](https://thinkingmachines.ai/blog/) 8 卡至 2025-09-10；[News](https://thinkingmachines.ai/news/) 16 条至 10-01；同期 [公开发布报道](https://www.axios.com/2025/02/18/mira-murati-thinking-machines-lab-startup)定位机构公开亮相在 2025-02-18，晚于窗口，不以成员早期工作填充。 |
| SRC-PRIME-INTELLECT | [Blog](https://www.primeintellect.ai/blog)相邻日期 2025-01-21、01-06、2024-11-29。01-06 机构新闻属于暂缓的 AI for Science 范围，题名已足以排除；不打开正文、不提取技术细节。 |
| SRC-SAKANA-AI | [Blog](https://sakana.ai/blog/)跨 2025-01-15 Transformer² 至 2024-12-24，查 [SakanaAI org](https://github.com/SakanaAI)导航和 Transformer² 官方原文，未以置顶/更新日当事件。Transformer² 旧稿身份只保留上述日期停点。 |
| SRC-RECURSIVE | [Recent Stories](https://recursive.com/)与 [Updates](https://recursive.com/updates)早端 2026-05 出潜消息、2026-06 首批技术公开，所列公开机构入口晚于目标周。 |
| SRC-MIND-LAB | [登记入口](https://macaron.im/mindlab)跳到 [官网](https://www.mindlab.im/)，[Publications](https://www.mindlab.im/publications)目录和 [Updates](https://www.mindlab.im/updates) 2025-12-01 Introducing Mind Lab 都晚于本窗。 |
| SRC-SAND-AI | [GitHub org](https://github.com/SandAI-org)和 [官方 Research](https://sand.ai/research/)看 MAGI-1 与 MAGIAttention，研究目录最早公开项目代码/权重卡为 2025-04-21。[MAGI-1 Releases](https://github.com/SandAI-org/MAGI-1/releases)空，[MagiAttention Releases p2](https://github.com/SandAI-org/MagiAttention/releases?page=2)五条至正式 v1.0.0 `2025-04-21T01:51:24Z`。仅对两个登记项目及已读目录作结论。 |
| SRC-EVERMIND | [主页](https://evermind.ai/)与 [Blogs](https://evermind.ai/blogs)可见最早目标研究卡到 2025-09-30；未恢复早期机构首发目录，不以目录早端代历史零命中。 |
| SRC-METR | [Research](https://metr.org/research/) 2025-01-31 至 2024-11-22；[Updates](https://metr.org/blog/) 01-17 至 2024-10-11。核日期卡到越窗，未发现本周需要进入的候选，不查攻击或对抗细节。 |

## 周级工程发布原件

读取 GitHub Releases HTML 中 `released this` 所邻接的 `relative-time[datetime]`，不使用 tag commit time，也不使用可能随显示环境变动的相对日期；表列 UTC 原样或明确写 BJT。空第 2/3 页只表示当前可见目录结束。PyPI JSON 仅作 artifact 事件日期，逐版本最早上传文件按 UTC 比较再换北京时间。没有扫描普通提交。

| ID | 实际停止范围（原始字段） | 当窗状态 |
| --- | --- | --- |
| SRC-PYTORCH | [Releases p2](https://github.com/pytorch/pytorch/releases?page=2)十条，`v2.5.1` `2024-10-29T17:58:24Z`／`v2.6.0` `2025-01-29T17:18:54Z` | 无可见当窗 release；未来日程不作证据。 |
| SRC-MEGATRON-LM | [Releases p5](https://github.com/NVIDIA/Megatron-LM/releases?page=5)十条，`core_r0.9.0` `2024-10-24T10:30:36Z`／`core_r0.10.0` `2025-02-17T17:31:57Z`；p6 空 | 无当窗 release；PyPI 元数据全表首次请求超时，只以正式 Release 断言。 |
| SRC-DEEPSPEED | [Releases p4](https://github.com/deepspeedai/DeepSpeed/releases?page=4)十条，`v0.16.2` `2024-12-18T17:51:35Z`／`v0.16.3` `2025-01-21T22:30:14Z`；p5 均更早，[PyPI](https://pypi.org/pypi/deepspeed/json)也跨过 | 无当窗 release/artifact。 |
| SRC-VERL | [Releases p2](https://github.com/verl-project/verl/releases?page=2)七条，`v0.1` `2024-12-11T16:14:55Z`／`v0.2` `2025-02-15T15:18:59Z`；[PyPI](https://pypi.org/pypi/verl/json)同边界 | 无当窗 release/artifact。 |
| SRC-VLLM | [Releases p7](https://github.com/vllm-project/vllm/releases?page=7)十条，`v0.6.6.post1` `2024-12-27T06:24:26Z`／`v0.7.0` `2025-01-27T05:50:13Z`；p8 均更早 | [01-10 官方回顾](https://vllm.ai/blog/2025-01-10-vllm-2024-wrapped-2025-vision)已有 2024 功能回顾与 V1 重构目标，非本窗 V1 机制实装/可比实测。代表排除。 |
| SRC-SGLANG | [Releases p5](https://github.com/sgl-project/sglang/releases?page=5)十条，`v0.4.1` `2024-12-25T23:27:01Z`／`v0.4.3` `2025-02-14T02:50:47Z`；[PyPI](https://pypi.org/pypi/sglang/json) `post3` 12-29Z 至 `post6` 01-15Z | `0.4.1.post4` `2025-01-05T17:30:19.524064Z` = BJT 01-06，`post5` `2025-01-11T15:10:32.400344Z` = BJT 01-11。源码/包内共存约束与更新归同一家族，见下面的校准原件。 |
| SRC-TRITON-LANGUAGE | [Releases p1](https://github.com/triton-lang/triton/releases)八条最早 `v3.4.0`（2025-07），p2 空；[PyPI](https://pypi.org/pypi/triton/json) `3.1.0` `2024-10-14T16:05:32.106954Z`／`3.2.0` `2025-01-22T19:12:21.872012Z` | 历史 artifact 无窗内，GitHub 切片覆盖不到本窗；只限 Triton kernel language，非 Triton Inference Server。 |
| SRC-FLASHINFER | [Releases p38](https://github.com/flashinfer-ai/flashinfer/releases?page=38)十条；[post1](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.2.0.post1) `2024-12-23T00:49:27Z`／[post2](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.2.0.post2) `2025-01-31T19:49:18Z`；[PyPI post1](https://pypi.org/project/flashinfer-python/0.2.0.post1/) `2025-01-09T09:32:35.800829Z` | 窗内只有既有 post1 源版本的分发事件。官方 changelog 列 [#688](https://github.com/flashinfer-ai/flashinfer/pull/688) 后端判定条件修复，不把它当本周新增 Attention kernel。 |
| SRC-NCCL | [Releases p2](https://github.com/NVIDIA/nccl/releases?page=2)十条到 `v2.28.3-1` `2025-10-06T16:21:34Z`，p3 空；[NVIDIA 官方 wheel](https://pypi.org/project/nvidia-nccl-cu12/2.24.3/)最早 `2025-01-07T00:30:07.253608Z`，由 [PyPI JSON](https://pypi.org/pypi/nvidia-nccl-cu12/json)复算，邻接 `2.23.4` 09-11Z、`2.25.1` 01-24Z | `2.24.3` 拟准入；版本精确的 [Release Notes](https://docs.nvidia.com/deeplearning/nccl/archives/nccl_2243/release-notes/rel_2-24-3.html)、[RAS](https://docs.nvidia.com/deeplearning/nccl/archives/nccl_2243/user-guide/docs/troubleshooting/ras.html)、[配置](https://docs.nvidia.com/deeplearning/nccl/archives/nccl_2243/user-guide/docs/env.html)。不将 docs 页眉 PDF 的旧版名称/更新时间用作 wheel 日期。 |
| SRC-HF-TRANSFORMERS | [Releases p12](https://github.com/huggingface/transformers/releases?page=12)十条；[v4.48.0](https://github.com/huggingface/transformers/releases/tag/v4.48.0) `2025-01-10T12:14:21Z`，邻接 `v4.47.1` 12-17Z／`v4.48.1` 01-20Z，p13 均更早 | 拟准入，一家族；[PR #35342](https://github.com/huggingface/transformers/pull/35342) 的 backend forward 约定和 [PR #35116](https://github.com/huggingface/transformers/pull/35116) 的候选张量设备边界；原变更也可用两 PR 的 `.patch` 复核。 |
| SRC-KSERVE | [Releases p3](https://github.com/kserve/kserve/releases?page=3)十条，`v0.14.1` `2024-12-25T04:23:53Z`／`v0.15.0-rc0` `2025-01-27T21:59:47Z`；p4 全更早，[PyPI](https://pypi.org/pypi/kserve/json)为同两版本 | 无当窗 release/artifact。 |
| SRC-RAY | [p4](https://github.com/ray-project/ray/releases?page=4)、[p5](https://github.com/ray-project/ray/releases?page=5)各十条，`ray-2.40.0` `2024-12-04T00:01:15Z`／`ray-2.41.0` `2025-01-23T10:02:16Z` | 无窗内正式 GitHub release；PyPI 全表首次请求超时。 |
| SRC-MCP | [规范 Releases p1](https://github.com/modelcontextprotocol/modelcontextprotocol/releases?page=1)九条；`2024-10-07` 的 GitHub Release `2024-11-06T10:59:21Z`，`2024-11-05` tag 的 GitHub Release 在 `2025-01-17T20:37:02Z`，不能用后补 release 推迟协议规范日期。另仅按需查 [官方 Python 分发](https://pypi.org/pypi/mcp/json)，`1.2.0` `2025-01-03T16:23:36.863122Z`／`1.2.1` `2025-01-27T16:48:01.930698Z` | 无窗内规范 release/Python SDK 包；不声称检查全部 SDK。 |

## 按需触发和补检停点

- `SRC-OPENREVIEW`：以七份 Daily 的实际触发处置为起点；AgentRefine 和 SaLoRA 只复用 01-07 具名的论坛身份与访问限制，Grokking 只复用 01-10 已取得的匿名同核旧稿和日期缺口，不因为当周有投稿而扫会议。指定暂停家族从不重开。§5 中逐条恢复原件/授权才重开。
- `SRC-LLAMA-CPP`：复用 01-12 Daily 已审的 [llama.cpp CUDA 三值提案](../../../01/12/README.md#2-来源覆盖)，不再候选。旧稿的 [llama-cpp-python v0.3.6](https://github.com/abetlen/llama-cpp-python/releases/tag/v0.3.6) 是不同项目的版本，GitHub `2025-01-08T21:53:54Z` = BJT 01-09；[精确 tag changelog](https://raw.githubusercontent.com/abetlen/llama-cpp-python/v0.3.6/CHANGELOG.md)只列上游 pin 及特定 streaming resource lock 修复，不能独立建立通用流式调度或证明并发正确，代表排除。
- `SRC-JAX`、`SRC-TENSORRT-LLM`、`SRC-LM-EVAL-HARNESS`：旧稿工程来源或当前实际评估入口定点查，不重跑日报。[JAX Releases p3](https://github.com/jax-ml/jax/releases?page=3)十条，`0.4.38` `2024-12-17T23:00:55Z`／`0.5.0` `2025-01-17T18:27:26Z`，[PyPI](https://pypi.org/pypi/jax/json)同版本；[TensorRT-LLM Releases p9](https://github.com/NVIDIA/TensorRT-LLM/releases?page=9)十条，`v0.16.0` `2024-12-24T08:07:23Z`／`v0.17.0` `2025-02-07T05:59:24Z`，p10 均更早、p11 空；[TensorRT-LLM artifact](https://pypi.org/pypi/tensorrt-llm/json)同邻界但 0.17.0 包上传在 01-30Z；[lm-eval release](https://github.com/EleutherAI/lm-evaluation-harness/releases) `v0.4.7` `2024-12-17T10:37:09Z`／`v0.4.8` `2025-03-05T07:49:46Z`（[官方包](https://pypi.org/pypi/lm-eval/json)同邻界）。限定上述可见发布目录与分发，无窗内条目。
- 具名日期未决：对 [TREAD](https://compvis.github.io/tread/) 只读作者项目页日期字段，当前页面对应 ICCV 展示且没有可证 Jan 9/10 首公的同版日期；第三方 Jan 8 标签不是作者公告。[EMMA 作者主页](https://emma-benchmark.github.io/)标 Jan 9 发布，[官方仓库](https://github.com/EMMA-Bench/EMMA)把论文可读/数据标为 Jan 10；不能排除此前同核提交部署。只重试前一条 [2040424255 statuses](https://api.github.com/repos/emma-benchmark/emma-benchmark.github.io/deployments/2040424255/statuses) 即响应 HTTP 403；没有再打第二条，也不改道，待符合 01-11 日报恢复条件的公开原件。排除同名 Waymo 家族。FuSe 核[作者目录](https://www.oiermees.com/publication/)和[项目页](https://fuse-model.github.io/)，只到后续会议、无同核心旧版当时可见证据。FrameFusion 核[官方项目代码](https://github.com/thu-nics/FrameFusion)，后续发布不能排除 Daily 保存的 12-31～01-07 包络。DPO-Kernels [v1 题录](https://arxiv.org/abs/2501.03271v1)只有提交与后续版本；第三方 Podcast 的 01-10 只表示其评论，不能区别 BJT 01-07/08。FlexCache 定点的作者/索引结果没有能排除最早界的当期正文，不用二手日期。
- 其余日级具名缺口按共同失败模式分开：01-06 的五项区间可能越过周首、AgentRefine/SaLoRA 缺早稿公开、Qwen2.5 v2 缺修订公告；01-07 的跨日题摘与七个差额已核原件的修订缺具体公告；01-08 的六项联合界完全在本周但未达 §3 日期精度，2309.04195v2 缺版本公告；01-09 的 FlexCache 等存在周内跨日或越周首的不同区间，FuSe/Grokking 较早正文不明；01-10 的 EMMA/TREAD 如上；01-11 未知非常规事件不靠重抓重建。身份、直接原件和只对相应项生效的精确恢复条件沿七份 Daily 的 §5 和 DISCOVERY。不得以周内必然性伪造明确公开日。

## 当前校准与下一步

- 首批已提交：Transformers `v4.48.0` 拟 `2 + 2 + 2 = 6`，以两个受限接口变更设问，不把现有算法、其他模型接入或性能计入贡献。PR #35116 `.patch` 先把 candidate ids 搬至目标模型设备，讨论还指出跨设备来回有成本；不把张量放置等同任意 `device_map` 的可行性。PR #35342 `.patch` 对齐后端适配函数及允许的实现选择，不给 mask/布局/数值的通用等价。Ch48「Lossless 要区分分布、有限精度轨迹与任务结果」「从 Accepted Progress 到真实成本」已承载使用这些变更时的验收框架。vLLM 年度回顾不入，Search-o1 已审去重。
- 后续提交 NCCL `2.24.3` 拟 `2 + 2 + 2 = 6`，严格配置和运行期诊断分别复核。精确配置文档的 `NCCL_ALGO` 不合法输入失败，若不允许 `ring` 不再隐式回退；`NCCL_PROTO` 也新增细粒度和严格解析。精确 RAS 文档 Principle of Operation、RAS Queries、Sample Output 支撑健康通道及响应边界，不是自动恢复、全部 hang 必诊、吞吐或开销的验证。长期缺口为 [`PLATFORM-LOGGING` Ch68](../../../../../books/part-06-ai-infrastructure/68-logging.md#collective-timeout-需要冻结-participant-local-history) 只有超时后的 rank-local history；逐字补充建议已交主协调人，未写 Books。
- 后续提交 SGLang 同一家族两个发布事件，建议 `2 + 2 + 2 = 6` 并按实际调度与正确性语义加深。精确 [post3→4](https://github.com/sgl-project/sglang/compare/v0.4.1.post3...v0.4.1.post4.diff)、[post4→5](https://github.com/sgl-project/sglang/compare/v0.4.1.post4...v0.4.1.post5.diff)；tags 分别 `03d5fbfd441ad1b03feb66a4d1cbb03088399eff`／`2f0d3864962343ce894b7abc705b876028f2c668`／`f624901cdd5da4ad6ffa20a5c29561dcbac0eb4a`。post4 在 `EAGLEWorker` 落地 draft/verify，并在 `ServerArgs` 钳制非共存的 cache/prefill/overlap 路径；两版的实际 PyPI sdist 均读到这些配置（`server_args.py`，post4 L252–260、post5 L253–261）。post5 改 `eagle_worker.py` 接受长度汇总/传递、添加服务端及停止相关测试，并另加 `Session` 请求树的 append/replace/offset 状态，仅说明已实现的 token 历史边界，不证明跨用户复用、取消正确或性能。`TestEAGLEEngine.test_eagle_accuracy` 是一个 Llama-2-7B-chat、greedy、8 token 的定向文本等值断言；有代码不表示这次已运行或认证所有 sampler。Ch48 的成本与正确性合同、Ch51 Trade-off 下真实生效配置和版本化边界已有覆盖；版本案例只用于报告，不由名称推断现行功能限制。
- 主执行者已独立回第一批有限准入（Transformers、NCCL），后按 SGLang 相邻改动及分发补齐候选复核；Ch68 的写入顺序与读回记在 [Books 记录](BOOKS_PRE.md)。[周报 §6](../README.md#6-复核)是本周验收入口。校验命令：`python3 -B scripts/validate_research.py --report papers/2025/weekly/2025-W02/README.md`；它不替代独立验收。
