# W11 · 周级补查：原始入口、准入和停止

检查时间：2026-11-22 16:46～17:00（北京时间）。主窗 03-08～14。未重新抓取七份 Daily 或宽列表；只检查周频机构主线方向、交付/兼容/正确性及精确已触发材料。官方仅显示日期时保留日期级，不把目录日期补造为午夜。GitHub `released this` 的 `relative-time` 原值与对应 `section id=release-…` 配对；表中箭头方向按日期窗邻接，不混用 tag commit、PR merge、artifact upload。官方版号相邻不保证每天的 nightlies、未发布分支或普通 PR 已查。

## 机构、技术发布及代表性准入边界

| 来源 | 有界入口与原证停点 | 判断 |
| --- | --- | --- |
| Mistral | [News](https://mistral.ai/news/) 的 03-16 Mistral Small 4/Leanstral → 03-11 Rails → 02-04 Voxtral；[Changelog](https://docs.mistral.ai/resources/changelogs) 03-16→03-12→02-04 | [Rails 案例](https://mistral.ai/news/rails-testing-on-autopilot-building-an-agent-that-writes-what-developers-wont/)核心 RSpec/Context/Tools 是仓库文件扫描、提示技能与现成覆盖/风格/执行门组合，没有独立反事实或新增验收机制。03-12 的 Guardrails 是实有接口变动；Moderation 2603 模型版公告没有独立机制/评价，不另开评分。 |
| Ai2 | [Papers](https://allenai.org/papers) 仅可读精选；[Latest `o=27`](https://allenai.org/research?o=27) 9 条，04-23→02-27，其中原字段 03-18 MolmoPoint → 03-11 MolmoBot → 03-05 Olmo Hybrid；`o=36` 更早起于 02-25 | 只有 MolmoBot 技术事件落窗。区分 03-11 发布核心、03-17 arXiv v1 提交和当前技术页 `Update 3/27`；不把后一阶段论文、下载链接或独立会议重新发现日期当初版。Papers 历史独立连续日期切片仍不足。 |
| Black Forest Labs | [Research](https://bfl.ai/research) 03-03 self-supervised flow → 2025-11-25 latent comparison；[Blog 第2页](https://bfl.ai/blog?page=2) 2026-05-07T21:56Z → 02-24T20:30Z | 相邻原日期跨窗；不把较晚 robotics 项放回本周。 |
| Physical Intelligence | 停止，无新访问 | 不援引任何替代入口或代理证明缺口。 |
| World Labs | [Research & Insights](https://www.worldlabs.ai/blog) 原显 03-03 `3D as code`、01-21 World API 及其后更新 | 03-03 非本窗；同一列表不能证明未披露研究。 |
| SSI | [Updates](https://ssi.inc/updates) 可见 2026-07、2025-07、2024-09 | 仅公开范围，不从人员/资金推导研发证据。 |
| Reflection AI | [Blog](https://reflection.ai/blog) 独立允许入口，技术卡 2026-10-05→2025-08-09 | Newsroom 停止，不访问、不替代，技术 Blog 不证明 Newsroom 范围。 |
| AMI | [Updates](https://amilabs.xyz/updates) 原 03-10 Official launch | 资金与 world-model/记忆方向，未公开模型、训练构造或可核评价。 |
| Thinking Machines | [Connectionism](https://thinkingmachines.ai/blog/) 8 项，05-11→2025-10-27；[News](https://thinkingmachines.ai/news/) 03-19→03-10→2025-12-12 | 03-10 NVIDIA 联盟是未来 compute 计划，没有可验证新训练/推理合同。 |
| Prime Intellect | [Blog](https://www.primeintellect.ai/blog) 03-16 NVIDIA 合作→02-10 Lab→01-01 RLM | 两原日期跨窗；不把合作路径算实现。 |
| Sakana AI | [Blog](https://sakana.ai/blog/) 03-19→[03-13](https://sakana.ai/atla-contract-2026/)→03-06；[官方组织](https://github.com/SakanaAI) 定位公开项目，不扫普通提交 | 03-13 是委托开始公告，无可纳入模型或评估研究，不展开应用细节。 |
| Recursive | [Updates](https://recursive.com/updates) 最早相关技术可见卡 06-11；有公告日期 05-13/14 | 公司成立相关公告不代当时研究，均窗外。 |
| Mind Lab | [Updates](https://www.mindlab.im/updates) 原 `2026-03-16` MindClaw → `2026-02-28`; [Publications](https://www.mindlab.im/publications) 最早可见 2026-05-12 | 精选不作全机构无遗漏证明；03-16 不提前。 |
| Sand.ai | [Org](https://github.com/SandAI-org)、[MAGI-1 Releases](https://github.com/SandAI-org/MAGI-1/releases) 可见空、[MagiAttention 第1页](https://github.com/SandAI-org/MagiAttention/releases) 10 项，v1.1.1 `05-21T04:11:06Z` → v1.1.0 `02-28T06:55:52Z` | 只证发布面，不等同不存在开发。 |
| EverMind | [Blog](https://evermind.ai/blogs) MSA 03-18→01-05；[EverOS Releases 第3页](https://github.com/EverMind-AI/EverOS/releases?page=3) 6 项，最早 v1.0.0 `06-06T05:50:36Z` | 技术稿与软件发布分开查；没有本窗披露。 |
| METR | [Research](https://metr.org/research/)、[Notes](https://metr.org/notes/) 03-19→03-10→03-03、[Updates](https://metr.org/blog/) 03-26→03-12 | 两份采纳为独立事件的限界见正文：03-10 Methods/Results/Appendix A1–A3 检查「历史已接受」作为正控；03-12 两版审阅 PDF 分别是 [02-11 输入](https://metr.org/assets/sabotage-risk-report-opus-4-6-review-feb-2026.pdf) 的 Assessments（pp.12–15）、Recommendations（p.19）与 Appendices（pp.20–21），以及 [03-03 输入](https://metr.org/assets/sabotage-risk-report-opus-4-6-review-mar-2026.pdf) 的 Recommendations（pp.16–17）及 Differences（pp.20–23）。两版不重复计数。 |

## 工程 release 的实际日期邻界

下表 UTC 原字段仅省略年份，为 2026 年，除 MCP 另列 2025 边界；同侧更远版本不逐项读。

| 来源 | 官方页及可复核原日期 |
| --- | --- |
| PyTorch | [第1页](https://github.com/pytorch/pytorch/releases) 10 项：v2.11.0 `03-23T18:38:28Z`、v2.10.0 `01-21T17:05:16Z`。 |
| Megatron-LM | [第2页](https://github.com/NVIDIA/Megatron-LM/releases?page=2) 10 项：Core v0.16.1 `03-20T21:24:09Z`、Core v0.16.0 `02-26T04:17:50Z`。 |
| DeepSpeed | [第2页](https://github.com/deepspeedai/DeepSpeed/releases?page=2) 10 项：v0.18.9 `03-30T16:42:21Z`、v0.18.8 `03-13T18:48:54Z`、v0.18.7 `03-05T20:43:52Z`。[#7898](https://github.com/deepspeedai/DeepSpeed/pull/7898) 的实际修复检查 grad 生产与归约; 官方 release 另有 Ascend 异步 IO 构建兼容、Evoformer 多架构 dispatch、fp16 loss_scale 校验和 double-reduction 诊断，其版本局部事实不增加长期命题。 |
| verl | [第1页](https://github.com/verl-project/verl/releases) 10 项：v0.7.1 `03-16T03:18:38Z`、v0.7.0 `01-05T10:17:48Z`。 |
| vLLM | [第3页](https://github.com/vllm-project/vllm/releases?page=3) 10 项：v0.18.0 `03-20T21:31:36Z`、v0.17.1 `03-11T10:24:34Z`、v0.17.0 `03-07T00:46:41Z`。采用 [#35219](https://github.com/vllm-project/vllm/pull/35219/files) 初始化修正，不把发布中的模型注册和 MTP indexer 优化自动拆成机制家族。 |
| SGLang | [第2页](https://github.com/sgl-project/sglang/releases?page=2) 10 项：v0.5.10rc0 `03-28T05:58:32Z`、v0.5.9 `02-24T01:14:21Z`；[第3页](https://github.com/sgl-project/sglang/releases?page=3) gateway-v0.3.1 `01-09T06:18:26Z`。 |
| Triton | [第1页](https://github.com/triton-lang/triton/releases) 8 项：v3.7.0 `05-07T22:19:06Z`、v3.6.0 `01-21T23:27:22Z`。 |
| FlashInfer | [PyPI 历史](https://pypi.org/project/flashinfer-python/#history) 03-25 v0.6.7→03-11 v0.6.6→03-04 v0.6.5；[GitHub v0.6.6](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.6.6) `03-11T01:28:43Z`; [PyPI JSON](https://pypi.org/pypi/flashinfer-python/0.6.6/json) wheel `03-11T01:36:19.198579Z`，打包事件不替代 release 日期。[#2645](https://github.com/flashinfer-ai/flashinfer/pull/2645) 加入可缩放状态，[#2699](https://github.com/flashinfer-ai/flashinfer/pull/2699) 只限部分精确参考/测试，[#2619](https://github.com/flashinfer-ai/flashinfer/pull/2619) 作者原说明及调用概念只支持 BF16、T=1～4、K=V=128 的 state pool 原位访问（对照 gather/scatter），不核所有几何或并行写安全。 |
| NCCL | [第2页](https://github.com/NVIDIA/nccl/releases?page=2) 8 项：v2.30.3-1 `04-15T03:03:54Z`、v2.29.7-1 `02-27T20:38:14Z`。 |
| Transformers | [第4页](https://github.com/huggingface/transformers/releases?page=4) 尾 v5.4.0 `03-27T00:33:02Z`、[第5页](https://github.com/huggingface/transformers/releases?page=5) 首 v5.3.0 `03-04T17:42:16Z`。仅官方 GitHub 项目 Release，未请求原拒绝 Hugging Face 端点。 |
| KServe | [第2页](https://github.com/kserve/kserve/releases?page=2) 10 项：v0.17.0 `03-13T23:12:37Z`（BJT 03-14）、v0.17.0-rc1 `03-12T14:27:48Z`、v0.17.0-rc0 `03-06T18:55:36Z`（BJT 03-07）。旧周档 03-13 的官方展示原日期不改；RC1 cherry-pick 的 GIE CRDs bundle 属于旧稳定版已审的安装与控制面身份，不另评分。[RC1 原件](https://github.com/kserve/kserve/releases/tag/v0.17.0-rc1)。 |
| Ray | [第2页](https://github.com/ray-project/ray/releases?page=2) 10 项：2.54.1 `03-25T23:37:39Z`、2.54.0 `02-18T23:44:44Z`。 |
| MCP | [第1页](https://github.com/modelcontextprotocol/modelcontextprotocol/releases) 9 项：2026-07-28-RC `05-29T12:51:22Z`、2025-11-25 `2025-11-25T21:17:42Z`，只核协议。 |
| NVIDIA Dynamo | [官方 v1.0 GA 文档](https://docs.nvidia.com/dynamo/dev/reference/releases/v1-0-0) 的 03-12 GA 说明，与 [GitHub v1.0.0 released 原字段](https://github.com/ai-dynamo/dynamo/releases/tag/v1.0.0) `03-13T20:57:29Z`（BJT 03-14）是两个可复核载体；复用旧档同一 GA 家族证据，不改原日期或重新开版。 |

初筛校准取训练流、引擎生命周期、低位递推、维护者评价、独立安全审阅、真实操作迁移，以及后续发现的入站审核接口；反侧为已有 Rails 门、机构启动、算力合作、委托开工。再定点读决定性的原方法、实现或反侧；资料不全之处不以摘要、release 版本号或研究领域替代。vLLM [#36494](https://github.com/vllm-project/vllm/pull/36494) 是一个具名 FP8 TRTLLM backend 恢复 EP 兼容的补丁，对照只有所测 Nemotron 3 Nano FP8、4×B200、FlashInfer 0.6.4 的 GSM8K；不采通用 EP 质量或性能，也不用于 Mamba 初始化论证。日频 OpenReview 精确身份只见 [Daily 原停点](./DAILY_REUSE.md)，未重新请求。

同一发行的剩余具名纠错只保留必要差额：[vLLM #36017](https://github.com/vllm-project/vllm/pull/36017) 向两个 FlashInfer MoE 入口传递实际 activation type，旧 NVFP4 路径遗漏可落入默认激活；作者未提供同条件量化质量对照。[#36296](https://github.com/vllm-project/vllm/pull/36296) 的作者测试只支持其 DeepSeek-R1／TP8／GSM8K 配置，不授整套 block-FP8 兼容矩阵。[DeepSpeed #7889](https://github.com/deepspeedai/DeepSpeed/pull/7889) 拒绝非有限与负的 FP16 `loss_scale`，保留 `0` 的动态缩放语义；这是独立输入校验，不能解释主候选的 BF16 归约竞态。以上同一 release 内子事件不增加家族数或单独入 Books。

## 定点恢复三个具名日期限制

仅恢复 03-15 Daily §5 已点名的三份精确 DOI（HTTP 200）；[官方 arXiv 日程](https://info.arxiv.org/help/availability.html) 和 [DataCite `registered` 定义](https://support.datacite.org/docs/what-is-the-difference-between-the-created-and-registered-date-in-the-datacite-rest-api) 依当前研究合同 §2 组合。三份原件都具有同一精确 DOI/作者稿 v1 身份、`relationships.client.data.id=arxiv.content`、`attributes.state=findable`；只用 `registered` 作分配/公告上界，并按 UTC 的 Friday submission 与当时 EDT 规则取 Sunday 20:00 = Monday 03-16 08:00 BJT 为最早公告界。没有重新查询任何全月宽列表或受限 OpenReview/HF 入口。

| 身份 | v1 Submitted（UTC 原值） | Registered（UTC 原值） | arXiv v1 公告可能区间（BJT） |
| --- | --- | --- | --- |
| TERMINATOR [2603.12529 DOI 原响应](https://api.datacite.org/dois/10.48550/arXiv.2603.12529) | `2026-03-13T00:07:18Z` | `2026-03-16T01:44:08.000Z` | 03-16 08:00～09:44:08，同一自然日且在窗外 |
| KWM [2603.13423 DOI 原响应](https://api.datacite.org/dois/10.48550/arXiv.2603.13423) | `2026-03-13T00:30:30Z` | `2026-03-17T03:51:34.000Z` | 03-16 08:00～03-17 11:51:34，跨日但全在窗外 |
| OATS [2603.13426 DOI 原响应](https://api.datacite.org/dois/10.48550/arXiv.2603.13426) | `2026-03-13T02:13:05Z` | `2026-03-17T03:51:38.000Z` | 03-16 08:00～03-17 11:51:38，跨日但全在窗外 |

`scripts/arxiv_publication_date.py` 逐份得到 `bounded / 2026-03-16`、`unresolved / cross_bjt_dates`、`unresolved / cross_bjt_dates`，和人工复算一致。不是全球首公开，不处理 TERMINATOR v3（2026-11 后续版本），也不把现有项目页或旧档索引当更早正文的证据。只在取得 03-08～14 同核心作者正文确切公开依据时重开本周身份门；旧日报及旧档不改。
