# W06 · 增量证据与实查停点

检查时间：2026-11-22 16:13～16:22（北京时间）。窗口是北京时间 02-01～02-07，GitHub 原日期按 `released` 字段转换，不用 tag commit、资产日期或 PR merge 代替。机构原页只按其日期粒度定位，不补造秒。没有全量审阅领域新闻、普通提交、夜构和榜单。需要精确 URL 时见同一行；没有从暂存目录迁一份不可持续的副本，以下保留本次实际足以复查的字段和停止点。未访问 Hunyuan、Physical Intelligence 或 Reflection Newsroom；未访问任何既知会话挑战入口。

## 周频入口与停止点

机构限查与代码入口分别执行；在已获得目标上下界后停止。`ISO` 原值含 `Z` 表示该字段来自正式 release 的 UTC 时间；裸日期保留作者显示。缺口不是被忽略的未读正文，正文 §5 单列稳定限制及可接受替代。

| ID | 原件、查询／停点及范围判断 |
| --- | --- |
| SRC-MISTRAL | [News](https://mistral.ai/news/) 的官方邻域卡片定位 [Voxtral v2/Realtime](https://mistral.ai/news/voxtral-transcribe-2/)，官站补查 `site:mistral.ai/news February 2026 Mistral`，再核 01-27 Vibe 邻界及 [02-04 changelog](https://docs.mistral.ai/getting-started/changelog/)。仅读取 02-04 相关核心，非同名 API 旧组件的重复首发。同机制前周见 [vLLM 与 Mistral 01-31 原文](https://vllm.ai/blog/2026-01-31-streaming-realtime)，论文 [2602.11298v1](https://arxiv.org/abs/2602.11298v1) 02-11 才提交。 |
| SRC-AI2 | [Papers 第1/2页](https://allenai.org/papers?o=10)，第 2 页显示 11–20、精选年标；[下一段 o=20](https://allenai.org/papers?o=20) 未恢复。Latest 第4页 `?o=27` 到第 36 条 02-27 →正常 Next 到 [第5页 `?o=36`](https://allenai.org/research?o=36) 实际 37–45，从 02-25 到 01-27，近段 `02-10 How2Everything → 02-04 Nature 发表消息 → 01-28 Theorizer` 已跨窗停；不使用第6页失败证明零。News 19–27 有 Feb 两项和 Jan coding/Mar hybrid，只作月份定位；[02-04 原消息](https://allenai.org/blog/nature-openscilm) 是科学文献综合的正式发表，不重计更早的原机制或逾越 AI for Science 暂缓范围。 |
| SRC-BLACK-FOREST-LABS | [研究](https://bfl.ai/research) `2026-03-03` self-supervised flow→`2025-11-25` latent comparison；[Blog](https://bfl.ai/blog) 作者时间字段 `2026-02-24T20:30:00.000Z`→`2026-01-15T15:00:00.000Z`。停于跨窗，不重读旧模型页；日期补检定位后来防护公告，不迁入本窗。 |
| SRC-PHYSICAL-INTELLIGENCE | 只记继承停止；无入口、代理或其他读取，不指挥别的执行者。 |
| SRC-WORLD-LABS | [Research & Insights](https://worldlabs.ai/blog) 03-03 3D as code→01-21 World API；News 02-18 资金→2025-10-28，按分栏跨窗即停。 |
| SRC-SSI | [Updates](https://ssi.inc/updates) 可读仅 2026-07、2025-07、2024-09 三个更新；不从人才、合作或融资推内部系统。 |
| SRC-REFLECTION-AI | [注册 Blog](https://reflection.ai/blog) 当前技术/新闻卡片 2026-10-05→2025-08-09；未访问链接中的 Newsroom，不从 Blog 推其全部更新。 |
| SRC-AMI-LABS | [Updates](https://amilabs.xyz/updates) 03-10 official launch 晚于目标周，组织研究源不适用；不按创始人独立作品填空。 |
| SRC-THINKING-MACHINES | [Connectionism](https://thinkingmachines.ai/blog/) 八项、相邻 05-11 Interaction Models→2025-10-27 On-Policy Distillation；可读研究日期切片不是产品全史。 |
| SRC-PRIME-INTELLECT | [作者 Blog](https://www.primeintellect.ai/blog) 日期排序 02-10 Lab→01-01 RLM→2025-11-26，不打开窗外正文。 |
| SRC-SAKANA-AI | [Blog](https://sakana.ai/blog/) 目标邻段 02-16→01-23、01-20、01-19；仅核日期相邻及机制题名，未遍历机构仓库活动。 |
| SRC-RECURSIVE | 注册首页 → [Updates](https://recursive.com/updates) Latest updates 中首个机构研究为 06-11，链接 05-13/14 为第三方出潜报道；不追窗外采访融资或幕后研发。 |
| SRC-MIND-LAB | [Updates](https://www.mindlab.im/updates) 02-28 Context Learning→01-28 Router Replay→01-24 Memory，另看 [Publications](https://www.mindlab.im/publications) 精选页；不扫其他作品。 |
| SRC-SAND-AI | [MagiAttention Releases](https://github.com/SandAI-org/MagiAttention/releases) 第1页实际 10 项，v1.1.0 `2026-02-28T06:55:52Z`→v1.0.5 `2025-11-19T09:17:39Z`（年度同源原件 MAGI）。[MAGI-1](https://github.com/SandAI-org/MAGI-1/releases) 有旧原空页记录，当前网页获取不足不声称本轮成功复取；未逐个审拟议改动。 |
| SRC-EVERMIND | [主页](https://evermind.ai/) 与[作者 Blog](https://evermind.ai/blogs) 公开日期段 03-18→01-05；[EverOS Release 第3页](https://github.com/EverMind-AI/EverOS/releases?page=3) 实际 6 项，末项 06-06 v1.0.0。研究原件与软件发布分别限定。 |
| SRC-METR | [Research](https://metr.org/research/) 02-24 experiment design→01-29 Time Horizon 1.1；[Notes](https://metr.org/notes/) 02-10 timelines→01-29 reference；[Updates](https://metr.org/blog/) 02-17 confidentiality→01-29 既有 Time Horizon 公告；主题日期越界后不扩正文。 |
| SRC-PYTORCH | [第1页](https://github.com/pytorch/pytorch/releases) 10 项；v2.11.0 `2026-03-23T18:38:28Z`→v2.10.0 `2026-01-21T17:05:16Z`；年度同源原件 PT1。 |
| SRC-MEGATRON-LM | [第2页10项](https://github.com/NVIDIA/Megatron-LM/releases?page=2)，core_v0.16.0 `02-26T04:17:50Z`→[core_v0.15.3](https://github.com/NVIDIA/Megatron-LM/releases/tag/core_v0.15.3) `02-06T16:30:51Z`（BJT 02-07）→core_v0.15.2 `01-08T15:42:04Z`。精确页 signed `309ffca` 与[NVIDIA 厂商修补版本表](https://nvidia.custhelp.com/app/answers/detail/a_id/5769) 限防御性处置。发版和 March 后到安全公告不混时钟。 |
| SRC-DEEPSPEED | [第2页10项](https://github.com/deepspeedai/DeepSpeed/releases?page=2)，v0.18.6 `02-12T23:21:28Z`→v0.18.5 `01-30T18:21:49Z`；北京时间分别 02-13、01-31。 |
| SRC-VERL | [第1页10项](https://github.com/verl-project/verl/releases)，v0.7.1 `03-16T03:18:38Z`→v0.7.0 `01-05T10:17:48Z`，未进入普通 PR 目录。 |
| SRC-VLLM | [第3页10项](https://github.com/vllm-project/vllm/releases?page=3)，v0.16.0 `02-25T19:58:49Z`→[v0.15.1](https://github.com/vllm-project/vllm/releases/tag/v0.15.1) `02-04T20:48:08Z`（02-05 BJT）→v0.15.0 `01-29T10:21:01Z`。[#33524](https://github.com/vllm-project/vllm/pull/33524) 具名修复及关联测试反侧，旧 [#33702](https://github.com/vllm-project/vllm/issues/33702) 仅复用开启事实与旧档，后改 roadmap 不回填。 |
| SRC-SGLANG | [第2页10项](https://github.com/sgl-project/sglang/releases?page=2)，v0.5.9 `02-24T01:14:21Z`→v0.5.8 `01-23T22:09:28Z`；[第3页](https://github.com/sgl-project/sglang/releases?page=3) 首个 gateway-v0.3.1 `01-09T06:18:26Z` 接边，未扫 nightly/main。 |
| SRC-TRITON-LANGUAGE | [第1页8项](https://github.com/triton-lang/triton/releases)，v3.7.0 `05-07T22:19:06Z`→v3.6.0 `01-21T23:27:22Z`。 |
| SRC-FLASHINFER | [GitHub 第4页](https://github.com/flashinfer-ai/flashinfer/releases?page=4) 实际尚在 08-07/11 的 nightly 栈，不借其判断 February；[PyPI 项目历史](https://pypi.org/project/flashinfer-python/#history) 2.19 v0.6.4→2.06 v0.6.3→1.23 v0.6.2（PyPI 原日）。[v0.6.3 原版](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.6.3) `06 Feb 00:15` UTC，核 [#2415](https://github.com/flashinfer-ai/flashinfer/pull/2415) 作者说明和测试边界；#2414 直接原件未取回，停止未重试，不称已验引擎集成。 |
| SRC-NCCL | [第2页8项](https://github.com/NVIDIA/nccl/releases?page=2)，v2.29.7-1 `02-27T20:38:14Z`→[v2.29.3-1](https://github.com/NVIDIA/nccl/releases/tag/v2.29.3-1) `02-03T02:19:27Z`→v2.29.2-1 `2025-12-24T01:24:52Z`；[厂商 exact 说明](https://docs.nvidia.com/deeplearning/nccl/archives/nccl_2303/release-notes/rel_2-29-3.html) Compatibility/Fixed Issues。 |
| SRC-HF-TRANSFORMERS | [第5页10项](https://github.com/huggingface/transformers/releases?page=5)，v5.2.0 `02-16T18:55:53Z`→[v5.1.0](https://github.com/huggingface/transformers/releases/tag/v5.1.0) `02-05T15:44:54Z`→v5.0.0 `01-26T10:17:10Z`；具名 [#42809](https://github.com/huggingface/transformers/pull/42809) 解释 TP 与 EP 的专家覆盖差异，#43695 只按 Release 确认修复标签，不补代码机制。 |
| SRC-KSERVE | [第2页10项](https://github.com/kserve/kserve/releases?page=2) v0.17.0-rc0 `03-06T18:55:36Z`→v0.16.0 `2025-11-03T02:40:28Z`。 |
| SRC-RAY | [第2页10项](https://github.com/ray-project/ray/releases?page=2) 2.54.0 `02-18T23:44:44Z`→2.53.0 `2025-12-20T15:16:24Z`。 |
| SRC-MCP | [Specification 第1页](https://github.com/modelcontextprotocol/modelcontextprotocol/releases) 9 项，2026-07-28-RC `2026-05-29T12:51:22Z`→2025-11-25 `2025-11-25T21:17:42Z`；不把 SDK 或普通草案变协议版本。 |

## 已知 Daily 日期缺口

只由 [02-02](../../../02/02/README.md#5-缺口与下一步)、[02-07](../../../02/07/README.md#5-缺口与下一步)、[02-08](../../../02/08/README.md#5-缺口与下一步) 的公开日期明确受阻具名问题定点恢复，未重扫每日源。以下[公告与发号条件](https://info.arxiv.org/help/availability.html)在冬时区为当地工作日 14:00 cut-off / 20:00 regular announcement；提交最终何时 accepted 可能推迟实际公告。每条精确 DOI 均实核 `relationships.client.data.id=arxiv.content` 和 `state=findable`；引用 `registered` 而非 `created` 最晚界，不改名为原稿发布时间。

| 家族 | v1 提交 UTC | DataCite `registered` UTC | 结论 |
| --- | --- | --- | --- |
| [ByteDistill 2602.01007v1](https://arxiv.org/abs/2602.01007v1) | `2026-02-01T04:16:49Z` | [02-03T04:50:52Z](https://api.datacite.org/dois/10.48550/arXiv.2602.01007) | 02-03 09:00 BJT～12:50:52 授自然日日界；作者 later code README 不作手稿日。 |
| [CoSA 2602.05148v1](https://arxiv.org/abs/2602.05148v1) | `2026-02-05T00:11:43Z` | [02-06T02:51:29Z](https://api.datacite.org/dois/10.48550/arXiv.2602.05148) | 02-06 09:00～10:51:29 BJT；复核仅 v1，不混 02-11 v2。 |
| [Parity 2602.05896v1](https://arxiv.org/abs/2602.05896v1) | `2026-02-05T17:14:33Z` | [02-06T03:09:32Z](https://api.datacite.org/dois/10.48550/arXiv.2602.05896) | 02-06 09:00～11:09:32 BJT；后续 v2 不倒灌。 |
| [GPU-to-Grid 2602.05116v1](https://arxiv.org/abs/2602.05116v1) | `2026-02-04T23:04:33Z` | [02-06T02:50:44Z](https://api.datacite.org/dois/10.48550/arXiv.2602.05116) | 02-06 09:00～10:50:44 BJT；原稿日期/提交不是公开日期。 |
| [Hot Mess 2601.23045v1](https://arxiv.org/abs/2601.23045v1) | `2026-01-30T14:52:03Z` | [02-02T03:11:08Z](https://api.datacite.org/dois/10.48550/arXiv.2601.23045) | 常规最早界 02-02 09:00 BJT，与官方 ID 月份规则和 Jan ID 冲突；不能选一个破坏联合约束。作者[博客](https://alignment.anthropic.com/2026/hot-mess-of-ai/)仅 February，不能确定本周或是同稿的新公开事件，保持日期外部保留。 |
| [Parallel Track 2602.07306v1](https://arxiv.org/abs/2602.07306v1) | `2026-02-07T01:42:20Z` | [02-10T04:24:21Z](https://api.datacite.org/dois/10.48550/arXiv.2602.07306) | 周六 v1 提交最早 02-10 09:00 BJT，最晚 02-10 12:24:21 BJT。仅 arXiv 正文归窗外，Apple 月粒度不构成本周较早事件。 |
| [VTok 2602.04202v1](https://arxiv.org/html/2602.04202v1) | `2026-02-04T04:39:46Z` | [02-05T02:53:26Z](https://api.datacite.org/dois/10.48550/arXiv.2602.04202) | arXiv 日期落 02-05；与 [02-05 日报](../../../02/05/README.md#4-证据与知识整合)已验 Seed 正式目录 02-04 作为不同事件，不重复家族和 Books。 |

具名筛选：GPU-to-Grid 的 GPU 最大 batch 并非普通电网类比；先用实际推理功率/ITL/吞吐测量定位服务约束，再在仿真中引入设施侧反馈，收窄到服务设置是否还有可行集合。Parallel Track 仅定点核窗外日期，不审核心。Hot Mess 的正文比较确有评价潜力，不按研究范围否决，隔离的是日期和事件。更早存在的 Bot/RFC/论文不要因为本周找到而改归属。

## 代表性负侧和窗口边界

- Daily 的 GLM-OCR 02-03 API 产品事件已有定点初筛，02-02 初版 README 与以后技术报告不合并；后继 Transformers 集成只作兼容事实。Protenix 与旧 AI for Science 应用只存旧证据指针，不重新准入或写书；不新增安全风险方法。
- vLLM #33702 与正式 v0.15.1 的身份不同：RFC 图谱不能当首发实现；已发生的具体版本回归修复才进入差额。此前已采的 NIXL 实现不重计；本周维护说明也不回填以后 roadmap。
- Black Forest Labs 同周没有当前 Research 可见日期项；02-24 Blog 后界不得因文章引用 February evaluation 而提前。DeepSpeed 0.18.5 位于 01-31 BJT，SGLang v0.5.8 位于 01-24 BJT；未来 v0.5.9、v0.18.6 均不混入。Ai2 月度目录只保留已知日期边界；不以搜索无命中否定未知 Papers 发布。
- 旧档书稿的 #33702 和 TensorRT v10.15 保持旧日期、分数；新的 release 日期字段仅确认仍在周窗，不修订旧敘述。旧稿 Sequential Attention 首稿 `2209.14881` 更早，正式发表状态不构成此周同机制首公开。
