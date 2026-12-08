# W17 周源、发行和触发查证

按 [来源清单](../../../../../docs/RESEARCH_SOURCES.md) 仅扫描周频、已触发入口及具名缺口；Daily 复用见 [START](START.md)。窗口 UTC [04-19 16:00, 04-26 16:00)。包索引的快速近窗查询取各版本最早的一件 `upload_time_iso_8601`（2025-04-16 到 05-01 UTC）；另以固定 GitHub release/tag 和机构条目定点交叉，首组件分发时间不能代跨平台可用。不使用 Catchup，不扫用户暂停源。

| ID | 检查范围与依据 | 结果 | 限制 |
| --- | --- | --- | --- |
| SRC-MISTRAL | [News](https://mistral.ai/news/) 与[版本档](https://docs.mistral.ai/resources/release-notes)；04-09 RAG judge、04-16 Classifier Factory 至 05-07 Medium 3 | 已检查 | 所查官方研究/版本档本窗无相关新材料 |
| SRC-AI2 | [Research o=72](https://allenai.org/research?o=72) 73–81 夹 04-15、04-28；[Papers](https://allenai.org/papers) 为研究索引 | 受阻 | 新闻档未见可用窗内机制，Papers 仍缺逐日完整层 |
| SRC-BLACK-FOREST-LABS | [Research](https://bfl.ai/research) 可见最早技术条目为 05-29 Kontext | 受阻 | 当前目录不能证明 04-20～26 无活动；缺可定日同期集 |
| SRC-PHYSICAL-INTELLIGENCE | [官方目录](https://www.pi.website/) 04-22 日签 π0.5；复用 04-24 日报 §5 已读同核官档 | 受阻 | 已知在周窗可见但不足以定首次北京时间日；包络不当精确日、不写候选 |
| SRC-WORLD-LABS | [Research & Insights](https://www.worldlabs.ai/blog) 当前目录前后为 2024-12-02 与 2025-09-16；另看 News 区 | 已检查 | 限当前可见条目 |
| SRC-SSI | [Updates](https://ssi.inc/updates) 2024-09-04 与 2025-07-03 临近官方事件 | 已检查 | 目录内无当窗技术项目 |
| SRC-REFLECTION-AI | [Blog](https://reflection.ai/blog) 当前可见的技术条目与 [News](https://reflection.ai/news) | 受阻 | 当期可定日历史层未恢复 |
| SRC-AMI-LABS | [Updates](https://amilabs.xyz/updates) 标 2026-03-10 才 official launch | 不适用 | 本窗尚未公开 |
| SRC-THINKING-MACHINES | [Connectionism](https://thinkingmachines.ai/blog/) 可见早期技术项在 2025-09 | 受阻 | 组织已经存在但缺 4 月可定日官方历史层 |
| SRC-PRIME-INTELLECT | [Blog](https://www.primeintellect.ai/blog) 04-15 INTELLECT-2 到 04-28 Planetary-Scale Inference | 已检查 | 限公开官方目录条目 |
| SRC-SAKANA-AI | [Blog](https://sakana.ai/blog/) 的 04-01 Karumaru、04-04 访谈到 05-12 CTM；另见 04-07 AI Scientist v2 技术稿窗外 | 已检查 | 限博客和具名项目，非组织全部代码 |
| SRC-RECURSIVE | [官方 Recent Stories](https://www.recursive.com/) 与官方历史公开启动在 2026 | 不适用 | 目标入口晚于本窗，不展开 Science |
| SRC-MIND-LAB | [Publications](https://macaron.im/mindlab) 与 [Updates](https://www.mindlab.im/updates) 可定位到后来的 2025-12 | 受阻 | 无日期可核的相应旧目录 |
| SRC-SAND-AI | [Research 三张卡](https://sand.ai/research/)、4 月 MAGI-1 固定提交及 MagiAttention v1.0.0 Release | 已检查 | 同日技术稿 URL、权重宣告与分布式实现分别归证据；不采后版全文/性能 |
| SRC-EVERMIND | [站点](https://evermind.ai/) 与 EverMemOS 2026 原稿 | 受阻 | 未取得可证明目标期的官方历史目录 |
| SRC-METR | [Research](https://metr.org/research/) 04-16 o3/o4-mini 至 07-14 可见夹界 | 已检查 | 限目录，没有读取攻击或高风险工作流 |
| SRC-PYTORCH | [v2.7.0](https://github.com/pytorch/pytorch/releases/tag/v2.7.0) 核 Release / BJT 04-24 与 PyPI 首件 / 04-23 | 已检查 | 不推同时齐全、兼容或实测 |
| SRC-MEGATRON-LM | [core_r0.11.0 tag](https://github.com/NVIDIA/Megatron-LM/releases/tag/core_r0.11.0) 界为 UTC 05-06；近窗 PyPI 无新版本 | 已检查 | 限定正式 distribution 与已见 tag 非全部 PR |
| SRC-DEEPSPEED | [v0.16.7](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.16.7) 04-18，v0.16.6 04-16 PyPI；近窗包索引未见新版本 | 已检查 | 仅核发行，不称无提交 |
| SRC-VERL | [v0.3.0.post0](https://github.com/verl-project/verl/releases/tag/v0.3.0.post0) 03-30；04-16～05-01 UTC PyPI 无新版本 | 已检查 | 限所查发布事件 |
| SRC-VLLM | [v0.8.4](https://github.com/vllm-project/vllm/releases/tag/v0.8.4) 04-14 → [v0.8.5](https://github.com/vllm-project/vllm/releases/tag/v0.8.5) UTC 04-28、BJT 04-29；PyPI 同属窗外 | 已检查 | 不以 nightly 作稳定版 |
| SRC-SGLANG | [0.4.5.post2](https://pypi.org/pypi/sglang/0.4.5.post2/json) 与 [post3](https://pypi.org/pypi/sglang/0.4.5.post3/json) 窗内；0.4.6 Release / PyPI 均 04-28 | 已检查 | 仅静态 ZIP 差分 |
| SRC-TRITON-LANGUAGE | [v3.3.0](https://github.com/triton-lang/triton/releases/tag/v3.3.0) tag 04-09 UTC；04-16～05-01 UTC PyPI 无新事件 | 已检查 | PyTorch 2.7 依赖选择不重报 Triton 独立发行 |
| SRC-FLASHINFER | [v0.2.5](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.2.5) 04-04 → [v0.2.6](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.2.6) UTC 06-06；另查本窗 PyPI | 已检查 | 不把 PR 与 stable Release 合并 |
| SRC-NCCL | [v2.26.5-1](https://github.com/NVIDIA/nccl/releases/tag/v2.26.5-1) 04-22T20:55:13Z（BJT 04-23）标签；PyPI 2.26.5 04-08 | 已检查 | 同版本旧分发不重报；源码标签不能独证新增 collective；2.7 tracked regression 不是该 tag 的机制 |
| SRC-HF-TRANSFORMERS | [4.51.3](https://github.com/huggingface/transformers/releases/tag/v4.51.3) 04-14→ [4.52](https://github.com/huggingface/transformers/releases/tag/v4.52.0) 05-20 UTC；近窗 PyPI 无发行 | 已检查 | 限有界正式发布 |
| SRC-KSERVE | [官方发布 API](https://api.github.com/repos/kserve/kserve/releases?per_page=75) 核 [v0.15.0](https://github.com/kserve/kserve/releases/tag/v0.15.0) UTC 03-31 11:17:55 至 [v0.15.1](https://github.com/kserve/kserve/releases/tag/v0.15.1) 05-15 15:23:01；主线同核后者 | 已检查 | 稳定 0.15 正式发行夹窗，不推主线 PR/commit 无变化 |
| SRC-RAY | [2.45.0](https://github.com/ray-project/ray/releases/tag/ray-2.45.0) UTC 04-29 BJT 04-30；近窗 PyPI 无发行 | 已检查 | 限所见公开版本 |
| SRC-MCP | [规范 Releases](https://github.com/modelcontextprotocol/modelcontextprotocol/releases) 的 03-26 后，Python SDK [1.7.0](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v1.7.0) UTC 05-01；近窗 mcp PyPI 无 | 已检查 | 只覆盖本次核协议/SDK切片 |
| SRC-TENSORRT-LLM | [0.20.0rc0](https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v0.20.0rc0) UTC 04-23 15:42:36Z（BJT 04-23）与 PyPI 17:18:32Z（BJT 04-24） | 已检查 | MLA 仅固定 RC 的 PyTorch 路径和能力判据，见 [证据](EVIDENCE.md#tensorrt-llm-0200rc0) |
| SRC-OPENREVIEW | [ICLR 2025](https://iclr.cc/Conferences/2025) 开始 04-24；[04-24 日报 §5](../../../04/24/README.md#5-缺口与下一步) 具名 LongMamba 验证页 | 受阻 | 保实际停点，不重试；只在可定日同核公开原件可得时重开，不扫全会 |
| SRC-USENIX | [NSDI 25](https://www.usenix.org/conference/nsdi25/technical-sessions) 公开论文集公告 04-28 | 已检查 | 不读仅参会者材料，不回填 |
| SRC-DEEPGEMM | 作者[定时官方 commits](https://api.github.com/repos/deepseek-ai/DeepGEMM/commits?since=2025-04-19T16:00:00Z&until=2025-04-26T15:59:59Z&per_page=50) 实得 403 `rate limit exceeded`；独立方已有同日期界正常返回的有界清单及固定 [#88](https://github.com/deepseek-ai/DeepGEMM/pull/88)、[#90](https://github.com/deepseek-ai/DeepGEMM/pull/90) | 已检查 | 不重试限流路径；原 403 保留为访问记录，已有主线合入证据不降格为缺档，也不冒充稳定发行。详见[独立检查](INDEPENDENT.md#两项终验新发现) |
| SRC-TORCHTITAN | PyTorch 2.7 [官网例证](https://pytorch.org/blog/pytorch-2-7/)只证集成；[定时官方 commits](https://api.github.com/repos/pytorch/torchtitan/commits?since=2025-04-19T16:00:00Z&until=2025-04-26T15:59:59Z&per_page=50) 403 `rate limit exceeded`；主线官方搜索 `repo:pytorch/torchtitan is:pr merged:2025-04-19..2025-04-27 context parallel in:title` 为 0，`incomplete=false` | 受阻 | 题名 0 不代正式主线清单；不重试、不绕开，仅以该日期界合法原始切片或具名同核主线证据重开 |

表外：[Kubernetes v1.33](https://github.com/kubernetes/kubernetes/releases/tag/v1.33.0) 实读 release（04-23 17:44:49Z）、04-23 官博与固定 `resource/v1beta2` 源；不借 Kubeflow、Kueue 或一整包来声称 DRA 已 GA。SRC-MLSYS 有 [04-23 日报的实际触发](../../../04/23/README.md#2-来源覆盖)，复用 LServe v2 同族确认，不重读会议或搬运内容。暂未见 MLPerf、HELM、harness 自身发布、JAX、llama.cpp、Kubeflow、llm-d、Gateway API Inference Extension、Kueue、DeepEP 和 A2A 的当窗新增事由；已有 Daily 实际触发的入口按其记录复用。没有把仅候选标题可见当成完成审阅。
