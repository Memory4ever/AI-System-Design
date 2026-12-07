# W10 · 补查入口、原件与停止位置

检查：2026-11-22（北京时间）；新增窗口为 03-01～03-07。仅处理周频来源、已触发的依赖和具名日级线索。GitHub 用 release 的 `released` UTC 字段并转北京时间，不用合并时间、tag commit 时刻或资产上传替代。组织原页只标日期时不补造时刻。部分历史 release 目录采用共享保存的同一官方页面原响应，本周按对应 release 卡重读条目／日期并独立判断差额。

## 29 个周频入口

| ID | 实际原件、结果及停点 |
| --- | --- |
| SRC-MISTRAL | [News](https://mistral.ai/news/)技术目录 03-11 Rails → 02-04 Voxtral，[Changelog](https://docs.mistral.ai/resources/changelogs) 03-12 → 02-04；按主线相关官方域只补查 03-01～07，未得窗内新机制。 |
| SRC-AI2 | [Papers](https://allenai.org/papers) 为非连续日序的精选目录；[March 2026 Newsletter](https://allenai.org/newsletters/2026-03-newsletter) 定位到 [03-05 Olmo Hybrid](https://allenai.org/blog/olmohybrid)，核技术正文与后来[报告](https://arxiv.org/html/2604.03444v1)。必要 Papers 连续历史目录未恢复；newsletter 不充当全部日报或正式论文日。 |
| SRC-BLACK-FOREST-LABS | [Research](https://bfl.ai/research) 的作者卡明确 03-03 Self-Flow，其前后具日期研究项，核[官网技术正文](https://bfl.ai/techblog/self-flow/index.html)、[作者 PDF](https://black-forest-labs.github.io/Self-Flow/self_flow.pdf)与 [arXiv exact v1](https://arxiv.org/html/2603.06507v1)；[Blog](https://bfl.ai/blog)仅看产品/研究边界的相邻卡，不追一般产品更新。 |
| SRC-PHYSICAL-INTELLIGENCE | 继承明确停止；没有打开、重试、代查或替代入口。 |
| SRC-WORLD-LABS | [Research & Insights](https://worldlabs.ai/blog) 04-14 Spark LOD → 03-03 3D as code → 01-21 World API；读[03-03 正文](https://worldlabs.ai/blog/3d-as-code)的 runtime/concrete representations 部分后排除，理由见下。 |
| SRC-SSI | [Updates](https://ssi.inc/updates) 原公告 2026-07、2025-07、2024-09，跨界停止，不从经营动态反推研究。 |
| SRC-REFLECTION-AI | 单查[注册 Blog](https://reflection.ai/blog)，可见技术卡跨 2026-10-05 ～ 2025-08-09；Newsroom 继续停止，Blog 不能替代。 |
| SRC-AMI-LABS | [Updates](https://amilabs.xyz/updates) 最早组织正式启动 03-10，本窗不适用；非创始人个人研究的首次公开日。 |
| SRC-THINKING-MACHINES | [Connectionism](https://thinkingmachines.ai/blog/) 八个可见研究条目，05-11 Interaction Models → 2025-10-27 On-Policy Distillation；本窗未有可见技术条目。 |
| SRC-PRIME-INTELLECT | [Blog](https://www.primeintellect.ai/blog) 03-16 NVIDIA 合作 → 02-10 Lab；只按公开研究及发布卡，不扫所有 git 提交。 |
| SRC-SAKANA-AI | [Blog](https://sakana.ai/blog/) March–February 邻段与 03-01～07 具名主题补检，未见新模型/训练机制；经营与领域应用条目不收。 |
| SRC-RECURSIVE | [Updates](https://recursive.com/updates) 可见最早技术研究 06-11，不把后续团队叙述变成本周原稿。 |
| SRC-MIND-LAB | [Updates](https://www.mindlab.im/updates) 从 02-28 Context Learning 条目向上核时间相邻段，[Publications](https://www.mindlab.im/publications) 只核在架精确论文线索；未见本窗技术新项，更新页不授全论文覆盖。 |
| SRC-SAND-AI | [MagiAttention Releases p1](https://github.com/SandAI-org/MagiAttention/releases) v1.1.1 `05-21T04:11:06Z` → v1.1.0 `02-28T06:55:52Z`；[MAGI-1 Releases](https://github.com/SandAI-org/MAGI-1/releases) 无公开发布卡，非 Git 历史审计。 |
| SRC-EVERMIND | [Blog](https://evermind.ai/blogs) 03-18 → 01-05 研究邻接；[EverOS GitHub Releases p3](https://github.com/EverMind-AI/EverOS/releases?page=3) 最早 v1.0.0 `06-06T05:50:36Z`，不从软件版本回推研究首发。 |
| SRC-METR | [Research](https://metr.org/research/)、[Notes](https://metr.org/notes/)、[Updates](https://metr.org/blog/)；Notes 03-10 SWE-bench PRs → 03-03 两个 CLI runs → 02-19 附近；Updates 03-12 评估复核 → 02-17 机密政策。03-03 条目读正文且核标注的后更，见下。 |
| SRC-PYTORCH | [Releases p1](https://github.com/pytorch/pytorch/releases) v2.11.0 `03-23T18:38:28Z` → v2.10.0 `01-21T17:05:16Z`，不扫 nightly／普通提交。 |
| SRC-MEGATRON-LM | [Releases p2](https://github.com/NVIDIA/Megatron-LM/releases?page=2) core_v0.16.1 `03-20T21:24:09Z` → core_v0.16.0 `02-26T04:17:50Z`。 |
| SRC-DEEPSPEED | [Releases p2](https://github.com/deepspeedai/DeepSpeed/releases?page=2) v0.18.8 `03-13T18:48:54Z` → v0.18.7 `03-05T20:43:52Z` → v0.18.6 `02-12T23:21:28Z`；本周核 v0.18.7 中 #7832 与精确发布代码。 |
| SRC-VERL | [Releases p1](https://github.com/verl-project/verl/releases) v0.7.1 `03-16T03:18:38Z` → v0.7.0 `01-05T10:17:48Z`。 |
| SRC-VLLM | [Releases p3](https://github.com/vllm-project/vllm/releases?page=3) v0.17.1 `03-11T10:24:34Z` → v0.17.0 `03-07T00:46:41Z` → v0.16.0 `02-25T19:58:49Z`；精确 `b31e932`，围绕 #34896，只定位 Runner V2 的发布说明，不遍历其它 PR。 |
| SRC-SGLANG | [Releases p2/3](https://github.com/sgl-project/sglang/releases?page=2) v0.5.10rc0 `03-28T05:58:32Z` → v0.5.9 `02-24T01:14:21Z`，另定位 gateway-v0.3.1 `01-09T06:18:26Z`，不混版本族。 |
| SRC-TRITON-LANGUAGE | [Releases p1](https://github.com/triton-lang/triton/releases) v3.7.0 `05-07T22:19:06Z` → v3.6.0 `01-21T23:27:22Z`，非 Triton Inference Server。 |
| SRC-FLASHINFER | [PyPI 历史](https://pypi.org/project/flashinfer-python/#history) 与 [v0.6.5 正式源](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.6.5)：发布 `03-04T03:37:13Z`，核 #2631/#2654 的 SM121 条件与产物范围，不扩夜构。 |
| SRC-NCCL | [Releases p2](https://github.com/NVIDIA/nccl/releases?page=2) v2.30.3-1 `04-15T03:03:54Z` → v2.29.7-1 `02-27T20:38:14Z`，不迁 02-28 BJT 发布。 |
| SRC-HF-TRANSFORMERS | [Releases p5](https://github.com/huggingface/transformers/releases?page=5) v5.3.0 `03-04T17:42:16Z` → v5.2.0 `02-16T18:55:53Z`；核精确生成代码及 #44130，#44226 由 release 列名与对应 tag 验，不需访问任何受限的 HF 索引。 |
| SRC-KSERVE | [Releases p2](https://github.com/kserve/kserve/releases?page=2) v0.17.0 RC0 `03-06T18:55:36Z`，RC1 `03-12T14:27:48Z`、稳定 v0.17.0 `03-13T23:12:37Z` 均窗外；核 #4839 具名对象和测试。 |
| SRC-RAY | [Releases p2](https://github.com/ray-project/ray/releases?page=2) ray-2.54.1 `03-25T23:37:39Z` → ray-2.54.0 `02-18T23:44:44Z`。 |
| SRC-MCP | [规范 Releases p1](https://github.com/modelcontextprotocol/modelcontextprotocol/releases) 2026-07-28-RC `05-29T12:51:22Z` → 2025-11-25 稳定 `2025-11-25T21:17:42Z`；不把 SDK 或桥接当本周规范。 |

## 具名证据和筛选停点

- **Self-Flow 时间分账。** [BFL Research](https://bfl.ai/research) 的同标题正式卡明确列 Mar 3, 2026，作者技术正文与现有 PDF 同作者身份及方法；作者 PDF 首页亦标 March 3。arXiv 唯一 v1 的 Submitted 原字段为 `2026-03-06T17:41:49Z`；[DataCite DOI](https://api.datacite.org/dois/10.48550/arXiv.2603.06507) 的已登记字段为 `2026-03-09T02:01:03.000Z`（findable），不把较晚提交／登记改名为首次公开，也不靠它们推作者网页的逐字先期快照。比较仅据作者正文及 exact-v1 §§3.3–3.4、4.1，Fig.2(b)/11／Tables 1–4。无更早同核心信号需要扩展；不扫后续榜单与 artifact 历史。
- **World Labs 03-03。** `3D as code` 提出 state / update / observation 的概念拆分以及显式几何交换，以游戏引擎、CAD、仿真作为理由；正文未交付状态转换合约、可重放的实现或比较，对 Ch25 的持久状态、行动条件转换和观测分层没有新实证。以具体贡献关闭，不计论文或实现。
- **METR 03-03。** [两次 CLI 游戏重做](https://metr.org/notes/2026-03-03-balatro-sts-cli/)读 Summary、设置、初评与页首后更。任务是两款已知游戏的简化复刻，作者初评更正发现一个关键机制不正确；后更不倒填至首发。没有成对工具/评价加盲对照、固定成品测试协议或独立负载样本，故只说明可玩表面可能漏缺陷，未给 Ch66 新的验收维度或对照因果。核纠正后关闭，03-10 的独立研究不移入 W10。
- **Dynamo → TensorRT-LLM 按需。** 旧档明示工程 release 差额；定点取得 [Dynamo v0.9.1](https://github.com/ai-dynamo/dynamo/releases/tag/v0.9.1) `03-04T19:45:20Z`（BJT 03-05），原文精确点名 TRT-LLM v1.3.0rc1→rc3 与 KVBM workaround 去除、测试恢复。[#6495](https://github.com/ai-dynamo/dynamo/pull/6495)／[上游 #11247](https://github.com/NVIDIA/TensorRT-LLM/pull/11247) 原项在检索中一次 cache miss；仅采用发行者明确陈述的依赖及测试启用事实，不断言上游修复内部机制、已验证回归结果或吞吐。没有把一个依赖升级变成第二个 Dynamo 或所有 TRT nightly 候选。
- **其他边界。** 不重新访问已拒绝的 OpenReview/HF 端点；旧推荐流和 catchup lag 不能授权扫描他日。未将受阻材料、挥发式仓库标签、后到安全说明或撤回历史算进本窗。只累加真正新增的发布／研究家族，不用宽目录高召回填候选数量。
