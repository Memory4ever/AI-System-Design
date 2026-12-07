# Weekly Research — 2026-W33

**规范：** V3
**窗口：** 2026-08-09 ～ 2026-08-15
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-11-22T19:02:38+08:00

按 08-16 运行周日的 ISO 周号归档，复用 [08-10～16 七份验收日报](./_sources/RESEARCH.md#七个日窗)的补充自然日。按 2026-11-22 恢复授权冻结既有候选的身份、日期及有效证据；[旧档](./_sources/RESEARCH.md#冻结旧档)原 08-10～16 口径不改写，本周按现合同归档。新核的证据与旧时段并列，不继承旧评分或已撤回的完成声明。

## 1. 结论

**分布式推理首先要让执行状态的含义跨节点保持一致。** vLLM 的 NIXL 租约修正说明：同一条跨节点截止值不能直接按两个节点的单调钟比较。改为传剩余保留时长，接收方据本地时钟起算；到期仍不等于远端读写已经退出。这项长期机制已进 Ch55，并获非写入者写后复核。本周另见三种不同的兼容边界：FlashInfer 的低比特权重比例与输入比例不应共用同一参数；NCCL 让某些设备侧等待能返回超时但不改变完成含义；verl 区分恢复后保留的已完成样本和需要重提的请求。

本轮新增 **17 个评分候选家族**，均已完成相应证据审阅，其中 5 篇来自旧具名发现差额、3 项机构技术发布、9 项工程发行家族。另复用七个已验日窗与旧档的 25 个材料身份，不将其与本轮候选简单相加；旧 discovery 只有身份不是已评候选，其 32 行现按[逐项处置](./_sources/RESEARCH.md#旧具名发现的-32-条差额)分流。没有自行运行 GPU、集群、模型服务或安全复现。具名日期、原文与历史目录缺段见 §5。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [已验七日窗](./_sources/RESEARCH.md#七个日窗) §2；复用 Research、RSS 与具名补窗 | 已检查 | 不推断未标记的历史修订 |
| SRC-ANTHROPIC | 复用七日 Research 与具名 Multiagent 原版本日期判断 | 受阻 | Multiagent 历史版本和首发时钟未定；只保书目信息与防御范围 |
| SRC-GOOGLE-AI | 复用七日 DeepMind／Google Research 与 Gemini 具名卡 | 受阻 | 引用实际可见目录及具名材料，不补作完整 Publications 日切片 |
| SRC-META-AI | FAIR、Meta Blog 与已恢复的原发布资料 | 受阻 | 独立 Publications 历史切片缺段；不以 Blog 替代 |
| SRC-QWEN | 复用 Qwen Blog、作者模型原记录及 Code 版本说明 | 已检查 | 已验 Git、制品与公告分别归日，不以仓建日代首发 |
| SRC-DEEPSEEK | 复用官网／API 发布；区分 DeepSeek V4-Pro GA 与价格生效 | 已检查 | 不以 API 提供宣布代逐模型全面兼容 |
| SRC-MOONSHOT | 复用 Kimi 官网和已验具名发版 | 受阻 | 沿日报保留具体历史目录缺段 |
| SRC-TENCENT-HUNYUAN | 沿全源停止，复用既有记录；不触达、替代、委派或重试 | 受阻 | 合规历史目录和 ELR 首发时间 |
| SRC-ZAI | 复用 Research 与正式 GLM 具名制品、发布说明 | 已检查 | 08-15 日稿旧行原样保留，不以制品补件改期 |
| SRC-BYTEDANCE-SEED | 复用具名 Seed 作者正文与技术目录 | 受阻 | 08-15 BJT 独立 Blog 历史完整目录未恢复 |
| SRC-BAIDU-ERNIE | 复用已验技术 Blog／具名 release | 受阻 | 08-14 BJT 历史日切片保留 |
| SRC-XIAOMI-MIMO | 复用 Paper／Blog 和具名制品 | 受阻 | 08-14/15 BJT 历史 Blog 缺段 |
| SRC-MINIMAX | 复用中英技术 Blog 与具名 Music 3.0 等 | 受阻 | 08-15 BJT Agent Tech Blog 历史缺段 |
| SRC-ARXIV | 七日公告/联合日期、12 分类主题已验；沿旧档仅补[具名差额](./_sources/RESEARCH.md#旧具名发现的-32-条差额) | 受阻 | 保留日报具名早稿/日期保留项及周级 12322；不全量重抓 |
| SRC-MISTRAL | [News](https://mistral.ai/news/) 08-20 Retrieval → 08-11 欧洲基础设施与开放方案 → 08-04 Shieldstral | 已检查 | 08-11 是战略宣布，未见可改变技术选择的机制细节 |
| SRC-AI2 | [Papers](https://allenai.org/papers) 当前精选，日期化 [Latest](https://allenai.org/research?o=12) 09-01 BenchMIRT → 08-07 TutorMoments → 07-28 OlmoEarth | 受阻 | Latest 有可复查夹段，但缺独立 Papers 历史日片 |
| SRC-BLACK-FOREST-LABS | [Research](https://bfl.ai/research) 09-22 FLUX Action → 03-03 Flow；[Blog](https://bfl.ai/blog) 08-20 upscale → 08-04 video | 已检查 | 两个列表各保实际范围，不把后发 Video 规划当本周技术版 |
| SRC-PHYSICAL-INTELLIGENCE | 沿全源停止，不请求、替代、转交或重试 | 受阻 | 可合法提供的当期公开原件或明确解除 |
| SRC-WORLD-LABS | [Research & Insights](https://www.worldlabs.ai/blog) 09-01 Atlas → 07-28 R2S2R 与相邻公告 → 07-21 SceniX | 已检查 | 窗外出版/项目页不回填 |
| SRC-SSI | [Updates](https://ssi.inc/updates) 07-26 NVIDIA 合作 → 2025-07-03 | 已检查 | 合作不披露本窗新机制 |
| SRC-REFLECTION-AI | [Blog](https://reflection.ai/blog) 10-05 Beam → 2025-08-09；未触达 Newsroom | 受阻 | Blog 不替代 Newsroom 对应历史片 |
| SRC-AMI-LABS | [Updates](https://amilabs.xyz/updates) 可见日期回到 03-10 Launch | 已检查 | 限公开可见列表 |
| SRC-THINKING-MACHINES | [Connectionism](https://thinkingmachines.ai/blog/) 11-13 → 07-31 Open Weights；[News](https://thinkingmachines.ai/news/) 08-24 Grants → 07-30 Inkling-Small | 已检查 | 不按下游模型支持倒推作者新机制 |
| SRC-PRIME-INTELLECT | [Blog](https://www.primeintellect.ai/blog) 08-25 → 08-15 nanoGPT → 08-13 Kernel/Mixedbread → 08-07 Agent；[prime-rl](https://github.com/PrimeIntellect-ai/prime-rl/releases) 与 [Verifiers](https://github.com/PrimeIntellect-ai/verifiers/releases) 两侧标签 | 已检查 | 采用两篇技术原文；旧仓与支持关系不作新版本 |
| SRC-SAKANA-AI | [Blog](https://sakana.ai/blog/) 08-21 → 08-13 Chat → 08-10 Fugu → 08-05；读 Gemma 4 Fugu 原文 | 已检查 | Fugu 只支持本次 conductor 重训，08-13 不重计 |
| SRC-RECURSIVE | [Recent Stories](https://www.recursive.com/) 可见 10-21 → 06-11 初步研究 → 05-13 | 受阻 | 可见卡非历史全目录，旧精确 API 不触达 |
| SRC-MIND-LAB | [Updates](https://macaron.im/mindlab) 08-31 LoRA → 08-10 KV Resharding → 07-21 V1；按原 href 定点请求 | 受阻 | 原正文 HTTP 404；不替代、不用目录卡采机制 |
| SRC-SAND-AI | [MAGI-1](https://github.com/SandAI-org/MAGI-1/releases) 无正式发行卡；[MagiAttention](https://github.com/SandAI-org/MagiAttention/releases) v1.1.2（09-15）→v1.1.1（05-21），另区分 08-03 tag/签名 | 已检查 | 不把 tag 或普通组织提交当技术发行 |
| SRC-EVERMIND | [Blog](https://evermind.ai/blogs) 08-17 → 08-14 分身 → 08-11 数据控制 → 08-07/06；[EverOS Releases p2](https://github.com/EverMind-AI/EverOS/releases?page=2) 09-07 v1.3.0→08-07 v1.2.3 | 已检查 | 宣介与正式发行分账；不触达已停 EverOS API |
| SRC-METR | [Research](https://metr.org/research/) 08-26→07-21；[Blog](https://metr.org/blog/) 08-31→08-14 Funding→07-28；[Notes](https://metr.org/notes/) 08-14 发现率→07-24 | 已检查 | 两个 08-14 条目相关性/增量排除，不采攻击附件 |
| SRC-PYTORCH | [Releases](https://github.com/pytorch/pytorch/releases) v2.14.0（09-03 BJT）→v2.13.0（07-09 BJT） | 已检查 | 无当窗正式 release，不遍历普通提交 |
| SRC-MEGATRON-LM | [Releases p1](https://github.com/NVIDIA/Megatron-LM/releases) core v0.19.0（08-20 BJT）→0.18.2（07-21） | 已检查 | 不触达 #4556 停止的 API |
| SRC-DEEPSPEED | [Releases](https://github.com/deepspeedai/DeepSpeed/releases) 0.19.6→0.19.5→0.19.4 | 已检查 | 只采外部 accumulation 和 offload/活动集合的差额 |
| SRC-VERL | [Releases](https://github.com/verl-project/verl/releases) 0.9.1→0.9.0→0.8.0 | 已检查 | 核恢复、staleness 的精确交付，不转述发布速率 |
| SRC-VLLM | [Releases](https://github.com/vllm-project/vllm/releases) 0.28.0→0.27.1/0.27.0→0.26.0 | 已检查 | 核跨节点时钟 bug 与修订范围；两发行不重复评分 |
| SRC-SGLANG | [Releases](https://github.com/sgl-project/sglang/releases) 0.5.18（08-22）→0.5.17（08-08） | 已检查 | 不把窗外 release 或普通 PR 当本窗新交付 |
| SRC-TRITON-LANGUAGE | [Releases](https://github.com/triton-lang/triton/releases) 3.8.0（08-29 BJT）→3.7.1（06-18） | 已检查 | 不以 Triton 推理服务名触发语言发行 |
| SRC-FLASHINFER | [GitHub 精确 tag](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.6.17) 与 [PyPI 版本历史](https://pypi.org/pypi/flashinfer-python/json) .18 → .17/.16.post4 → .17rc5/.16.post3 | 已检查 | 两发行分账；质量纠错、前序实现、默认与后端适配分开 |
| SRC-NCCL | [Releases](https://github.com/NVIDIA/nccl/releases) core 2.32.3→2.31.2→2.30.7；nccl4py 0.5.0→0.4.1→0.3.1 | 已检查 | Core 与 Python 包不同发行；不用递归树 API |
| SRC-HF-TRANSFORMERS | [Releases p2](https://github.com/huggingface/transformers/releases?page=2) 5.15.1→5.15.0→5.14.1 | 已检查 | 精确次版本契约，#42894/#47174 仍停止 |
| SRC-KSERVE | [Releases](https://github.com/kserve/kserve/releases) 0.21.0-rc0（09-11 BJT）→0.20.0（08-06）→rc1（08-04 BJT） | 已检查 | 08-06 正式版归窗外，不按旧签名改日 |
| SRC-RAY | [Releases](https://github.com/ray-project/ray/releases) 2.58→2.57→2.56.1 | 已检查 | 新默认 scanner 与实验 shuffle 分开 |
| SRC-MCP | [Releases](https://github.com/modelcontextprotocol/modelcontextprotocol/releases) 07-29 BJT GA → 05-29 RC | 已检查 | GA 既有独立复核不重读；精确旧 API 不触达 |
| SRC-TENSORRT-LLM | FlashInfer TRTLLM 后端触发；[releases p2](https://github.com/NVIDIA/TensorRT-LLM/releases?page=2) rc25→rc24→rc23 | 已检查 | RC 的已知缺陷限正式发行说明列出的条件 |
| SRC-DEEPEP | FlashInfer 确切集成触发；[Releases](https://github.com/deepseek-ai/DeepEP/releases) 既有 v1.2.1 发布及边界 | 已检查 | 没有本窗上游正式交付；不扫普通合入 |
| SRC-DEEPGEMM | FlashInfer 组合路径触发；[Releases](https://github.com/deepseek-ai/DeepGEMM/releases) 可见 07-20 nv_dev 与既有稳定系列 | 已检查 | 下游集成不是上游版本增量 |
| SRC-OPENREVIEW | 继承已验具名 Actions Speak / COLM 早发边界，不探测已停止 API；不扩为会议全站 | 受阻 | 厂商日前正文或可合法使用的 COLM 早发原件 |
| SRC-MLCOMMONS | 日报与周级证据无新评测轮次或规则钩子 | 未触发 | — |
| SRC-STANFORD-CRFM | 无需用 HELM 原件判断本窗候选 | 未触发 | — |
| SRC-LM-EVAL-HARNESS | 无具名实现变化影响本窗证据可比性 | 未触发 | — |
| SRC-MLSYS | 无新 proceedings 批次指向；延续旧 virtual 停止 | 未触发 | — |
| SRC-USENIX | 无 OSDI/NSDI/ATC/FAST 新批次钩子 | 未触发 | — |
| SRC-JAX | 无需新增具名编译/训练语义入口 | 未触发 | — |
| SRC-LLAMA-CPP | 无需新增具名版本验证，旧通用版本提及不作触发 | 未触发 | — |
| SRC-TORCHTITAN | 无具名并行参考实现切换 | 未触发 | — |
| SRC-KUBEFLOW | 无具名训练控制面发行 | 未触发 | — |
| SRC-LLM-D | 未见需另追的精确路由/状态版本钩子 | 未触发 | — |
| SRC-GATEWAY-INFERENCE | 无新增网关路由接口须核 | 未触发 | — |
| SRC-KUEUE | 无具名 admission／配额差额须核 | 未触发 | — |
| SRC-A2A | 问题限定 MCP 邻接的协议身份；比对 [Releases](https://github.com/a2aproject/A2A/releases) v1.0.1（05-28）→ v1.0.0（03-13 BJT） | 已检查 | 仅排除将旧协议卡误当 MCP 本窗变更，不扫 SDK |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Transformers v5.15.0](https://github.com/huggingface/transformers/releases/tag/v5.15.0) | 2026-08-10 | 线性注意力 kernel 从自动切为显式选择，缓存截断改为相对负偏移；3 + 2 + 1 = 6 | 深入完成 | 仅报告：精确迁移，不普适化为框架设计 |
| [Sakana Fugu：Gemma 4 conductor](https://sakana.ai/fugu-gemma4/) | 2026-08-10 | 将只替换专家池扩至重新训练不同底座的指挥模型，同一公开结构的可迁移反例；2 + 2 + 1 = 5 | 标准完成 | 仅报告：内部题集与等规模单次对照，不证明随插随用 |
| [DeepSpeed v0.19.5](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.19.5) | 2026-08-11 | 外部 step 拥有 accumulation 边界，ZeRO 2/3 仍逐 backward 分片，并在 step 仅提交当前活跃分片；3 + 2 + 1 = 6 | 深入完成 | 仅报告：限定版本/offload 组合，不改写通用 ZeRO |
| [vLLM v0.27.0](https://github.com/vllm-project/vllm/releases/tag/v0.27.0) | 2026-08-11 | NIXL worker 把剩余租约从发件时钟转成本地截止，避免跨节点时基造成过早回收；3 + 2 + 2 = 7 | 深入完成 | 整合：`INFER-PD-DISAGGREGATION`，[Ch55 Handoff 状态机](../../../../books/part-05-inference-system/55-pd-disaggregation.md#handoff-状态机) |
| [FlashInfer v0.6.17](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.6.17) | 2026-08-11 | SM12x W4A4 分离权重 scale 与输入量化，修复精确分支算术；3 + 2 + 1 = 6 | 深入完成 | 仅报告：指定后端接口与兼容修复 |
| [NCCL v2.31.2-1](https://github.com/NVIDIA/nccl/releases/tag/v2.31.2-1) | 2026-08-11 | GIN 应用可为精确设备侧等待选择 timeout 结果接口，且各 DevComm 可选后端；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`TRAIN-DISTRIBUTED-TRAINING`，[Ch36](../../../../books/part-04-training-system/36-distributed-training.md) 区分等待、源复用与远端可见 |
| [Ray 2.57.0](https://github.com/ray-project/ray/releases/tag/ray-2.57.0) | 2026-08-11 | hash shuffle 中间驻留由 actor 堆改为可 spill 对象，保留阶段屏障；2 + 2 + 2 = 6 | 标准完成 | 仅报告：真实可用但实验开关、未测生产净成本 |
| [nccl4py v0.4.1](https://github.com/NVIDIA/nccl/releases/tag/nccl4py-v0.4.1) | 2026-08-12 | 暴露 host 拥有的资源给 CuTe JIT、明确 device bitcode 版本和 EP 包分开；2 + 2 + 1 = 5 | 深入完成 | 仅报告：分发及运行兼容 |
| [TensorRT-LLM v1.3.0rc24](https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v1.3.0rc24) | 2026-08-12 | 多 rank 共享编译产物、图捕获与混合缓存出现具名回归；3 + 2 + 1 = 6 | 深入完成 | 仅报告：RC 的 known-issue 否决条件 |
| [Prime Flash MoE](https://www.primeintellect.ai/blog/prime-flash-moe) | 2026-08-13 | 中间 SwiGLU 驻留与重分块可少一次 HBM 往返，但保分阶段分支处理占用率；2 + 2 + 2 = 6 | 标准完成 | 仅报告：局部核对照不改写通用融合论证 |
| [verl v0.9.0](https://github.com/verl-project/verl/releases/tag/v0.9.0) | 2026-08-14 | 默认统一 rollout loop，区分保存完成样本、重提未完成请求和 stale 丢弃/回填；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`TRAIN-CHECKPOINT`，[Ch35](../../../../books/part-04-training-system/35-checkpoint.md) 的 rollout 恢复权威和采样身份 |
| [Reasoning Jury: Multi-Model Consensus for Evaluating Reasoning Traces](https://arxiv.org/html/2608.12585v1) | 2026-08-14 | 分离独立缺陷候选集合与后置裁决，union 对照揭示 deliberation 并非必需；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受分段与人工标签限制 |
| [EgoCITE: Context-Augmented Indexing and Time-Aware Retrieval](https://arxiv.org/html/2608.12627v1) | 2026-08-14 | 切分索引粒度并让查询时间意图参与证据选择；2 + 2 + 2 = 6 | 标准完成 | 仅报告：局部视频 QA 证据，不能推导独立组件因果 |
| [Predictive Memory Localization](https://arxiv.org/html/2608.12892v1) | 2026-08-14 | 用与干预剂量不相交的小幅响应预测同时带目标和副作用门的后续行为；2 + 2 + 2 = 6 | 标准完成 | 仅报告：有限探针/小模型，非可持久编辑保证 |
| [CAPRI: Contract-Aware Proof Repair for Isabelle](https://arxiv.org/html/2608.13459v1) | 2026-08-14 | 编译证明通过不等于在权限内修改，用精确保护范围作独立检查；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`AGENT-WORKFLOW`，[Ch81](../../../../books/part-07-agent/81-workflow.md) 已分开产物校验与提交权限 |
| [SAEVerbalizer](https://arxiv.org/html/2608.13538v1) | 2026-08-14 | 让解释器读内部方向、比较同空间直接迁移和跨空间适配；2 + 2 + 2 = 6 | 标准完成 | 仅报告：自动质量度量和局部干预，不认定真实机制归因 |
| [Measuring Autonomous AI Research](https://www.primeintellect.ai/blog/measuring-autonomous-research) | 2026-08-15 | 依同 wall/实验数/输出 token 分别比较候选优化器结果并暴露 run 方差；2 + 2 + 2 = 6 | 标准完成 | 仅报告：nanoGPT 单程序，作者筛选的 best run 不是随机平均处理效应 |

## 4. 证据与知识整合

### [Transformers v5.15.0](https://github.com/huggingface/transformers/releases/tag/v5.15.0)

精确 tag 的 Breaking Changes、Attention、Generation：Mamba/GDN 等线性注意力的原生 fallback 与外置 kernel 解耦，默认行为变化要求依赖旧选择的调用方显式启用。直接使用 `crop` 的调用方要迁移到负相对位移；用负数不是“达到某绝对目标长度”。T5 默认 backend 也可能变化，依赖 eager 的配置应显式声明。它确定迁移边界，不证明原生 fallback 与任一第三方 kernel 等性能或数值逐 bit 一致。只核 release 的明确约束，不重开之前已拒的 API。

### [Sakana Fugu：Gemma 4 conductor](https://sakana.ai/fugu-gemma4/)

作者的验证与图表改变的是重新训练 conductor 时所用基础模型，不是无训练热替换。保持训练方法并用 Gemma 4 E2B 做指挥，作者内部冻结题集单次比较既有 conductor 与未训练随机路由，报告同量级正确率及相对成本；任务含知识、代码与其他测试，不采用科学专项结果。随机路由只是一个初始化对照，样本逐项与服务成本分布未披露。新增训练、组合校准和回归对外接口均有成本，不推广任意模型池/相同尺寸即可迁移。

### [DeepSpeed v0.19.5](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.19.5)

发行与 [#8225 Summary / Test](https://github.com/deepspeedai/DeepSpeed/pull/8225) 确认 `managed_gradient_accumulation=false` 新扩至 ZeRO 优化器状态／参数的 CPU/NVMe offload。Stage 2/3 **仍逐 backward reduce/partition**，只是 norm、FP32 或 NVMe 梯度拷贝的边界工作交给 `step`，并只接受本窗口发生 reduce 的参数，避免不活跃参数用残留梯度；Stage 1 走已有 step all-reduce。作者两卡节点本地对照与交替激活头检查不建立所有硬件支持；NVMe 测试受 async I/O 条件限制，pipeline、DeepCompile、Apex AMP 等仍不支持，不能把本次交付当“每个 backward 都省了通信”。

### [vLLM v0.27.0](https://github.com/vllm-project/vllm/releases/tag/v0.27.0)

Large Scale Serving 把 [#50326](https://github.com/vllm-project/vllm/pull/50326) 带入本次正式发行。旧路径由调度进程用其单调时钟写下截止，但另一节点 worker 用不同起点的时钟判断过期，可能在远端读取前回收；读到同槽新内容不一定由 metadata 异常暴露。pull/push worker 改用由同源时钟推导出的剩余时长再本地起算，传播只延后保留，增加驻留容量；不改 D-side turn-2 的既有 clock-offset 估计，不把 timeout 当完成。Ch55 放在已有 abort/retire/reclaim 后，[非写入者已实际读回](./_sources/RESEARCH.md#ch55-写后复核)。

同版 Mooncake [#49481](https://github.com/vllm-project/vllm/pull/49481) 是另一个校验：full hit 为重算最后 token 向下取整时，较细的逻辑边界并不证明 producer 曾持久化；用同一可见快照重新查实际已存边界。与 [W31](../2026-W31/README.md) 已有缓存证据相邻，不再改书。08-11 的 [v0.27.1](https://github.com/vllm-project/vllm/releases/tag/v0.27.1) 单独记录 quantized DSpark Markov head 兼容，不给同发行家族第二分、不称所有 DSpark 路径或质量已验。

### [FlashInfer v0.6.17](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.6.17)

发行的 SM12x W4A4 节与 [#3932](https://github.com/flashinfer-ai/flashinfer/pull/3932) 作者说明确认：非 fast-math 路径旧版倒置 pack multiplier，可打成零；缺少独立 input 量化 scale 时，集成侧不得不把权重比例折到 E4M3 block scale 中且会改变数值。可选 `input_global_scale` 接管 FC1 输入量化，`w1_alpha` 留给准确的权重比例，输出尺度内部仍需合成，省略新参数保留旧行为。PR 数值回归与 [#4285](https://github.com/flashinfer-ai/flashinfer/pull/4285) 的 shape 覆盖只说明所测运行域，不证明所有 SM12x 的模型准确率或量化后端等价。另有 opt-in EP 超时 rank mask 路线，跳过失联 rank 维持运行并不证明输出精确或已恢复专家状态；此前 ragged Q 不作为本版原创重评。

同日 side-release [v0.6.16.post4](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.6.16.post4) 修的是 `flashinfer.comm` 的导入阶段在仍受支持的 Python 3.10/3.11 上提前求值类型注解而失败，下游初始化也会受影响。PyPI 制品和正式 tag 另记，不因名称接近就外推整个 stable 支线、所有进口模块或 CI 矩阵已验。

### [NCCL v2.31.2-1](https://github.com/NVIDIA/nccl/releases/tag/v2.31.2-1)

[精确厂商说明](https://docs.nvidia.com/deeplearning/nccl/archives/nccl_2312/release-notes/rel_2-31-2.html) 与 [tag gin.h](https://github.com/NVIDIA/nccl/blob/v2.31.2-1/src/include/nccl_device/gin.h#L317) 可相互核实：原阻塞签名仍存在；新增接收设备 cycle 限额、返回 `ncclResult_t` 的重载。[实现](https://github.com/NVIDIA/nccl/blob/v2.31.2-1/src/include/nccl_device/impl/gin__funcs.h#L86) 的等待轮询可返回 `ncclTimeout`；flush 成功的既有合同也只说明源 buffer 能复用，不能据此签远端可见。不同 DevComm 选 GIN backend 并不保证复刻顺序或故障边界；分层 PAT 在该版默认关闭。Ch36 已把 GIN 的完成范围和安全回退分开，本次记录精确 API，不把错误返回当自动撤销、状态清洁、恢复或普遍端到端时间界。

### [Ray 2.57.0](https://github.com/ray-project/ray/releases/tag/ray-2.57.0)

Ray Data Highlights/New Features 与 [#63598](https://github.com/ray-project/ray/pull/63598) 定位两个不同的选择：DataSourceV2 默认读节点可做 row-group 划分及谓词拆分；hash shuffle V2 仍受 env flag 控制。旧 actor 汇聚池预留容量且 actor heap 中间分区不能 spill；新无状态 map/reduce 任务把分片放 object store，可 spill，被调度器作为显式段处理但仍保 map/reduce 屏障。PR 的 join/repartition 与原 Aggregate/GPU 分支不能泛化为同一迁移。所需 object store、磁盘/拥塞及重取都计费；未以同负载、同 spill 介质的真实吞吐核新路径。实验 KV-aware 路由也不能由 release 当稳定支持。

### [nccl4py v0.4.1](https://github.com/NVIDIA/nccl/releases/tag/nccl4py-v0.4.1)

New Features、Breaking Changes、Compatibility、Known Issues：host 创建的 communicator/window/barrier 等可传 CuTe JIT 作为运行资源，rank 编址与上层团队映射显式化。device bitcode 必须匹配底层 NCCL，包装不替用户核版本；EP Python 包另发。CuTe DSL device API 仍实验，列出的 GIN/同步调用有 CUDA 12 JIT 问题，部分其余调用还要求 NCCL 2.31；不由核心 release 或 import 通过证明可用。不进行硬件验证。

### [TensorRT-LLM v1.3.0rc24](https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v1.3.0rc24)

精确 RC 的 Known Issues 明示多 rank 并发编译同一共享 FlashInfer 工件会启动失败；另列 MLA/MTP 同 SM120 多流／分段 CUDA Graph 组合可能异步崩溃，以及某些低比特 MoE 融合归一/归约会明显掉准。资格须分开看生成产物是否可共享、运行路由是否可用及固定 workload 质量。不能泛称这些问题由某个依赖全盘导致，也不能用 RC 中其他模型的支持或后续新闻代修复。只按厂商负证组织规避已知组合与保守 fallback，未复现故障。

### [Prime Flash MoE](https://www.primeintellect.ai/blog/prime-flash-moe)

§§2–7 的 fused 核让 SwiGLU 中间激活留在 SM；切分大的中间维度以配合流水缓冲，MXFP8 路径仍需中间量化。split 的三阶段路径仍是保稳默认，不是宣传的单 launch 必定最优。§8 B200（环境披露 8×）、E32/top-k4、给定 K/N/H、50 次中位数，和 PyTorch grouped GEMM 以 CUDA Graph replay 比；routing、sort、gather/scatter 在计时外。带同样中间 requantize 的对照才可讨论相同工作，另一条 BF16 down 对照不做同精度等价解释。未见等服务质量、端到端训练/服务 SLO 或跨硬件性能足以支持正文改写。

### [verl v0.9.0](https://github.com/verl-project/verl/releases/tag/v0.9.0)

Unified V1 trainer、[恢复 #7037](https://github.com/verl-project/verl/pull/7037) 与 [策略 #6778](https://github.com/verl-project/verl/pull/6778) 的范围不同：统一同步/同置异步/分离异步控制面不改变各自实际并行方式；TransferQueue checkpoint 给已完成的样本保留身份，未完成 prompt 重新发出，而不是把未完成轨迹无损接续；stale 的 drop/refill 或 wait 仍是独立调度政策。作者提供恢复测试说明，要求对应 TransferQueue 版本，没有外部环境 exactly-once 或全场景恢复论证。Ch35 已区分训练端 step 提交、rollout 恢复和样本权重身份，现版本只补交付凭据。

### [Reasoning Jury: Multi-Model Consensus for Evaluating Reasoning Traces](https://arxiv.org/html/2608.12585v1)

v1 §§2、3、4.7–4.8、7：各评审先独立给带 step 与 severity 的错误候选，再由汇总或多轮审议接受/去重。固定前一轮结果的 union 获得主要召回帮助；审议在六组里赢四输二，精确逐 step 多数票会因相邻位置不一致丢召回。Hard2Verify 约 200 条记录、逐 step 和特定人工标注；DeltaBench 是附加验证。按不同模型标价估算成本能低于较贵的单 judge，却用更多 Token 和串行轮次；不是等 Token 或实时 RL 成本优势。

### [EgoCITE: Context-Augmented Indexing and Time-Aware Retrieval](https://arxiv.org/html/2608.12627v1)

v1 §4.1–4.2、§5 Tables 2–5：索引用相邻片段补说话者／指代并保未解歧义，动作/活动/话语/对话分视图；查询显式以时间倾向构造候选，最后筛时间一致证据。三类数据分别给答题与对目标片段的命中，检索对照最多 15 条，并做多轮增量对比。长上下文开销含不同模型/输入，作者平台价格与处理表不证明任意摄像装置的真机或生产效益。取得时间先验、写时索引成本和 caption 误差仍重要；不授单组件因果。

### [Predictive Memory Localization](https://arxiv.org/html/2608.12892v1)

v1 §§3–5、7，Table 1/3/4：先对同一记录定义目标和邻语义、通用能力探针，以随机方向校准，比较静态表征与未落在评估强度中的小剂量响应。受控 held-out 记录上后者利于选择强度或放弃；主要收益来自少伤邻居，增强方向对比不干预不显著，方向拟合时间不在扫描对照内。小模型、有限层与有限测量网格仅支持“先验证可控工作区”，不证明可编辑权重或普适能力保持。采用命题在具名 v2 对读不变。

### [CAPRI: Contract-Aware Proof Repair for Isabelle](https://arxiv.org/html/2608.13459v1)

v1 §§2–4/8：以受保护文本的独立 frame 检查和 Isabelle 的证明接受组成双门；proof-body-only 是在部分条件下不让未授权改动进入 prover 的设计。十二个失败证明、五个配置各三次，共 180 次；144 个 prover 接受的终端候选中六个跨出授权，而窄接口的有效修复数略低于完整文件相应条件。它是当下有限样本里的“证明通过不是提交权限”，不推出普适越界率或脚本、进程隔离。Ch81 既有 proposal/validate/commit 权威边界已承载。

### [SAEVerbalizer](https://arxiv.org/html/2608.13538v1)

v1 §§3、4.2–4.3 及 Limitations：直接向已微调的解释器注入 SAE decoder direction；同层相同 representation space 可直接比较不同词典，跨不同模型另学 adapter。监督量、层、强度和可用词典各有局部消融；表中的自动释义比较与少量方向符号翻转/方向组合案例说明有可训练信号，不独立证明语言解释忠实、分解唯一或模型选择的因果。训练标签与 judge 同源风险、跨更大 backbone 的外部效用还未测。

### [Measuring Autonomous AI Research](https://www.primeintellect.ai/blog/measuring-autonomous-research)

原文 Harness、Equal-budget comparison、Noise、Limits：在同一 nanoGPT speedrun 以经过验证的改进为响应，分别按时间、实验次数和生成 Token 查看排序。最强观测组对这三个轴较稳定，但多数先跑至少三个 seed，再继续早期最好的一次；扰动、launcher 和重启策略并非全程冻结。它检测预算选择和 run 选择如何影响模型能力判断，不提供随机效果大小，也不外推开放科研、长期生产自主迭代或其他训练任务。

## 5. 缺口与下一步

没有留待处理的窗内可执行工作。以下为本窗终态保留项，不用于正面证据、不进入 Books、不支撑无遗漏或性能、安全保证；仅在指定资料到达时定点重开。

- **停止的机构原件**：[腾讯混元](https://hunyuan.tencent.com/research)、[Physical Intelligence](https://www.pi.website/)、[Reflection News](https://reflection.ai/news) 延续停止，不代查。历史切片缺失只能由合法可用的对应官方存档或明确解除后恢复；不以邻周精选断言零发布。Ai2 Papers、Recursive、Meta/Google 的完整历史目录，以及七日材料链列出的 Seed/MiMo/ERNIE/MiniMax/Kimi 缺段，等相同来源的日期化切片。
- **Mind Lab 具名正文**：[原作者目录](https://macaron.im/mindlab)标出 08-10 Page-Level 2D KV Resharding，但 [原发布](https://macaron.im/updates/serving-macaron-v1-at-scale-page-level-2d-kv-resharding) HTTP 404。因二维分片、索引/传输边界与对照原文未取得，不进入候选、Books 或无遗漏推断。仅合法作者原文/可验证存档到达后重开该条。
- **具名首公开**：[What Drives LLM Self-Reflection](https://arxiv.org/abs/2608.12322v1) 的 05-29 提交与 08-14 登记之间无法限定本窗首发；须含精确 ID 的公告或可定年的作者全文。既有 [Anthropic Multiagent](https://www.anthropic.com/research/multiagent-systems)、Hunyuan ELR、[Actions Speak](https://arxiv.org/abs/2608.11110v1) 仍待具名原发日期或当时正文；逐日原有日期/勘误/安全隔离及可接受证据见[七个来源记录](./_sources/RESEARCH.md#七个日窗)各 §5。旧 QueryProof 的 08-10 行与当轮核得 08-11 BJT 的 arXiv 公告范围并列，不改旧期。
- **跨窗**：08-16 及之后按各自 owner，不以 08-17 发现日补入本窗；不重开已验报告。已停止的精确 OpenReview、GitHub APIs、ICML/MLSys 及递归树等未探测。

## 6. 复核

复核者：`/root`（未撰写本周研究与初稿）；Ch55 写后由非写入者 `/root/w33_recover` 实际读回。

结论：通过

逐项检查 17 个新增家族的证据、审阅深度及处置，复核发布配置、确切故障反证和旧线索身份。分层抽查机构战略公告、FlashInfer 的 RC／制品、Mimir 与 Syfer 的准入排除；确认 QueryProof 旧日期不动、TRAPSBench 复用正确论文身份、不从 Mind Lab 目录卡采用未获正文的机制。核 Ch55 只收时基转换，不把租约到期当远端完成。V3 格式和可判定一致性另行通过，不代语义复核。
