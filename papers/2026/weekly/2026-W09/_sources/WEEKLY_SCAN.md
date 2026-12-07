# W09 · 周频入口与实际停点

实查 2026-11-22 16:33～16:43（北京时间）。只查 02-22～02-28 BJT 的注册主题；入口为目录、正式 release 和明确触发时的同项目证据，既不扫普通提交，也不把搜索首页/报错当零命中。每个 GitHub 日期取同一 `section[data-release-anchor]` 中 `relative-time.no-wrap[datetime]` 的正式发布字段，记录原 UTC；不用资产、commit 或 PR 日期。原机构日期粒度不变。年度临时响应中的同源页面重新按 W09 截取原字段，与精确发布页互核，未借其他周的候选或结论。

| ID | 原件与查询、实际日期邻界 |
| --- | --- |
| SRC-MISTRAL | [News](https://mistral.ai/news/) 读到 03-11 Rails case → 02-04 Voxtral → 01-27 Vibe；定向发现查询 `site:mistral.ai/news February 2026` 只辅助，窗内机制卡片零由官方日期邻接限定。 |
| SRC-AI2 | [Papers 第2页](https://allenai.org/papers?o=10)不是按日日历；[Latest 第4页](https://allenai.org/research?o=27)的 28–36 末端 03-05 Olmo Hybrid → 02-27 Asta Interaction Dataset；实际 [下一页](https://allenai.org/research?o=36&tags=asta) 37–45 从 02-25 PreScience 到 01-27，越过下界；公开论文目录另用 [Asta 主题分页](https://allenai.org/papers?o=20&tags=Asta)定位身份而非全刊。AID 仅查通用 RAG 观测口径；PreScience 具体评团队、研究问题和科学影响，属项目暂缓，未审科学预测方法。 |
| SRC-BLACK-FOREST-LABS | [Research](https://bfl.ai/research) 03-03 Self-Supervised Flow → 2025-11-25 Latent Space；[Blog](https://bfl.ai/blog) 02-24 防护评估原卡含 `publishedAt=2026-02-24T20:30:00.000Z`、slug `capable-open-and-safe-combating-ai-misuse`，归 02-25 BJT；近界一边为 March 案例，另一边 01-15 Klein。只核防御评估证据，不复制测试方法的操作细节。 |
| SRC-PHYSICAL-INTELLIGENCE | 继承访问停止，本轮未读、重试、替代或委派；不以其他机构相似 VLA 替代。 |
| SRC-WORLD-LABS | [Research & Insights](https://worldlabs.ai/blog) 03-03 3D as Code → 01-21 World API；News 最新 02-18 资金消息及 2025-10-28 旧记录，以各栏目相邻日期停，业务不代技术。 |
| SRC-SSI | [Updates](https://ssi.inc/updates) 全部三个可见月份 2026-07、2025-07、2024-09，越过本窗；无本窗公开目录研究项，不推内部研发。 |
| SRC-REFLECTION-AI | [独立注册 Blog](https://reflection.ai/blog) 2026-10-05 → 2025-08-09 两端跨周；不访问/重试/绕行 Newsroom，也不由 Blog 替它授覆盖。 |
| SRC-AMI-LABS | [Updates](https://amilabs.xyz/updates) Official launch 2026-03-10，组织源在本窗尚未公开上线，不代个人研究。 |
| SRC-THINKING-MACHINES | [Connectionism](https://thinkingmachines.ai/blog/) 8 条，05-11 Interaction Models → 2025-10-27 OPD；仅可见研究栏目。 |
| SRC-PRIME-INTELLECT | [Blog](https://www.primeintellect.ai/blog) 03-16 NVIDIA 合作 → 02-10 Lab → 01-01 RLM，过两端止；不把 2025-02-28 融资同月同日当 2026 年。 |
| SRC-SAKANA-AI | [Blog](https://sakana.ai/blog/) 03-06 金融案例 → 02-27 Doc/Text-to-LoRA → 02-26 Datadog 合作 → 02-24 Citi → 02-19 Salesforce，跨窗停。两则合作只给计划/投资，无对应运行机制。Doc-to-LoRA 是旧 v1 §5.2 已披露的图像转接与补的交互 transcript；[官方 DOI](https://api.datacite.org/dois/10.48550/arxiv.2602.15902) findable/registered 02-19 02:33:33Z 已在窗口前，不能从 v1 提交单独给精确首公开日。Text-to-LoRA [2025 作者原文](https://sakana.ai/text-to-lora/) 同核心；本周未见新对照、版本机制或可定新的独立实现事实足以划为候选。 |
| SRC-RECURSIVE | 主页 Recent Stories → [Updates](https://recursive.com/updates)，最早机构技术文 06-11 First Steps；05-13/14 是出潜报道；不将未公开时段补成已知。 |
| SRC-MIND-LAB | [Updates](https://www.mindlab.im/updates) 03-16 MindClaw → 02-28 Context Engineering to Context Learning → 01-28 Router Replay。读 02-28 [正文](https://www.mindlab.im/updates/from-context-engineering-to-context-learning) §§3–7：同一已采 token 的额外 context teacher 是既有 on-policy self-distillation 分工；扩到连续产品经验只给拟议 loop 和示意，不报告新的对照、分布控制或独立安全边界。2 月内不为其改名重评旧机制。 |
| SRC-SAND-AI | [MagiAttention Releases](https://github.com/SandAI-org/MagiAttention/releases) 第1页 10项，v1.0.5 `2025-11-19T09:17:39Z` → v1.1.0 `2026-02-28T06:55:52Z` → v1.1.1 `2026-05-21T04:11:06Z`。[MAGI-1 正式页](https://github.com/SandAI-org/MAGI-1/releases) 有既存同入口空页证据，实时工具返回 cache miss，故不声称本轮完整复验其 release 子段；不由旧快照推未开发。v1.1.0 联读挂接的 [group collectives 原技术说明](https://sandai-org.github.io/MagiAttention/docs/main/blog/magi_attn.html) 与 [CP benchmark](https://sandai-org.github.io/MagiAttention/docs/main/blog/cp_benchmark.html)，当前 main 只辅助读设计/评价口径，不将后版细节倒填 tag。 |
| SRC-EVERMIND | [机构](https://evermind.ai/) 和[作者 Blog](https://evermind.ai/blogs)日期原材料能见技术段 Jan 5 EverOS → Mar 18 MSA；[软件 Release 第3页](https://github.com/EverMind-AI/EverOS/releases?page=3) 六条且末项初始 v1.0.0 `2026-06-06T05:50:36Z`。主页研究和正式发布各自定界，不把发布后对作者研究的回指看成二月软件版本。 |
| SRC-METR | [Research](https://metr.org/research/) 04-10 MirrorCode → 02-24 redesign → 01-29 Time Horizon；[Notes 第3页](https://metr.org/notes/?page=3) 03-03 → 02-19 从两侧跨周，只看边界不读窗外正文；[Updates](https://metr.org/blog/) 03-12 → 02-17 相邻日。三栏分别判断，02-24 新反证不与 02-17 探索计时混为一个评估。 |
| SRC-PYTORCH | [第1页](https://github.com/pytorch/pytorch/releases) 10项，v2.10.0 `01-21T17:05:16Z` → v2.11.0 `03-23T18:38:28Z`，窗内正式 release 零。 |
| SRC-MEGATRON-LM | [第2页](https://github.com/NVIDIA/Megatron-LM/releases?page=2) 10项，core_v0.15.3 `02-06T16:30:51Z` → core_v0.16.0 `02-26T04:17:50Z` → core_v0.16.1 `03-20T21:24:09Z`。精确 v0.16.0 Highlights、Router Replay [#2101](https://github.com/NVIDIA/Megatron-LM/pull/2101)，不审全部 CI 或一般修复。 |
| SRC-DEEPSPEED | [第2页](https://github.com/deepspeedai/DeepSpeed/releases?page=2) 10项，v0.18.6 `02-12T23:21:28Z` → v0.18.7 `03-05T20:43:52Z`，两边 BJT 分别 02-13、03-06。 |
| SRC-VERL | [第1页](https://github.com/verl-project/verl/releases) 10项，v0.7.0 `01-05T10:17:48Z` → v0.7.1 `03-16T03:18:38Z`，不扩大到 PR。 |
| SRC-VLLM | [第3页](https://github.com/vllm-project/vllm/releases?page=3) 10项，v0.15.1 `02-04T20:48:08Z` → v0.16.0 `02-25T19:58:49Z` → v0.17.0 `03-07T00:46:41Z`。窗内唯一正式版本为 02-26 BJT；登记到旧日期冻结的同一材料，不再入池或重读 RFC。 |
| SRC-SGLANG | [第2页](https://github.com/sgl-project/sglang/releases?page=2) 10项，v0.5.8 `01-23T22:09:28Z` → v0.5.9 `02-24T01:14:21Z` → v0.5.10rc0 `03-28T05:58:32Z`；[第3页](https://github.com/sgl-project/sglang/releases?page=3) 相邻 gateway-v0.3.1 `01-09T06:18:26Z`。旧 v0.5.9 去重，非 nightly 大扫。 |
| SRC-TRITON-LANGUAGE | [第1页](https://github.com/triton-lang/triton/releases) 8项，v3.6.0 `01-21T23:27:22Z` → v3.7.0 `05-07T22:19:06Z`，只 kernel 编译语言。 |
| SRC-FLASHINFER | [GitHub 第4页](https://github.com/flashinfer-ai/flashinfer/releases?page=4) 仍为较晚 nightly；[PyPI history](https://pypi.org/project/flashinfer-python/#history) + GitHub 原版确认 [v0.6.4](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.6.4) 02-19 07:20 UTC → [v0.6.5](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.6.5) 03-04 03:37 UTC；只覆盖相邻稳定发布/制品，不以夜构历史缺段作零。 |
| SRC-NCCL | [第2页](https://github.com/NVIDIA/nccl/releases?page=2) 8项，v2.29.3-1 `02-03T02:19:27Z` → v2.29.7-1 `02-27T20:38:14Z` → v2.30.3-1 `04-15T03:03:54Z`；[厂商 2.29.7](https://docs.nvidia.com/deeplearning/nccl/archives/nccl_2297/release-notes/rel_2-29-7.html) 的 Features / Fixed / Known Issues 确认 GIN 与 LSA 编译合同差异。 |
| SRC-HF-TRANSFORMERS | [GitHub 第5页](https://github.com/huggingface/transformers/releases?page=5) 10项，v5.2.0 `02-16T18:55:53Z` → v5.3.0 `03-04T17:42:16Z`。这些是公开 GitHub 发布，不访问既知被拒 HF Papers 请求。 |
| SRC-KSERVE | [第2页](https://github.com/kserve/kserve/releases?page=2) 10项，v0.16.0 `2025-11-03T02:40:28Z` → v0.17.0-rc0 `2026-03-06T18:55:36Z`；按 release 原字段越界。 |
| SRC-RAY | [第2页](https://github.com/ray-project/ray/releases?page=2) 10项，ray-2.54.0 `02-18T23:44:44Z` → ray-2.54.1 `03-25T23:37:39Z`；本窗没有正式版，不推全部 fixes。 |
| SRC-MCP | [规范 repo](https://github.com/modelcontextprotocol/modelcontextprotocol/releases) 9项，规范 2025-11-25 `2025-11-25T21:17:42Z` → 2026-07-28-RC `2026-05-29T12:51:22Z`，仅正式协议/RC 均跨窗，不扩 SDK 或普通草案。 |
| SRC-DEEPEP | MagiAttention 精确说明已触发其 native 给出的依赖边界；[原项目 Release](https://github.com/deepseek-ai/DeepEP/releases) 可见稳定条目用于身份，仅查触发的 group collective 消费变动，不把 MagiAttention 集成为 DeepEP 自己的新 release，不扩普通 commit。 |

按需来源仅触发 DeepEP 的集成证据。已冻结旧的正式发布、删改日期或会议后版没有新的公开批次线索；无由此触发的 OpenReview/HF 扫描。定点发现查询保留在已定位的机构主题：Mistral News，Ai2 AID/PreScience，Sakana Doc/Text-to-LoRA，METR 评估，FlashInfer 稳定 artifacts。均在取得原件与实际邻接后停止，非全站无遗漏声明。
