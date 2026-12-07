# W14 · 周源增量原证与筛选

执行 2026-11-22 北京时间，窗口 2026-03-29～04-04。机构只读官方索引的跨窗相邻/具名事件，GitHub `relative-time` 使用发行者行的公开时间或 API `published_at`（UTC+8 判日，不用 tag commit、`created_at`、`updated_at`）。部分官方页面取自同日共享历史快照再独立解析；下表保留可辨识的原字段、相邻标签及确切官方入口，临时路径不作为归档依赖。不逐扫 release 的普通 PR、不重放 arXiv、推荐或审稿网站。

## 机构入口与负例

| 来源 | 实际原件/停点 | 原字段及判定 |
| --- | --- | --- |
| SRC-MISTRAL | [News](https://mistral.ai/news/)，逐页可见 `Speaking of Voxtral` → `Spaces` → `Workflows` | 发布站显示 `March 23, 2026` / `March 31, 2026` / `April 27, 2026`；只深挖当窗 [Spaces](https://mistral.ai/news/spaces/)，教学示例不是对照实验。 |
| SRC-AI2 | [Papers](https://allenai.org/papers) / [Latest o=27](https://allenai.org/research?o=27)，分页显示 `28–36`；`March 24, 2026` MolmoWeb → `April 7, 2026` WildDet3D | Latest 已读本窗相邻日期。Papers 自报精选，显示 `2026` 等年份与会议，不能证明 03-29～04-04 的首次公开完整目录；例如 MolmoAct2/CoRL 的年份不给日。没有将 Papers 认作 `0`。 |
| SRC-BLACK-FOREST-LABS | [Research](https://bfl.ai/research)，相邻带日研究条目 | `Mar 3, 2026` Self-Supervised Flow Matching，列表下一条带日研究到 `Sep 22, 2026` FLUX 3 Action；核 Research 时窗，无新机制行，非全站 Blog 声明。 |
| SRC-PHYSICAL-INTELLIGENCE | 延续本轮停止 | 无新增请求、重试、替代、委派或覆盖结论。 |
| SRC-WORLD-LABS | [Research & Insights](https://worldlabs.ai/blog) | `March 3, 2026` 3D as code → `April 14, 2026` Streaming 3DGS，站列相邻；无本窗新条目。 |
| SRC-SSI | [Updates](https://ssi.inc/updates)／[官方主页](https://ssi.inc/) | 快照只显示公司使命与联系页，无可界定目标日的公开研究目录。缺历史原件，不记零。 |
| SRC-REFLECTION-AI | 只 [Blog](https://reflection.ai/blog) 可见带日列表 | `August 9, 2025` Building Frontier Open Intelligence → `October 5, 2026` Introducing Beam；Newsroom 不请求、不借 Blog 放大到 Newsroom coverage。 |
| SRC-AMI-LABS | [Updates](https://amilabs.xyz/updates) | 官方快照 `Last Published ... Mar 16 2026`；仅 `March 10, 2026` 创建宣布，未形成窗后停点，不证 4 月没有发文。 |
| SRC-THINKING-MACHINES | [Connectionism](https://thinkingmachines.ai/blog/) 与同站可见 News 栏 | Connectionism 可见边界至 `2026-05-11`；News 带日期为 `2026-03-19` 与 `2026-05-19`（另 03-10 在前），News 只能证明本栏；不以 News 静默补齐 Blog 历史。 |
| SRC-PRIME-INTELLECT | [Blog](https://www.primeintellect.ai/blog)，`MAR 16, 2026` → `MAR 30, 2026` → `APR 16, 2026` | [BrowserEnv/Browserbase](https://www.primeintellect.ai/blog/browserbase) 具名合作原文只采用合规训练环境证据边界判断：部署或环境接口可用不等于 RL 数据或泛化受控，未公开同预算验证或可回放的历史真实站点状态；按具体增量不足排除。不采平台保护绕行、自动化外部站点操作或相关细节。 |
| SRC-SAKANA-AI | [Blog](https://sakana.ai/blog/) 原时字段 `2026-03-26` → `2026-04-02T00:00:00+09:00` → `2026-04-07`；[组织入口](https://github.com/SakanaAI) 可见仓库只供事件确认 | [Marlin Beta 正文](https://sakana.ai/marlin-beta/)明载 `April 02, 2026`，页面面向当地站历，索引字段为文章日期字段（不按时分迁日）。复用 AB-MCTS 与既有研究工作流，长运行/出样例/使用反馈未提供新的可审搜索调度或同成本对照，不纳入。组织页不证明未列出的历史代码事件。 |
| SRC-RECURSIVE | [Recent Stories](https://www.recursive.com/) 和官方摘录，早期可见日期 `2026-05-13`／`2026-05-14` | 最早可见记录晚于本窗；不能由现站主页断言机构或公开研究入口本窗一定尚不存在。 |
| SRC-MIND-LAB | [官方 Updates](https://www.mindlab.im/updates)，卡片 `2026-03-24` → `2026-04-03` → `2026-04-20` | 首次检查[旧域原链接](https://macaron.im/updates/openclaw-skill-security-intent-capability-behavior-consistency-framework) GET 404。后从当前官方目录定位[同名带公开字段的作者正文](https://www.mindlab.im/updates/openclaw-skill-security-intent-capability-behavior-consistency-framework)，`Publish 04.03.2026`，核 §§2–4 的权限、执行观察与送审阈值，只重开本项。未读取原始样本或操作性演示。 |
| SRC-SAND-AI | [组织](https://github.com/SandAI-org)、[MAGI-1 releases](https://github.com/SandAI-org/MAGI-1/releases)、[MagiAttention releases](https://github.com/SandAI-org/MagiAttention/releases) | MAGI-1 Releases API 可读返回空数组，只限发行列表；MagiAttention 快照日期 `v1.1.0` `2026-02-28T06:55:52Z` → `v1.1.1` `2026-05-21T04:11:06Z`。不遍历未触发的一般 PR 或把组织主页当历史 release。 |
| SRC-EVERMIND | [EverMind](https://evermind.ai/) 带日公开研究目录 | `2026-03-18` → `2026-04-13` 跨窗，无窗内研究行；日期级字段保站历。 |
| SRC-METR | [Research](https://metr.org/research/)、[Notes](https://metr.org/notes/)、[Blog](https://metr.org/blog/) | 研究页可见 02-24～04-10；Notes 03-20 → 04-01 → 04-21，故不能用 Research 单栏宣布无当窗研究。[04-01 作者 Note](https://metr.org/blog/2026-04-01-fine-tuning-cot-controllability/) 只采用有限度的可观察代理漂移，非监测规避配方。 |

## 发行原字段与停止位置

| 来源 | 带日期的原件切片 | 当窗处理 |
| --- | --- | --- |
| SRC-PYTORCH | [Releases](https://github.com/pytorch/pytorch/releases)，第 1 页 `v2.11.0` `2026-03-23T18:38:28Z` → `v2.12.0` `2026-05-13T17:38:06Z` | 稳定 release 已跨窗；预发行和包上传如无新语义线索不构成另查。 |
| SRC-MEGATRON-LM | [Releases 第 2 页](https://github.com/NVIDIA/Megatron-LM/releases?page=2)，`core_v0.16.1` `2026-03-20T21:24:09Z` → `core_v0.17.0` `2026-04-16T19:59:42Z` | 无本窗的 release；不扩 repo PR。 |
| SRC-DEEPSPEED | [Releases 第 2 页](https://github.com/deepspeedai/DeepSpeed/releases?page=2)，`v0.18.8` `2026-03-13T18:48:54Z`、`v0.18.9` `2026-03-30T16:42:21Z`、`v0.19.0` `2026-05-06T21:47:04Z` | v0.18.9 归 03-31 BJT。tag 提交时间 `2026-03-30 16:40:53 UTC` 未作发布日期。 |
| SRC-VERL | [Releases](https://github.com/verl-project/verl/releases)，`v0.7.1` `2026-03-16T03:18:38Z` → `v0.8.0` `2026-06-01T11:24:51Z` | 无当窗正式发行，不查 ordinary PR。 |
| SRC-VLLM | [Releases 第 3 页](https://github.com/vllm-project/vllm/releases?page=3)，`v0.18.0` `2026-03-20T21:31:36Z`、`v0.18.1` `2026-03-31T00:53:26Z`、`v0.19.0` `2026-04-03T02:19:12Z`、`v0.19.1` `2026-04-18T05:44:42Z` | 两个当窗事件同家族，分别审窄 scope，不合并日期或浮到 0.19.1。 |
| SRC-SGLANG | [Releases 第 2 页](https://github.com/sgl-project/sglang/releases?page=2)，`v0.5.10rc0` `2026-03-28T05:58:32Z` → `v0.5.10` `2026-04-06T04:42:12Z` | 两头窗外。已有旧 Kernel-Smith merge 不等新 release，不重审。 |
| SRC-TRITON-LANGUAGE | [Releases](https://github.com/triton-lang/triton/releases)；精确 tag API `v3.6.0` `2026-01-21T23:27:22Z` → `v3.7.0` `2026-05-07T22:19:06Z` | 语言/runtime 项目；不是 NVIDIA Triton Server。无本窗 GitHub release 行。 |
| SRC-FLASHINFER | [Releases](https://github.com/flashinfer-ai/flashinfer/releases)，精确 [v0.6.7](https://api.github.com/repos/flashinfer-ai/flashinfer/releases/tags/v0.6.7) `2026-03-25T04:25:39Z` → [v0.6.8](https://api.github.com/repos/flashinfer-ai/flashinfer/releases/tags/v0.6.8) `2026-04-16T00:32:01Z`；[PyPI JSON](https://pypi.org/pypi/flashinfer-python/json)各版可见文件最早 upload `0.6.7.post1=2026-04-03T09:28:25.477389Z`、`post2=2026-04-04T07:10:22.712580Z`、`post3=2026-04-06T01:42:58.408617Z`。 | 两个包发布在本窗，一个在下一窗；把包发布与标签 source commit `d6129c7ab41e2e2427e6fbf6d3d8001e5b0d5449` 和 `49e2c92c35f7dec3d1e69731486fc5da2a17637f` 分开，不据后者日期推 wheel 已可公开下载。精确审两个 tag 的受影响代码，非所有夜包或 PyPI 算子包。 |
| SRC-NCCL | [Releases 第 2 页](https://github.com/NVIDIA/nccl/releases?page=2)，`v2.29.7-1` `2026-02-27T20:38:14Z` → `v2.30.3-1` `2026-04-15T03:03:54Z` | 未用 tags 时间倒推出 release，窗内无正式行。 |
| SRC-HF-TRANSFORMERS | [GitHub Releases API](https://api.github.com/repos/huggingface/transformers/releases?per_page=65)，`v5.4.0` `2026-03-27T00:33:02Z` → `v5.5.0` `2026-04-02T16:15:33Z` → `v5.5.1` `2026-04-09T05:53:03Z` | v5.5.0 归 04-03 BJT。仅官方 GitHub release 与自身 cache 变更原件；不打开已受限 HF 条目或推荐流。 |
| SRC-KSERVE | [Releases 第 2 页](https://github.com/kserve/kserve/releases?page=2)，`v0.17.0` `2026-03-13T23:12:37Z` → `v0.18.0-rc0` `2026-04-20T15:31:27Z` | 跨窗，无本窗发行项。 |
| SRC-RAY | [Releases 第 2 页](https://github.com/ray-project/ray/releases?page=2)，`ray-2.54.1` `2026-03-25T23:37:39Z` → `ray-2.55.0` `2026-04-15T20:34:27Z` | 跨窗，无本窗发行项。 |
| SRC-MCP | [Releases](https://github.com/modelcontextprotocol/modelcontextprotocol/releases)，`2025-11-25` `2025-11-25T21:17:42Z` → `2026-07-28-RC` `2026-05-29T12:51:22Z` | 规范已存在但无当窗发布；不替开发 SDK 或厂商 adapter 全部历史。 |
| SRC-TENSORRT-LLM | 原周报点名 Infra 差额且有 [v1.3.0rc10](https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v1.3.0rc10)：`published_at=2026-03-31T10:02:15Z`、`prerelease=true`，前后 `rc9` `2026-03-24T17:08:27Z`／`rc11` `2026-04-09T12:57:17Z` | 实际变化触发；保留 RC 身份，不把 `stable` 当唯一有语义的发布。 |

只对具体关注点恢复原件：tag 下代码与直接关联 PR，不以 PR merge 日替 release 日。没有跑 benchmark、训练或服务，也没有声称复现。上表对动态入口写明的历史缺段，不能支撑零命中。

## 实际触发的补证

- [MLCommons 04-01 结果公告](https://mlcommons.org/2026/04/mlperf-inference-v6-0-results/)使用显示公开日期 `April 1, 2026`，不以日志文件或结果集提交的时间代替。取官方 `inference_results_v6.0` 快照 `4d3916ac9cf474b679cdfcf492d43a0559418ad1`，只读同一 Closed NVIDIA 提交的系统 JSON／性能与准确性两支；`accuracy.txt` 尾部 `num-samples=4388`，Performance `Scenario=Server` 而路径是 `Interactive`、实际 `ttft_latency=1500000000 ns` 与 `tpot_latency=15000000 ns`。这一文件在仓库历史可见的 Git committer 日期早于公告，不单独等同公开日期。[03-24 规则说明](https://mlcommons.org/2026/03/mlperf-inference-gpt-oss/)不重复评分；结果采用边界见正文。
- [TensorRT-LLM rc10](https://api.github.com/repos/NVIDIA/TensorRT-LLM/releases/tags/v1.3.0rc10)因原档具名 Infra 历史差额且 API 直接列 breaking default，在 `#12366` 检查发布变化、绑定/Runner 与测试；未扩其它按需软件或会议。Tech note `#12514` 只用于区分温度与归一配置，不把发布前外部文档或后版行为回填成通用合同。
- 原具名 Google 行为对齐与 GLM 上市/技术报告只核去重关系，见 Daily brief 与冻结档。原 04-05 推荐流窗外；04-04 读本地已验的 04-05 Daily，旧 `Backdoor Attacks on Decentralised Post-Training` 不具可用可定日原始身份/防御证据；`Cactus` 按旧 04-05 窗外保持。没有建立新一轮宽学术索引任务。
