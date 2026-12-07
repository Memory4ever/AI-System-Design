# W19 周频：原始停点与增量筛选

检查从 2026-11-22T17:25:27+08:00 启动，窗口 05-03～05-09 BJT；仅周频和实际触发项。以下由本周作者重读官方目录/项目返回和具名原件，复用了其他执行槽保存的原始页面，但未继承其结论。已冻结日报与旧档见 [REUSE](./REUSE.md)。不打开旧明确停止入口；搜索仅定位精确名字，不用于覆盖、归属或证明结论。

## 研究机构

| ID 与实际入口 | 日期停点和处置 |
| --- | --- |
| SRC-MISTRAL [News](https://mistral.ai/news/)、[Changelog](https://docs.mistral.ai/getting-started/changelog) | News 在 05-22 两张 Studio/Mistral Medium 3.5→04-27 Workflows 跨窗。目录的 JSON-LD `datePublished=2026-05-05T14:36:32.207Z` 对象是 “Latest updates from Mistral”，不是产品。官法律清单的版本日期和后期发布文章日期各有不同角色，均不构造本周研究事件；changelog 只读夹窗段。 |
| SRC-AI2 [Papers](https://allenai.org/papers)、[Latest](https://allenai.org/blog)、[EMO](https://allenai.org/blog/emo)、[MolmoAct2](https://allenai.org/blog/molmoact2)、[OMAI](https://allenai.org/blog/omai-compute-now-live) | Latest 可见 05-13 AIMIP→05-08 EMO→05-05 MolmoAct2→04-30 AstaBench；EMO exact-v1 在 05-09 日报，MolmoAct2 exact-v1 在 05-05 日报，原日期不搬；博客未取得改变机制或实验结论的新事件。OMAI 05-07 是算力可用性/开放目标，未披露拓扑、调度器或 SLO；旧档已有。Papers 为精选非连续历史，保缺口。 |
| SRC-BLACK-FOREST-LABS [Research](https://bfl.ai/research)、[Blog](https://bfl.ai/blog) | Research 可见四卡跨至 03-03 Self-Flow；Blog 05-14→05-07 [FDE](https://bfl.ai/blog/how-we-get-the-most-out-of-our-models-for-our-partners)。后者 `publishedAt=2026-05-07T21:56:00.000Z`（BJT 05-08），是客户适配和工作流约束，未公开训练/生成机制或同条件模型比较；不准入。 |
| SRC-PHYSICAL-INTELLIGENCE | 用户明确停止；未访问、重试或以其他入口替代。 |
| SRC-WORLD-LABS [Research & Insights](https://www.worldlabs.ai/blog) | 06-03→04-14 Spark→03-03 条目；无本窗已知技术条目；不把浏览器 Gaussian 渲染当作生成模型动力学。 |
| SRC-SSI [Updates](https://ssi.inc/updates) | 三卡从 2026-07 到 2025-07，限公开当前目录。 |
| SRC-REFLECTION-AI [Blog](https://reflection.ai/blog) | 当前可见从 2026-10-05 到 2025-08-09；仅独立 Blog；不请求、搜索替代或委派 Newsroom。 |
| SRC-AMI-LABS [Updates](https://amilabs.xyz/updates) | 当前公开目录见 03-10 launch；站点构建时间不是研究事件，覆盖仅所见公开目录。 |
| SRC-THINKING-MACHINES [Connectionism](https://thinkingmachines.ai/blog/) | 05-11 交互模型文章→2025-10-27 已公开技术卡；05-11 不前移。 |
| SRC-PRIME-INTELLECT [Blog](https://www.primeintellect.ai/blog) | 05-12 renderers→05-07 两项→04-20/16。Lab [GA](https://www.primeintellect.ai/blog/lab-is-open)连接已公开的环境、harness、eval、hosted RL、推理和 adapter 交付，未披露足以验收新的 rollout 一致性/权重新鲜度合同。独立 [Ramp 案例](https://www.primeintellect.ai/case-study/ramp)有 Qwen3.5-35B-A3B 前后、限定 spreadsheet 14 类任务、non-thinking、exact completion 和相对 Haiku 的均值计时；没有足以分离任务/评估构建、训练预算或真实端到端主 agent 收益的证据，既有可执行 reward＋专用 adapter 的有限实例，不追加候选。 |
| SRC-SAKANA-AI [Blog](https://sakana.ai/blog/)、[项目](https://github.com/SakanaAI/sparser-faster-llms) | 05-11→05-09 [TwELL ICML 公告](https://sakana.ai/twell/)→04-30；[技术博客](https://pub.sakana.ai/sparser-faster-llms/)页面 `publishedDate: 2026-04-01`，[2603.23198](https://arxiv.org/abs/2603.23198)官方 v1 提交 03-24、v2 提交 `2026-05-08T10:05:19Z`。05-09 博客指向同家族；不能以目录的统一午夜或 v2 提交代修订公告，未指出另外已公开技术差额。 |
| SRC-RECURSIVE [Recent Stories](https://www.recursive.com/) | 首屏 05-13/14 公司新闻→06-11 技术稿；不外推组织没有其他未披露研究。 |
| SRC-MIND-LAB [Updates](https://macaron.im/mindlab) | 05-29→04-30→04-23；不沿既有受限精确索引请求追查未触发论文。 |
| SRC-SAND-AI [MagiAttention](https://github.com/SandAI-org/MagiAttention/releases)、[MAGI-1](https://github.com/SandAI-org/MAGI-1/releases) | MagiAttention `v1.1.1` `2026-05-21T04:11:06Z` 到 `v1.1.0` `2026-02-28T06:55:52Z`；MAGI-1 正式 Releases 空卡。不是普通提交或权重版本零变化。 |
| SRC-EVERMIND [Blog](https://evermind.ai/)、[EverOS](https://github.com/EverMind-AI/EverOS/releases) | 日期目录 06-08→04-27，稳定 v1.0.0 06-06；不把后续发布回填窗口，也不把 blog 版本当出包。 |
| SRC-METR [Research](https://metr.org/research/)、[Notes](https://metr.org/notes/)、[Updates](https://metr.org/blog/) | Research 实有 05-11→05-08 [Task Substitution](https://metr.org/blog/2026-05-08-task-substitution-and-uplift/)→04-10；Notes 05-19→04-21；Updates 同周 [外部 Review](https://metr.org/blog/2026-05-08-rd-section-anthropic-risk-report-feb-2026-review/)。后者是对报告内部证据能否独立支撑总风险判断的保留，不把模型特定评估转成生产风险或可复现能力。只保留非操作性证据权限，没有新的通用评价机制，不为其所述风险材料扩查。 |

## 软件与系统发行

GitHub 日期来自各 release 卡自己的 `released this`＋`relative-time[datetime]`，不是提交、签名或 tag 创建字段。选用可验证更早上线的同号 PyPI 制品时，与 release 说明合并为单个家族／事件；将 UTC 时标转 BJT 后取日，不按页面显示区域。只核确切关键兼容、修复或新机制，未运行测试或推理。

| ID 与官方入口 | 页与停止点、结论 |
| --- | --- |
| SRC-PYTORCH [Releases](https://github.com/pytorch/pytorch/releases) | p1 `v2.12.0` `2026-05-13T17:38:06Z`→`v2.11.0` `2026-03-23T18:38:28Z`；本窗无正式发布行。 |
| SRC-MEGATRON-LM [Releases p2](https://github.com/NVIDIA/Megatron-LM/releases?page=2) | `core_v0.17.1` 05-28 UTC→`26.04-alpha.rc2` `2026-05-07T07:07:42Z`→`26.04-alpha.rc1` 04-23 UTC。精确 [compare](https://github.com/NVIDIA/Megatron-LM/compare/26.04-alpha.rc1...26.04-alpha.rc2)、[#4560](https://github.com/NVIDIA/Megatron-LM/pull/4560.patch)、[#4649](https://github.com/NVIDIA/Megatron-LM/pull/4649.patch)。只核同步后的 colwise/MXFP8，release 表中没有把 rc2 改为稳定 Core。 |
| SRC-DEEPSPEED [Releases p2](https://github.com/deepspeedai/DeepSpeed/releases?page=2) | v0.19.1 05-27 UTC→v0.19.0 `2026-05-06T21:47:04Z`→v0.18.9 03-30 UTC。核心变更表筛选两项实际纠错并对读 tag 的 `stage_1_and_2.py`、发布测试；不把一般 build/格式/CI 理由送全文队列。 |
| SRC-VERL [Releases](https://github.com/verl-project/verl/releases) | p1 `v0.8.0` 06-01 UTC→`v0.7.1` 03-16 UTC；不把其他项目 rollout 更新算其发布。 |
| SRC-VLLM [Releases p2](https://github.com/vllm-project/vllm/releases?page=2) | v0.20.2 `2026-05-10T07:37:57Z`→v0.20.1 `2026-05-04T10:36:26Z`→v0.20.0 04-27 UTC；前者窗外，后两项中的当窗事件已在旧档，仅作去重。 |
| SRC-SGLANG [Releases p2](https://github.com/sgl-project/sglang/releases?page=2)、[PyPI JSON](https://pypi.org/pypi/sglang/json) | v0.5.12 05-16 UTC→v0.5.11 PyPI `2026-05-05T08:23:46.097691Z`、GitHub `2026-05-05T21:28:56Z`→v0.5.10.post1 04-09 UTC；[#22145](https://github.com/sgl-project/sglang/pull/22145.patch) 和 [#22240](https://github.com/sgl-project/sglang/pull/22240.patch) 均以最终 tag 对读。未按数百条提交创建待办。 |
| SRC-TRITON-LANGUAGE [Releases](https://github.com/triton-lang/triton/releases) | p1 v3.7.1 06-18 UTC→v3.7.0 `2026-05-07T22:19:06Z`→v3.6.0 01-21 UTC。核 Blackwell descriptor、N 方向 lowering 修复、block pointer 警告三条；未由警告推断移除，也不以预发测量代运行。 |
| SRC-FLASHINFER [PyPI JSON](https://pypi.org/pypi/flashinfer-python/json)／项目精确 tags | PyPI 0.6.10rc1 `2026-04-30T11:14:02.359497Z`→0.6.10 `2026-05-04T23:23:21.580100Z`（tag `23:07:47Z`）→0.6.10.post1 `2026-05-07T10:43:53.942054Z`（tag `10:32:44Z`）→0.6.11rc1 `2026-05-09T03:40:17.537674Z`→0.6.11 `2026-05-09T09:23:03.267011Z`（tag `09:05:45Z`）→0.6.11.post1 `2026-05-13T01:31:28.985786Z`。只跟 [RC→稳定](https://github.com/flashinfer-ai/flashinfer/compare/v0.6.10rc1...v0.6.10)、[post1](https://github.com/flashinfer-ai/flashinfer/compare/v0.6.10...v0.6.10.post1) 和 v0.6.11 具名正确性；RC 若无另行机制不重复。 |
| SRC-NCCL [Releases p2](https://github.com/NVIDIA/nccl/releases?page=2) | v2.30.4-1 `2026-04-22T23:52:44Z`→v2.30.3-1 `2026-04-15T03:03:54Z`（p1 不见本窗新主版本）；05-07 [Inspector](https://developer.nvidia.com/blog/real-time-performance-monitoring-and-faster-debugging-with-nccl-inspector-and-prometheus/) 是旧档具名观测插件说明，不另计 core launch 或新性能证据。 |
| SRC-HF-TRANSFORMERS [Releases p3](https://github.com/huggingface/transformers/releases?page=3)／[p4](https://github.com/huggingface/transformers/releases?page=4)、[PyPI JSON](https://pypi.org/pypi/transformers/json) | v5.8.1 `2026-05-13T03:21:23Z`→v5.8.0 `2026-05-05T16:52:21Z`，PyPI `2026-05-05T16:50:01.026425Z`→v5.7.0 04-28 UTC。只取 Gemma Assistant 变更；常规模型纳管不据架构名称重新评分。 |
| SRC-KSERVE [Releases p2](https://github.com/kserve/kserve/releases?page=2) | 旧维护 v0.17.1 `2026-05-21T15:30:23Z`→主线 v0.18.0 `2026-04-29T18:14:59Z`，并核 p1 窗外 v0.19.0-rc0；没有本窗发行，不看 commit 簽名换日。 |
| SRC-RAY [Releases p1](https://github.com/ray-project/ray/releases)／[p2](https://github.com/ray-project/ray/releases?page=2) | v2.56.0 `2026-06-29T20:32:55Z`→v2.55.1 `2026-04-22T20:24:41Z`；不扩普通修复 PR 或 nightly。 |
| SRC-MCP [规范 Releases](https://github.com/modelcontextprotocol/modelcontextprotocol/releases) | `2026-07-28-RC` 真实 `2026-05-29T12:51:22Z`→`2025-11-25` `2025-11-25T21:17:42Z`；不对此前受限精确 API 项重试或绕行。 |

具名按需触发为 [NSDI ’26 正式批次](./NSDI.md)；未因学界广泛相关、会议录页数或历史旧 Gate 打开其他固定批次。旧 Kubernetes 四篇、NCCL Inspector 与 vLLM v0.20.1 只复用实际旧证，不转抄旧采用用语。如果后续版本或发行原件与这些精确说明发生冲突，才定点重开对应声明。
