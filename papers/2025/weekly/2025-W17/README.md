# Weekly Research — 2025-W17

**规范：** V3
**窗口：** 2025-04-20 ～ 2025-04-26
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-08T11:54:20+08:00

## 1. 结论

编译 cache 的导入、设备资源广告的续存和推理状态迁移是三件事。PyTorch 2.7.0 只能预填匹配的已记录产物；Kubernetes 1.33 的 DRA beta 保广告对象滚更，不替 ResourceClaim 或设备恢复签字。MAGI-1 的当期代码区分多块在途与 clean 输出，MagiAttention 的首版调度又显示等 token 不等于注意力等负载；SGLang 的两个 post 只按实际 wheel 归语法 mask 路径与传输后端。

已复用窗内七份完成 Daily，不按旧稿窗口或分数搬运。TensorRT-LLM 同一 RC 移入日级复用；终验补入 Prompt Depth Anything 的基线修订和 DeepGEMM 的 SM90 主线条件回退。§3/§4 最终 39 个家族（8 深入、31 标准；一项同家族重要修订不重复评分）。三个窄章段的独立写后和本周终验通过。具名筛选与出窗证据见[定点补查](_sources/LEGACY_SCREEN.md)，外部来源限制见 §5。

## 2. 来源覆盖

[七份日报路径、窗口和日级复用](./_sources/START.md)，[周源封闭范围和实际触发](./_sources/WEEKLY_SOURCES.md)，[具名原榜与 DOI 恢复](./_sources/LEGACY_DELTA.md)。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | 七日 V3；04-24 日报的 gpt-image-1 Images API 原件与审核 | 已检查 | 只复用接口及格式，不推训练架构 |
| SRC-ANTHROPIC | 七日原件；04-22 Values 公开日及预印边界、后续具名筛选 | 已检查 | 风险条目只按处置复用，不读攻击或规避 |
| SRC-GOOGLE-AI | DeepMind 与 Google Research 日报具名和相邻档；ICLR 依原件另核 | 受阻 | Pubs 的带日历史卡不完整 |
| SRC-META-AI | 日级官 Blog、FAIR 官卡和命中家族 | 受阻 | 历史 Research 根/逐日目录缺口保留 |
| SRC-QWEN | 日报官方 Blog 分页与确定事件 | 已检查 | 仅实际可读范围，无窗外倒入 |
| SRC-DEEPSEEK | 日报厂方日志及具名入口；周级 DeepGEMM 另列 | 受阻 | 原 Research 目录历史层并非逐日完整 |
| SRC-MOONSHOT | 日报平台 Blog/GitHub；[04-27 日报 §5](../../04/27/README.md#5-缺口与下一步) 的 Kimi-Audio 作者日期冲突 | 受阻 | 04-25／04-26 未收敛；一手 PDF 可达不是首次公开，版本差额已关闭 |
| SRC-TENCENT-HUNYUAN | 用户暂停，从七日记录继承 | 受阻 | 仅用户解除后定点恢复 |
| SRC-ZAI | 日级 release notes 与公开资产 | 受阻 | 缺原 Research 历史层 |
| SRC-BYTEDANCE-SEED | 日报的官 API Papers/Blog 日期夹界 | 已检查 | 仅实际可见跨度 |
| SRC-BAIDU-ERNIE | 现技术页、逐日直达项目；复用符合证据的已审条目 | 受阻 | 早期技术目录未恢复 |
| SRC-XIAOMI-MIMO | 日报官方开放模型线最早可定日 04-30 | 不适用 | 本窗尚未开放，限该源 |
| SRC-MINIMAX | 日报中英文官入口和具名时点 | 受阻 | 旧技术目录缺日级层 |
| SRC-ARXIV | 七日来源/证据定点复用；旧稿具名 DOI/公告边界 [补查](_sources/LEGACY_SCREEN.md)；[04-23 Replacement #508](_sources/FINAL_DELTA.md#prompt-depth-anything-241214015v2) 复用已实读原榜并核 v2 差额 | 已检查 | 限实际分类切片及具名线索，不宣称全部分类无遗漏 |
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
| SRC-KSERVE | [v0.15.0](https://github.com/kserve/kserve/releases/tag/v0.15.0) 03-31 至 [v0.15.1](https://github.com/kserve/kserve/releases/tag/v0.15.1) 05-15 15:23:01Z 夹窗 | 已检查 | 限 0.15 稳定正式发行，不推主线 PR/commit |
| SRC-RAY | [2.45.0](https://github.com/ray-project/ray/releases/tag/ray-2.45.0) UTC 04-29 BJT 04-30；近窗 PyPI 无发行 | 已检查 | 限所见公开版本 |
| SRC-MCP | [规范 Releases](https://github.com/modelcontextprotocol/modelcontextprotocol/releases) 的 03-26 后，Python SDK [1.7.0](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v1.7.0) UTC 05-01；近窗 mcp PyPI 无 | 已检查 | 只覆盖本次核协议/SDK切片 |
| SRC-TENSORRT-LLM | [0.20.0rc0](https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v0.20.0rc0) UTC 04-23 15:42:36Z（BJT 04-23）与 PyPI 17:18:32Z（BJT 04-24） | 已检查 | 确版 RC，限 PyTorch MLA 的 RoPE 决策 |
| SRC-OPENREVIEW | [ICLR 2025](https://iclr.cc/Conferences/2025) 开始 04-24；LongMamba 继承 [04-24 日报 §5](../../04/24/README.md#5-缺口与下一步) 的具名停点 | 受阻 | 不重试、不扫会议；只待可定日的同核公开原件 |
| SRC-USENIX | [NSDI 25](https://www.usenix.org/conference/nsdi25/technical-sessions) 公开论文集公告 04-28 | 已检查 | 不读仅参会者材料，不回填 |
| SRC-DEEPGEMM | [有界主线停点](_sources/INDEPENDENT.md#两项终验新发现)与[确版 #90 差分](_sources/FINAL_DELTA.md#deepgemm-90-indivisible-tma) | 已检查 | 原请求 403 保留为访问记录，#88 仅作先行上下文；#90 主线合入不等发行或 SGL wheel 消费 |
| SRC-TORCHTITAN | [PyTorch 2.7 官网例证](https://pytorch.org/blog/pytorch-2-7/)；官方定时 commits 403，官方 CP 题名检索 0 | 受阻 | 集成例与题名不足以断言主线无变；合法原始切片或具名同核原件再开 |
| SRC-MLSYS | 复用 [04-23 日报 §2](../../04/23/README.md#2-来源覆盖) 的 LServe v2 触发和 MLSys 2025 正式记录 | 已检查 | 只核同题同作者，不作精确发稿日，不以会议稿补 arXiv 修订数据 |
| 表外：[Kubernetes v1.33](https://github.com/kubernetes/kubernetes/releases/tag/v1.33.0) | 官方 GitHub UTC 04-23 17:44:49；官博 04-23 与固定 API | 已检查 | 限 DRA beta 生命周期，不声称全包或 GPU DRA GA |

未因候选另触发 MLPerf、HELM、LM Evaluation Harness 自身版本、JAX、llama.cpp、Kubeflow、llm-d、Gateway API Inference Extension、Kueue、DeepEP、A2A 的新增查证；不覆盖已有 Daily 的实际触发。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [PyTorch 2.7.0](https://github.com/pytorch/pytorch/releases/tag/v2.7.0) | 2025-04-24 | 编译缓存可预填，但可导入、可用 key 与进程/CP 状态迁移是不同命题；3+2+2=7 | 深入完成 | 整合：PLATFORM-PRODUCTION [Ch73](../../../../books/part-06-ai-infrastructure/73-production-best-practice.md#production-contract)，独立静态 POST 通过 |
| [Kubernetes v1.33 DRA](https://github.com/kubernetes/kubernetes/releases/tag/v1.33.0) | 2025-04-24 | beta 结构化设备广告支持滚更存活，和 claim/prepare 恢复分开；3+2+2=7 | 深入完成 | 整合：PLATFORM-GPU-SCHEDULER [Ch63](../../../../books/part-06-ai-infrastructure/63-gpu-scheduler.md#dra-带来的资源表达)，独立静态 POST 通过 |
| [MAGI-1 四月公开代码与说明](https://github.com/SandAI-org/MAGI-1/tree/dd77c19ad2bd4e6ed69b83cfd40f983bda313c7f) | 2025-04-21 | 块间因果和块内联合去噪允许错时窗口，clean 提交另判；3+2+2=7 | 深入完成 | 已有覆盖：MULTIMODAL-GENERATIVE-PARADIGMS Ch24 [对照](_sources/BOOKS_PRE.md#ch24--magi-1)，四月实现只留报告 |
| [MagiAttention v1.0.0](https://github.com/SandAI-org/MagiAttention/releases/tag/v1.0.0) | 2025-04-21 | 等 chunk 数保护非注意力工作，另以 mask area 重分 CP attention；2+3+2=7 | 深入完成 | 整合：TRAIN-DISTRIBUTED-TRAINING [Ch36](../../../../books/part-04-training-system/36-distributed-training.md) FlashCP 后、LiquidCP 前，独立静态 POST 通过 |
| [SGLang 0.4.5.post2 / post3](https://pypi.org/project/sglang/0.4.5.post3/) | 2025-04-21 | 04-21 语法 mask CUDA/Triton 分派，04-22 NIXL 传输与完成状态；2+2+2=6 | 深入完成 | 已有覆盖：INFER-SGLANG [Ch51](../../../../books/part-05-inference-system/51-sglang.md#偏好探索与约束执行开销)、INFER-PD-DISAGGREGATION [Ch55](../../../../books/part-05-inference-system/55-pd-disaggregation.md) |
| [CameraBench](https://arxiv.org/html/2504.15376v1) | 2025-04-23 | 相机物理运动、zoom、相对对象与配对答对必须拆分；2+2+2=6 | 标准完成 | 已有覆盖：PLATFORM-EVALUATION-SYSTEM [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) 的配对分母和有据事实 |
| [Roll the Dice, but Look Before You Leap](https://arxiv.org/html/2504.15266v1) | 2025-04-22 | 多 token 训练在普通图构造题上改变有效性和非复读；2+2+2=6 | 标准完成 | 仅报告：受控构造反例，不改通用生成原理 |
| [RealisDance-DiT](https://arxiv.org/html/2504.14977v1) | 2025-04-22 | 低噪热身和过度微调反侧改变视频适配核验；2+1+2=5 | 标准完成 | 仅报告：限 1.3B 同族曲线和视频适配失败切片 |
| [All-Angles Bench](https://arxiv.org/html/2504.15280v1) | 2025-04-22 | 分散可见性与问法配对揭示真实跨视角不足；2+2+2=6 | 标准完成 | 已有覆盖：PLATFORM-EVALUATION-SYSTEM [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) 的 paired comparison 和可见信息分母 |
| [Uni3C](https://arxiv.org/html/2504.14899v1) | 2025-04-22 | 同几何参考系协调相机和人物；去静态人体前景有反侧；2+2+2=6 | 标准完成 | 仅报告：有限视频控制结果不是物理或真实场景状态 |
| [Pre-DPO](https://arxiv.org/html/2504.15843v1) | 2025-04-23 | reference 先学习与 policy 更新分两段，须把 reference 训练纳入等预算；2+2+2=6 | 标准完成 | 仅报告：Ch34 现有 reference 与优化对象分责；补局部对照，不普遍替换 |
| [LUFFY](https://arxiv.org/html/2504.14945v1) | 2025-04-22 | 混组的行为策略分母和 πφ=1 工程代理是不同目标；3+2+2=7 | 深入完成 | 已有覆盖：TRAIN-GRPO [Ch33](../../../../books/part-04-training-system/33-grpo.md) 的外部 anchor 混组、行为概率与归一口径；不纳代理配方 |
| [Efficient Pretraining Length Scaling](https://arxiv.org/html/2504.14992v1) | 2025-04-22 | 重复 token 训练、隐藏 KV 保留和 chunk 内依赖需分别作证；2+2+2=6 | 标准完成 | 仅报告：模型训练与固定窗口联动的局部对照，不是新推理开关 |
| [ThinkPRM](https://arxiv.org/html/2504.16828v1) | 2025-04-24 | 逐步生成式验算可换验证计算，判分、采样与预算需拆；2+2+2=6 | 标准完成 | 仅报告：普通数学 verifier 的既有标签、失分与有限对照，不授自动验收 |
| [DyMU](https://arxiv.org/html/2504.17040v1) | 2025-04-25 | 虚拟展开合并表示的 RoPE 位置，不恢复原 token；2+2+2=6 | 标准完成 | 仅报告：位置敏感质量反退、校准费用与未获相应墙钟收益 |
| [Quicksviewer](https://arxiv.org/html/2504.15270v1) | 2025-04-22 | 在相近 token 帐下，变长时间块比分段均匀另有一组设计与控制；2+2+2=6 | 标准完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION` [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#离线分组流式参考与状态增长) 的局部与跨块证据分责。 |
| [ReDi](https://arxiv.org/html/2504.16064v1) | 2025-04-23 | 语义特征成为第二个采样状态，而非只在训练时对齐；2+2+2=6 | 标准完成 | 仅报告：受控架构分支，不据迭代数、单质量轴或额外特征断言替换整个模型。 |
| [MR. Video](https://arxiv.org/pdf/2504.16082v1) | 2025-04-23 | 分片可独立观察，但跨片实体身份与按题查回要分别验；2+2+2=6 | 标准完成 | 已有覆盖：`AGENT-RAG` [Ch76](../../../../books/part-07-agent/76-rag.md#连续媒体必须回到原始时间窗口验收) 的媒体回原片与跨段聚合。 |
| [DeGLA](https://arxiv.org/html/2504.16801v1) | 2025-04-24 | 局部组合辨别与全局读出回归不是同一目标；2+2+2=6 | 标准完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION` [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#对齐不是把向量拉近这么简单) 的对齐目标和回归。 |
| [TimeChat-Online](https://arxiv.org/html/2504.17343v1) | 2025-04-25 | 在相同删减比例下，对比相邻帧特征差与像素差；2+2+2=6 | 标准完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION` [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#未来问题连续采样与异常细节) 的未来问题、细节及实际节省。 |
| [Token-Shuffle](https://arxiv.org/html/2504.17789v1) | 2025-04-25 | 用通道组合减少序列长度，与直接丢局部 token 分验；2+2+2=6 | 标准完成 | 仅报告：局部生成接口和窗口回退，不能用重排形状自证无损。 |
| [Italian Vocabulary Adaptation](https://arxiv.org/html/2504.17025v1) | 2025-04-25 | 新词元的共享锚点映射与原词表继续训练的对照；2+2+2=6 | 标准完成 | 已有覆盖：`MODEL-EMBEDDING` [Ch12](../../../../books/part-02-model/12-embedding.md#共享锚点与新行初始化) 的行初始化、形状和原行为回归。 |
| [UniME](https://arxiv.org/html/2504.17432v1) | 2025-04-25 | 先筛疑似假负再采近邻，负例强度和错罚不是同一旋钮；2+2+2=6 | 标准完成 | 仅报告：过滤比例不是真实假负率，OOD 数量扫描不授权固定阈值。 |
| [I-Con](https://arxiv.org/html/2504.16929v1) | 2025-04-24 | 用邻域分布提出可调图扩散监督，需分 backbone 验收；2+2+2=6 | 标准完成 | 仅报告：有限离线聚类，不以统一数学记号证明全部表示或任务等价。 |
| [Kuwain](https://arxiv.org/html/2504.15120v1) | 2025-04-22 | 恒等初始化插层不替插入位置和末层可训练性验收；2+2+2=6 | 标准完成 | 仅报告：局部继续训练消融，不把混语质量保留归于单一组件。 |
| [OTC: Optimal Tool Calls via Reinforcement Learning](https://arxiv.org/html/2504.14870v1) | 2025-04-22 | 分账任务正确与工具调用次数，保跨类型反侧；2+2+2=6 | 标准完成 | 仅报告：有限任务的预算对照，不把少调用当费用、时延或跨任务收益。 |
| [Tina](https://arxiv.org/html/2504.15777v1) | 2025-04-23 | 低秩 RL 也能改受测任务；同一 LIMR 设置中，rank 32 未超过 rank 16；2+2+2=6 | 标准完成 | 已有覆盖：`TRAIN-LORA` [Ch30](../../../../books/part-04-training-system/30-lora.md) 的低秩约束、强基线和行为验证。 |
| [LLMs are Greedy Agents](https://arxiv.org/html/2504.16078v1) | 2025-04-23 | bandit 中合理解释与真实动作可分叉；2+2+2=6 | 标准完成 | 仅报告：用受控环境反证文字合理即动作正确，不外推真实流程。 |
| [DRAGON](https://arxiv.org/html/2504.15217v1) | 2025-04-22 | 音频单样本代理与整批分布奖励改变多样性取舍；2+2+2=6 | 标准完成 | 仅报告：保留实验的评价分账，不以通用伪码证明专用实现。 |
| [Paper2Code](https://arxiv.org/html/2504.17192v1) | 2025-04-25 | 方法覆盖高不替数据、评估和可运行性签字；2+1+2=5 | 标准完成 | 仅报告：有限评估数据，不采用自动操作，也不重复早先 PaperBench。 |
| [CRUST-Bench](https://arxiv.org/html/2504.15254v1) | 2025-04-22 | 类型、构建与行为测试分属不同正确性检查；2+2+2=6 | 标准完成 | 仅报告：安全类型和行为证据分账，不采漏洞利用、复现或流程。 |
| [PHYBench](https://arxiv.org/html/2504.16074v1) | 2025-04-23 | 表达式距离为同一最终答案的错误程度提供补充分级，不替答案准确率；2+1+2=5 | 标准完成 | 仅报告：等价与距离区分，不采样本节约倍率或步骤正确保证。 |
| [VisuLogic](https://arxiv.org/html/2504.15279v1) | 2025-04-22 | 多生成推理与额外提供参考解线索不是等信息对照；2+2+2=6 | 标准完成 | 仅报告：提示对照限定输入，不单凭响应差推视觉瓶颈。 |
| [Describe Anything](https://arxiv.org/html/2504.16072v1) | 2025-04-23 | 对照视觉编码器内局部/全局融合与向语言模型直接拼接；2+2+2=6 | 标准完成 | 仅报告：保不同阶段计算和局部证据职责，不以语言 token 数推完整开销。 |
| [RefVNLI](https://arxiv.org/html/2504.17502v1) | 2025-04-25 | 共用评审器仍分报文本与主体一致性，顺序敏感可反转；2+2+2=6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#judge-的误差会传入总体比例和下游统计) 的分项、校准和独立真值。 |
| [Perspective-Aware Reasoning / APC](https://arxiv.org/html/2504.17207v1) | 2025-04-25 | 将估计对象转换到指定观察者参照系后才做关系判断；2+2+2=6 | 标准完成 | 仅报告：显式变换与几何真值分责，不用受限渲染结果签实际场景。 |
| [CAPTURe](https://arxiv.org/html/2504.15485v1) | 2025-04-23 | 可见基线、oracle 和预测补全各自回答不同问题；2+2+2=6 | 标准完成 | 仅报告：遮挡任务中的受控反证，不把估计当真实物体数。 |
| [Prompt Depth Anything v1 → v2](https://arxiv.org/html/2412.14015v2#S4.T1) | 2025-04-23 | ARKitScenes 表 1 的 Lotus 三档基线修订，原比较优势收窄；同家族重要修订，不重复评分 | 深入完成 | 已有覆盖：PLATFORM-EVALUATION-SYSTEM [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#第一个不变量评估声明必须绑定完整对象) 的版本与评测归因；无 Books 改动 |
| [DeepGEMM #90：Indivisible TMA](https://github.com/deepseek-ai/DeepGEMM/pull/90) | 2025-04-23 | SM90 FP8 普通及连续分组 GEMM 对可配对 tile 保留条件双播，单块尾组用普通 TMA；2+2+2=6 | 深入完成 | 已有覆盖：INFER-TENSORRT-LLM [Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md#tma-解决搬运不负责矩阵计算) 的搬运、同步与专用分支，[Ch54](../../../../books/part-05-inference-system/54-gpu-memory.md#从-memory-hierarchy-开始) 的物理流量边界；无 Books 改动 |

## 4. 证据与知识整合

### [PyTorch 2.7.0](https://github.com/pytorch/pytorch/releases/tag/v2.7.0)

BJT 04-23 PyPI 首 wheel、04-24 Release；v2.7.0 的 save/load 接口与四类 key/bytes 归档按版本和工作负载限定。导入不代探测命中、冷启动验收、分布式状态或模型加载。发布说明的 CUDA 12.2/535 部分初始化回归另列，不推各版 NCCL 不可用。 [原件及限制](_sources/EVIDENCE.md)。

### [Kubernetes v1.33 DRA](https://github.com/kubernetes/kubernetes/releases/tag/v1.33.0)

04-23 官博日签另保；固定 v1beta2 ResourceSlice 以 driver/pool/device 标识，并用最高 generation 和分片数判断完整视图。滚更保留广告不替资源分配或进程恢复；不称 GPU DRA 整体 GA。 [原件及限制](_sources/EVIDENCE.md)。

### [MAGI-1 四月公开代码与说明](https://github.com/SandAI-org/MAGI-1/tree/dd77c19ad2bd4e6ed69b83cfd40f983bda313c7f)

当日 README 加非作者 PR 时钟固定公布事件，作者代码按 stage 调不同 chunk 的 timestep，窗口被重叠不等 clean 状态已发布。晚期 HF 文件和五月 arXiv 只佐证族谱，不把当期所有权重或所有性能口径签齐。 [原件及限制](_sources/EVIDENCE.md)。

### [MagiAttention v1.0.0](https://github.com/SandAI-org/MagiAttention/releases/tag/v1.0.0)

v1.0.0 solver 按面积类工作量排序后把最大剩余工作优先送不满的轻桶，各 bucket 仍等 chunk 数；这是 heuristic，面积不是时间也不是通信。仅此首版的分派机制，不用后版全面兼容描述。 [原件及限制](_sources/EVIDENCE.md)。

### [SGLang 0.4.5.post2 / post3](https://pypi.org/project/sglang/0.4.5.post3/)

同族双事件按实际 wheel。现文已有 mask 必须对齐到该步采样，以及目标写入就绪和请求交接分离；新版本特定后端只作报告史料，未执行或泛化。 [原件及限制](_sources/EVIDENCE.md)。

### [CameraBench](https://arxiv.org/html/2504.15376v1)

Wednesday New #40；表 2 的 Q-Acc 两片都答对才计分，不是普通 Acc，也不是姿态回归真值。限制同该数据的手工单镜头与标注人口。 [原件及限制](_sources/LEGACY_DELTA.md)。

### [Roll the Dice, but Look Before You Leap](https://arxiv.org/html/2504.15266v1)

Tuesday New #803；Fig.3/4 和附录 D/E 约束模型、训练目标和有效/新颖计数；小模型任务存在记忆反侧，不能通签自然语言创造力。 [原件及限制](_sources/LEGACY_DELTA.md)。

### [RealisDance-DiT](https://arxiv.org/html/2504.14977v1)

Tuesday New #657；低噪热身只保 1.3B 的训练对照，14B 模型设计表不混用。迭代继续可能损多样性或背景，不能用训练 loss 当最终语义、实际成本。 [原件及限制](_sources/LEGACY_DELTA.md)。

### [All-Angles Bench](https://arxiv.org/html/2504.15280v1)

Tuesday New #810；成对皆对/皆错/只对一次和跨视角计数不是同一分母，保固定视图组合、scene 与语义范围，不宣称一般重建能力。 [原件及限制](_sources/LEGACY_DELTA.md)。

### [Uni3C](https://arxiv.org/html/2504.14899v1)

Tuesday New #622；分别读相机控制、联合样本和去前景 ablation，画质提高和相机准确退化并存。点云来自估计，条件可视化不认证真实几何。 [原件及限制](_sources/LEGACY_DELTA.md)。

### [Pre-DPO](https://arxiv.org/html/2504.15843v1)

v1 表 2 把普通 DPO 两 epoch 与两阶段各一 epoch 对读，作者报告两个模型在本评测的局部益处；不把同训练轮数当全路径墙钟或普遍推出参考更优。 [原件及限制](_sources/LEGACY_DELTA.md)。

### [LUFFY](https://arxiv.org/html/2504.14945v1)

§2 整条换测度需要真实行为概率与支持覆盖，不能搬到逐 token `πφ=1`、shaping 和去 clip。表 3 混组本身均分 43.2 低于纯在线 44.8；完整组合 49.6。每题匹配 8 条不匹配教师制备与生成 token。[原件及限制](_sources/LEGACY_DELTA.md#其余逐项审阅)。

### [Efficient Pretraining Length Scaling](https://arxiv.org/html/2504.14992v1)

原 token KV 可长驻、隐藏重复 token 的 KV 仅短期消费；CSWA 将隐藏依赖限制在块内。1.2B 表 1 和 550M 消融不是同一组，`K=2` 局部基准有反退，不写同 FLOPs 训练、无损或统一加速。[原件及限制](_sources/LEGACY_DELTA.md#其余逐项审阅)。

### [ThinkPRM](https://arxiv.org/html/2504.16828v1)

合成链须符合既有步标签，不能说无标注。同样解答数不等同验证成本；普通数学配对里表 2 的坏输出有反侧，分开报首错步、终局和分数校准。[原件及限制](_sources/LEGACY_DELTA.md#其余逐项审阅)。

### [DyMU](https://arxiv.org/html/2504.17040v1)

虚拟展开恢复的是重复表示的位置信息，不是被合并前的各自内容。low 档的 TextVQA 明显回退，表 1 的 attention FLOPs 配置不等墙钟，且 no finetune 仍需校准阈值。[原件及限制](_sources/LEGACY_DELTA.md#其余逐项审阅)。

### 跨日复用

- [04-22 日报](../../04/22/README.md) 的 UQ 长度反证、RLVR pass@k 及 ShadowKV 修订，与本周评估量尺和状态归属分别叙述；已验日级 Books 决定不复制。
- [04-24 日报](../../04/24/README.md) 的 GPT Image API 和视频理解、[04-27 日报](../../04/27/README.md) 的 Kimi-Audio 保留各自口径；原有接口事实不倒推闭源训练或跨模态能力。
- **TensorRT-LLM 0.20.0rc0：** [04-24 日报的同一 RC、同一 #3610](../../04/_sources/daily-20250424/EVIDENCE.md#tensorrt-llm-v0200rc0) 已独立验收；Release 北京时间 04-23、PyPI 04-24 并非两件。固定源码在 `mha.support_fused_rope()` 为假时独立旋转 `q` 的 PE 分量与 `k_pe`、保留 `compressed_kv`，在 context/generation 分支各自消费 `position_ids`；QKV 融合另判。这是同一事件的源码细化，不另评分，不推所有后端、普通 TRT 图、混形正确性或时延。[原件及限制](_sources/EVIDENCE.md#tensorrt-llm-0200rc0)。

### [Quicksviewer](https://arxiv.org/html/2504.15270v1)

Tuesday New #805。§3–4 的帧间特征变化决定变长时间块，再每块固定输出 64 个 token。Table 2 限同 Llama3.1、同 FPQ 和可比序列长度，未比等 GPU 时间；Table 3 的全参设置整体 45.96 但 30–60 分钟组从 43.44 降至 38.44。Fig. 4 的 visual lag 是两个事件尾帧跨块的例子，不是响应延迟测量。完整视觉特征、决定边界、重采样和后端计费。

### [ReDi](https://arxiv.org/html/2504.16064v1)

Wednesday New #361。§3 将图像 latent 和降维 DINOv2 特征共同加噪并生成；REPA 在本对照中只约束训练表示，不生成第二份采样状态。Table 1 固定骨干和迭代次数仍非等成本，Table 2 有 FID 降而 sFID/precision 退的设置；Table 4 的 Representation Guidance 还要另付条件路径。只保与既有扩散状态的区别，受限 ImageNet 图像协议不替其它制品验收。

### [MR. Video](https://arxiv.org/pdf/2504.16082v1)

Wednesday New #372，使用确版 PDF；同 ID 的 v1 HTML 不是可读正文。§4.4/Fig. 6 在 LVBench 的 6 个视频、98 题子集，移除跨片实体统一或问题细查分别为 59.2%／52.0%，完整为 62.2%。同段的区间重叠召回不是问答准确率；增加片级观察、标准化和聚合均计费，也不能据文本实体相同认定原片同一对象。只采用普通视频评估。

### [DeGLA](https://arxiv.org/html/2504.16801v1)

Thursday New #336。§3 本地组合负例和全局 EMA 蒸馏针对不同指标。§4.4 Table 7 加蒸馏后 ARO 86.2→86.1，零样本均值 56.9→58.7 但低于原 CLIP 61.0；Fig. 6 的权重取舍也不证明消除遗忘。硬负生成、错误负例及局部/全局分别回归都付费；不把平均结果当全部组合能力。

### [TimeChat-Online](https://arxiv.org/html/2504.17343v1)

Friday New #180。§4.4/Table 4 固定未 SFT 的 Qwen2.5-VL-7B 和 82.5% 删减，特征差 72.0 对像素差 68.8，但两种特征分配在该点同为 72.0，不把全部收益归给整片分配。Fig. 3 的短视频在激进删减时退步；§5 的 81.1% 延迟设置和 82.8% 质量点不是同一次测量。先做视觉编码再筛，未来事件、细文字和完整响应都须分验。

### [Token-Shuffle](https://arxiv.org/html/2504.17789v1)

Friday New #376。§3 固定窗口沿通道合并、经学习投影进入 Transformer，再投影回来分到空间位置。Fig. 9(b) 固定 512²、窗口 2 的消融只比训练 loss，与只留末 token 不等价；Fig. 8/10 大窗口反退。通道重排本身不等于经历学习投影和生成之后还原旧表示，不由更少序列 token 外推到 2048² 的净速度或等质量。

### [Italian Vocabulary Adaptation](https://arxiv.org/html/2504.17025v1)

§3.1/§4–5 用共同词元估计跨模型映射，再初始化新行。Table 4 是 Llama-3.1-8B 训练 3000 步后，在六项由英语自动翻译成意大利语的零样本多选任务上的平均分：SAVA 66.29，对原词表 LAPT 66.62。同新词表的随机初始化对照在 Mistral Table 3，不在 Table 4。意大利语词元切分减少不直接证明质量或服务速度；新行几何、词表和后续训练分别负责，Ch12 已讲。

### [UniME](https://arxiv.org/html/2504.17432v1)

§3.3 按与正例的相对相似度先削疑似假负，再从余下同批候选取近邻。§5/Tables 4–5 的过滤率是发生过滤的样本比例，不是独立标注的假负率；OOD 平均 `k=8` 为 52.7、`k=64` 为 51.1。阈值、批内候选与模型相似度共同决定错误损失，不能据一个设置批准通用向量或固定最佳值。

### [I-Con](https://arxiv.org/html/2504.16929v1)

§§3.1、3.3.3、4.3 用条件邻域刻画监督和学习对象，图扩散可更换监督邻域。Table 4 的冻结 DINO 特征 ImageNet-1K 聚类中，ViT-S 一到两步 58.09→57.84，ViT-L 的效果方向不同。这不是端到端等预算训练、任意表示的统一实现或更深邻域普遍更优。

### [Kuwain](https://arxiv.org/html/2504.15120v1)

§4.1/§5.1 Fig. 4 即使新层恒等初始化，冻结末层或连续插层在受测训练中仍有反侧。§5.3–5.4 的 CPT 比较同时改变可训练参数范围与数据配比，不能把英语留存单归插层，或承诺无遗忘。保局部配置时对原语种、目标语种与训练预算分别回归。

### [OTC: Optimal Tool Calls via Reinforcement Learning](https://arxiv.org/html/2504.14870v1)

§§3–5/Tables 1–2，同 7B NQ 比较的调用数 3.282→1.040，EM 44.9%→44.6%；作者另列初步代码工具对照的 AIME24 26.7%→20.0%，不能拼成同任务。只保次数与正确性可以不同向的受限证据；调用开销、端到端时间和预算不能从次数倒推，不采用工具工作流。

### [Tina](https://arxiv.org/html/2504.15777v1)

§4–5/Tables 3–4，1.5B 基座的 LIMR 设置中 rank 16、32 最佳点同在 58% epoch、六题集均分 48.92／48.47，子任务可反转。相同 epoch 进度不等计算量；全参基线用统一推理口径重评，也并非同预算重训。不采作者的成本倍率或用格式曲线认证知识保留。

### [LLMs are Greedy Agents](https://arxiv.org/html/2504.16078v1)

§4.2–4.4/Figs. 5–8，Gemma2-27B 的受控 bandit 中，符合作者判断准则的解释里仍有 58% 的动作落入 greedy 桶，只有 21% 取该 UCB 对照的选择；引言的不同百分比不混用。RLFT 改善来自另测的 2B/9B，不给 27B 或实际动作成功签字。

### [DRAGON](https://arxiv.org/html/2504.15217v1)

§5.4／Fig. 4 报单曲代理与整批目标下的 Vendi 多样性降幅分别为 17.7% 和 3.2%；附录 C Table 5 比较 PANNs FAD 与 CLAP FAD，不是这两项 Vendi 数值。不能由整批分数变好推出每个样本都更优。Algorithm 1 在旧分严格更高时保留旧样本，等分没有排除替换，不是最大化方向反转；附录 F 对 FAD 使用更低值判据。只取实验分账，不用伪码认证复现、收敛或最优。

### [Paper2Code](https://arxiv.org/html/2504.17192v1)

§4.3、§5/Fig. 4 由原作者分项读代码，数据处理／方法／评估覆盖分别为 48%／85%／70%；静态 Code-Dev 分不等完整重跑率。与 [04-03 Daily 的 PaperBench](../../04/03/README.md)仅共用评估背景，不重列其机制；不采用自动工作流。

### [CRUST-Bench](https://arxiv.org/html/2504.15254v1)

§3、§5/Table 4，同一受限代码翻译评估，人工指定语言安全类型和所有权接口，编译、行为测试各自计量。o1 的受测三组中，构建通过与行为测试的相对排序不同；不能由前者代签后者，也不能由测试证明全输入等价或无漏洞。只保防御性的质量验收结论。

### [PHYBench](https://arxiv.org/html/2504.16074v1)

§3.3、§4.3 与附录 B/Table 3 并列二元符号等价和表达式树距离；两种量尺都读取同一最终答案，距离只是补充分级，不是独立证据。正文、附录比较 500 题时给出不同换算，不采节省题数倍率。偏差小也不代表中间步骤正确或可取代正确性基线。

### [VisuLogic](https://arxiv.org/html/2504.15279v1)

§4.1–4.2/Tables 2–3，同视觉模型、同题集，逐步作答在 Table 2 的 Overall 最大增幅为 GPT-4o-mini 的 23.1→24.3（1.2 点），不是各题型的增幅上限。Table 3 中，从参考解提取提示后，四款受测模型中三款的 Overall 各增逾 8 点，GPT-4o 增 3.7 点。后者补了信息，不是纯增加推理预算；不能由此判定内部视觉瓶颈或推断 RL 改善原因。

### [Describe Anything](https://arxiv.org/html/2504.16072v1)

§3.2 的局部 query 与全图 K/V 在视觉侧融合；§6.3/Table 8 直接拼接为 392 个语言模型视觉 token、Avg Pos/Neg 为 42.4%；交叉注意力分支为 196 个、63.2%。两者前端计算与下游形状不同，不能当等算力或整服务延迟试验。限制给定局部描述任务，不推广任意视觉区域、对象或坐标质量。

### [RefVNLI](https://arxiv.org/html/2504.17502v1)

§3/Tables 1、4 的同次判分输出分别回答文本及主体一致性；综合量是两项 ROC AUC 的调和均值，不是单个通过率。反转顺序在 ImagenHub 多主体使一致性 AUC 62.8→68.7，DreamBench++ 却 82.7→80.9；阈值、顺序和不同评估人口须单独回归。

### [Perspective-Aware Reasoning / APC](https://arxiv.org/html/2504.17207v1)

§3/§4.3 Table 1 先依据估计中心与朝向变换到指定观察者坐标系，才给模型数值或简图。实图改编的可见性任务仍仅 67.44%／62.79%（简图／数值）；估计姿态、遮挡与输出正确性各须验证。附录 A 的双 RTX 3090 属推理设置，不冒训练配置或性能证据。

### [CAPTURe](https://arxiv.org/html/2504.15485v1)

§4.1/Fig. 5 的未参与 CountGD 训练子集中，数可见物体仍是重要基线。§4.3/Table 5 同一真实遮挡子集中，三模型平均 sMAPE 的无辅助、全坐标 oracle 和预测补全为 25.66、10.01、23.22；其中 GPT-4o 的预测补全反而从 14.75 恶化到 15.89。分看可见计数、真值上界和真实可用预测，不把 oracle 当成在线产物。

### [Prompt Depth Anything v1 → v2](https://arxiv.org/html/2412.14015v2#S4.T1)

04-23 原榜 Replacement #508，不是 04-22 的 Seed 卡或提交时间。[v1](https://arxiv.org/html/2412.14015v1#S4.T1) 到 v2 的 ARKitScenes 表 1，Lotus 后对齐三档 L1/RMSE 分别由 0.0853/0.1793、0.1038/0.1782、0.1941/0.2741 改为 0.0624/0.0970、0.0621/0.0962、0.0622/0.0965。最高档 1440×1920 的 `Ours_syn` 仍为 0.0170/0.0376，优势收窄而未逆转。Lotus 的 RANSAC 后对齐与模型内融合不是单变量对照；修订未说明基线改数原因、未报告本模型新实现，4K 运行展示也不是这张表的精度证据。[确版差分、来源与 Ch66 判断](_sources/FINAL_DELTA.md#prompt-depth-anything-241214015v2)。

### [DeepGEMM #90：Indivisible TMA](https://github.com/deepseek-ai/DeepGEMM/pull/90)

04-23 北京时间合入 [`95e81b3` 固定 patch](https://github.com/deepseek-ai/DeepGEMM/commit/95e81b3dd6704e279e5f4757c5b94776ac988a8d.patch)。普通及连续分组将奇数 tile 数切为可配对部分与单块尾组；连续分组的 B 双播还须同组，不满足即普通单播 TMA，不是退出整个 TMA 路径。没有实际同伴时 barrier 到达通知改投本 CTA，与 B 不共享同一 operand 的资格判断分开。当前选参最多两路、SM 数仍须对双播数整除；masked 分组仍只允许 A 且要求 N tile 数为偶数。仅静态 SM90 FP8，不推任意形状、Blackwell、稳定发行、下游消费或净加速。[固定读点、反侧与 owner](_sources/FINAL_DELTA.md#deepgemm-90-indivisible-tma)。

已在 [04-25](../../04/25/README.md) 与 [04-26](../../04/26/README.md) 处理的续训、稀疏和评估按日稿具体版本复用；不替代未覆盖家族的证据。

## 5. 缺口与下一步

**本窗终态保留项：** π0.5／LongMamba 继承 [04-24 日报 §5](../../04/24/README.md#5-缺口与下一步)，只在取得能定日的同核公开原件时重开，不重取 π0.5 快照、不重试 OpenReview 验证页。Kimi-Audio 只在收到足以确证或排除北京时间 04-25 的同族同期正式发帖、可信官方时标或成功公开档时重开日期，见 [04-27 日报 §5](../../04/27/README.md#5-缺口与下一步)；不迁移日期。TorchTitan 定时主线切片 403，DeepSeek 与 Moonshot 各三个日级具名 API 的限流见 [04-25 日报 §5](../../04/25/README.md#5-缺口与下一步)；不重试限流路径，只在取得相应日期界合法切片或具名正式发布／可定日合入原件时重开。Ai2 Papers、BFL、Reflection、Thinking Machines、Mind Lab、EverMind 和日级机构历史目录只在取得同期可定日官方入口或具名同核正文时重开，Google Research Pubs 夹档和当前栏目不能代完整目录。MAGI-1 只有早期 PDF 固定字节可支持四月全文新增细节，五月全文不代四月版本。混元仅用户解除暂停后重开。上述外部保留不用于正面证据，不进入 Books，不支撑无遗漏或性能／安全保证。CameraBench 已有 04-23 原榜，不在隔离。

**不属本窗。** [旧稿 DOI 表](_sources/LEGACY_DELTA.md) 中 04-28 的 arXiv 事件，包括曾跨日待定、现已由原榜确认为 04-28 的[两件](_sources/LEGACY_SCREEN.md#直接定位的六件与跨窗核查)，以及 04-28 SGLang 0.4.6、04-29 vLLM 0.8.5；均不因发现或提交时间而回填。

## 6. 复核

复核者：Carver（非本周作者、非三处 Books 写入者）

结论：通过

核验七份 Daily、最终 §3/§4 的 39 项、关键反证及分层排除、实际源止点和三处 [Books 独立 POST](_sources/INDEPENDENT.md#books-独立-post)。TensorRT-LLM 同一事件移入复用；五处读回修正，另两件窗内差额经作者实审与独立定点复核后落表；外部保留按 §5 隔离，不作覆盖或性能保证。[实际独立回执与 V3 校验](_sources/INDEPENDENT.md#最终结果)。
