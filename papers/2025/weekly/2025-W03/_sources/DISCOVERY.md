# 2025-W03 来源与准入记录

检查：2026-12-08 09:33～09:49 +0800。ISO 汇编日 2025-01-19（周日），源窗为北京时间 2025-01-12～2025-01-18（UTC 左闭右开 2025-01-11T16:00:00Z 至 2025-01-18T16:00:00Z）。仅 W03；校准不等最终验收。

## 日级复用与旧稿隔离

| 源窗日 | 日报（§2/§4/§5/§6） | 原件 |
| --- | --- | --- |
| 01-12 | [01-13 Daily](../../../01/13/README.md)，完成、通过 | [发现](../../../01/_sources/daily-20250113/DISCOVERY.md) |
| 01-13 | [01-14 Daily](../../../01/14/README.md)，完成、通过 | [发现](../../../01/_sources/daily-20250114/DISCOVERY.md)；[日期与榜位](../../../01/_sources/daily-20250114/ARXIV_DATES.md) |
| 01-14 | [01-15 Daily](../../../01/15/README.md)，完成、通过 | [发现](../../../01/_sources/daily-20250115/DISCOVERY.md) |
| 01-15 | [01-16 Daily](../../../01/16/README.md)，完成、通过 | [发现](../../../01/_sources/daily-20250116/DISCOVERY.md) |
| 01-16 | [01-17 Daily](../../../01/17/README.md)，完成、通过 | [发现](../../../01/_sources/daily-20250117/DISCOVERY.md) |
| 01-17 | [01-18 Daily](../../../01/18/README.md)，完成、通过 | [发现](../../../01/_sources/daily-20250118/DISCOVERY.md) |
| 01-18 | [01-19 Daily](../../../01/19/README.md)，完成、通过 | [发现](../../../01/_sources/daily-20250119/DISCOVERY.md) |

七份的窗口、V3、完成状态与独立通过逐份核对；逐份运行 validate_research.py --report 通过，只验证结构。十四个日源的实际覆盖以各自 §2 为准。日级终态外部保留不计为零结果；不重抓每日分类、机构全组或推荐全组。

Git 2040758 的 W03 README（blob c812b1ff06bba8dcfa04d9627cef317307b25730）是 01-13～01-19。旧 63 项分母、纳入、提交日期、评分和验收标签不继承。只定点回看 JAX（变更日志与性能边界须由当前原件确认）、FAST（定位正文，不继承日期）、PRESERVE/MiniMax-01（以有效 Daily exact-v1 为准）、ComplexFuncBench（论文落 01-20，工件仍待公开凭证）。不把旧 01-19 行移入当前窗口。

| 准入样本 | 判据 |
| --- | --- |
| [JAX 0.5.0](https://github.com/jax-ml/jax/releases/tag/jax-v0.5.0) | BJT 01-18。默认 Threefry 分片实现改变具体随机数和复现约束；首批拟入并触发深入，不推普适加速。 |
| [Transformer² 官方技术发布](https://sakana.ai/transformer-squared/) | 初拟单列官文。主执行者校准及 v1 定点回读均确认官文核心与同论文等价，不单列。精确论文 DOI 的公告最晚界早于该文且区间跨周窗，仍保留论文日期缺口；见[恢复记录](./RECOVERY.md)。 |
| [PRESERVE v1](../../../01/16/README.md#preserve-prefetching-model-weights-and-kv-cache-in-distributed-llm-serving) | Daily 已完成，公告为 01-15，不重列。旧稿的 01-14 及仅归 Weekly 说法不继承。 |
| BIOMEDICA（arXiv 2501.07171） | 旧稿线索，超出主线，排除；不提取生物双用机制、实现或数据。 |
| [Transformers v4.48.0](https://github.com/huggingface/transformers/releases/tag/v4.48.0) | published_at=2025-01-10T12:14:21Z，PyPI 首文件 2025-01-10T12:14:03.939802Z；窗外。 |
| [Codestral 25.01](https://mistral.ai/news/codestral-2501/) | 窗内发布；没有具体架构/tokenizer 变更及可归因的速度配置。官方 FIM 评价保留为发布背景，不收为机制。 |
| [FLUX Pro Finetuning API](https://bfl.ai/blog/25-01-16-finetuning) | 窗内；托管个性化入口与示例，不披露可验新训练机制或对照。 |
| [MCP GitHub Release 2024-11-05](https://github.com/modelcontextprotocol/modelcontextprotocol/releases/tag/2024-11-05) | 发布对象落窗，协议正文早发；[2024-11-25 原始开源公告](https://www.anthropic.com/news/model-context-protocol)已指向规范。发行只封装初始 revision，不计新协议。 |
| [SGLang 0.4.1.post6](https://github.com/sgl-project/sglang/releases/tag/v0.4.1.post6) | 01-15 tag/PyPI 真命中；[官方比较原件](https://github.com/sgl-project/sglang/compare/v0.4.1.post5...v0.4.1.post6.patch) 34 个 patch，token-in/token-out、E4M3 KV cache 与显存交接有实质变化。按一个发行家族补提准入；保留 TurboMind AWQ 在同区间 revert 的反例。 |
| [Ray 2.41.0](https://github.com/ray-project/ray/releases/tag/ray-2.41.0) | 01-15 19:47:23 UTC 位于签名验证面板；真正 released this 是 01-23 10:02:16Z，PyPI 日期也是 01-23；发行窗外。固定 PR 的初始 patch 日期在 2024-11，没证成新的本窗事件。 |

## 每周研究入口

| 来源 | 官方入口、边界和实际结果 |
| --- | --- |
| SRC-MISTRAL | [News 模型切片](https://mistral.ai/news/?search=AI+models)、[官方版本日志](https://docs.mistral.ai/resources/release-notes)：2024-11-18→01-13 Codestral→01-28（API）/01-30（模型）；News 另见 01-16 非研究发布。定点读 Codestral 正文和评价，见上。 |
| SRC-AI2 | [Papers](https://allenai.org/papers) 初始页为精选，不代表 2025-01。沿 [OLMo release notes](https://docs.allenai.org/release_notes/olmo-release-notes)、[Tülu](https://allenai.org/tulu) 与 [一月 newsletter](https://allenai.org/newsletters/2025-01-newsletter)补查。 [OLMo 2 v1](https://arxiv.org/abs/2501.00656v1) 的[精确 DOI](https://api.datacite.org/dois/10.48550/arxiv.2501.00656) registered=2025-01-03T03:41:17.000Z、findable，首公开上界窗外；newsletter 不新增正文。限日官方域开放训练/数据/基础模型补检未找到另一个确证，Papers 同期日切片未恢复。 |
| SRC-BLACK-FOREST-LABS | [Research](https://bfl.ai/research)、[Blog](https://bfl.ai/blog) 定点 FLUX 表示、生成、训练，回到 01-16 微调 API 原帖。所读目录不是同期快照，示例不是机制证据。 |
| SRC-PHYSICAL-INTELLIGENCE | [研究入口](https://www.pi.website/research)沿 π₀（2024-10-31）→ [FAST](https://www.pi.website/research/fast)（原页标 01-16）→ π₀/π₀-FAST 开源（02-04）；FAST 留作当窗日期恢复，不把后发权重提前。 |
| SRC-WORLD-LABS | [Research & Insights](https://www.worldlabs.ai/blog) 在 [Generating Worlds 2024-12-02](https://worldlabs.ai/blog/generating-worlds) 和 [Bigger Worlds 2025-09-16](https://worldlabs.ai/blog/bigger-better-worlds)间无相关条目；亦核 News 栏，范围限可见目录。 |
| SRC-SSI | [Updates](https://ssi.inc/updates) 的 2024-09-04、2025-07-03 相邻项夹窗，均机构消息，至 Back 停。 |
| SRC-REFLECTION-AI | [Blog](https://reflection.ai/blog) 首查，[News→Newsroom](https://reflection.ai/newsroom)补原始发布；当前目录未下探至 2025-01，官方域初期开放模型/Agent 查漏未复原同期技术切片，不写零结果。 |
| SRC-AMI-LABS | [Updates](https://amilabs.xyz/updates) 明示 2026-03-10 官方启动，注册研究源本窗不适用。 |
| SRC-THINKING-MACHINES | [Connectionism](https://thinkingmachines.ai/blog/) 至 2025-09-10 首批可见条目，无同期专栏；后发研究不回填本窗。 |
| SRC-PRIME-INTELLECT | [博客](https://www.primeintellect.ai/blog)历史序列 2025-01-06→01-21，中间无条目；2024-11-29 INTELLECT-1 更早。不读取或摘录生物双用细节。 |
| SRC-SAKANA-AI | [博客](https://sakana.ai/blog/) 技术项从 2024-12-24→01-15 Transformer²→01-30 TinySwallow；只对首批具名 Transformer² 官文、早发 v1 与工件续核。 |
| SRC-RECURSIVE | [Recent Stories/Updates](https://recursive.com/updates)最早机构公开落 2026-05；[技术原件](https://recursive.com/updates/first-steps-toward-automated-ai-research)也为 2026；当前研究源不回填。 |
| SRC-MIND-LAB | [入口](https://macaron.im/mindlab)跳转现 [Publications](https://www.mindlab.im/publications) 与 [Updates](https://www.mindlab.im/updates)，公开论文列表止于 2026-05-12；不以团队成员的独立研究反推历史源。 |
| SRC-SAND-AI | [MAGI-1](https://github.com/SandAI-org/MAGI-1) 和 [MagiAttention](https://github.com/SandAI-org/MagiAttention) 官方项目历史，后者 Releases 页 1～2 最早可见 v1.0.0 是 2025-04-21（精确 released 为 01:51:24Z）；MAGI-1 无可解析 release 卡，后续公开不移入一月。 |
| SRC-EVERMIND | [首页](https://evermind.ai/) EverCore 与其[机构发布](https://www.prnewswire.com/news-releases/ai-infrastructure-company-evermind-released-evermemos-responding-to-profound-challenges-in-ai-302640548.html)（2025-12-12 发稿，不等精确开源时间）；本窗早于具名公开体系，不回填。 |
| SRC-METR | [Research](https://metr.org/research/) 和 [Updates](https://metr.org/blog/)以能力测量方向检查跨年处（RE-Bench 2024-11-22 到 2025 一季度评估档），未发现本窗新技术项；只保留这些目录的边界。 |

## 每周工程入口

公共 GitHub REST releases 列表首请求 HTTP 403，配额字段 x-ratelimit-remaining=0。改用来源清单给定的 GitHub 公共页面、具名 tag 及正式包频道，不轮换身份。初步分页只用于定位，不把面板里首个 relative-time 当发行；精确 tag 页以紧跟 released this/tagged this 的 datetime 为准，排除 Verified 面板字段。PyPI JSON 的 releases 以版本首个文件的 upload_time_iso_8601 筛窗口；这是包发布，不用于推断尚未公开的 tag、预览或其他频道。

| 来源 | 实查范围与停止位置 |
| --- | --- |
| SRC-PYTORCH | [Releases p2–3](https://github.com/pytorch/pytorch/releases?page=2) 查 v2.5.1/v2.6.0 夹窗；[torch](https://pypi.org/pypi/torch/json)相邻文件为 10-29 与 01-29 UTC，无窗内版本。 |
| SRC-MEGATRON-LM | [Releases p5–6](https://github.com/NVIDIA/Megatron-LM/releases?page=5)可定时早端 core_r0.10.0 为 02-17 UTC，下一页无可解析日期卡；[包历史](https://pypi.org/pypi/megatron-core/json) 0.9.0（10-24）→0.10.0（02-17）。不覆盖未发行 RFC 或尚未恢复日期的卡。 |
| SRC-DEEPSPEED | [Releases p4–5](https://github.com/deepspeedai/DeepSpeed/releases?page=4) v0.16.2（12-18）→v0.16.3（01-21 UTC）；[包记录](https://pypi.org/pypi/deepspeed/json)同版本夹持。 |
| SRC-VERL | [Releases p2](https://github.com/verl-project/verl/releases?page=2) 从 v0.1rc（11-01）至 v0.2（02-15）；[包频道](https://pypi.org/pypi/verl/json) 0.1（12-11 UTC）→0.2（02-15 UTC）。 |
| SRC-VLLM | 初次分页超时，随后定点 [Releases p7](https://github.com/vllm-project/vllm/releases?page=7)解析全部 10 张发行卡，夹窗相邻 [0.6.6.post1](https://github.com/vllm-project/vllm/releases/tag/v0.6.6.post1) released 2024-12-27T06:24:26Z 和 [0.7.0](https://github.com/vllm-project/vllm/releases/tag/v0.7.0) 2025-01-27T05:50:13Z；p6、p8 为前后时间段，后者已到 2024-10，停止。[PyPI](https://pypi.org/pypi/vllm/json)同期无新包。 |
| SRC-SGLANG | [Releases p5–6](https://github.com/sgl-project/sglang/releases?page=5) 穿越一月。窗内 [tag](https://github.com/sgl-project/sglang/releases/tag/v0.4.1.post6) tagged 2025-01-15T08:23:42Z，[PyPI](https://pypi.org/pypi/sglang/0.4.1.post6/json)首文件 2025-01-15T08:24:10.907075Z；上版上传 01-11 15:10Z，下一版 01-20 13:51Z，均窗外。见准入项。 |
| SRC-TRITON-LANGUAGE | [v3.1.0](https://github.com/triton-lang/triton/releases/tag/v3.1.0) 与 [v3.2.0](https://github.com/triton-lang/triton/releases/tag/v3.2.0) tag，后者 tagged 01-22T17:37:24Z；[PyPI](https://pypi.org/pypi/triton/json) 10-14→01-22，没见本窗新包。 |
| SRC-FLASHINFER | 初至 Releases p35 仍是 2025-08，续核 p36–39；[p38](https://github.com/flashinfer-ai/flashinfer/releases?page=38)的 10 张发行卡中 [0.2.0.post1](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.2.0.post1) released 2024-12-23T00:49:27Z → [post2](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.2.0.post2) 2025-01-31T19:49:18Z 为相邻，p39 全部早侧停止。 [包历史](https://pypi.org/pypi/flashinfer-python/json)后承 01-09→01-31 UTC；GitHub 和包的两条时间线均无窗内可见发行。 |
| SRC-NCCL | [Releases p2](https://github.com/NVIDIA/nccl/releases?page=2)未下探至目标月；[2.24.3-1](https://github.com/NVIDIA/nccl/releases/tag/v2.24.3-1)、[2.25.1-1](https://github.com/NVIDIA/nccl/releases/tag/v2.25.1-1) tagged 01-07T10:01:15Z、01-27T11:33:57Z，核 [CUDA 12 包](https://pypi.org/pypi/nvidia-nccl-cu12/json) 01-07→01-24；不外推其他 CUDA 分发。 |
| SRC-HF-TRANSFORMERS | [Releases p12–13](https://github.com/huggingface/transformers/releases?page=12)可解析预览卡最早仍是 02-20，另查 [4.48.0](https://github.com/huggingface/transformers/releases/tag/v4.48.0)/[4.48.1](https://github.com/huggingface/transformers/releases/tag/v4.48.1)与 [PyPI](https://pypi.org/pypi/transformers/json) 01-10→01-20 UTC，正式两版不在窗。 |
| SRC-KSERVE | [Releases p3–4](https://github.com/kserve/kserve/releases?page=3)回到 v0.14 段；具名 [v0.14.1](https://github.com/kserve/kserve/releases/tag/v0.14.1) 和 [0.15.0-rc0](https://github.com/kserve/kserve/releases/tag/v0.15.0-rc0)，[PyPI](https://pypi.org/pypi/kserve/json) 12-25→01-27 UTC，无窗内包。 |
| SRC-RAY | [Releases p4–5](https://github.com/ray-project/ray/releases?page=4)与具名 2.40.0（12-04）/[2.41.0](https://github.com/ray-project/ray/releases/tag/ray-2.41.0)（01-23）。另核 [PyPI](https://pypi.org/pypi/ray/2.41.0/json)首文件 01-23；已按 DOM 角色消解签名验证/发行两时钟。 |
| SRC-MCP | [Releases p1](https://github.com/modelcontextprotocol/modelcontextprotocol/releases) 夹 2024-10-07→2025-03-26；唯一窗内发行对象 2024-11-05 的 released=2025-01-17 20:37:02 UTC，页面另一时间 2025-01-03 21:17:59 UTC 不作发行日。2024-11-25 开源原告已指向初始协议，见代表排除。 |

## 按需触发

- **SRC-JAX。** 旧稿具名项触发。 [官方 changelog](https://docs.jax.dev/en/latest/changelog.html#jax-0-5-0-jan-17-2025)的 01-17 为原标日期；[Release JSON](https://api.github.com/repos/jax-ml/jax/releases/tags/jax-v0.5.0) published_at=2025-01-17T18:27:26Z，[PyPI JSON](https://pypi.org/pypi/jax/0.5.0/json)首文件 upload_time_iso_8601=2025-01-17T17:40:30.655985Z，均 BJT 01-18。只核 RNG/分片/恢复和非绩效边界。
- **SRC-OPENREVIEW。** 复用 01-14 对 AlgoFormer 与 Diffusion Samplers 的定点日期恢复，以及 01-16/17 的 ILR、RLHS 和 Agentic Flow 具名旧稿停点；本轮核 [ICLR 日程](https://iclr.cc/Conferences/2025/Dates) 01-22 AoE 决定批次且不作公开证据。仅许可内具名条目；暂停家族不请求、不用替代。
- **SRC-TENSORRT-LLM。** 旧稿工程旁证定点复查 [v0.16.0](https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v0.16.0) 12-24 和 [v0.17.0](https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v0.17.0) 02-07 UTC；[包频道](https://pypi.org/pypi/tensorrt-llm/json) 后版首文件为 01-30 UTC。GitHub 目录 p9–10 触及早侧，不用未解析的卡作证明。
- **其余未触发。** 周源、已验收 Daily 和旧稿给出的具名线索未指向本窗 MLPerf/HELM 新轮次、Harness 评价变化、MLSys/USENIX 批次，或 llama.cpp、TorchTitan、Kubeflow、llm-d、Gateway Inference、Kueue、DeepEP、DeepGEMM、A2A 的重要版本/协议。未触发不是全站搜索无命中。
