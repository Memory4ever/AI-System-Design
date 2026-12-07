# W13 · 入口、原件与筛选停点

检查于 2026-11-22 北京时间。只处理本轮 03-22～03-28 的周频切片、已触发入口和明确具名差额。[日频原材料](./DAILY_REUSE.md)直接复用，[旧周报原材料](./LEGACY_ARCHIVE.md)另保留。GitHub 采用 release 的 `released` 字段，以 UTC 原值转日；不以 PR 合并、tag commit、asset 上传或推荐时点替代。官方只给日期的不补造时刻。检查有限目录不等于全站无遗漏。

## 29 个周频来源

| ID | 实际入口、范围与停止位置 |
| --- | --- |
| SRC-MISTRAL | [News](https://mistral.ai/news/) 03-31 Spaces → 03-23 Voxtral TTS → 03-17 Forge；[Changelog](https://docs.mistral.ai/resources/changelogs)对应模型 `voxtral-tts-2603`。同一模型事件，读技术原文 Architecture、Streaming、comparative study。 |
| SRC-AI2 | [Papers](https://allenai.org/papers) 自述精选，Year / Tags 而非历史日序；定点读 [Latest o=27](https://allenai.org/research?o=27) 04-07 WildDet3D → [MolmoWeb](https://allenai.org/blog/molmoweb) 03-24 → [MolmoPoint](https://allenai.org/blog/molmopoint) 03-18，以及 [MolmoBot](https://allenai.org/blog/molmobot-robot-manipulation) 03-27 作者更新。后者是 03-11 家族的新公开 artifact，首次开放训练/评测、轨迹数据和 procedural engine，不新增策略或部署结论，不重复评分；未跑代码。Papers 目标主题的连续目录仍不由精选和文章替代。 |
| SRC-BLACK-FOREST-LABS | [Research](https://bfl.ai/research) 可见四张技术卡；03-03 Self-Flow 至 09-22 FLUX 3 Action 跨窗，停止；不扩商业发布流或模型仓变更。 |
| SRC-PHYSICAL-INTELLIGENCE | 明确停止沿用；未查、未重试、未转交、未走等价入口。 |
| SRC-WORLD-LABS | [Research & Insights](https://www.worldlabs.ai/blog) 技术流 04-14 Spark LOD → 03-03 3D as code → 01-21 World API，窗内无可见项。 |
| SRC-SSI | [Updates](https://ssi.inc/updates) 原件可见三日期：2026-07 → 2025-07 → 2024-09，夹窗；不由经营公告反推未公开研究。 |
| SRC-REFLECTION-AI | [注册 Blog](https://reflection.ai/blog) 技术日期邻段 2026-10-05 Beam → 2025-08-09 Building Frontier Open Intelligence；只证明 Blog 当前公开切片。Newsroom 明确停止，不用 Blog 冒充该入口。 |
| SRC-AMI-LABS | [Updates](https://amilabs.xyz/updates) 现有列表只展示 03-10 Official launch，组织当时已存在；只记可见段，不倒填个人研究或把非完整目录宣称无遗漏。 |
| SRC-THINKING-MACHINES | [Connectionism](https://thinkingmachines.ai/blog/) 可见研究卡 05-11 Interaction Models → 2025-10-27 On-Policy Distillation，停止于前一条。 |
| SRC-PRIME-INTELLECT | [Blog](https://www.primeintellect.ai/blog) 03-30 Browserbase → 03-16 NVIDIA 合作；只查技术公开流，不扩普通仓库提交。 |
| SRC-SAKANA-AI | [Blog](https://sakana.ai/blog/) 04-02 Marlin → 03-26 Nature → 03-24 Namazu → 03-23 转载 → 03-19 银行业务。03-24 [Namazu α](https://sakana.ai/namazu-alpha/) 核三基座、厂商专有后训练数据与三类评价：缺可区分配方或泛化的对照，地域适配结果不建立长期新机制。Nature 文章为暂缓科学应用与既有论文发表事件；03-23 转载无可用当窗机制证据。 |
| SRC-RECURSIVE | [Recent Stories / Updates](https://recursive.com/updates) 可见最早模型/GPU 技术稿 06-11，较早报道 05-13 也在窗外；不从随后回忆推定公开。 |
| SRC-MIND-LAB | [Updates](https://www.mindlab.im/updates) 04-03 → 03-24 Triquetra → 03-16 MindClaw，查 Triquetra exact 公告正文；精选 Publications 不当作全日期索引，未重走既有拒绝的 HF 定点访问。 |
| SRC-SAND-AI | [MagiAttention Releases](https://github.com/SandAI-org/MagiAttention/releases) v1.1.1 `05-21T04:11:06Z` → v1.1.0 `02-28T06:55:52Z`；[MAGI-1 Releases](https://github.com/SandAI-org/MAGI-1/releases) 无发行卡；不把仓库 tag/普通提交当公告。 |
| SRC-EVERMIND | [Blog](https://evermind.ai/blogs) 04-17 mRAG → 03-18 MSA → 01-05 EverOS；[EverOS Releases p3](https://github.com/EverMind-AI/EverOS/releases?page=3) 最早可见正式软件 v1.0.0 `06-06T05:50:36Z`。研究和软件版本独立。 |
| SRC-METR | [Research](https://metr.org/research/) 04-10 MirrorCode → 02-24 实验重设计，[Notes](https://metr.org/notes/) 04-01 CoT 可控性 → 03-20 Time Horizon 方法，[Updates](https://metr.org/blog/) 05-08 → 03-26 Anthropic 监控 → 03-12；只取 03-26 发布的非操作性、防御范围，URL 日不是发布日期，May addendum 另分时点，不恢复未公开攻击原件。 |
| SRC-PYTORCH | [Releases p1](https://github.com/pytorch/pytorch/releases) v2.12.0 `05-13T17:38:06Z` → v2.11.0 `03-23T18:38:28Z` → v2.10.0 `01-21T17:05:16Z`；[官方工程流相邻段](https://pytorch.org/blog/page/6/) 确认 Release Blog 03-23、Flight Recorder 与 TorchTitan recipe 03-25，均旧档同家族。旧 v2.11 值仍冻结，当前 timestamp 转换仅证明落新窗、不重记该家族。 |
| SRC-MEGATRON-LM | [Releases p2](https://github.com/NVIDIA/Megatron-LM/releases?page=2) 26.04-alpha.rc1 `04-23T08:22:11Z`、core_v0.17.0 `04-16T19:59:42Z` → core_v0.16.1 `03-20T21:24:09Z`；未在窗内见正式或 RC 卡。 |
| SRC-DEEPSPEED | [Releases p2](https://github.com/deepspeedai/DeepSpeed/releases?page=2) v0.18.9 `03-30T16:42:21Z` → v0.18.8 `03-13T18:48:54Z`。 |
| SRC-VERL | [Releases p1](https://github.com/verl-project/verl/releases) v0.8.0 `06-01T11:24:51Z` → v0.7.1 `03-16T03:18:38Z`；未以普通提交扩大范围。 |
| SRC-VLLM | [Releases p3](https://github.com/vllm-project/vllm/releases?page=3) v0.18.1 `03-31T00:53:26Z` → v0.18.0 `03-20T21:31:36Z`，稳定 release 不在本窗；保留旧 [#38006](https://github.com/vllm-project/vllm/issues/38006)/[#38476](https://github.com/vllm-project/vllm/pull/38476) 家族和 [#38256](https://github.com/vllm-project/vllm/issues/38256) 的跨周后续边界，不重审普通 PR。 |
| SRC-SGLANG | [Releases p2](https://github.com/sgl-project/sglang/releases?page=2) v0.5.10 `04-06T04:42:12Z` → v0.5.10rc0 `03-28T05:58:32Z` → v0.5.9 `02-24T01:14:21Z`。核 RC0 默认 graph 及 exact tag guard，未把同 RC 内普通模型接入逐 PR 审；[Gateway 独立发行](https://github.com/sgl-project/sglang/releases?page=3) v0.3.1 `01-09T06:18:26Z` 属不同制品，不计 engine 发行。 |
| SRC-TRITON-LANGUAGE | [Releases p1](https://github.com/triton-lang/triton/releases) v3.7.0 `05-07T22:19:06Z` → v3.6.0 `01-21T23:27:22Z`，不是 Triton Inference Server。 |
| SRC-FLASHINFER | 官方稳定 tag 邻界 [0.6.8](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.6.8) 04-16 → [0.6.7](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.6.7) `03-25T04:25:39Z` → [0.6.6](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.6.6) `03-11T01:28:43Z`。只核影响正确性和后端资格的具名 delta；不扩 nightly、不由 tag 规模推整库收益。 |
| SRC-NCCL | [Releases p2](https://github.com/NVIDIA/nccl/releases?page=2) v2.30.3-1 `04-15T03:03:54Z` → v2.29.7-1 `02-27T20:38:14Z`；与 PyTorch 工程文章分开，不把记录器当 NCCL release。 |
| SRC-HF-TRANSFORMERS | [Releases p4](https://github.com/huggingface/transformers/releases?page=4) v5.5.0 `04-02T16:15:33Z` → v5.4.0 `03-27T00:33:02Z` → v5.3.0 `03-04T17:42:16Z`。核具名 generation 迁移，GitHub 注册软件入口不替代也不尝试受限的 HF Papers／其他 HF 停点。 |
| SRC-KSERVE | [Releases p2](https://github.com/kserve/kserve/releases?page=2) v0.18.0-rc0 `04-20T15:31:27Z` → v0.17.0 `03-13T23:12:37Z`，无当窗 tag 事件。 |
| SRC-RAY | [Releases p2](https://github.com/ray-project/ray/releases?page=2) ray-2.55.0 `04-15T20:34:27Z` → ray-2.54.1 `03-25T23:37:39Z` → ray-2.54.0 `02-18T23:44:44Z`；核 #61895 说明、默认 detector list 与修改的测试。 |
| SRC-MCP | [规范 Releases p1](https://github.com/modelcontextprotocol/modelcontextprotocol/releases) 2026-07-28-RC `05-29T12:51:22Z` → 2025-11-25 `2025-11-25T21:17:42Z`；非各语言 SDK 和桥接项目。 |

## 按需与有界排除

- **MLCommons**：当窗 03-24 [Task Force 的直接公开说明](https://mlcommons.org/2026/03/mlperf-inference-gpt-oss/)触发具体 suite 规则；只读 GPT-OSS Accuracy / Performance / Compliance 与 DeepSeek-R1 Interactive 条款，核官方 [TEST07](https://github.com/mlcommons/inference/tree/master/compliance/TEST07)、[TEST09](https://github.com/mlcommons/inference/tree/master/compliance/TEST09) 定义。这里的日期是该技术公开说明，不声称精确规则版本在当日才首次发布；04-01 结果公告另立时间，不采用就绪成绩。
- **TorchTitan、DeepEP**：旧 [官方 PyTorch 工程流](https://pytorch.org/blog/page/6/) 确认 03-25 的已归一化 MXFP8＋DeepEP family，复用其旧正文／合入 recipe 对应关系和边界；不将 TorchTitan、DeepEP 另计两个家族，不扫描普通 PR 或仓库全年历史。
- **FIPO 日级具名缺口**：由 [W12 有界回查](../../2026-W12/_sources/WEEKLY_SCAN.md#定点日期与相邻事件)确认 03-23 BJT arXiv 公告。精确 ID 和题名在本周七份日报与相关日期原处理记录未得有效同家族处置；旧周档只写 03-20 provisional 并转出，不在旧评分表。本次读 v1 核心和评价、必要附录和 v2 公告的改链说明，不改冻结记录、不比较完整版本历史、不扩 arXiv 检索。
- **Ai2 MolmoBot**：03-27 更新提供原家族的新取得条件，不把公开训练、数据或 benchmark 制品当成新政策或更多实机验证；不以稍后日期搬移 03-11。MolmoWeb 则是 W13 冻结项；后补全文与完整代码不等于 03-24 均已交付。
- **拒绝／窗外**：不重新访问 ClawKeeper 的原明确受限正文、既有受限 HF、OpenReview 或 OpenAlex 精确查询；不由原档不可访问推“本周无遗漏”。W13 不是日期校正委托；不以 03-29 冻结条目制造新窗补查，不扩官方资料无具体增量时的更早论文、训练 code 或 benchmark。
