# Weekly Research — 2025-W04

**规范：** V3
**窗口：** 2025-01-19 ～ 2025-01-25
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-08T09:53:39+08:00

## 1. 结论

本周新增材料把两个容易漏验的边界具体化：训练不是算出 token 分母就完成归一化，还必须证明实际 loss 消费了同一人口；部署不是看到节点有空余资源就可以绑定新任务，还必须确认节点没进入排空。多模态材料则把长程表示拆成三条有不同证据权限的路线：旧状态在线递推、固定窗口带显式旧锚，以及一批已到达视图的联合融合；三者不是同一世界模型的版本演进。

周日 01-26 汇总，复用 [01-20 至 01-26 七份已验收 Daily](./_sources/DISCOVERY.md#daily-复用) 的实际筛选、证据、Books 和独立记录，未重抓日组。§3 只计本周新增需审的 **19 个**唯一材料家族，6 项深入、13 项标准审阅。累积分母交接、ZeRO leaf 缓冲粒度、AoE 选前/选后的计算分工、MAGI 的帧级与序列质量对照已落实到四处书稿；CUT3R 的读写边界已有覆盖，无需另写。保留项的证据与结论隔离，见 §5。

## 2. 来源覆盖

日级记录的首公开、精确版本、独立复核及未恢复边界按 [Daily 逐日映射](./_sources/DISCOVERY.md#daily-复用) 复用。下表的「已检查」只指实际约定主题与止点，不等于全历史或无遗漏。新增周级原件、包及版本字段见[发现记录](./_sources/DISCOVERY.md#每周源实际止点)和[续查差分](./_sources/EVIDENCE.md)。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [01-20～26 Daily](./_sources/DISCOVERY.md#daily-复用)；复用 [Operator 的 01-24 BJT 原件](../../01/25/README.md#4-证据与知识整合)。 | 受阻 | 指定旧 Research 日档未恢复；具名 Operator 事件有证据，不外推整源。 |
| SRC-ANTHROPIC | 复用 [01-22 独立结果](../../01/22/README.md)，仅保留研究证据权限范围。 | 受阻 | 01-19～25 部分历史 Research 切片不复原；见逐日 §5。 |
| SRC-GOOGLE-AI | 复用 [01-23、01-24 的机构和去重记录](../../01/23/README.md)；Chain of Agents 是已在先发表家族的官方说明。 | 受阻 | 部分 History Pubs 切片缺失；指定 Google/OpenReview 家族保持范围排除。 |
| SRC-META-AI | [Daily 来源表](./_sources/DISCOVERY.md#daily-复用) 的机构切片，与作者论文证据分开。 | 受阻 | 未恢复相应 FAIR Research 日档；不以作者论文证明机构覆盖。 |
| SRC-QWEN | [01-22 的全批 MoE 均衡](../../01/22/README.md#4-证据与知识整合)；不把归档另计。 | 受阻 | Daily 仍留有历史日档缺口；旧稿 01-26/27 版本不移入本窗。 |
| SRC-DEEPSEEK | [01-21 R1 发布与在先 PDF](../../01/21/README.md#4-证据与知识整合)，其后 arXiv 是同事件归档。 | 已检查 | 无新增具名日档任务。 |
| SRC-MOONSHOT | [01-21 Kimi k1.5](../../01/21/README.md#4-证据与知识整合)、[01-24 作者仓先公开补证](../../01/24/README.md#5-缺口与下一步)。 | 受阻 | 部分 1 月平台博客档不可复原，不影响具名首公开。 |
| SRC-TENCENT-HUNYUAN | 七份 Daily 的明确授权排除，整源未访问、未代查、未走替代入口。 | 受阻 | 用户边界，并非材料不存在或重试待办。 |
| SRC-ZAI | 复用 Daily 的官方 Research、发布说明与 CogAgent 指向。 | 受阻 | 对应日的 1 月官方研究目录未恢复；无具名当窗原件足以关闭。 |
| SRC-BYTEDANCE-SEED | 复用 [UI-TARS 作者预览](../../01/22/README.md)、[Doubao 及作者论文](../../01/23/README.md)；VDA 按旧稿具名 arXiv 差分。 | 受阻 | 历史目录非完备；日级已证条目与周增量分开。 |
| SRC-BAIDU-ERNIE | [Daily 来源表](./_sources/DISCOVERY.md#daily-复用) 的中文技术目录、作者仓及同期查询。 | 受阻 | 1 月精确历史切片未恢复。 |
| SRC-XIAOMI-MIMO | 复用 [七份 Daily](./_sources/DISCOVERY.md#daily-复用) 的 4 月后研究源边界。 | 不适用 | MiMo 研究发布尚未到目标周。 |
| SRC-MINIMAX | 复用 MiniMax-01 的 01-15 已知窗外日签及 [日报技术目录记录](../../01/24/README.md#2-来源覆盖)。 | 受阻 | 1 月历史档与迁移入口未完整恢复。 |
| SRC-ARXIV | [Daily 主题切片](./_sources/DISCOVERY.md#daily-复用)与 01-22 `cs/new`、01-24 `cs.AI/new` 具名差分、同 DOI 登记；不重扫十二类，不用 Catchup。 | 受阻 | 01-19 原始日档未恢复；跨日材料和晚版见 §5。 |
| SRC-MISTRAL | [Research 历史专题](https://mistral.ai/news/?category=Research)，到 01-13 / 01-16 / 01-30 相邻事件。 | 已检查 | Codestral 25.01 明确窗外。 |
| SRC-AI2 | [Papers](https://allenai.org/papers) 与 [Research 历史切片](https://allenai.org/research?o=81)，01-21 ScholarQA 至 01-30 Tülu 405B。 | 已检查 | 03-05 修订和 2024 表格生成方法不回填。 |
| SRC-BLACK-FOREST-LABS | [Research](https://bfl.ai/research) 可见到 05-29；补到 [01-16 Finetuning API](https://bfl.ai/blog/25-01-16-finetuning)。 | 受阻 | 所列窗口早于 Research 可见端点，未恢复 1 月原始完整研究切片。 |
| SRC-PHYSICAL-INTELLIGENCE | [Research 主页](https://www.pi.website/) 的 01-16 FAST 到 02-04 权重/代码。 | 已检查 | 两个边界事件窗外。 |
| SRC-WORLD-LABS | [Research & Insights](https://worldlabs.ai/blog) 中 2024-12-02 前期 3D 工作与 2025-09-16 下一条主题研究。 | 已检查 | 可见主题切片无窗内项。 |
| SRC-SSI | [Updates](https://ssi.inc/updates) 3 条，从 2024-09-04 到 2025-07-03 与 2026-07-26。 | 已检查 | 无窗内技术条目。 |
| SRC-REFLECTION-AI | [Blog](https://reflection.ai/blog) 与 [Newsroom](https://reflection.ai/newsroom) 的可见研究/新闻端点，另定点核 Asimov 官方线索。 | 受阻 | 现行官方早档不能重建目标周；不从晚版博客推断机构尚未成立。 |
| SRC-AMI-LABS | [官方启动说明](https://amilabs.xyz/updates) 2026-03-10。 | 不适用 | 注册的公开研究源启动晚于目标周。 |
| SRC-THINKING-MACHINES | [Connectionism](https://thinkingmachines.ai/blog/) 的可见起点 2025-09-10；[News](https://thinkingmachines.ai/news/) 未发现本窗条目。 | 不适用 | 注册的公开研究栏目晚于目标周，不据此推断某个人员团队成立日。 |
| SRC-PRIME-INTELLECT | [官方 Blog](https://www.primeintellect.ai/blog) 01-06 / 01-21 / 01-28 段，01-21 正文 §4。 | 已检查 | 01-06 科学应用路线排除、01-28 TOPLOC 窗外。 |
| SRC-SAKANA-AI | [Blog](https://sakana.ai/blog/) 止于 01-15 / 01-30 邻接研究条目，GitHub 未有具名触发。 | 已检查 | 未扩扫所有 Git 工作。 |
| SRC-RECURSIVE | [Updates](https://recursive.com/updates) 的最早可见官方研究 2026-06。 | 不适用 | 注册的公开研究序列晚于目标周。 |
| SRC-MIND-LAB | [官方研究组介绍](https://macaron.im/mindlab/research/building-ai-that-learns-from-real-experience) 发布 2025-12-01。 | 不适用 | 公开研究组入口不在目标周。 |
| SRC-SAND-AI | [组织](https://github.com/SandAI-org)、[MAGI-1](https://github.com/SandAI-org/MAGI-1)、[MagiAttention](https://github.com/SandAI-org/MagiAttention) 的 2025-04 发布锚点。 | 不适用 | 两个注册工程源未在本窗发布；不因 MAGI 名字把一月论文当其一月代码。 |
| SRC-EVERMIND | [主页](https://evermind.ai/) 的 EverCore、[EverOS 变更](https://github.com/EverMind-AI/EverOS/blob/main/CHANGELOG.md)，核组织身份防混。 | 受阻 | 未有可枚举的目标窗历史目录，后期代码不证明当周有无公开。 |
| SRC-METR | [Research](https://metr.org/research/) 至 01-31 机构评估及前一批；[Updates](https://metr.org/blog/) 区分组织新闻。 | 已检查 | 01-31 评估发布窗外，不拿测试日代发布日。 |
| SRC-PYTORCH | [2.6 RC](https://dev-discuss.pytorch.org/t/pytorch-release-2-6-0-final-rc-is-available/2748) BJT 01-18；[2.6 正式 GitHub Release](https://github.com/pytorch/pytorch/releases/tag/v2.6.0) BJT 01-30；[wheel](https://pypi.org/project/torch/2.6.0/) 亦 BJT 01-30。 | 已检查 | 不从配套 Triton 推 PyTorch 发版。 |
| SRC-MEGATRON-LM | [仓](https://github.com/NVIDIA/Megatron-LM)与 [0.9.0](https://pypi.org/project/megatron-core/0.9.0/)、[0.10.0](https://pypi.org/project/megatron-core/0.10.0/) 原始 artifacts；前为 2024-10-24，后为 BJT 02-18。 | 已检查 | 针对可安装版本与具名训练机制，GitHub 后加标签不代首次包公开。 |
| SRC-DEEPSPEED | [0.16.3](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.16.3) 与 [0.16.2 差分](./_sources/EVIDENCE.md#deepspeed-0163-精确实现)；深查 ZeRO-3 leaf。 | 已检查 | 未运行 GPU 或比较峰值。 |
| SRC-VERL | [仓](https://github.com/verl-project/verl) 与 [0.1](https://pypi.org/project/verl/0.1/) 和 [0.2](https://pypi.org/project/verl/0.2/)；包端点 2024-12-11 UTC 至 2025-02-15 UTC。 | 受阻 | 精确早期仓发布切片未恢复；包时间只证安装事件。 |
| SRC-VLLM | [0.6.6.post1](https://github.com/vllm-project/vllm/releases/tag/v0.6.6.post1) 到 [0.7.0](https://github.com/vllm-project/vllm/releases/tag/v0.7.0)，核 R1 带来的新增机制与已经能加载的路径。 | 已检查 | 0.7.0 的 V1 与 sleep/wake 窗外。 |
| SRC-SGLANG | [0.4.1.post6](https://pypi.org/project/sglang/0.4.1.post6/) 到 [post7](https://pypi.org/project/sglang/0.4.1.post7/) 和 [0.4.2](https://github.com/sgl-project/sglang/releases/tag/v0.4.2)，补标签列表不显的 post7 包。 | 已检查 | post7 精确差分见 §4，未核运行或把旧 session/MLA 当新机制。 |
| SRC-TRITON-LANGUAGE | [3.2.0](https://github.com/triton-lang/triton/releases/tag/v3.2.0) 官方日期 01-22；[包时间和 TTIR 定点差分](./_sources/EVIDENCE.md#triton-320发布标签之外的标准审阅)。 | 已检查 | 不重扫全部 553 个提交，不推吞吐。 |
| SRC-FLASHINFER | [0.2.0](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.2.0)、[post1 包](https://pypi.org/project/flashinfer-python/0.2.0.post1/) 01-09 到 [post2](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.2.0.post2) 01-31 UTC。 | 已检查 | 可安装发布序列无窗内项，不据此枚举全部 PR。 |
| SRC-NCCL | [2.25.1 官方说明](https://docs.nvidia.com/deeplearning/nccl/release-notes/rel_2-25-1.html) 与 [01-24 wheel](https://pypi.org/project/nvidia-nccl-cu12/2.25.1/)，[01-27 标签](https://github.com/NVIDIA/nccl/releases/tag/v2.25.1-1) 窗外。 | 已检查 | 说明仅硬件支持和 NVTX 增强，不当作集体通信机制或 RAS 当周证据。 |
| SRC-HF-TRANSFORMERS | [4.48.1 精确 source diff](./_sources/EVIDENCE.md#v4480--v4481-trainer-深入)；邻接 4.48.2 BJT 01-31。 | 已检查 | 纠错仅归精确 Trainer 路径；普通模型兼容修复不另入。 |
| SRC-KSERVE | [0.14.1](https://github.com/kserve/kserve/releases/tag/v0.14.1) 到 [0.15.0-rc0](https://github.com/kserve/kserve/releases/tag/v0.15.0-rc0)；窗内 [#4207](https://github.com/kserve/kserve/issues/4207) 是停用 proposal，[#4455](https://github.com/kserve/kserve/pull/4455.patch) 的实际方案更晚。 | 已检查 | 不从 proposal 推出请求 drain、停止语义已经上线。 |
| SRC-RAY | [ray-2.41.0](https://github.com/ray-project/ray/releases/tag/ray-2.41.0)、[排空节点更正](https://github.com/ray-project/ray/pull/49517.patch) 与 [DAG 回归更正](https://github.com/ray-project/ray/pull/49118.patch)。 | 已检查 | 精确发布修复，非当周首次公开全部 PR。 |
| SRC-MCP | [spec 发布](https://github.com/modelcontextprotocol/modelcontextprotocol/releases) 2024-11-05 标签 BJT 01-18 到 2025-03-26，Python SDK 1.2.0 与 1.2.1 邻接出窗。 | 已检查 | 不把窗外传输或授权内容前置。 |
| SRC-OPENREVIEW | [ICLR 会历](https://iclr.cc/Conferences/2025/Dates)和 [Daily 的具名根帖复核](../../01/24/README.md#5-缺口与下一步)。 | 受阻 | 仅授权边界内公开事件；指定家族不访问；通知日不是一批新稿首发。 |
| SRC-JAX | [0.5.0 改动](https://docs.jax.dev/en/latest/changelog.html#jax-0-5-0-jan-17-2025)：发布日期和安装 artifact BJT 最晚到 01-18。 | 已检查 | 窗外，不因此常扫 JAX。 |
| SRC-TENSORRT-LLM | [旧 R1 工件触发](./_sources/DISCOVERY.md#按需触发及当窗确认)；0.16.0 与 0.17.0 包/标签分别在前后窗。 | 已检查 | 不把 0.17 的 backend 或 Blackwell 承诺归本周。 |
| SRC-LLAMA-CPP | [R1-Distill-Qwen-GGUF #11324](https://github.com/ggml-org/llama.cpp/issues/11324) 兼容修复线索。 | 已检查 | 仅 tokenizer 加载/适配，不是当周完整 MLA 后端或可比性能。 |
| SRC-MLSYS | [2025 Proceedings](https://proceedings.mlsys.org/paper_files/paper/2025) 只查正式会议批次信号。 | 未触发 | 不从整届论文链接推断当周首次公开。 |
| SRC-USENIX | [NSDI 25](https://www.usenix.org/conference/nsdi25)、[FAST 25](https://www.usenix.org/conference/fast25) 检查会期及正式批次线索。 | 未触发 | 未确认当窗新官方批次，未浏览全会论文。 |
| SRC-MLCOMMONS | [Inference Datacenter](https://mlcommons.org/benchmarks/inference-datacenter/) 已看评测轮次入口。 | 未触发 | 无具名当窗发布触发。 |
| 表外：[Scale AI / CAIS](https://scale.com/blog/humanitys-last-exam-results) | 核 HLE 当窗作者发布与后发 preprint 的独立身份。 | 已检查 | 仅评测设计，不取题项或危险领域内容。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [SGLang 0.4.1.post7](https://pypi.org/project/sglang/0.4.1.post7/) | 2025-01-20 | 过滤或合并动态 batch 时保持按请求的采样处理范围；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`INFER-SGLANG` [Ch51](../../../../books/part-05-inference-system/51-sglang.md#structured-generation-也是-runtime-state) |
| [INTELLECT-MATH](https://www.primeintellect.ai/blog/intellect-math) | 2025-01-21 | 同 RL 配置下的策略初始化与达到质量门的在线开销；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`TRAIN-GRPO` [Ch33](../../../../books/part-04-training-system/33-grpo.md) |
| [Transformers v4.48.1 梯度累积纠错](https://github.com/huggingface/transformers/releases/tag/v4.48.1) | 2025-01-21 | 修复全累积窗口分母传递及 fallback 条件；3 + 2 + 2 = 7 | 深入完成 | 整合：`TRAIN-DISTRIBUTED-TRAINING` [Ch36 Data Parallel](../../../../books/part-04-training-system/36-distributed-training.md#最简单的扩展data-parallel) |
| [Ai2 ScholarQA](https://allenai.org/blog/ai2-scholarqa) | 2025-01-21 | 先抽可回查引文再定问题分节，公开代价和反侧；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`AGENT-RAG` [Ch76](../../../../books/part-07-agent/76-rag.md) |
| [DeepSpeed 0.16.3 ZeRO-3 leaf 快路径](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.16.3) | 2025-01-22 | 叶组缓冲与依赖反馈由逐参数切换到组边界；2 + 2 + 2 = 6 | 深入完成 | 整合：`TRAIN-DEEPSPEED` [Ch41 Parameter Lifecycle](../../../../books/part-04-training-system/41-deepspeed.md#stage-3-parameter-lifecycle) |
| [Condor](https://arxiv.org/html/2501.12273v1) | 2025-01-22 | 显式主题预算、题型展开与生成后精炼；2 + 1 + 2 = 5 | 标准完成 | 仅报告：套件对照不足以独立归因于标签树 |
| [InternLM-XComposer2.5-Reward](https://arxiv.org/html/2501.12368v1) | 2025-01-22 | 同多模态评分器跨 PPO、采样选择和数据检查，但评价权限不同；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`TRAIN-RLHF` [Ch31](../../../../books/part-04-training-system/31-rlhf.md) |
| [Video Depth Anything](https://arxiv.org/html/2501.12375v1) | 2025-01-22 | 区分局部滑窗过渡平滑与跨窗尺度漂移；2 + 1 + 2 = 5 | 标准完成 | 仅报告：关键长程佐证为有限定性对照，未采无限稳定主张 |
| [MMVU](https://arxiv.org/html/2501.12380v1) | 2025-01-22 | 用时间证据标注和错因拆分识别视觉任务里的文本捷径；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) |
| [CUT3R](https://arxiv.org/html/2501.12387v1) | 2025-01-22 | 真实观测持续更新场景 token，不写回的虚拟几何读口；2 + 2 + 3 = 7 | 深入完成 | 已有覆盖：`MULTIMODAL-WORLD-MODELS` [Ch25 观测校正](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md#persistent-world-state-需要流式更新与观测校正) |
| [Taming Teacher Forcing](https://arxiv.org/pdf/2501.12389v1) | 2025-01-22 | 帧内 mask 与跨帧已完成状态分开，显式训练历史条件；2 + 2 + 3 = 7 | 深入完成 | 整合：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24 跨帧记忆](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#视频-ar-可以分离帧内精确路由与跨帧记忆) |
| [Autonomy-of-Experts](https://arxiv.org/html/2501.13074v1) | 2025-01-23 | 用专家低维前段激活范数路由，改变稀疏计算开始的位置；2 + 2 + 3 = 7 | 深入完成 | 整合：`MODEL-MOE` [Ch21 Expert 自激活](../../../../books/part-02-model/21-moe.md#从中心-top-k-到-expert-自激活控制面并未消失) |
| [Ray 2.41.0 调度纠错](https://github.com/ray-project/ray/releases/tag/ray-2.41.0) | 2025-01-23 | 空余容量与接收新任务的节点资格分开；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`PLATFORM-GPU-SCHEDULER` [Ch63](../../../../books/part-06-ai-infrastructure/63-gpu-scheduler.md#filterscore-与-bind) |
| [Triton 3.2.0 显式循环展开接口](https://github.com/triton-lang/triton/tree/v3.2.0) | 2025-01-23 | 普通 `tl.range` 的 factor 沿前端进入 TTIR pass，版本边界可测试；1 + 2 + 2 = 5 | 标准完成 | 仅报告：现有循环优化的版本级控制，不代表新跨层机制 |
| [Humanity’s Last Exam 作者发布](https://scale.com/blog/humanitys-last-exam-results) | 2025-01-23 | 发现旧测量天花板后引入专家筛选与保留集，结果仍相对于筛选人口；1 + 2 + 2 = 5 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#第二个不变量评估结论总是相对于分布) |
| [Debate Helps Weak-to-Strong Generalization](https://arxiv.org/html/2501.13124v1) | 2025-01-24 | 强模型论据辅助弱监督构造，区分教师改善与学生结果；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`TRAIN-RLHF` [Ch31](../../../../books/part-04-training-system/31-rlhf.md#weak-to-strong-不能只用-capacity-mismatch-解释) |
| [Video-MMMU](https://arxiv.org/html/2501.13826v1) | 2025-01-24 | 配对无视频/有视频区分知识适用与失去原正确答案；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) |
| [Image Generation with CoT](https://arxiv.org/html/2501.13926v1) | 2025-01-24 | 中间样本清晰度、是否续算、终态择优分成不同判分；2 + 2 + 2 = 6 | 标准完成 | 仅报告：当前净成本和独立任务覆盖不足以替换长期验证规则 |
| [Fast3R](https://arxiv.org/html/2501.13928v1) | 2025-01-24 | 批联合视图转移配准成本，有别于在线状态递推；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION` [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#多视几何读取与压缩) |

## 4. 证据与知识整合

### [SGLang 0.4.1.post7](https://pypi.org/project/sglang/0.4.1.post7/)

已校验发行方的 [post6/post7 带 hash 源码](./_sources/EVIDENCE.md#sglang-041post7-精确包对照)。新行为是把请求级采样策略的归属一起带入动态 batch：过滤时随保留行重索引，合并时按同一行顺序拼接，对未绑定该策略的半批补空。退一步仍可把异质请求拆批，以额外调度/少共享换简单的绑定关系。会话树在 post6 已存在，typed result 并不自动证明调度算法或运行时加速。Ch51 已把约束状态绑定到实际 token/KV 进度与回退边界；该版本是 batch 维保持同一绑定的实现例，不提供运行、性能或不可信插件安全保证。

### [INTELLECT-MATH](https://www.primeintellect.ai/blog/intellect-math)

官方 01-21 Better Initializations / Performance：作者对 Qwen-7B-Math 比较两种 SFT 初始化后的在线 PRIME-RL（自述 setup/data 同）。早期 checkpoint 到对照质量为 47 对 592 RL steps、约十分之一 RL GPU 小时。SFT 各约 733k 与 230k，teacher、轨迹长度与制备也同时变；网页另以 766k 描述扩数据前规模，不把两种口径合并。SFT checkpoint 有冗长自问、循环，RL 后观察到长度下降，不能归因于某个算法。造数、筛选、SFT、在线采样和验收均计入全生命周期；缺严格全成本、泄漏及地域对照。Ch33 已用 R1-Zero/R1 区分初始策略与 RL 并保留 cold-start 代价；本项补一条历史实验，不修改原则，也不把 PRIME-RL 写作 GRPO。

### [Transformers v4.48.1 梯度累积纠错](https://github.com/huggingface/transformers/releases/tag/v4.48.1)

确切比较 [4.48.0/4.48.1 Trainer、loss 和回归报告](./_sources/EVIDENCE.md#v4480--v4481-trainer-深入)。原版在接受 loss kwargs 的分支漏传 `num_items_in_batch`；补丁恢复统一传递，且 fallback 只在模型不接收该参数且无自定义 loss 时除以累积次数。`sum/count` 与 `mean` 为不同目标口径，`labels != -100` 和 causal shift 后的标签人口须另核，不能以接受 kwargs 推出实际消费。PR 只支持其受限 loss 对照，不证明任意 rank/后端正确。Ch36 保留原公式，加入「计数存在→分支传递→consumer 实际使用」的历史反例及按同样本验单步梯度的办法。

### [Ai2 ScholarQA](https://allenai.org/blog/ai2-scholarqa)

取 01-21 发布的 Corpus、Section Planning、Learnings：检索重排后先抽回链片段，再由其安排分节和逐段生成。证据优先也会带来拉入外围材料、局部连贯性下降和更高等待；是作者观察，未见同预算证据顺序独立消融。旧 [ArxivDIGESTables](https://aclanthology.org/2024.emnlp-main.538/) 已有 schema/value 两段，03-05 的代码和语料更新不是当窗能力。Ch76 小结已把候选、证据接纳、context 分配与 attribution 分成各自的步骤，也保留原文回查和不足时拒答；无需另写领域应用条目。

### [DeepSpeed 0.16.3 ZeRO-3 leaf 快路径](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.16.3)

精确版本文件和 [#6694](./_sources/EVIDENCE.md#deepspeed-0163-精确实现) 证实：选中 leaf 时改变逐参数 dependency / 内存反馈粒度，仍等待真实 collective 并按后端规则管理消费流及临时缓冲；不把释放内存的调用视为全设备同步。增加组工作集驻留与后端依赖正确性压力；非 leaf 和未启用阈值保持旧路径，不宣布吞吐/峰值。Ch41 已将这段放在原有 v0.18.6 之前：一次 gather 内管理的粒度，与多个消费者合并一次 in-flight gather 是两条独立的取舍。

### [Condor](https://arxiv.org/html/2501.12273v1)

v1 §3/Fig.2 与 §4–7/Tables 1–2：先由多层知识标签生成题型/难度，再用反思等步骤精炼并做 SFT。由初始集到精炼集可验证整个制备流程在所测偏好指标上的差异；GPT-4o 判分和问题分布同时限制结论，知识测试差距小，不能由偏好提升推出新增可靠知识。当前只保留「配额设计可控、质量另验」的一项实例，不把标签树绑定为常设 SFT 机制。

### [InternLM-XComposer2.5-Reward](https://arxiv.org/html/2501.12368v1)

v1 §§3–5：将隐状态聚合到 scalar score，供 PPO、同策略多 seed BoN、以及发现疑似图文/视频错配。VLRewardBench 准确率与聊天基准是不同评价，Fig.2 低分样本是诊断展示，不等于误删率或清洗后的端到端净收益；消融中长度约束与 judge 偏好有反侧。Ch31 已把 reward proxy、训练 policy 和发布时独立 evaluator 分权；相同 RM 被多阶段复用不是三份外部证据。

### [Video Depth Anything](https://arxiv.org/html/2501.12375v1)

精确 v1 可读 HTML §3.3、Fig.3、Table 5/Fig.7 均匹配题名与 ID。短窗模型摄入邻窗重叠与稀疏旧锚；重叠段插值处理接缝，anchor 负责不同时间尺度的 scale/shift 参照。最多 500 帧量化下普通邻窗对齐表现可相近，7,320 帧例只支持一种可见漂移反侧；旧锚重复使用、未来帧输入、再求值均付费，不是零等待流式、任意时长或跨窗真实深度保证。v1/v2 仅比对这条命题相关的机制和消融行，两处一致，不另计重要修订；不推两个版本全文相同。

### [MMVU](https://arxiv.org/html/2501.12380v1)

只审一般评测机制：v1 §§3.2、4.1–4.2、5 以相关时间区段、去音频/弱化屏幕文字、不同回答形式制约文本捷径；错例人工归因仍观察到模型绕过视频依赖。后验归因与同题无视频干预不同，闭源/开源输入帧数、judge 与部分子样本测试也不统一，不能按榜单推视觉因果。Ch66 的分布、可见条件与完整评估身份已经承载该限制。本报告不读取或复述领域试题、科学用途或可操作内容。

### [CUT3R](https://arxiv.org/html/2501.12387v1)

v1 §§3–4、Fig.3：真实新图的 patch token 与场景 token 双向交互得到更新与读出；虚拟相机查询利用已有状态预测 pointmap，不以预测写回为新增真实观测。§4.5/Table 5 在 7-Scenes、NRGBD 对照在线与冻结最终状态的 revisiting；后者允许看完整场景再回看，测的是补充观测后的价值，不是在线指标。Limitations 明确无 global alignment 可漂移、较远虚拟视角变糊。保先前图像可再读或离线全局配准作反侧，固定状态不代表所有输出保存成本常数，也不是动作动力学。Ch25 的「Persistent World State 需要流式更新与观测校正」已明确真实观测的写权及漂移回退，后一节还区分版本化的假设读口和生成结果不写回；本项仅作已有规则的早期实例。

### [Taming Teacher Forcing](https://arxiv.org/pdf/2501.12389v1)

精确 v1 PDF §§3–5、Fig.4/5：帧内按 mask 迭代，帧间按时间推进；CTF 从完整的过去帧读条件，MTF 的训练条件另有 mask。UCF-101 首帧条件的作者对照显示 CTF 的 FVD 更好而逐帧 FID 略差；64 次帧内迭代、codec、缓存驻留照付。动态间隔/加噪对未来生成错误仅为有限缓解；不拿 Kinetics-600 的其他预算或不同 VAE 报普适加速。Ch24 已在 Teacher Forcing 与块内并行的既有段落中加入这组双指标反侧；完整可见也不等部署时的自产历史无误。

### [Autonomy-of-Experts](https://arxiv.org/html/2501.13074v1)

v1 §2/Alg.1、§3.2/Alg.2 和 §4.1/Table 5 区分两个选择：在现成 MoE 上用完整中间激活代 router 的实验很贵；从头设计 AoE 时所有专家先做低维投影并据范数排序，只有 top-k 继续计算，低维结果可复用。取消独立 router 不等只为 k 个专家读前段权重。表 5 作者训练吞吐最高约传统 MoE 的 97% 且多占内存；顺序 expert 设置与实际 EP 不同，不能接受文中理想负载推算作实测收益。Ch21 在已有「专家内部评分后用阈值决定动态 fanout」段落后补入这条保留中心 Top-K 的分支，不动通信章节。

### [Ray 2.41.0 调度纠错](https://github.com/ray-project/ray/releases/tag/ray-2.41.0)

v2.41.0 Core 发布将 [#49517](https://github.com/ray-project/ray/pull/49517.patch) 纳入可安装版本；调度测试特意使 local node 仍有空余资源但已经 draining，避免偏好该节点。该回归关注候选资格，不验证运行中作业终止、迁移、资源回收或 GPU 尾部。另读 [#49118](https://github.com/ray-project/ray/pull/49118.patch) 的 compile DAG 多返回依赖修复与回归测试，保留为实现纠错旁证，不作为同一个调度命题或额外家族。Ch63 的 Filter/Score/Bind 已要求先判可行再优化，回收协议另处理在途状态；Ray 修复是既有不变量的反证实例。

### [Triton 3.2.0 显式循环展开接口](https://github.com/triton-lang/triton/tree/v3.2.0)

官方日签 01-22；时间明确的 wheel 为 BJT 01-23。源代码定点比较证实 [3.2.0 TTIR 路由](./_sources/EVIDENCE.md#triton-320发布标签之外的标准审阅)，而不是 promotion 标签提供的结论：`tl.range` 的显式 factor 从参数到 `scf.for` 元数据，再由 LoopUnroll 消费；测试只是数 IR 中的原子 op，余数循环仍可能存在。没有实测 SASS、寄存器压力、spill 或 kernel 净速；保原不展开/静态展开分支，不新增 Books owner。

### [Humanity’s Last Exam 作者发布](https://scale.com/blog/humanitys-last-exam-results)

只核首发公告的 Testing Methodology：征题不是公开完整题集，发布记录说明专家审校、既有模型筛选和保留部分题目的评价策略。它改变的是题目人口/版本，不能把通过筛选的模型排序变成开放域能力或校准保证，也不能用稍后 arXiv 窗外登记覆盖作者公开。Ch66 第二不变量已说明题库分布、可见条件、不可复用的独立 holdout 与评分器权限。这里不包含任何题项、危险领域内容、试验或复现实操。

### [Debate Helps Weak-to-Strong Generalization](https://arxiv.org/html/2501.13124v1)

[01-24 官方日榜 New 栏](./_sources/EVIDENCE.md#日榜和重要修订定点恢复)确认日期，不采用 v1 提交日。v1 §§3–5、Tables 2/4：先让弱评审在训练时利用强模型给出的竞争论据，再将其生成的弱标签用来训练较强 student；额外金标、论据长度、ensemble 和额外计算的作用不能从组合结果中全部隔离。7B/14B、二分类 QA 及偏好任务的相对恢复支持一种监督构造，不是弱人类可普遍验强模型，更不证明监督主体有真值权。Ch31 已把强模型侧输入用于改造弱标签，以及原金标/held-out/同错风险分开；本项作为文本论据形式的受限对照，不替既有规则。

### [Video-MMMU](https://arxiv.org/html/2501.13826v1)

精确 v1 §3–5、Fig.5 以同题看前/看后作配对；正确翻转和错误翻转分别保留，净增益受初始正确率分母制约，接近满分时小分母会放大变化；加转录可提升某些阶段，也可损 adaptation。只证明当次 test-time 条件化表现，不证明模型学到能持久迁移的知识。Ch66 已有同题双向 flip、人口和比较空间的规则，纳入作方法参照而不复制 benchmark 清单，不采用任何领域题项。

### [Image Generation with CoT](https://arxiv.org/html/2501.13926v1)

精确 v1 §3/Fig.4/Table 3、§4/Table 4：Show-o 渐进图像在过模糊时不可判断，先门控可辨识度，再判候选是否续算，终局择优另算；当全部候选被拒仍有作者实现的选择回退，不是证明不可救回。GenEval 的所测增益与 best-of-20、判分器训练、迭代 DPO 及生成步数绑定，额外细化并非免费；Table 4 的自纠训练单独低于 base。保留为视觉中间状态何时可评分的版本证据，现有 Ch24 的生成/验证边界不因一次榜单替换。

### [Fast3R](https://arxiv.org/html/2501.13928v1)

精确 v1 §3.3、Tables 1/3/4、§5：先独立编码，再将已到达的所有 view patch 一起做全连接 attention，读出 local/global pointmaps；第一图仍定义全局坐标身份。与成对图像加后处理配准的较快作者对照受视图数、分辨率、设置与数据约束，Table 3 的部分 DUSt3R 用 224 尺寸才适配显存；一次前向不意味着线性资源增长或线上每到一帧增量维护。Ch23 的 FUSER 段已经比较联合预测与成对匹配再全局优化，FlashVGGT 段区分全局跨帧 attention、坐标与历史读取成本；Fast3R 用于和 CUT3R 区分部署负载，不另设 owner。

### 跨日综合：策略初始化与更新实现不是一层

[R1/Kimi 的日报原件](../../01/21/README.md#4-证据与知识整合)与 Prime 都改变「在线采样从哪种策略开始」，预算、监督信号和后续处理不同，不能合算一个冷启动提速。Transformers 的纠错在下一层：模型与数据完全相同也可能因分母没有传到 consumer 而实质改变优化目标。两层须分别保留同质量和同更新校验；相似 loss 曲线不能把两类差异抹平。

### 跨日综合：分批训练与在线执行都需要明确状态资格

[Qwen 全批 MoE 均衡](../../01/22/README.md#4-证据与知识整合)改变均衡信号的统计人口，[日报中的 Glinthawk/AdaServe](../../01/23/README.md#4-证据与知识整合)分别涉及多层执行和按 SLO 管理推测计算。共同教训仅是「观察状态和允许执行的条件不可混用」：DeepSpeed availability、Ray 节点 draining、MoE 负载统计不是同种状态变量，不能把跨材料类比写成直接谱系或性能证据。

### 跨日综合：观测证据与滚动生成各有更新权限

[Zep 的 01-22 证据](../../01/23/README.md#4-证据与知识整合)把来源和事件时间分开；CUT3R 的读取不取得写入真实观测的资格，Video Depth Anything 的历史锚也不等真值。MAGI 的完整历史只是当前生成模型的条件，不能当场景事实。与 [已验收 VideoLLaMA 3](../../01/24/README.md#4-证据与知识整合) 的媒体表示接口相比，这些是状态生产和消费的不同层，不应按同一准确率轴排名。

## 5. 缺口与下一步

- **本窗终态保留项**：Daily §5 逐机构未恢复的日档、01-19 arXiv 原始日切片，以及 §2 的 BFL / Reflection / EverMind 与 verl 早期发布史；没有精确原件不支持正面证据、Books 或无遗漏断言。接受对应入口的当年带日期主题记录、具名官方原始发布或精确包/代码与可复查公开事件，仅重开该来源和日期。混元及指定 Google/OpenReview 家族是授权排除，不发请求、不走替代入口。
- **窗外，不阻塞本窗**：DeepFlow、CoRAG 的 arXiv 归属 01-27，Qwen2.5-VL、1M 等不按旧 01-20～26 窗口继承；只在相应归属材料持有者处按精确证据定点处理。本周不创建或修改其他周/日。

## 6. 复核

复核者：主协调（非 W04 报告原作者、非本周四处 Books 写入者）

结论：通过

逐一核对七份 Daily 的路径、标题、连续窗口和 §6，按[首批准入与确版记录](./_sources/EVIDENCE.md)核对 19 项新增家族。回读官方机制及其反侧：包内采样掩码、训练分母的真实消费者、ZeRO leaf、Ray 排空和 Triton 展开均核到真实实现或测试；作者发布和论文的主张按实际实验限制，未用摘要或后发版本代替。在 Ch21、Ch24、Ch36、Ch41 的实际正文与上下文分别复查选前成本、帧级反侧、有效标签人口和调度等待；CUT3R 与 Ch25 现有写入权限对照后关闭为已有覆盖。四处限于静态与原论文证据，未复现。

关键排除复核：Video Depth Anything 版本差额、HLE 作者公开与预印本分别对时、Ray 变更对节点资格的纠错范围。分层样本为窗外的 DeepFlow、Qwen2.5-VL，已由 Daily 处理的 R1，NCCL 的硬件兼容说明，KServe 的开发提案，视觉个性化 TokenVerse，共 6 项；不外推到未抽检的排除。`python3 -B scripts/validate_research.py --report papers/2025/weekly/2025-W04/README.md` 的 V3 结构校验独立于以上语义结论。
