# W17 · 周频入口及按需触发

检查于 2026-11-22 北京时间。只读本窗所需的目录切片和具名候选原件；复用既有官方响应时重新判断 W17，不沿用其他周研究结果。GitHub release 用卡片相邻的 `released this`，PyPI 用该精确版本首次可见文件的 upload UTC（不是另一个包、tag commit 或第一次安装）；仅有日的机构原文不补造发布时间。实际观察和排除如下，技术证据见[本周正文](../README.md#4-证据与知识整合)。

## 机构停点

| 来源 | 官方入口、停点、筛选 |
| --- | --- |
| SRC-MISTRAL | [News](https://mistral.ai/news/) 04-27 与 04-17 日期卡跨窗；中间没有本窗口可见技术条目。仅可见发布流。 |
| SRC-AI2 | [Papers](https://allenai.org/papers) 是精选而非全日序；[research o=21](https://allenai.org/research?o=21)、[o=24](https://allenai.org/research?o=24) 共用跨窗卡 04-30 MolmoAct2 → 04-23 OlmPool → 04-13 BAR，读三篇定点正文。OlmPool 正面入选；[OlmoEarth](https://allenai.org/blog/olmoearth-embeddings)列表与正文各标 04-20 / 04-23，正文以既有模型服务遥感区域/时期裁切和 COG 导出为主，未改变通用表示训练机制，不为这项排除另取精确时间；[AstaBench 更新](https://allenai.org/blog/astabench-update-spring-2026)列表旧日期不能压过正文 04-30，且为暂缓科学应用路线，不引入榜单。 |
| SRC-BLACK-FOREST-LABS | [Research](https://bfl.ai/research) 可见技术卡 03-03 Self-Flow 到 09-22 FLUX.3 Action 直接跨窗；未将公开商业列表或无关模型制品当研究队列。 |
| SRC-PHYSICAL-INTELLIGENCE | 用户停止沿用；没有访问、重试、换入口或转交。 |
| SRC-WORLD-LABS | [Research & Insights](https://www.worldlabs.ai/blog) 技术流 06-03 taxonomy → 04-14 Spark LOD → 03-03 3D as code；无当窗可见项。 |
| SRC-SSI | [Updates](https://ssi.inc/updates) 三个可见公告节点 2026-07 → 2025-07 → 2024-09；无窗内可见研究，非未公开研究的结论。 |
| SRC-REFLECTION-AI | [Blog](https://reflection.ai/blog) 2026-10-05 Beam → 2025-08-09 Building Frontier Open Intelligence 切片，无当窗可见技术条目。与 Newsroom 是两个独立入口；后者停止，未访问。 |
| SRC-AMI-LABS | [Updates](https://amilabs.xyz/updates) 当前可见 03-10 Official launch，组织当时已存在；该可见入口未给窗内技术条目或连续历史全集。 |
| SRC-THINKING-MACHINES | [Connectionism](https://thinkingmachines.ai/blog/) 05-11 Interaction Models → 2025-10-27 On-Policy Distillation，夹窗的研究流无本窗项。 |
| SRC-PRIME-INTELLECT | [Blog](https://www.primeintellect.ai/blog) 的 04-20 [Zapier/AutomationBench](https://www.primeintellect.ai/case-study/zapier) 至 04-16 FrontierSWE；读前者 Challenge、Solution、Results；供应商案例只支持一条有限诊断、不采量化成效。 |
| SRC-SAKANA-AI | [Blog](https://sakana.ai/blog/) 日期卡 04-27 Conductor → 04-26 Trinity → 04-24 Fugu → 04-21 SSoT → 04-19 Digital Ecosystems → 04-07；对四个具名卡定点判别。Trinity 和 [SSoT](https://sakana.ai/ssot/) 明挂旧 `2512.04695` / `2510.21150`，博客未给实质更新；[Fugu](https://sakana.ai/fugu-beta/) 描述商业 beta，相对旧编排研究的新实现和受控预算未公开；[Digital Ecosystems](https://sakana.ai/digital-ecosystem/) 交互演示沿用 Petri Dish NCA 的局部在线更新，不提供足以判断基础模型/基础设施长期取舍的新对照。日粒度网页模板的 00:00 不当实际首发时刻。本周从博客和 [SakanaAI 组织入口](https://github.com/SakanaAI) 仅回查这些具名技术链接，不扩普通 commit。 |
| SRC-RECURSIVE | [Updates](https://recursive.com/updates) 已见最早带日期技术稿 06-11，较早 05-13 报道仍在窗外；不能由后来的技术回忆推回公开日。 |
| SRC-MIND-LAB | [Updates](https://www.mindlab.im/updates) 04-30 Macaron A2UI → 04-23 MinT GLM5 → 04-20 rank scaling → 04-03 Skill security；读两篇精确技术正文。与已受限的 HF 精确请求分开、不请求 `#42894`；[Publications](https://www.mindlab.im/publications) 是精选，不等价日期流。 |
| SRC-SAND-AI | [组织入口](https://github.com/SandAI-org)仅沿注册技术项目，[MagiAttention Releases](https://github.com/SandAI-org/MagiAttention/releases) v1.1.1 `05-21T04:11:06Z` → v1.1.0 `02-28T06:55:52Z`；[MAGI-1 Releases](https://github.com/SandAI-org/MAGI-1/releases) 无发行卡，不把普通 commit/tag 当公告。 |
| SRC-EVERMIND | [Blog](https://evermind.ai/blogs) 日期卡 04-27 → 04-17 mRAG → 04-13；另核 [EverOS p3](https://github.com/EverMind-AI/EverOS/releases?page=3) 最早正式 v1.0.0 `06-06T05:50:36Z`，制品与博客分别核。 |
| SRC-METR | [Research](https://metr.org/research/) 05-08 task substitution → 04-10 MirrorCode；[Updates](https://metr.org/blog/) 05-08 → 03-26 Anthropic；[Notes](https://metr.org/notes/) 04-21 NanoGPT → 04-01 CoT → 03-20 Time Horizon。只读 04-21 NanoGPT 的测量问题与已公开榜单分层，不开展操作性安全研究。 |

## 软件发行停点

| 来源 | 官方入口、停点、筛选 |
| --- | --- |
| SRC-PYTORCH | [p1](https://github.com/pytorch/pytorch/releases) v2.12.0 `05-13T17:38:06Z` → v2.11.0 `03-23T18:38:28Z`；窗内无正式发行卡，不从普通 PR 推断机制发布。 |
| SRC-MEGATRON-LM | [p2](https://github.com/NVIDIA/Megatron-LM/releases?page=2) core_v0.17.0 `04-16T19:59:42Z` → **26.04-alpha.rc1 `04-23T08:22:11Z`** → rc2 `05-07T07:07:42Z`；独立预发行线，取 [精确 tag 末端 patch](https://github.com/NVIDIA/Megatron-LM/commit/85bced0.patch)，不把 core_v0.17.0 或后来的 alpha 内容算进来。 |
| SRC-DEEPSPEED | [p2](https://github.com/deepspeedai/DeepSpeed/releases?page=2) v0.19.0 `05-06T21:47:04Z` → v0.18.9 `03-30T16:42:21Z`，无中间发行。 |
| SRC-VERL | [Releases](https://github.com/verl-project/verl/releases) v0.8.0 `06-01T11:24:51Z` → v0.7.1 `03-16T03:18:38Z`；[MinT 文章](https://www.mindlab.im/updates/support-glm5-and-glm51-in-mint-lora-training-for-dsa-and-mtp)给具名 DSA rollout-correction 合同，不另建重复 family。 |
| SRC-VLLM | [p2](https://github.com/vllm-project/vllm/releases?page=2) 最旧 v0.20.0 `04-27T21:20:28Z` → [p3](https://github.com/vllm-project/vllm/releases?page=3) 最新 v0.19.1 `04-18T05:44:42Z`；[PyPI](https://pypi.org/pypi/vllm/json) 对应首文件 04-27 / 04-18；MinT 的 #35077 和 KServe case 按各自家族去重。 |
| SRC-SGLANG | [p2](https://github.com/sgl-project/sglang/releases?page=2) v0.5.11 `05-05T21:28:56Z` → v0.5.10.post1 `04-09T03:21:07Z`，并核 [PyPI](https://pypi.org/pypi/sglang/json) 本窗无首上传版本；不混 gateway 的独立版本身份。 |
| SRC-TRITON-LANGUAGE | [Releases](https://github.com/triton-lang/triton/releases) v3.7.0 `05-07T22:19:06Z` → v3.6.0 `01-21T23:27:22Z`，非 Triton Inference Server。 |
| SRC-FLASHINFER | [v0.6.8.post1](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.6.8.post1) `04-18T18:15:50Z`、[v0.6.9rc1](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.6.9rc1) `04-23T20:47:03Z`、[v0.6.9](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.6.9) `04-24T14:09:20Z`；[PyPI JSON](https://pypi.org/pypi/flashinfer-python/json) 对应最早上传 `04-18T18:28:10.285037Z`、`04-23T20:56:52.643809Z`、`04-24T14:20:55.163332Z`，前邻 0.6.8 (04-16)，后邻 0.6.10rc1 (04-30)。RC 和稳定共 04-24 BJT，不将 LSE 的引入+回滚报告为稳定功能。 |
| SRC-NCCL | [p2](https://github.com/NVIDIA/nccl/releases?page=2) 及 [v2.30.4-1](https://github.com/NVIDIA/nccl/releases/tag/v2.30.4-1) `04-22T23:52:44Z`（04-23 BJT），前邻 v2.30.3-1 `04-15T03:03:54Z`；另查精确 diff。 |
| SRC-HF-TRANSFORMERS | [p4](https://github.com/huggingface/transformers/releases?page=4) v5.5.4 `04-13T16:58:06Z` → v5.6.0 `04-22T15:52:30Z` → v5.6.1 `04-23T08:20:03Z` → v5.6.2 `04-23T18:36:03Z`（04-24 BJT）→ v5.7.0 `04-28T18:32:50Z`；只核影响执行/兼容的具名差额。不重新访问受限 HF Papers。 |
| SRC-KSERVE | [p2](https://github.com/kserve/kserve/releases?page=2) rc0 `04-20T15:31:27Z`、rc1 `04-22T16:31:46Z` → 稳定 `04-29T18:14:59Z`；核 rc0/rc1 不重记原档家族，日期不取 tag。04-21 项目站 Tesla 部署文章是另外的观察证据；随实际链接查 llm-d / Gateway Inference。 |
| SRC-RAY | [p2](https://github.com/ray-project/ray/releases?page=2) ray-2.55.1 `04-22T20:24:41Z` 只有 ray-llm 镜像 SSH 连通性和 slim base 包更新，未改训练/推理调度契约；与 ray-2.55.0 `04-15T20:34:27Z` 分开，不入选。 |
| SRC-MCP | [Releases](https://github.com/modelcontextprotocol/modelcontextprotocol/releases) 2026-07-28-RC `05-29T12:51:22Z` → 2025-11-25 `11-25T21:17:42Z`。另以 [GitHub 窄 SEP 查询](https://github.com/modelcontextprotocol/modelcontextprotocol/pulls?q=is%3Apr+created%3A2026-04-18..2026-04-25+SEP) 看 12 个标题，再用 PR 公开创建时间转 BJT，重要草案用当窗版本，不把当前 PR body 倒填。 |

## 实际触发和停止

- [ICLR 主会官方日期](https://iclr.cc/Conferences/2026/Dates)当地 04-23～25；只定点校验日报具名旧稿和 Sakana 实际发布所引的前稿。会期、宣讲、接收和链接均不等于论文第一次可看；OpenReview 的既有 exact 限制继续隔离。未打开受限身份、未遍历投稿或全会。
- [llm-d Releases](https://github.com/llm-d/llm-d/releases) v0.6.0 `04-03T16:48:54Z` → v0.7.0 `05-12T19:15:56Z`；KServe 04-21 使用案例不创造新 llm-d 发版。[Gateway Inference v1.5.0](https://github.com/kubernetes-sigs/gateway-api-inference-extension/releases/tag/v1.5.0) `04-19T18:13:38Z`（04-20 BJT），[与 RC2 的精确差额](https://github.com/kubernetes-sigs/gateway-api-inference-extension/compare/v1.5.0-rc.2...v1.5.0)主要为 chart / bundle / conformance 的版本提升和示例镜像改动；稳定 release 的合并型说明包含更早 RC 的插件/路由变化，未见实际改动这些机制，不将标准 promotion 误计为新机制。
- MCP 负侧：[#2641](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2641/files) 将已合入的 SEP-2243 标为 Final，差额只改状态、文档分组和索引，没有重新发布 HTTP header 语义；[Skills charter 更新](https://github.com/modelcontextprotocol/modelcontextprotocol/pulls?q=is%3Apr+created%3A2026-04-18..2026-04-25+SEP) 后续合入不是正式规范；[#2632](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2632) 是可选结构字段/占位草案，不另承诺 progress 与实际执行进度对应；[#2633](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2633) 仅通用客户端配置文件起草，未确定运行时/授权互操作规则；[#2624](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2624) 拟将 validators / mutators 中间件标准化，挂点文案与原型不足以确定跨实现顺序、组合及故障模型；[#2614](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2614) 可选 Implementation keywords 只是路由发现元数据，不是路由授权、工具完整性或调度方案。当前正式版不从新 draft 推断。
- MLSys [正式会期](https://mlsys.org/Conferences/2026)为 05-18～22，USENIX [NSDI](https://www.usenix.org/conference/nsdi26/technical-sessions)为 05-04～06；没有在本轮命中具体发布批次。MLPerf [Inference v6.0](https://mlcommons.org/2026/04/mlperf-inference-v6-0-results/) 是 04-01 原发布。本轮未见需要新增检索的其他按需入口，不做它们的历史全站扫描。
