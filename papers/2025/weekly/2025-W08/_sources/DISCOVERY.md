# W08 来源、去重与窗口记录

有效周窗为北京时间 2025-02-16～22，周日 02-23 汇编。以下不是独立复核。Git `2040758:papers/2025/weekly/2025-W08/README.md` 的 02-17～23 旧窗、旧分数、旧完成状态全部隔离；仅用 §Discovery 的标题/ID、精确版本链接及旧证据引文定位原件。

## 七日复用

| 日报 | 实际来源日（BJT） | 核对结果及取证入口 |
| --- | --- | --- |
| [02-17](../../../02/17/README.md) | 02-16 | V3 完成、§6 通过；用其 §2/4/5，周日不是工作日批次新公告证明。 |
| [02-18](../../../02/18/README.md) | 02-17 | V3 完成、§6 通过；见 §2/4/5 与来源附件。 |
| [02-19](../../../02/19/README.md) | 02-18 | V3 完成、§6 通过；[历史覆盖记录](../../../02/_sources/daily-20250219/SOURCES.md)。 |
| [02-20](../../../02/20/README.md) | 02-19 | V3 完成、§6 通过；见 §2/4/5 与来源附件。 |
| [02-21](../../../02/21/README.md) | 02-20 | V3 完成、§6 通过；MMTEB 是 §5 条目，未当作已审。 |
| [02-22](../../../02/22/README.md) | 02-21 | V3 完成、§6 通过；MLGym、vLLM 0.7.3 按 §4 复用。 |
| [02-23](../../../02/23/README.md) | 02-22 | V3 完成、§6 通过；周六仍可有独立公开事件。 |

按旧稿 arXiv ID 在这七份 §3–5 和各自 `_sources` 交叉匹配后筛差额，不重复扫描每日分类。Qwen2.5-VL、LoRA Knowledge Capacity、Magma、Multimodal Mamba、Craw4LLM、Selective QA、SafeRoute、RelaCtrl、LongPO、Autellix、LServe、HippoRAG 2、LoRAM、Text2World、HeadInfer、SWE-Lancer、S*、LongWriter-V 等复用其处置；MLGym 代码是否早于论文公开仍是独立历史限制，不重复录入该家族。PC-Agent、S2R、Template-Anchored Safety、NExT-Mol 要区分已登记筛除与已审候选；后两项不展开风险/暂缓领域。LUME、OctoTools、MUDDFormer 不以旧稿“回拨”字样定归属，查实际日报证据或版本原件。旧稿 AI co-scientist 属暂缓的 AI for Science。未访问混元/关联暂停材料，未用 arXiv Catchup。

**日期对照方法。** 对旧稿未匹配的具名 arXiv ID，在 DataCite REST `GET /dois?query=doi:10.48550/arXiv.<id> OR …` 逐组读取 `dates[Submitted]` 与 `registered`，以 [公告日程](https://info.arxiv.org/help/availability.html)、已知的历史公告记录、版本页及作者入口交叉判定。DataCite 登记仅作时间上界旁证，不当单独公开证明；arXiv 页日期标签和 v1 提交时刻也不互相替代。以下为 UTC 登记日期（不是直接可复制进 §3 的日期）：02-18：`11564 12152 11357 11433 12143 11573 11775 11831 12018 12146 12148 12154`；02-19：`12900 13063 13128 12524 13131 13143 13144 12513 12215 12859 13138`；02-20：`13685 13943`；02-21：`14296 14739 14768 14786 14854 14258 14844 14669 14846`，编号前缀 `2502.`。`14372` 是量子纠错应用，不为无关用途另追日期。

## 周级入口及实际停止依据

| 来源 | 原件与查看范围 | 结果摘要 |
| --- | --- | --- |
| Mistral | [News](https://mistral.ai/news/)、[Saba](https://mistral.ai/news/mistral-saba/) | 02-17 见地区语言模型及用途；未见足以支持新系统执行机制或把效果归因给某种数据配方的对照。 |
| Ai2 | [Research 历史页](https://allenai.org/research?o=81)、[Papers 分页](https://allenai.org/papers?o=111)、[CoSyn 作者页](https://yueyang1996.github.io/cosyn/) | 研究列表相邻 OLMoE on iOS 02-11/olmOCR 02-25，Papers 仅年标；两者都不是研究产出的全集。旧稿具名命中 CoSyn，回 contemporaneous v1；同一材料不按 Ai2 / arXiv 重计。 |
| Black Forest Labs | [Research](https://bfl.ai/research)、[Blog](https://bfl.ai/blog) 页面日期字段 | 所见公开 Blog 日期序列相邻 2025-01-16、05-29；只覆盖可见目录。 |
| Physical Intelligence | [官方发布列表](https://www.pi.website/) | 02-04 π0 开源与 02-26 Teaching Robots 夹住本窗，目录内无新机制发布。 |
| World Labs | [Research & Insights](https://www.worldlabs.ai/blog) | 所见日期序列 2024-12-02 到 2025-09-16 之间无本窗条目；不是机构产出的完备证明。 |
| SSI | [Updates](https://ssi.inc/updates)、[主页](https://ssi.inc/) | 2024-09-04 与 2025-07-03 更新夹住本窗；不把公告当技术贡献。 |
| Reflection AI | [Blog](https://reflection.ai/blog)、[Newsroom](https://reflection.ai/newsroom) | 可见日期和新闻索引无法封住 2025-02 窗口；不写零命中或“不适用”。 |
| AMI Labs | [Updates](https://amilabs.xyz/updates) | 官方成立说明在 2026-03-10，历史窗不适用。 |
| Thinking Machines | [Connectionism](https://thinkingmachines.ai/blog/)、[News](https://thinkingmachines.ai/news/) | 机构成立线索不构成技术稿；现有 Connectionism 与新闻公开目录没有 02-16～22 的技术正文。 |
| Prime Intellect | [02-06 预告](https://www.primeintellect.ai/blog/synthetic-1)、[02-20 公开发布](https://www.primeintellect.ai/blog/synthetic-1-release) | 同一项目；仅审 02-20 新公开数据、验证与使用边界，不把预告当本周新机制。 |
| Sakana AI | [Blog](https://sakana.ai/blog/)、[组织仓库](https://github.com/SakanaAI) | Blog 2025-01-30 TinySwallow 至 02-25 TAID 的主题/日期边界；仓库组织入口不代表历史 tag 全覆盖。 |
| Recursive | [Updates](https://www.recursive.com/updates) | 可见历史首端为 2026 年公开亮相；未建立更早历史活动档案。 |
| Mind Lab | [Publications / Updates](https://macaron.im/mindlab) | 可见公开目录最早为 2025 年末的介绍；不将今日页面可见性倒推历史完备。 |
| Sand.ai | [Research](https://sand.ai/research/)、[MAGI-1](https://github.com/SandAI-org/MAGI-1)、[MagiAttention](https://github.com/SandAI-org/MagiAttention) | 已知公开研究目录从 2025-04-21 起；只据可见记录，未证明早期组织条目的完备性。 |
| EverMind | [官方技术入口](https://evermind.ai/) | 现有入口的具名技术材料晚于本窗；不据此认定全部旧档不存在。 |
| METR | [Research](https://metr.org/)、[Updates](https://metr.org/blog/) | 所见相邻研究/更新早于 02-16 或晚于 02-22，自动 kernel 评估不纳入本窗。 |

## 版本原件与分发分离

GitHub Release UTC 从发布元数据而不是本地格式化日期读取；[PyPI JSON API](https://docs.pypi.org/api/json/) 对照 `releases` 每个非空版本的最早上传。邻接版本仅界定所查公开渠道；不把包记录当整个官方目录。

| 源 | 历史停止范围与处理 |
| --- | --- |
| PyTorch | [v2.6.0](https://github.com/pytorch/pytorch/releases/tag/v2.6.0) 01-29、[v2.7.0](https://github.com/pytorch/pytorch/releases/tag/v2.7.0) 04-23 UTC 版本边界；不把 nightlies 当稳定事件。 |
| Megatron Core | [Releases](https://github.com/NVIDIA/Megatron-LM/releases) 与 [PyPI](https://pypi.org/pypi/megatron-core/json)：`0.10.0` 02-17 17:26:09Z、`0.11.0rc0` 02-20 09:56:04Z；分别是北京时间 02-18、02-20。实际归并见正文。 |
| DeepSpeed | [0.16.4](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.16.4) 02-20 15:25:19Z；[PyPI 0.16.4](https://pypi.org/pypi/deepspeed/0.16.4/json) 15:26:25Z 同日。界限以当前索引可见记录为准。 |
| verl | [v0.2](https://github.com/verl-project/verl/releases/tag/v0.2) 02-15 15:18:59Z，在 W07；[PyPI](https://pypi.org/pypi/verl/json) 同版本 16:13:05Z 已跨 BJT 日期，但仅分发。核两个独立 tag diff，不复述角色预算等 v0.2 主事件。 |
| vLLM | [0.7.3](https://github.com/vllm-project/vllm/releases/tag/v0.7.3) 02-20 17:08:41Z，BJT 02-21；[02-22 Daily](../../../02/22/README.md) 已验收，不入 §3。 |
| SGLang | [PyPI](https://pypi.org/pypi/sglang/json) `0.4.3.post1` 02-17 13:58:48Z、`post2` 18:48:53Z，各为 BJT 02-17、02-18。锁相邻 tag [base→post1](https://github.com/sgl-project/sglang/compare/v0.4.3...v0.4.3.post1.patch) 27 份、[post1→post2](https://github.com/sgl-project/sglang/compare/v0.4.3.post1...v0.4.3.post2.patch) 5 份。NextN 与 vLLM 执行约束不拼成同一实现。 |
| Triton | [v3.2.0](https://github.com/triton-lang/triton/releases/tag/v3.2.0) 到 [v3.3.0](https://github.com/triton-lang/triton/releases/tag/v3.3.0)，PyPI 2025-01-22 和 04-09 UTC；无窗内正式包，不等于无开发提交。 |
| FlashInfer | [0.2.1.post2](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.2.1.post2) 02-17 18:05:18Z（BJT 02-18），[同版 PyPI](https://pypi.org/pypi/flashinfer-python/0.2.1.post2/json) 02-19 01:45:23Z；不以 package 晚一天改候选日期。 |
| NCCL | [Releases](https://github.com/NVIDIA/nccl/releases)、[PyPI CUDA 12](https://pypi.org/pypi/nvidia-nccl-cu12/json) 2.25.1 01-24 到 2.26.2 03-13 UTC；不以这个包代替 CUDA 全分发索引。 |
| Transformers | [v4.49.0](https://github.com/huggingface/transformers/releases/tag/v4.49.0)、[PyPI](https://pypi.org/pypi/transformers/4.49.0/json) 02-17，前 4.48.3、后 4.50.0；区分新增模型入口、实现纠错与已审 Qwen 技报。 |
| KServe | [v0.15.0-rc0](https://github.com/kserve/kserve/releases/tag/v0.15.0-rc0) 与 [Releases](https://github.com/kserve/kserve/releases)、[PyPI](https://pypi.org/pypi/kserve/json) rc0 01-27 到 rc1 03-07 UTC；限定所见分发生产线。 |
| Ray | [ray-2.42.1](https://github.com/ray-project/ray/releases/tag/ray-2.42.1)、[ray-2.43.0](https://github.com/ray-project/ray/releases/tag/ray-2.43.0)，PyPI 02-11 至 02-27 UTC 的稳定邻接边界。 |
| MCP | [Spec Releases](https://github.com/modelcontextprotocol/modelcontextprotocol/releases) `2024-11-05` 到 `2025-03-26`；[Python stable](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v1.3.0) 02-20 21:44:28Z（BJT 02-21）。锁 [rc1→stable](https://github.com/modelcontextprotocol/python-sdk/compare/v1.3.0rc1...v1.3.0.patch)，不把 SDK 当新 spec。 |
| Accelerate（表外） | [v1.4.0](https://github.com/huggingface/accelerate/releases/tag/v1.4.0)、[PyPI](https://pypi.org/pypi/accelerate/1.4.0/json) 02-17 17:10:14Z（BJT 02-18）；旧稿具名，不据版本名单重复训练并行理论。 |
| JAX（触发） | [v0.5.0](https://github.com/jax-ml/jax/releases/tag/jax-v0.5.0) 01-17 与 [v0.5.1](https://github.com/jax-ml/jax/releases/tag/jax-v0.5.1) 02-24 UTC，旧稿触发，仅封这条发布链。 |
| TensorRT-LLM（触发） | [公开 dev 文件索引](https://pypi.nvidia.com/tensorrt-llm/)、[Releases](https://github.com/NVIDIA/TensorRT-LLM/releases)；发现 `0.18.0.dev2025021800`，邻近 `dev2025021101`、`dev2025022500`，不是稳定版证据。 |
| USENIX（触发） | [FAST '25 程序](https://www.usenix.org/conference/fast25/technical-sessions)，会议 02-25～27；节目/会期不等于任一论文的早期档案。 |

## 旧稿余项与处置

| 身份 | 当周处置依据与停止点 |
| --- | --- |
| LUME `2502.15097` | [主办方任务页](https://llmunlearningsemeval2025.github.io/) 02-03、02-09 已公开两档榜，01-07 已有流程更新；基准/制品核心不是本周首发。[arXiv v1](https://arxiv.org/abs/2502.15097v1) 的 02-20T23:30:45Z 已过美东 14:00 cutoff，下一例行公告为北京时间 02-24；[DataCite record](https://api.datacite.org/dois/10.48550/arXiv.2502.15097) 同为 02-24 更新/登记上界。旧稿 W08 的“2 月 20 日”是提交日，正式论文事件不在窗；此处不派发其他周任务、不处理攻击细节。 |
| AIDE `2502.13138`、OctoTools、MUDDFormer | [AIDE 2024 作者报告](https://www.weco.ai/blog/technical-report) 和 [2025-01 版本](https://github.com/WecoAI/aideml/releases/tag/v0.2.0) 已公开实验树的主机制；本周 arXiv 不能再定义 first-family，也无被采用的新对照。OctoTools、MUDDFormer 不沿用旧周回拨，按实际首发身份和既有 Daily 处置，不在 §3 重列。 |
| TrustGen `2502.14296`、FLAG-Trader `2502.11433`、AlphaMaze `2502.14669`、InfiR `2502.11573` | 题摘/旧原件入口：TrustGen 的治理综述与模块化榜单未提出本周足以采用的单一对照，不扩展安全操作；FLAG-Trader 是交易场景的既有 PEFT/策略梯度组合；AlphaMaze 的玩具迷宫证明有限训练任务指标，未改变 GRPO 或视觉接口；InfiR 小模型配方未给出可分辨的新部署机制或同设备效率约束。 |
| SGLang base、vLLM、MCP rc1、verl base | 前两段的真实时间和已处理证据见版本表及 [W07 证据](../../2025-W07/_sources/EVIDENCE.md)；MCP 仅 stable callback、verl 仅后续正增量，拒绝以 PyPI 换日或升稳定版复述已经审过的机制。 |
| AI co-scientist、RDLM `2502.11564`、量子纠错 `2502.14372`、NExT-Mol | AI for Science 暂缓；RDLM 同一稿混有双用生物生成应用，本周不采该稿作为可操作的生成配方；量子纠错不是本项目的模型系统机制。原暂停的关联源与单项继续不访问，不以标题/日期推断更多。 |
| RWKV-7 会议 vs 库制品 | [rwkv-fla PyPI](https://pypi.org/pypi/rwkv-fla/0.7.202502220932/json) 首个文件为 02-22T09:32:08.979775Z；项目链接到 TorchRWKV 的 FLA fork。独立库包的同日上传不是会议讲话公开证据，也不能从年份式版本号读取该包新机制；恢复只收原会议信息，另有具名库机制证据才重开相应软件分支。 |
| TensorRT-LLM 当周 dev | [首个上传](https://pypi.org/pypi/tensorrt-llm/0.18.0.dev2025021800/json) 02-19T02:18:48.744400Z；tar 仅 `PKG-INFO` 和 `pyproject.toml`，backend 为 wheel_stub，并指向 [NVIDIA 官方索引](https://pypi.nvidia.com/tensorrt-llm/)；该索引列 cp310 x86_64、cp312 x86_64/aarch64，不证明精确仓提交、完整 CUDA 兼容或机制差额。对应 Release 笔记后到，不回填；该分发线索按无可采用增量关闭。 |
| MMTEB 等日级早稿 | OpenReview 具名 root 返回校验页；[MMTEB 正式 PDF](https://proceedings.iclr.cc/paper_files/paper/2025/file/fc0e3f908a2116ba529ad0a1530a3675-Paper-Conference.pdf) 可读但不同于首个公开早稿；[PR #275](https://github.com/embeddings-benchmark/mteb/pull/275) API 原 `created_at` 2024-03-21、`merged_at` 03-24，只证项目工件。其余三个 `W2Wkp9MQsF`、`J4xLuCt2kg`、`KadOFOsUpQ` 查指定 root 只到校验、当期出版原件未给足首可见时间。不将 PDF 搜索收录时间当早稿日期。 |
| Test-time Scaling `2502.12215` | v1 Fig.6、Table 2 在同生成量讨论 coverage，和最终选中率分离；两份同次采样的投票不自动有效。最小下一步是对 `20250219001940` / `20250220000657` 的 New/Cross 具名 ID 取回或核日期相当的作者发布原件；此次两份 replay 均超时，不用提交日代 §3 的单一日期，不宣称范围跨周。 |
| 其余具名纳入 | Soundwave、DRM、AdaptiveStep、video-SALMONN-o1、Atom of Thoughts、Temporal Heads、Model-guidance 及 HumanUP、SongGen、RAD、SoFar、YOLOv12、RealSyn、Dynamic Concepts、Diffusion-Sharpening、HermesFlow、PAFT、Logic-RL、SuperGPQA 的采用域见正文对应 v1。Model-guidance 的周表 arXiv v1 为北京时间 02-18，先一天的 1.0 资产公告不加计；HermesFlow 已证公开代码与 Eq. 6 冲突，但缺 Table 5 运行桥接，单列不作为正证。原件见 [EVIDENCE](EVIDENCE.md)。SuperGPQA v1 署名材料是 M-A-P / ByteDance 等，未发现与暂停混元材料不可隔离的条件；评审只采用题库构建统计，不引用领域题目。 |
| Explorer `2502.11357` | [v1](https://arxiv.org/html/2502.11357v1) 的训练例只在成功轨迹上统计所谓均成本，Table 4 的设备外成功人口不能替所有尝试数量/权限和失败分类。Table 10 的局部训练配方对照未单独证明通用在线可靠性；本次不采用自动探索操作、访问路径、网站交互细节或数据量数字来充当机制准入。 |
