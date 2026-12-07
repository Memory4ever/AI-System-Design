# W12 · 周频原件、停止范围和代表性排除

2026-11-22（北京时间）实际检查。仅使用 03-15～03-21 BJT 的技术主题。GitHub release 日期取原 HTML 同一 `section[data-release-anchor]` 的 `relative-time.no-wrap[datetime]` 字段；只恢复目标 release 及其必要实现，不把 PR、tag commit 或 artifact 创建时刻当正式公开时刻。机构原文只给日期时保留原粒度。

| 来源 | 入口、日期邻接和筛选停止 |
| --- | --- |
| SRC-MISTRAL | [News](https://mistral.ai/news/) 03-23 Voxtral TTS → 03-17 Forge → 03-16 Small 4、NVIDIA 合作与 Leanstral → 03-11 Rails case；核 [版本 Changelog](https://docs.mistral.ai/resources/changelogs) 对应 03-16 两个模型。读 [Forge 核心](https://mistral.ai/news/forge/)的训练阶段与定制说明：有 pre/post/RL 流程，没有新训练机制、可核调度、质量对照或新的隔离验收，不入选；NVIDIA 联盟是承诺/伙伴，不把计划当新设计。 |
| SRC-AI2 | [Latest 28–36](https://allenai.org/research?o=27)：03-24 MolmoWeb → 03-18 MolmoPoint → 03-11 MolmoBot → 03-05 Olmo Hybrid；[Papers](https://allenai.org/papers)只用来交叉恢复同名原件，不把论文入口当完整日序。作者 03-18 发布不同于后来 arXiv `2603.28069v1`，两者体量冲突见正文。 |
| SRC-BLACK-FOREST-LABS | [Research](https://bfl.ai/research) 2026-09-22 → 03-03 Self-Supervised Flow → 2025-11-25 Latent Space，跨界停；[Blog](https://bfl.ai/blog) 可见列表另有分页，首屏只到 06-03，不转成对未读旧页的覆盖结论。 |
| SRC-PHYSICAL-INTELLIGENCE | 沿用停止，不触达、重试、替代或委派；没有可授本窗正面覆盖的原件。 |
| SRC-WORLD-LABS | [Research & Insights](https://worldlabs.ai/blog) 技术页 04-14 Streaming 3DGS → 03-03 3D as code → 01-21 World API；News 02-18 融资与晚于本窗的条目分开。 |
| SRC-SSI | [Updates](https://ssi.inc/updates) 2026-07-26 → 2025-07-03 → 2024-09-04 三项，公开目录跨界；非内部研发推断。 |
| SRC-REFLECTION-AI | [独立注册 Blog](https://reflection.ai/blog) 2026-10-05 → 2025-08-09 的相邻可见段跨窗；不访问 Newsroom，不以 Blog 授其覆盖。 |
| SRC-AMI-LABS | [Updates](https://amilabs.xyz/updates) 正文只列 03-10 official launch；原 HTML 的 03-16 18:36:01Z 是 Webflow “Last Published”页面构建记号，不是新研究事件。 |
| SRC-THINKING-MACHINES | [Connectionism](https://thinkingmachines.ai/blog/) May 11 2026 → Oct 27 2025；从机构菜单实际补其 [News](https://thinkingmachines.ai/news/) 03-19 Mantic guest technical post，毗邻 03-10 partnership（主要训练服务承诺，不转为性能证据）。 |
| SRC-PRIME-INTELLECT | [Blog](https://www.primeintellect.ai/blog) 03-30 Browserbase → [03-16 NVIDIA 合作](https://www.primeintellect.ai/blog/nvidia-collaboration) → 02-10 Lab；读技术方向与独立的 “Sandboxes on NVIDIA Vera CPUs”。路线和集成不作为机制证明；SMT 同设备对照、跨平台不对称比较及内存压力代理分账，只保实际证据。 |
| SRC-SAKANA-AI | [Blog](https://sakana.ai/blog/) 03-23 → 03-19 银行 Agent 访谈 → 03-13 项目合作；03-19 [核心](https://sakana.ai/mufg-ai-lending-interview/)是机构应用的开发记录，没有独立新训练、路由或控制机制的可核合同，不能凭场景入选。原刊日本日期，原 HTML 为 `2026-03-19T00:00:00+09:00`，落窗不受转换影响。 |
| SRC-RECURSIVE | 主页的 Recent Stories → [Updates](https://recursive.com/updates)，首段原技术 06-11 First Steps，之前最早可见 May 13/14 为出潜报道；只限公共源，未假定研发在何日起。 |
| SRC-MIND-LAB | [Updates](https://www.mindlab.im/updates) 03-24 Triquetra → 03-16 MindClaw → 02-28 Context Learning，并以 [Publications](https://www.mindlab.im/publications) 具名核对；[MindClaw](https://www.mindlab.im/updates/mindclaw-fine-tuning-openclaw-for-personalized-long-term-memory) §§Agent/Infrastructure/LoRA 用同周原 MetaClaw 采集/skill loop 与 MinT 承担参数服务，本条无独立训练或持续效果对照；仅证封装分工，不扩大候选/不打开 HF 目录。 |
| SRC-SAND-AI | [MagiAttention releases](https://github.com/SandAI-org/MagiAttention/releases) 第 1 页 10 项，v1.1.0 `02-28T06:55:52Z` → v1.1.1 `05-21T04:11:06Z`；[MAGI-1 Releases](https://github.com/SandAI-org/MAGI-1/releases) 有缓存缺段，旧快照未显示对应版本但不能补成历史覆盖。 |
| SRC-EVERMIND | [Blog](https://evermind.ai/blogs) 04-17 mRAG/自演进 → 03-18 MSA → 01-05 EverOS。博客原 datetime `2026-03-18T00:00:00.000Z`；[软件第 3 页](https://github.com/EverMind-AI/EverOS/releases?page=3) 第一版本 06-06，MSA 是独立论文家族，非 EverOS 软件 release。 |
| SRC-METR | [Research](https://metr.org/research/) 04-10 MirrorCode → 02-24；[Notes](https://metr.org/notes/) 04-01 → 03-20 fit sensitivity → 03-19 tabletop → 03-10；[Updates](https://metr.org/blog/) 03-26 → 03-12。03-19 桌面推演由 3 名研究者、主持人及设定能力组成，不是实测 Agent 或生产率，不能作为量化证据；03-20 是另一项实际拟合分析。 |
| SRC-PYTORCH | [第 1 页](https://github.com/pytorch/pytorch/releases) 10 项，v2.10.0 `01-21T17:05:16Z` → v2.11.0 `03-23T18:38:28Z`；无窗内正式发布，不将缓存中的更新 wheel 私派为新 core release。 |
| SRC-MEGATRON-LM | [第 2 页](https://github.com/NVIDIA/Megatron-LM/releases?page=2) 10 项，core v0.16.0 `02-26T04:17:50Z` → v0.16.1 `03-20T21:24:09Z` → v0.17.0 `04-16T19:59:42Z`；读 release、#3544（非均匀 PP）、#3628（persistent checkpoint worker GC）边界。 |
| SRC-DEEPSPEED | [第 2 页](https://github.com/deepspeedai/DeepSpeed/releases?page=2) 10 项，v0.18.8 `03-13T18:48:54Z`（03-14 BJT）→ v0.18.9 `03-30T16:42:21Z`（03-31 BJT），跨窗。 |
| SRC-VERL | [第 1 页](https://github.com/verl-project/verl/releases) 10 项，v0.7.0 `01-05T10:17:48Z` → v0.7.1 `03-16T03:18:38Z`，只查正式版及 `#5487` 必要 change note。 |
| SRC-VLLM | [第 3 页](https://github.com/vllm-project/vllm/releases?page=3) 10 项，v0.17.1 `03-11T10:24:34Z` → v0.18.0 `03-20T21:31:36Z` → v0.18.1 `03-31T00:53:26Z`。读正式已知问题、Highlight 及 tag 的 CPU reuse gate，实现不依赖未回取 #35342 页面。旧 experts offload PR 不等 KV 正式 release。 |
| SRC-SGLANG | [第 2 页](https://github.com/sgl-project/sglang/releases?page=2) 10 项 v0.5.9 `02-24T01:14:21Z` → v0.5.10rc0 `03-28T05:58:32Z`，gateway 邻接第 3 页 `01-09T06:18:26Z`；verl 依赖不是 SGLang 新 release。 |
| SRC-TRITON-LANGUAGE | [第 1 页](https://github.com/triton-lang/triton/releases) 8 项，3.6.0 `01-21T23:27:22Z` → 3.7.0 `05-07T22:19:06Z`；不是 NVIDIA Triton serving。 |
| SRC-FLASHINFER | [PyPI 稳定历史](https://pypi.org/project/flashinfer-python/#history) 0.6.6 03-11 → 0.6.7 03-25；vLLM 0.18.0 消费 0.6.6，并非新 FlashInfer release。GitHub 常规首几页为后期 nightly，不足给本窗历史 nightly 完整性。 |
| SRC-NCCL | [第 2 页](https://github.com/NVIDIA/nccl/releases?page=2) 8 项，v2.29.7-1 `02-27T20:38:14Z` → v2.30.3-1 `04-15T03:03:54Z`；只声明可核 release 断面。 |
| SRC-HF-TRANSFORMERS | [第 5 页](https://github.com/huggingface/transformers/releases?page=5) v5.3.0 `03-04T17:42:16Z` → [第 4 页](https://github.com/huggingface/transformers/releases?page=4) 末项 v5.4.0 `03-27T00:33:02Z`；正式 GitHub 版本，非被拒 HF Papers 请求。 |
| SRC-KSERVE | [第 2 页](https://github.com/kserve/kserve/releases?page=2) v0.17.0 `03-13T23:12:37Z` 为 03-14 BJT，之后 v0.18.0-rc0 `04-16T19:32:26Z`；已有 W11 匹配，不搬旧日期。 |
| SRC-RAY | [第 2 页](https://github.com/ray-project/ray/releases?page=2) 10 项，2.54.0 `02-18T23:44:44Z` → 2.54.1 `03-25T23:37:39Z`，跨窗。 |
| SRC-MCP | [第 1 页](https://github.com/modelcontextprotocol/modelcontextprotocol/releases) 规范 2025-11-25 `2025-11-25T21:17:42Z` → 2026-07-28-RC `2026-05-29T12:51:22Z`，不把 SDK/非发布草案算协议更新。 |
| SRC-KUBEFLOW／Dynamo／vLLM 开放 PR | 定点复用旧档 [Kubeflow Trainer v2.2/SDK/Distribution](LEGACY_ARCHIVE.md#full-source-review)、Dynamo 1.0.1/开发版及专家卸载开放 PR 已确认的身份；3 月 22 日 Distribution 旧行保在原档，不能计新窗。 |
| NVIDIA OpenShell／NemoClaw | Prime Intellect 03-16 原文直接点名触发。仅联读 NVIDIA [NemoClaw 公告](https://nvidianews.nvidia.com/news/nvidia-announces-nemoclaw)和同日 [OpenShell “How NVIDIA built OpenShell”](https://developer.nvidia.com/blog/run-autonomous-self-evolving-agents-more-safely-with-nvidia-openshell/)；两个来源一族，只取作者公开的防御性权限分工，不扫其它 GTC 项、晚版控制实现或安全操作。 |
| Kubernetes SIG Apps Agent Sandbox | [03-20 博客](https://kubernetes.io/blog/2026/03/20/running-agents-on-kubernetes-with-agent-sandbox/)是具名缺口。正式 release 仅查公开索引排序：v0.2.1 `03-14T00:17:10Z`、v0.3.10 `04-08T17:22:10Z`、v0.4.3 `04-28T21:32:52Z`。不能将 0.4.3 后来的 volume template、TTL、adoption 修复倒填。 |

## 定点日期与相邻事件

- [MSA 作者技术说明](https://evermind.ai/blogs/breaking-the-100m-token-limit-msa-architecture-achieves-efficient-end-to-end-long-term-memory-for-llms)网页日期 03-18；链接的 [Zenodo 官方 API](https://zenodo.org/api/records/19103670) `metadata.publication_date=2026-03-19`、`created=2026-03-19T02:22:35.368542+00:00`，[对应 DOI](https://api.datacite.org/dois/10.5281/zenodo.19103670) `findable`、`registered=2026-03-19T02:22:36.000Z`。实际下载 API 原件中 551370 字节 PDF，MD5 `3dbb01a6de46e9ef190e990d93bc4b20` 与登记匹配，20 页。较晚 [arXiv v1](https://arxiv.org/html/2603.23516v1)同命题可辅助定位，不用其 03-06 提交日替代公开日期；[arXiv DOI](https://api.datacite.org/dois/10.48550/arxiv.2603.23516) 03-26 登记也不是原作者技术稿的日期。定点回收 [03-10 Daily 的同一请求](../../../03/10/README.md#5-缺口与下一步)，不修改它。
- 对 W13 旧档送回 W12 的三个身份，读 arXiv exact v1 history 和 DataCite 同 DOI。S 指 `Submitted`，R 指 arXiv 登记方 `arxiv.content` 的 `findable/registered`，均为 UTC。FIPO [v1](https://arxiv.org/abs/2603.19835v1) S 03-20T10:24:50Z／[R](https://api.datacite.org/dois/10.48550/arxiv.2603.19835) 03-23T02:00:25Z；以周五提交／周日 EDT 20:00 最早公告推 03-23T00:00Z，在同一 BJT 日期，可确认 03-23 W13。Sommelier [v1](https://arxiv.org/abs/2603.25750v1) S 03-20T09:10:43Z／[R](https://api.datacite.org/dois/10.48550/arxiv.2603.25750) 03-30T01:44:44Z。SEAR [v1](https://arxiv.org/abs/2603.26728v1) S 03-20T04:51:35Z／[R](https://api.datacite.org/dois/10.48550/arxiv.2603.26728) 03-31T03:03:59Z；后二者普通公告下界同为 03-23 BJT，区间跨日，不伪定 03-30 或 03-31 真正公告；完整题摘/有限标题检未找到较早独立作者稿。以后只在取得具名当期作者首次正文或公告原件时定点重开。
- 窗外有真实档案而不重开：KServe v0.17.0（W11）；FlashInfer 0.6.7 和 PyTorch v2.11.0（W13）；Kubeflow Distribution 旧 03-22 仍按旧稿引用，不算本轮事件。SAST、MoDA 等旧候选日期不改，新证与旧时段分别记录。未发生相关会议/协议发布线索，不打开 OpenReview/HF 作为常规盘点，不开全 arXiv 修订、Release PR 或每日日源。
