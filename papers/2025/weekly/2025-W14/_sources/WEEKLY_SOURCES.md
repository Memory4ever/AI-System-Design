# W14 周源实查与触发

北京窗口 2025-03-30～04-05，换算为 UTC 半开区间 `[2025-03-29T16:00:00Z, 2025-04-05T16:00:00Z)`。下列“相邻”只对实读入口、指定版本或包成立；不同工件的发布钟不相互覆盖。日源及实际停查范围见 [Daily 复用](DAILY_REUSE.md)。

## 机构

| ID | 已读入口与停止点 | 窗内处置和限制 |
| --- | --- | --- |
| SRC-MISTRAL | [News](https://mistral.ai/news/) Small 3.1（03-17）到 RAG-as-a-Judge（04-09）；[Release Notes](https://docs.mistral.ai/getting-started/changelog/) 同一模型后到 Classifier Factory（04-16） | 可见主线新闻和发布说明夹窗，未见该切片内的新增机制。不外推模型仓或公告历史。 |
| SRC-AI2 | [Papers](https://allenai.org/papers) 可达但未返回可读当年切片；[Research o=72](https://allenai.org/research?o=72) 的 04-09 OLMoTrace，接 [o=81](https://allenai.org/research?o=81) 的 03-31 CodeScientist、03-26 Paper Finder | [CodeScientist](https://allenai.org/blog/codescientist) 面向自动科学研究，按 ROADMAP 暂缓范围排除；Research 已签可见日卡，不替未恢复的 Papers 逐日目录。 |
| SRC-BLACK-FOREST-LABS | [Research](https://bfl.ai/research) 最早可见日期 2025-05-29；[Blog](https://bfl.ai/blog) 该次返回的卡片较新 | 无夹窗；待当期官方研究页或同窗原文。 |
| SRC-PHYSICAL-INTELLIGENCE | [Blog](https://www.pi.website/blog) 02-26 Teaching Robots 到 04-22 π0.5 | 可见发布表内无落窗卡；不替未公开实验。 |
| SRC-WORLD-LABS | [Research & Insights](https://www.worldlabs.ai/blog) 2024-12-02 到 2025-09-16；[News](https://www.worldlabs.ai/news) 2024-09-20 到 2025-10-28 | 分别限实际所列研究和新闻切片。 |
| SRC-SSI | [Updates](https://ssi.inc/updates) 三张可见更新，2024-09-04 至 2025-07-03 夹窗 | 窗内可见零项，不推断内部研究。 |
| SRC-REFLECTION-AI | [Blog](https://reflection.ai/blog) 可读近期卡以 2026-11 为界；[News](https://reflection.ai/news) 本次未获取本窗 2025 年原始目录 | 历史档未闭；可接受当时 Blog/News 或具可核日期的作者正文。 |
| SRC-AMI-LABS | [Updates](https://amilabs.xyz/updates) 2026-03-10 明示正式启动 | 登记来源未在本窗存在。 |
| SRC-THINKING-MACHINES | [Connectionism](https://thinkingmachines.ai/blog/) 最早可见 2025-09-10 | 仅确定后界；不能拿较晚的技术博客首卡证明团队或其它发布当时不存在。 |
| SRC-PRIME-INTELLECT | [Blog](https://www.primeintellect.ai/blog) 可见 02-28 融资与 04-15 INTELLECT-2 | 所读博客列表无同窗技术卡。 |
| SRC-SAKANA-AI | [Blog](https://sakana.ai/blog/) 从 03-24 至 05-12 的公布切片；04-01 Karamaru、04-04 采访 | Karamaru 的原件与排除理由见[首批记录](FIRST_BATCH.md#版本与代表排除)；采访不是新技术原件，不作全仓覆盖。 |
| SRC-RECURSIVE | [Recent Stories](https://www.recursive.com/) 可见的公开故事均为后来，网站 2026 标识 | 没有本窗技术条目或夹窗，暂只签所见，不能仅凭页脚倒推成立日。 |
| SRC-MIND-LAB | [Updates](https://macaron.im/mindlab) 可见发布止于 2025-12-01 | 找到的是后界；若有近窗口官方目录或可定日 HF 作者版本再核。 |
| SRC-SAND-AI | [官方仓组织](https://github.com/SandAI-org)、[MAGI-1](https://github.com/SandAI-org/MAGI-1)、[MagiAttention](https://github.com/SandAI-org/MagiAttention)；历史 Research 页本次未得 | MAGI-1 具名发布后于周窗；不替 MagiAttention/机构当期历史目录。 |
| SRC-EVERMIND | [主页 EverCore](https://evermind.ai/) 是后续产品说明；[Blog](https://evermind.ai/blog) 可见最早的 LoCoMo 卡为 2025-09-30 | 未取得同窗署名论文或历史夹界，不消费当前结果数字。 |
| SRC-METR | [Research](https://metr.org/) 03-19 → [04-04 Claude 3.7 preliminary evaluation](https://metr.org/evaluations/claude-3-7-report/) → 04-16 | 只处理防御性评估限制：自评分可能无法代表目标，任务协议、人工基准与置信区间决定解释边界。没有独立的防御控制对照；不纳入攻击或自动化操作、重现信息、混合能力结果或安全保证。属于需独立复核的安全信号排除。 |

## 工程

GitHub `/releases?per_page=100&page=N` 从实返的 `published_at` 字段筛窗口；不从 tag 名、提交时间或 package upload 冒充另一种发布。包目录只用于指定项目的独立分发比对。

| ID | GitHub 停点与可用分发 | 本窗 |
| --- | --- | --- |
| SRC-PYTORCH | [API p1, 71 条](https://api.github.com/repos/pytorch/pytorch/releases?per_page=100&page=1) 2.6.0（01-29 17:18Z）→2.7.0（04-23 16:16Z）；[torch](https://pypi.org/pypi/torch/json) 同版名之间未见本窗发行 | 实际 Release 与包列表夹窗。 |
| SRC-MEGATRON-LM | [API p1, 53 条](https://api.github.com/repos/NVIDIA/Megatron-LM/releases?per_page=100&page=1) v0.11.0（03-14 22:59Z）→v0.12.0rc2（04-09 10:27Z）；[megatron-core](https://pypi.org/pypi/megatron-core/json)同样夹窗 | 无窗口 Release 卡，不逐扫提交。 |
| SRC-DEEPSPEED | [API p1, 100 条](https://api.github.com/repos/deepspeedai/DeepSpeed/releases?per_page=100&page=1) v0.16.5（03-27 21:47Z）→v0.16.6（04-17 00:44Z）；[包](https://pypi.org/pypi/deepspeed/json) 0.16.6 先于 GitHub 一天也仍出窗 | 两钟分别排。 |
| SRC-VERL | [API p1, 17 条](https://api.github.com/repos/verl-project/verl/releases?per_page=100&page=1)，本窗 post0/post1 夹在 02-21 post2 与 06-06 v0.4.0 | 两个版本事件，一个家族；[证据](FIRST_BATCH.md#定点补证)。 |
| SRC-VLLM | [API p1, 100 条](https://api.github.com/repos/vllm-project/vllm/releases?per_page=100&page=1) v0.8.2（03-23 21:05Z）→v0.8.3rc1（04-05 19:46Z）→v0.8.3（04-06 04:11Z）；[包](https://pypi.org/pypi/vllm/json) 下一稳定版北京 04-06 | rc1 和 stable 都是北京 04-06，不抢 W15。 |
| SRC-SGLANG | [API p1, 65 条](https://api.github.com/repos/sgl-project/sglang/releases?per_page=100&page=1) v0.4.4（03-13）→v0.4.5（04-07）；[包](https://pypi.org/pypi/sglang/json) v0.4.4.post3 03-29 06:21Z →post4 04-05 22:36Z | 两个 post 均窗外，第二个北京 04-06；不以 GitHub 不列 post 推 package 不存在。verl 的 SGLang 适配归 verl。 |
| SRC-TRITON-LANGUAGE | [API p1, 8 条](https://api.github.com/repos/triton-lang/triton/releases?per_page=100&page=1) 最早 2025-07-30；确版 [3.2.0](https://github.com/triton-lang/triton/releases/tag/v3.2.0)、[3.3.0](https://github.com/triton-lang/triton/releases/tag/v3.3.0) 和 [包](https://pypi.org/pypi/triton/json)（01-22→04-09） | 包和两版可核，历史 Release 主列表不夹窗，缺相邻完整官方段。 |
| SRC-FLASHINFER | API p1–3 各 100 条至 2025-11-14，[p4](https://api.github.com/repos/flashinfer-ai/flashinfer/releases?per_page=100&page=4) 91 条直至 2024-01-31；v0.2.3（03-11）→[.2.4/.2.5](FIRST_BATCH.md)，相应[包](https://pypi.org/pypi/flashinfer-python/json)源包下一版 06-06 | p4 按 UTC 半开区间只返 v0.2.5；0.2.4 源包归同机制分发，p4 到短末页止。 |
| SRC-NCCL | [API p1, 20 条](https://api.github.com/repos/NVIDIA/nccl/releases?per_page=100&page=1) 最早 2025-10-06；[确版 v2.26.2-1](https://github.com/NVIDIA/nccl/releases/tag/v2.26.2-1)，[cu12 包](https://pypi.org/pypi/nvidia-nccl-cu12/json) 2.26.2 03-13，post1 承载 04-08 | 包与确版事实，不当作完整历史 Release 列表。 |
| SRC-HF-TRANSFORMERS | [GitHub API p1](https://api.github.com/repos/huggingface/transformers/releases?per_page=100&page=1) 最早 4.51.1；[p2](https://api.github.com/repos/huggingface/transformers/releases?per_page=100&page=2) 4.50.3-DeepSeek-3（03-28 18:23Z）→4.51.0（04-05 20:07Z），两页各 100 条；[包](https://pypi.org/pypi/transformers/json) 后者同样北京 04-06 | 两钟都不入本窗，不迁移 W15。 |
| SRC-KSERVE | [API p1, 64 条](https://api.github.com/repos/kserve/kserve/releases?per_page=100&page=1) rc1（03-07）→0.15.0（03-31）→0.15.1（05-15）；发布包及 rc1 代码对照见[证据](FIRST_BATCH.md#定点补证) | 稳定版确有指定匹配修订，不重报 rc1 的缓存机制。 |
| SRC-RAY | [API p1, 100 条](https://api.github.com/repos/ray-project/ray/releases?per_page=100&page=1) ray-2.44.1（03-27 17:13Z）→ray-2.45.0（04-29 21:21Z）；[包](https://pypi.org/pypi/ray/json)同版夹窗 | 窗内未见 Release/包新增。 |
| SRC-MCP | [协议 Release API p1，9 条](https://api.github.com/repos/modelcontextprotocol/modelcontextprotocol/releases?per_page=100&page=1) 的 2025-03-26 14:28Z 与 2025-06-18 20:09Z；[Python SDK v1.6.0](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v1.6.0) 03-27，[包](https://pypi.org/pypi/mcp/json) 后继 1.7.0 05-01 | 协议与 Python SDK 分账，只覆盖可核的日期序列。 |

## 触发与表外

- SRC-MLCOMMONS、SRC-OPENREVIEW、SRC-MLSYS、SRC-LLAMA-CPP 的具名触发按 [Daily 复用](DAILY_REUSE.md)；未得的 MiLo 当期首公开条件照原日，不重开已停查论坛。
- SRC-TENSORRT-LLM：Llama 4 的上游触发复用 04-06 Daily，另核 [llama-models v0.2.0](https://api.github.com/repos/meta-llama/llama-models/releases/tags/v0.2.0) 04-05 19:02:56Z，即北京 04-06，不借该版本定英文博文。旧稿 [v0.18.0 stable](https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v0.18.0) 04-02 09:08:36Z；[同版 PyPI 对象](https://pypi.org/pypi/tensorrt-llm/0.18.0/json)独立记 09:38Z，不把上传称作 NVIDIA 真 wheel 的时刻。官方明确排除当时 dev 的功能，Windows 弃用但未移除，另有 SBSA 执行/依赖边界。 [0.19.0.dev2025040100](https://pypi.org/pypi/tensorrt-llm/0.19.0.dev2025040100/json) 是 04-01 15:38:47.752335Z 上传的 1445 字节 wheel stub，静态查 tar 仅 `PKG-INFO`、`pyproject.toml`；[NVIDIA 索引](https://pypi.nvidia.com/tensorrt-llm/)存在该确版的三个真 wheel，GitHub 同名 release 返回 404，前者没有 build-to-commit 证明。未安装执行，不与 stable 合并；只在获源码映射或可定版本的变更原件时重开。
- SRC-JAX：旧稿稳定分支具名对看 [0.5.3](https://github.com/jax-ml/jax/releases/tag/jax-v0.5.3) → [0.6.0](https://github.com/jax-ml/jax/releases/tag/jax-v0.6.0) 与[发布包](https://pypi.org/pypi/jax/json)；仅核旧线索，没有窗口新稳定机制证据。
- 表外：[Accelerate v1.6.0](https://github.com/huggingface/accelerate/releases/tag/v1.6.0)，`587bc68` 04-01 13:48:21Z、[包](https://pypi.org/pypi/accelerate/1.6.0/json) 同日 11:53:01.298773Z。FSDP2 和 DeepSpeed TP 的新增是框架接入契约，不是首次发明并行算法；定点检查状态形状和数据组。
- 清单其余按需项（SRC-STANFORD-CRFM、SRC-LM-EVAL-HARNESS、SRC-USENIX、SRC-TORCHTITAN、SRC-KUBEFLOW、SRC-LLM-D、SRC-GATEWAY-INFERENCE、SRC-KUEUE、SRC-DEEPEP、SRC-DEEPGEMM、SRC-A2A）目前没有独立的具名当窗信号。旧稿泛称当期没有更多 stable release 不是触发、也不是覆盖证据。
