# 2025-05-19 Daily：来源与筛选记录

检查：2026-11-23 12:20～12:26 +08:00。窗口是北京时间 2025-05-18，对应 UTC `[05-17 16:00, 05-18 16:00)`。按当日窗口从原始来源重建，不用旧 Weekly 或他日候选回填。

## arXiv 公告与登记

- [2025-01 官方历史版](https://raw.githubusercontent.com/arXiv/arxiv-docs/46793211923f3e84140efe04524a250a93b2577b/source/help/availability.md)及[现行公告说明](https://info.arxiv.org/help/availability.html)载明最终 ID 不早于公告分配。北京 05-18 覆盖美国东部 05-17 中午至 05-18 中午；周日 20:00 EDT = 北京周一 05-19 08:00，历史假日表无当日例外。日程只是约束。尝试官方旧日列表 `/list/cs.CL/2025-05-18` 与 `2025-05-19`，均 HTTP 400，不把错误当空列表。
- 使用 [DataCite 月度归档清单](../datacite-arxiv-202505-created/manifest.json)所指 100 个 gzip JSON 分片对 `data[].attributes.registered` 一次聚合；24,878 个不同 DOI 均有可解析 UTC 登记。按 +08:00 分桶：05-16 有 951、05-17 和 05-18 都为 0、05-19 有 935。左界末条 `2505.10566 @ 05-16 01:50:34Z`；右界首条 `2505.10567 @ 05-19 01:29:00Z`。计数是登记，不是论文候选数；[字段说明](https://support.datacite.org/docs/what-is-the-difference-between-the-created-and-registered-date-in-the-datacite-rest-api)区分创建与登记。本步计算不作月级逐项审阅。
- 左界 [3D-Fixup v1](https://arxiv.org/abs/2505.10566v1)提交 05-15 17:59:51 UTC，最早公告北京 05-16 08:00；[同 DOI](https://api.datacite.org/dois/10.48550/arxiv.2505.10566)属 `arxiv.content`、`findable`，`registered=2025-05-16T01:50:34.000Z`，区间同落 05-16。右界选主线材料 [Cross-Image Contrastive Decoding v1](https://arxiv.org/abs/2505.10634v1)：提交 05-15 18:16:56 UTC，最早公告北京 05-19 08:00；[同 DOI](https://api.datacite.org/dois/10.48550/arxiv.2505.10634)属 `arxiv.content`、`findable`、`registered=2025-05-19T01:30:32.000Z`，区间同落 05-19。登记不是确切公告时分，更不证明全球首公开。
- 至此仅浏览五月目标日及相邻日的 ID 边界，并用作者官方页补查 LLM/预训练/RL、KV/推理、模型多模态、Agent/评价主题。未形成需逐篇读题摘的当日公告池；不把 05-19 的相邻批次或未登记事件称零命中。

## 固定机构的有界检查

各站先看 [日报 §2](../../19/README.md#2-来源覆盖)列明的官方入口；网页搜索最多消费每个主题首批结果，无具名线索不回溯全年。日期边界用于定位目标日，不把窗外技术事实列为候选。

| 来源 | 本次有界范围与停止点 |
| --- | --- |
| OpenAI / Anthropic | 官方研究入口及 `site:openai.com/index after:2025-05-15 before:2025-05-22`、`site:anthropic.com (research OR news) after:2025-05-14 before:2025-05-23`；模型、系统、Agent、对齐/评价切片，锚为 Codex 05-16、Claude 4 05-22。 |
| Google | DeepMind 和 Google Research 双目录，官方研究/新闻域 05-15～22 模型、推理、多模态补检；[AlphaEvolve](https://deepmind.google/blog/alphaevolve-a-gemini-powered-coding-agent-for-designing-advanced-algorithms/)为 05-14、[Google I/O Gemini](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/google-gemini-updates-io-2025/)为 05-20。不访问指定停查 OpenReview 原件。 |
| Meta/FAIR | Research 页与 ai.meta.com、about.fb.com 两次 May 2025 主题补检，停在官方索引首批；不以现首页宣称覆盖整年。 |
| Qwen / DeepSeek / Moonshot | Qwen3 04-29 至 Qwen3 Embedding 06-05 的官方博客日期锚及 Qwen3/Qwen-Agent 合并补检；DeepSeek 公开发布记录 03-25 至 05-28、V3 等具名仓库；Kimi Blog 及[平台 changelog](https://platform.kimi.com/blog/posts/changelog)，Kimi-Audio 当窗合并补检。 |
| 腾讯混元 | 用户停止整源，不搜索或访问。 |
| Z.ai | 官方 Research 现目录、官方 release note 和 Z.ai GitHub，旧 GLM-4 定点补检。无日期线索后的终点是当窗仓库查询返回空，不把目录现页当旧日全量归档。 |
| Seed | Foundation 列表 [Seed-Coder 05-19](https://seed.bytedance.com/en/blog/seed-coder-open-sourced-llm-based-code-data-building-method-validated)至 05-13 Seed1.5-VL，中英文日期相符；Public Papers 并行核题名。Seed-Coder 官方 GitHub commits 查询 UTC 05-17 12:00～05-20 12:00 无提交；[Base 模型卡历史](https://huggingface.co/api/models/ByteDance-Seed/Seed-Coder-8B-Base/commits/main) 05-15 后下一提交 06-06。仓库创建/上传不证明首次可访问，现无 05-18 公开信号。 |
| ERNIE / MiMo / MiniMax | ERNIE 博客 [06-30 开源](https://ernie.baidu.com/blog/posts/ernie4.5/)及官方合并查询；MiMo 目录及作者仓库 News 定点核 7B 与 05-30 RL 变体；MiniMax 双语与 Agent 博客及 MiniMax-01 早期原件定向核长上下文、多模态、RL 和 Agent。无 05-18 具名事件。 |

## 按需触发与候选分层

GitHub `GET /search/issues` 限 `is:pr is:merged merged:2025-05-17T16:00:00Z..2025-05-18T15:59:59Z`、`per_page=100`，两次均一页且 `incomplete_results=false`：

1. `QwenLM/Qwen3`、`QwenLM/Qwen-Agent`、`deepseek-ai/DeepSeek-V3`、`MoonshotAI/Kimi-Audio`、`ByteDance-Seed/Seed-Coder`、`XiaomiMiMo/MiMo`、`PaddlePaddle/ERNIE`、`THUDM/GLM-4`、`MiniMax-AI/MiniMax-01` 计 0。该检索只补合并事件，不测论文、tag-only release 或未合并 RFC。
2. `deepseek-ai/DeepEP`、`deepseek-ai/DeepGEMM`、`NVIDIA/TensorRT-LLM`、`ggml-org/llama.cpp`、`kubeflow/kubeflow`、`kubernetes-sigs/gateway-api-inference-extension`、`kubernetes-sigs/kueue`、`a2aproject/A2A`、`llm-d/llm-d`、`jax-ml/jax`、`pytorch/torchtitan`、`EleutherAI/lm-evaluation-harness` 计 15。具体机制/兼容信号只触发 llama.cpp、TensorRT-LLM、llm-d 深入核对；其余不常规审阅 PR。MLSys 官方会议 05-12～15，卷 7 无当窗具名批次信号；未发现 MLPerf/HELM 等的当日触发线索。

| 事件 | 原始日期与具体处置 |
| --- | --- |
| llama.cpp [#13608](https://api.github.com/repos/ggml-org/llama.cpp/pulls/13608) | `merged_at=2025-05-17T21:59:48Z`（北京 05-18 05:59:48），`6a2bc8bf`。仅合并兼容选项，不重算四月已有续写行为。 |
| TensorRT-LLM [#4396](https://api.github.com/repos/NVIDIA/TensorRT-LLM/pulls/4396) | `merged_at=2025-05-18T11:13:22Z`（北京 05-18 19:13:22），`3e08cd23`。去掉分配前一次主机读取，保留实际路由计数。 |
| TensorRT-LLM [#4180](https://api.github.com/repos/NVIDIA/TensorRT-LLM/pulls/4180) | `merged_at=2025-05-18T15:27:25Z`（北京 05-18 23:27:25），`27afcb99`。合并后可见配置、词表和模型形态边界；同期公共事件正对照见下。 |

独立复核对应公共合并事件：llama.cpp #13608 在 [05-17 21Z](https://data.gharchive.org/2025-05-17-21.json.gz) 为 `49839603873`，TensorRT-LLM #4396 在 [05-18 11Z](https://data.gharchive.org/2025-05-18-11.json.gz) 为 `49847314803`，#4180 在 [05-18 15Z](https://data.gharchive.org/2025-05-18-15.json.gz) 为 `49850639482`。三者均有公开合并记录，落于北京 05-18；不以 Git 作者时间或后续版本发布日期替代。
| llama.cpp [#13595](https://github.com/ggml-org/llama.cpp/pull/13595) | Windows Arm CMake 配置导致 Vulkan shader generator 二进制输出目录不符；修复构建路径，不改推理执行机制。 |
| TensorRT-LLM [#4408](https://github.com/NVIDIA/TensorRT-LLM/pull/4408)、[#4334](https://github.com/NVIDIA/TensorRT-LLM/pull/4334)、[#4231](https://github.com/NVIDIA/TensorRT-LLM/pull/4231) | #4408 实际差异仅删除既有 helper 更新后已不接受的内部 `tokenize=False` 调用参数；属调用方与已变签名对齐，无新的模板策略。另两项是 Slurm CI 测试超时和 SBSA 镜像构建阶段；无独立模型执行变化或实际对外运行兼容证据。 |
| llm-d [#33](https://github.com/llm-d/llm-d/pull/33)、[#35](https://github.com/llm-d/llm-d/pull/35)、[#39](https://github.com/llm-d/llm-d/pull/39) | 提案文案、拼写、清理，不改缓存/路由协议。 |
| llm-d [#37](https://github.com/llm-d/llm-d/pull/37)、[#38](https://github.com/llm-d/llm-d/pull/38) | 只换依赖 SHA；#37 指向上游异步连接器，不能把依赖绑定当其原始发布，#38 未给出独立机制。 |
| llm-d [#40](https://api.github.com/repos/llm-d/llm-d/pulls/40) | `merged_at=2025-05-18T15:57:12Z`、`2ce3325a`。预编译 vLLM wheel 改用源码 merge-base commit 关联，针对上游 MoE interface 移动造成的错配；不是 ABI 通用证明。是否本窗公开未闭，隔离。 |
| JAX [#28808](https://github.com/jax-ml/jax/pull/28808)、LM Eval Harness [#2985](https://github.com/EleutherAI/lm-evaluation-harness/pull/2985) | CI 分片规避超时、删除旧成本估算脚本；均无目标训练语义或评估协议变化。 |

llm-d #40 日期恢复：[项目公告](https://llm-d.ai/blog/llm-d-announce)及[新闻稿](https://llm-d.ai/blog/llm-d-press-release)均 05-20，GitHub 目前公开及历史合并时间不能替代当时可见性。完整读取 [GH Archive 05-18 15:00 UTC 单分片](https://data.gharchive.org/2025-05-18-15.json.gz)，按 repo 名归一精确过滤，识别 `NVIDIA/TensorRT-LLM` #4180 关闭合并的公共事件 `49850639482`，`created_at=2025-05-18T15:27:26Z`、`public=true`；未见 `llm-d/llm-d` 事件。负结果只限该小时快照，不证明是私有。后续仅由该合并的同期公共事件或原始公开工件的可验日期重开。
