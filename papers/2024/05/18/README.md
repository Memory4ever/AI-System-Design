# Daily Research — 2024-05-18

**规范：** V3
**窗口：** 2024-05-17 ～ 2024-05-17
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-03T06:42:02+08:00

## 1. 结论

DeepSeek‑V2 Lite 的 Base 工件与技术稿在同一窗可证。原 Lite 所用 MLA 路径将 KV 压缩与 query 路径分开。完整 V2 的 API 0517 评测另以服务快照为运行对象。Qianfan 0.3.12 让 worker 可以读完整流再返回，异步包装存在列表与迭代器的消费差异。LoRA 的目标域和既有任务需要看相近工作点才能判断保留。

Friday 原榜 550 个不重复 ID，其中 283 New、72 Cross、195 Replacement。按本日主题逐项证据审阅 42 个家族，包括 32 首版 New、1 首版 Cross、6 个 arXiv 重要修订和 3 个官方家族。DeepSeek v3 修订归官方同家族，避免重复计数。24 项深入，18 项标准。另有 1 项 Books 整合和 41 项仅报告。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [窗口内原 News](https://web.archive.org/web/20240516221912id_/https://openai.com/news/)，[正式合作文](https://openai.com/index/openai-and-reddit-partnership/)，[API 记录](https://developers.openai.com/api/docs/changelog)及 [Python 分发](https://pypi.org/pypi/openai/json) | 已检查 | 旧 GPT‑4o 入口与 Reddit 合作各按其角色。无本窗 Python 新分发，合作未披露已上线调度、调用或评测机制。 |
| SRC-ANTHROPIC | [05-16 17:51Z](https://web.archive.org/web/20240516175127id_/https://www.anthropic.com/news) 和 [05-17 01:49Z](https://web.archive.org/web/20240517014920id_/https://www.anthropic.com/news) 原目录、[Research](https://www.anthropic.com/research)与[分发](https://pypi.org/pypi/anthropic/json) | 已检查 | 可见最近具名条仍是 05-15 人事；本窗新 Python 文件 0。仅按检查过的可见段判断。 |
| SRC-GOOGLE-AI | [DeepMind Publications p4](https://deepmind.google/research/publications/page/4/) 正式日期段为 05-08→05-28，[Google Research 05 月](https://research.google/blog/2024/05/)，[Vertex](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/release-notes) 与 [Gemini Python 0.5.4](https://pypi.org/project/google-generativeai/0.5.4/) | 受阻 | 已核 Python 兼容修复。Research 日期段和正式稿有 05-16 标示的 DP 合成数据一项，其公开时间未能约束到相邻北京日之一。 |
| SRC-META-AI | [05-16 原 Blog](https://web.archive.org/web/20240516053653id_/https://ai.meta.com/blog/)、[工程当月](https://engineering.fb.com/2024/05/) 和 Llama3／Cookbook 主线 0／4 条 | 已检查 | 已公布 #503、#506 当日 2 个合入角色和文档措辞校验，按同家族。原 Blog 为近日目录，不能覆盖未存档的发布。 |
| SRC-QWEN | [Blog 第 7 页](https://qwenlm.github.io/page/7/) 05-11→06-06，两条 Qwen1.5／VL 主线 0／0 | 已检查 | 两条有界历史路由未见本窗新模型或工程发布。 |
| SRC-DEEPSEEK | [API 官方变更](https://api-docs.deepseek.com/updates/#date-2024-05-17)、[V2 主线](https://github.com/deepseek-ai/DeepSeek-V2)、[Lite 模型](https://huggingface.co/deepseek-ai/DeepSeek-V2-Lite)、[Lite Chat](https://huggingface.co/deepseek-ai/DeepSeek-V2-Lite-Chat)、V2/Coder/MoE 主线 5／0／0 | 已检查 | 本窗 V2 Lite 技报、可见工件与完整 V2 API 别用各自日期字段。Chat SFT／RL 工件身份保未决。 |
| SRC-MOONSHOT | [日志](https://platform.kimi.com/blog/posts/changelog) 04-30→05-29，Cookbook 与作者网站主线 0／0 | 已检查 | 可见历史日志与两分支未见本窗变化。 |
| SRC-TENCENT-HUNYUAN | 用户整组停止，本窗没有请求 | 受阻 | 只按用户授权解除停止或给出权限原件。 |
| SRC-ZAI | [官方 Research](https://www.zhipuai.cn/zh/research) 和[正式发布说明](https://docs.z.ai/release-notes/new-released)，ChatGLM3、GLM‑4、CogVideo 三条主线 0／0／0 | 受阻 | 目标窗正式研究历史未获，现可证分支查询已结束。 |
| SRC-BYTEDANCE-SEED | [2024 正式技术目录](https://seed.bytedance.com/en/public_papers) 论文 47／52、博客 2／31，decoupleQ main 当窗 0 | 受阻 | 保可见分页及定点主线，需同期余量原目录。 |
| SRC-BAIDU-ERNIE | [2024 变更记录](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj)、[0.3.12 wheel](https://pypi.org/project/qianfan/0.3.12/)、ERNIE release/v1.5 当窗 0 | 已检查 | 0.3.12 安装包的 V2 控制面与流式统计按版本差分，固定早先 API 角色。 |
| SRC-XIAOMI-MIMO | [项目首页](https://mimo.xiaomi.com/)与[原初代 v1](https://arxiv.org/abs/2505.07608v1)晚至 2025-05 | 不适用 | 登记的模型组在本窗尚未出现。 |
| SRC-MINIMAX | [英文](https://www.minimax.io/blog)与[中文](https://www.minimaxi.com/blog)旧端第 8–10 页，原日期边缘 2024-10／2025-02 | 受阻 | 缺 2024-05 当日原目录，现列表不足以证明空日。 |
| SRC-ARXIV | [原 Friday CS 快照](https://web.archive.org/web/20240517040244id_/https://arxiv.org/list/cs/new)、[源件台账](../_sources/daily-20240518/SOURCE_EVIDENCE.md#arxiv-来源与筛选) | 已检查 | 命中取原 New/Cross/Replacement。补注册、元数据和分科入口不重算版本。 |
| SRC-MLSYS | [2024 正式日程](https://mlsys.org/Conferences/2024/Schedule) 05-16 09:00 PDT 至 05-17 09:00 PDT 前的尾日活动及 [正式论文集](https://proceedings.mlsys.org/paper_files/paper/2024) | 已检查 | 可见论文议程上界和具名已知论文角色；没有从活动安排推新论文的首次公开。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [DeepSeek-V2 家族 Lite 技术增量和 API 0517](https://arxiv.org/abs/2405.04434v3) | 2024-05-17 | DeepSeek-V2 新增小规格权重角色和完整模型的 API 快照升级，重要修订，仅此版差额，不重复评分 | 深入完成 | 仅报告 |
| [Gemini Python 0.5.4](https://pypi.org/project/google-generativeai/0.5.4/) | 2024-05-17 | Gemini Python 0.5.4 部署依赖从 generativelanguage 0.6.3 到 0.6.4，1+2+1=4 | 深入完成 | 仅报告 |
| [Qianfan Python 0.3.12](https://pypi.org/project/qianfan/0.3.12/) | 2024-05-17 | Qianfan 0.3.12 分开 worker 流消费、响应形状与延迟统计，2+3+2=7 | 深入完成 | 仅报告 |
| [Error-margin Analysis for Hidden Neuron Activation Labels](https://arxiv.org/abs/2405.09580v1) | 2024-05-17 | 神经元标签核验将正类覆盖和非目标激活分开度量，2+2+2=6 | 标准完成 | 仅报告 |
| [SQL-to-Schema](https://arxiv.org/abs/2405.09593v1) | 2024-05-17 | 以一份初步查询做 schema 线索，并保留完整 schema 作为最终输入，2+2+2=6 | 标准完成 | 仅报告 |
| [From NeRFs to Gaussian Splats, and Back](https://arxiv.org/abs/2405.09717v1) | 2024-05-17 | 比较 NeRF 与 Gaussian 两向转换、额外训练和目标表示的渲染差额，2+2+2=6 | 标准完成 | 仅报告 |
| [Balancing Similarity and Complementarity for Federated Learning](https://arxiv.org/abs/2405.09892v1) | 2024-05-17 | 按相似和互补分别设协作权重，影响非 IID 客户群的协作选择，2+2+2=6 | 标准完成 | 仅报告 |
| [SynthesizRR](https://arxiv.org/abs/2405.10040v1) | 2024-05-17 | 用检索多样证据控制合成数据生成，将文本分布与蒸馏结果并列验证，2+2+3=7 | 深入完成 | 仅报告 |
| [Revisiting OPRO](https://arxiv.org/abs/2405.10276v1) | 2024-05-17 | 将优化器、解题器和搜索预算分开，对小模型担任优化器给出反例，3+2+2=7 | 深入完成 | 仅报告 |
| [Grounding DINO 1.5](https://arxiv.org/abs/2405.10300v1) | 2024-05-17 | 比较同类融合下 Pro／Edge 的骨干与文本缓存工作点，2+2+3=7 | 深入完成 | 仅报告 |
| [BEIR-PL v2](https://arxiv.org/abs/2305.19840v2) | 2024-05-17 | 增加波兰语原生任务作为翻译 BEIR 以外的评价，重要修订，不重复评分 | 深入完成 | 仅报告 |
| [Reliability of Black-box Variational Inference v2](https://arxiv.org/abs/2203.15945v2) | 2024-05-17 | 在已有高斯和 HMC 对照上补不同变分族与收敛准确度的控制，重要修订，不重复评分 | 深入完成 | 仅报告 |
| [Self-Supervised Learning of Dynamic Planar Manipulation of Free-End Cables](https://arxiv.org/abs/2405.09581v1) | 2024-05-17 | 普通柔性线缆操作把失败后的状态重置作为采集接口，2+2+2=6 | 标准完成 | 仅报告 |
| [Improving Label Error Detection and Elimination with Uncertainty Quantification](https://arxiv.org/abs/2405.09602v1) | 2024-05-17 | 标注错误筛选应区分模型不确定和标注者分歧，2+2+2=6 | 标准完成 | 仅报告 |
| [LoRA Learns Less and Forgets Less](https://arxiv.org/abs/2405.09673v1) | 2024-05-17 | 在相近目标域成绩下比较 LoRA 和全量更新的旧域保留，3+3+3=9 | 深入完成 | 整合 `TRAIN-LORA` [对应章节](../../../../books/part-04-training-system/30-lora.md#起点继承与训练后的保持不是一回事) |
| [SOK-Bench: A Situated Video Reasoning Benchmark with Aligned Open-World Knowledge](https://arxiv.org/abs/2405.09713v1) | 2024-05-17 | 视频问答要把画面足够提供的证据与外部知识需求分档，2+2+2=6 | 标准完成 | 仅报告 |
| [Spectral Editing of Activations for Large Language Model Alignment](https://arxiv.org/abs/2405.09719v1) | 2024-05-17 | 激活谱编辑可比较固定层投影与保留任务的副作用，2+2+2=6 | 标准完成 | 仅报告 |
| [Harmonizing Generalization and Personalization in Federated Prompt Learning](https://arxiv.org/abs/2405.09771v1) | 2024-05-17 | 联邦提示把共用聚合部分与客户本地适配留存分责，2+2+2=6 | 标准完成 | 仅报告 |
| [Many-Shot In-Context Learning in Multimodal Foundation Models](https://arxiv.org/abs/2405.09798v1) | 2024-05-17 | 视觉 many-shot 要分别评估示例数量、batch 交付与 API 成本，2+2+2=6 | 标准完成 | 仅报告 |
| [Densely Distilling Cumulative Knowledge for Continual Learning](https://arxiv.org/abs/2405.09820v1) | 2024-05-17 | 连续学习在同一旧教师上对旧类子集分别归一及蒸馏，2+2+2=6 | 标准完成 | 仅报告 |
| [IGOT: Information Gain Optimized Tokenizer on Domain Adaptive Pretraining](https://arxiv.org/abs/2405.09857v1) | 2024-05-17 | 领域 tokenizer 新词筛选需要区分枚举、打分和继续训练预算，2+2+2=6 | 标准完成 | 仅报告 |
| [Dual3D: Efficient and Consistent Text-to-3D Generation with Dual-mode Multi-view Latent Diffusion](https://arxiv.org/abs/2405.09874v1) | 2024-05-17 | 多视角生成把 3D 感知去噪和低成本步分为两个模式，3+2+2=7 | 深入完成 | 仅报告 |
| [$\Delta\text{-}{\rm OPE}$: Off-Policy Estimation with Pairs of Policies](https://arxiv.org/abs/2405.10024v1) | 2024-05-17 | 离线评经验差时可对两个策略直接作共分母差估计，3+2+2=7 | 深入完成 | 仅报告 |
| [Listen Again and Choose the Right Answer: A New Paradigm for Automatic Speech Recognition with Large Language Models](https://arxiv.org/abs/2405.10025v1) | 2024-05-17 | ASR 多候选纠错保留原音频证据并且区分重排与自由生成，3+2+2=7 | 深入完成 | 仅报告 |
| [LaT-PFN: A Joint Embedding Predictive Architecture for In-context Time-series Forecasting](https://arxiv.org/abs/2405.10093v1) | 2024-05-17 | 时间序列预训练用合成先验及 latent 预测规则验局部迁移，2+2+2=6 | 标准完成 | 仅报告 |
| [Distilling Implicit Multimodal Knowledge into LLMs for Zero-Resource Dialogue Generation](https://arxiv.org/abs/2405.10121v1) | 2024-05-17 | 把图像模态的内部训练信号和文字任务使用条件分别检验，2+2+2=6 | 标准完成 | 仅报告 |
| [PL-MTEB: Polish Massive Text Embedding Benchmark](https://arxiv.org/abs/2405.10138v1) | 2024-05-17 | 波兰语检索基准要单列数据来源与英语迁移排名，2+2+2=6 | 标准完成 | 仅报告 |
| [Libra: Building Decoupled Vision System on Large Language Models](https://arxiv.org/abs/2405.10140v1) | 2024-05-17 | 分离的视觉 expert 与离散图像码可共同训练并分别验证，3+2+2=7 | 深入完成 | 仅报告 |
| [A Mess of Memory System Benchmarking, Simulation and Application Profiling](https://arxiv.org/abs/2405.10170v1) | 2024-05-17 | 分别按带宽压力和读写比例描绘内存延迟曲线，3+2+2=7 | 深入完成 | 仅报告 |
| [FFF: Fixing Flawed Foundations in contrastive pre-training results in very strong Vision-Language models](https://arxiv.org/abs/2405.10286v1) | 2024-05-17 | 对比预训分开修 false negatives 和增加单图多正例文本，3+2+2=7 | 深入完成 | 仅报告 |
| [Fine-Tuning Large Vision-Language Models as Decision-Making Agents via Reinforcement Learning](https://arxiv.org/abs/2405.10292v1) | 2024-05-17 | 视觉执行的策略更新需区分生成文字总似然与解析出的动作，3+2+2=7 | 深入完成 | 仅报告 |
| [HW-GPT-Bench: Hardware-Aware Architecture Benchmark for Language Models](https://arxiv.org/abs/2405.10299v1) | 2024-05-17 | GPT 样式架构搜索把共权质量代理与硬件尾部指标分别拟合，3+3+2=8 | 深入完成 | 仅报告 |
| [UniRAG: Universal Retrieval Augmentation for Multi-Modal Large Language Models](https://arxiv.org/abs/2405.10311v1) | 2024-05-17 | 多模态检索的模态配对与生成融合须分别比较，2+2+2=6 | 标准完成 | 仅报告 |
| [CAT3D: Create Anything in 3D with Multi-View Diffusion Models](https://arxiv.org/abs/2405.10314v1) | 2024-05-17 | 生成多视角候选后要另验三维拟合由真实或合成观测约束，3+2+2=7 | 深入完成 | 仅报告 |
| [TRANSIC: Sim-to-Real Policy Transfer by Learning from Online Correction](https://arxiv.org/abs/2405.10315v1) | 2024-05-17 | 在普通台架遇失败接触时，用真人残差纠正分开验仿真底座，3+3+2=8 | 深入完成 | 仅报告 |
| [Analogist: Out-of-the-box Visual In-Context Learning with Image Diffusion Model](https://arxiv.org/abs/2405.10316v1) | 2024-05-17 | 视觉类比示例用成对变化和目标图像做普通 In-context 迁移，2+2+2=6 | 标准完成 | 仅报告 |
| [Text-to-Vector Generation with Neural Path Representation](https://arxiv.org/abs/2405.10317v1) | 2024-05-17 | 文本引导的矢量图形需要分开路径合法性与渲染相似，2+2+2=6 | 标准完成 | 仅报告 |
| [Conformal Alignment: Knowing When to Trust Foundation Models with Guarantees](https://arxiv.org/abs/2405.10301v1) | 2024-05-17 | 回答可信选集用带真值参照的 conformal FDR 与自报分数分开验，3+2+2=7 | 深入完成 | 仅报告 |
| [PACE: Improving Prompt with Actor-Critic Editing for Large Language Model](https://arxiv.org/abs/2308.10088v2) | 2024-05-17 | PACE 新增单个初始提示的外部方法与运行成本对照，重要修订，仅此版差额，不重复评分 | 深入完成 | 仅报告 |
| [Incremental Learning of Humanoid Robot Behavior from Natural Interaction and Large Language Models](https://arxiv.org/abs/2309.04316v3) | 2024-05-17 | 人机互动式纠错补可数的普通模拟样本与首次成功对照，重要修订，仅此版差额，不重复评分 | 深入完成 | 仅报告 |
| [ReMax: A Simple, Effective, and Efficient Reinforcement Learning Method for Aligning Large Language Models](https://arxiv.org/abs/2310.10505v4) | 2024-05-17 | ReMax 新比较量化了贪心基线截断的成本与奖励影响，重要修订，仅此版差额，不重复评分 | 深入完成 | 仅报告 |
| [Interpreting Key Mechanisms of Factual Recall in Transformer-Based Language Models](https://arxiv.org/abs/2403.19521v3) | 2024-05-17 | 事实回忆的新对照检查同机制在不同模型和提示中的偏离，重要修订，仅此版差额，不重复评分 | 深入完成 | 仅报告 |

## 4. 证据与知识整合

### [DeepSeek-V2 家族 Lite 技术增量和 API 0517](https://arxiv.org/abs/2405.04434v3)

I-DS052。BJT 05-17 01:18:19 的公开 PushEvent `38447140138` 绑定作者首新版技术报告，R502 `2405.04434v3` App.B.1–2 取 15.7B/2.4B 活跃、27 层、KV latent 512 而 Q 路径无压缩、64 路由/2共享（每 token 6路由）。产品表 16B 为取整，32K 为已有卡列范围。本日模型卡将 Chat 标 SFT，v3 B.2 写 SFT 和 RL，未证当前可下载权重对应哪个阶段。训练/运行工件分证。正式 API `deepseek-chat` 升 `DeepSeek‑V2‑0517` 是完整模型渠道，作者 IFEval 63.9→77.6 和裸 JSON 78→85、另加 regex 97 分开，内部语料和实际部署范围不足以保证所有接口。只采用工程及测量差额，同家族重要修订。[05-16 17Z 公开事件](https://data.gharchive.org/2024-05-16-17.json.gz) · [作者 Lite 原始报告推送](https://github.com/deepseek-ai/DeepSeek-V2/commit/adc607e9d9a10423331863f5ed6e59d4bec32fe2) · [v3 Appendix B](https://arxiv.org/html/2405.04434v3) · [API 变更](https://api-docs.deepseek.com/updates/#date-2024-05-17)

仅报告，小规格实证与有版本号服务差额，长期的 MLA 表示和 MoE 责任归现有章节，训练身份保留冲突。

### [Gemini Python 0.5.4](https://pypi.org/project/google-generativeai/0.5.4/)

I-G054。版本实际 wheel 05-17T01:25:53.892386Z。精确两文件补丁更新包版本和 `google-ai-generativelanguage` 固定依赖，维护者说明目标是 timeout 错误。没有上层 Gemini request schema 改动，不由标签判断之后所有超时消失；未执行 API 调用。[精确补丁](https://github.com/google-gemini/deprecated-generative-ai-python/compare/v0.5.3...v0.5.4.patch)

仅报告，版本兼容角色；新接口机制无变化。

### [Qianfan Python 0.3.12](https://pypi.org/project/qianfan/0.3.12/)

I-B0312。0.3.12 wheel 05-16T17:34:03.403138Z。`chat_completion.py` 的 `batch_do/abatch_do` 新配 `body_list` 和可选 `enable_reading_buffer`，worker 可立即消费流并保响应列表，默认 False，非流 `QfResponse` 原样。`dataset_utils` 统计从带 `statistic` 的响应读 first token 与 total；启用 buffer 后 async worker 返回 list 而数据集 wrapper 仍 `async for`，该组合存在静态消费类型不合。纯 Python 复核了这一类型条件，未实际调用服务。另有 May11 已正式公布的 Model V2 `modelSetId/modelId` 包装，仍属同一机制的分发渠道。[固定 wheel 与 SHA](https://pypi.org/pypi/qianfan/0.3.12/json)

仅报告，精确包接口与 async 边界，不扩成千帆实时服务的性能/权限判断。

### [Self-Supervised Learning of Dynamic Planar Manipulation of Free-End Cables](https://arxiv.org/abs/2405.09581v1)

N5。作者 Fig3–5 把台架 reset、短动作采样、视觉目标误差和候选动作模型分开。留评测对象线缆、平面约束与 UR5 的复位条件。一次完成误差不能等长程状态稳定或任意物性追踪。[精确正文](https://arxiv.org/html/2405.09581v1)

仅报告，台架限定及采集费用在现场更换时需重测。

### [Improving Label Error Detection and Elimination with Uncertainty Quantification](https://arxiv.org/abs/2405.09602v1)

N17。§§2–5 用不同 dropout 前向的置信学习输出做多数投票，夹带配套的异质检测器对照。§4 将不同难度的标错注入与模型不确定度分开，保人工真值和标注回查职责。[精确正文](https://arxiv.org/html/2405.09602v1)

仅报告，保筛选与人工真值两层。

### [LoRA Learns Less and Forgets Less](https://arxiv.org/abs/2405.09673v1)

N28。§§3.1–3.3/4.1–4.5 Figs2–7 先各自扫 LR，继续预训练用唯一 token 预算，指令微调用 epochs。Llama‑2 代码 CPT 的最佳 LoRA 仍有 HumanEval 大差距，Fig4 部分代码 IFT 工作点在相近 HumanEval 时旧域均值更高。旧域只测 HellaSwag、ARC‑Challenge、WinoGrande。生成多样性只是同设置输出串计数，Fig7 全量权重更新谱的能量倾向不能决定任务必需的 rank。[精确正文](https://arxiv.org/html/2405.09673v1)

整合，Ch30 在零初始化解释后补相近目标成绩下的旧域保持比较，SFT 目标和更新空间继续独立判断。 `TRAIN-LORA` [对应章节](../../../../books/part-04-training-system/30-lora.md#起点继承与训练后的保持不是一回事)

### [SOK-Bench: A Situated Video Reasoning Benchmark with Aligned Open-World Knowledge](https://arxiv.org/abs/2405.09713v1)

N40。§§3–4/Fig1/T1 按视觉、开放世界知识和合成问答域构造，再分别检查问题标注与推断。原实验受生成模型和知识标注制约，正确率不能证明模型确实逐帧回指证据或知识来源独立。[精确正文](https://arxiv.org/html/2405.09713v1)

仅报告，保知识需求与证据身份分开。

### [Spectral Editing of Activations for Large Language Model Alignment](https://arxiv.org/abs/2405.09719v1)

N42。§2/Fig2 从成对示范离线确定受测方向，再在限定模型和事实问答中核对激活干预。§3 的普通事实问答和中性能力保留结果只定义被测设置；相关方向未证明知识局部化，模型换层、换域和推理成本均须独立验证。只采用良性真伪分类与一般能力对照。[精确正文](https://arxiv.org/html/2405.09719v1)

仅报告，不写偏见干预实现或模型安全通行证。

### [Harmonizing Generalization and Personalization in Federated Prompt Learning](https://arxiv.org/abs/2405.09771v1)

N59。§3/Fig1 托管共同提示同步而保 local residual，用对比约束处理共享/本地信号，§4 的少样本视觉分类量独立模型及客户端设置。标签空间与人群非 IID 改变相似性，参数不上传不证明隐私或保目标泛化。[精确正文](https://arxiv.org/html/2405.09771v1)

仅报告，现有联邦个性化已有通式，保本地样本设定。

### [Many-Shot In-Context Learning in Multimodal Foundation Models](https://arxiv.org/abs/2405.09798v1)

N71。§3–4/Figs2–4/T2 仅自然影像分类的同 task 切片。首次 GPT-4o/Gemini 对照常有模型和示例数量的交互，部分 GPT‑4o 曲线先降后升，多个 query 打包另计延迟/精度。初版 T1 为 10 个数据集，不移用后版总量。只保日常视觉分支，不使用医疗、分子子集和同一预算外插。[精确正文](https://arxiv.org/html/2405.09798v1)

仅报告，提示增长不等性能单调、跨版本价格或实际线上 SLO。

### [Densely Distilling Cumulative Knowledge for Continual Learning](https://arxiv.org/abs/2405.09820v1)

N81。§3.1–3.3/Eq1–5/Fig2 在上一阶段模型的同一 logits 上按旧任务及其组合集合分别置 softmax/KL，全密组付组合成本，RDKD 每步只抽一组。§4 的 CIFAR100／ImageNet100 按相同递增协议比较任务性能，换类序与回放预算需独立验。[精确正文](https://arxiv.org/html/2405.09820v1)

仅报告，保局部受测协议。

### [IGOT: Information Gain Optimized Tokenizer on Domain Adaptive Pretraining](https://arxiv.org/abs/2405.09857v1)

N92。§III‑B–C/Fig1 用领域词候选和小评分器筛选词表改动，§IV/Figs2–3 将 OpenLane/Llama2‑7B 的训练损失与可见分词差分开。token 数变动令单 token loss 不能直接跨 tokenizer 比。增量嵌入、域文本、整个 checkpoint 回归和编码费用有独立预算。[精确正文](https://arxiv.org/html/2405.09857v1)

仅报告，领域表征与原分词接口需要配套，不能由专名合并推普适优势。

### [Dual3D: Efficient and Consistent Text-to-3D Generation with Dual-mode Multi-view Latent Diffusion](https://arxiv.org/abs/2405.09874v1)

N98。§§4.1–4.3/Eq7 按步数周期在共享视角 latent 的 2D 去噪及较昂贵的 3D 渲染去噪之间切换。作者测试少了 3D 步会出现多视角伪影，2D 模式对部分未见文本有保留。§5 的资源和消融限定净收益，特定视角渲染指标不足以推 3D 几何成立。[精确正文](https://arxiv.org/html/2405.09874v1)

仅报告，模式切换依作者实际资源及对象分布。

### [$\Delta\text{-}{\rm OPE}$: Off-Policy Estimation with Pairs of Policies](https://arxiv.org/abs/2405.10024v1)

N159。§2 的 Δ‑OPE 用同一 logging policy 支持、同一条样本的权重差，评估差别而不分开估两份值后丢协方差。正文 Fig1/T1 用受测排序基线与线上对比，不保证日志外覆盖，propensity 估计与重叠样本条件要独立验。[精确正文](https://arxiv.org/html/2405.10024v1)

仅报告，不将架构无关估算当部署改进。

### [Listen Again and Choose the Right Answer: A New Paradigm for Automatic Speech Recognition with Large Language Models](https://arxiv.org/abs/2405.10025v1)

N160。§3–4/Figs1–3 把音频条件和 N-best 候选接给模型，拒绝按语义通顺随意丢原词。比较可选候选的选择模式、原始语音及部分基线的文本生成；WER 及覆盖上界受头部候选、语种和原评测限制。[精确正文](https://arxiv.org/html/2405.10025v1)

仅报告，模型建议仍由可观察音频和 ASR 真值验证。

### [LaT-PFN: A Joint Embedding Predictive Architecture for In-context Time-series Forecasting](https://arxiv.org/abs/2405.10093v1)

N186。§§2–4/Figs1/5/T1 在抽象相对时间轴喂可见历史，用遮掉预测窗的上下文与 JEPA 的目标表示做训练。把目标 encoder EMA 和解码器独立梯度分开。真实时序是零样本迁移检验，合成先验、单变量、上下文选择都限制跨域强度。[精确正文](https://arxiv.org/html/2405.10093v1)

仅报告，目标表示与未来泄漏范围依论文定义。

### [Distilling Implicit Multimodal Knowledge into LLMs for Zero-Resource Dialogue Generation](https://arxiv.org/abs/2405.10121v1)

N193。作者 Figs2–4 将文字图像匹配、文字辅助遮盖和下游重建分阶段，让仅文字条件的对话可以利用已蒸馏表示。实际受选定对话、样本造法与评分影响，不能由隐式视觉描述认定反映真实图像事实。[精确正文](https://arxiv.org/html/2405.10121v1)

仅报告，训练阶段和下游可见性上保受限对照。

### [PL-MTEB: Polish Massive Text Embedding Benchmark](https://arxiv.org/abs/2405.10138v1)

N205。§3–5 各测原语料和译入子集与不同 embedding 任务，域与语言假设改变混合排名。训练重合、翻译质量与新的本地分布不得简单用平均名次替代。[精确正文](https://arxiv.org/html/2405.10138v1)

仅报告，单语言排行榜不写为通用评估原则的重新发现。

### [Libra: Building Decoupled Vision System on Large Language Models](https://arxiv.org/abs/2405.10140v1)

N207。§3.1–3.3/Figs1–2 保预训冻结、指令微调解冻语言主支的不同角色，以 routed vision expert 处理图像 token，将语义 encoder latent 与无查表量化结合，固定码重构和下游 VQA 分开。§4 的 size、视觉重建和问答不证明独立模块没有交互或辅助基线成本相同。[精确正文](https://arxiv.org/html/2405.10140v1)

仅报告，受测视觉扩展不据结构宣称所有语言能力保留。

### [A Mess of Memory System Benchmarking, Simulation and Application Profiling](https://arxiv.org/abs/2405.10170v1)

N221。§II–IV/Figs1–3 由负载核与延迟测量核构造多读写比例的曲线，不以峰值带宽代替拥塞延迟，实机对照、模拟以及应用访存投影是三层证据。NUMA、页归属和混合流量决定同一曲线是否可迁移，不能用 CC/DDR 平均统计推出实际 GPU 推理端到端时延。[精确正文](https://arxiv.org/html/2405.10170v1)

仅报告，已覆盖容量与搬运成本，本工作细化测量协议。

### [FFF: Fixing Flawed Foundations in contrastive pre-training results in very strong Vision-Language models](https://arxiv.org/abs/2405.10286v1)

N265。§§2/4.1–4.4/Figs2–5 逐对整理错负样本资格，再用多文本增强构造 batch 内更多正例并用可容纳多标签的对比目标。§5 同一语料的两种变化消融及跨数据对照限制因果；合成 caption 的质量、去重与额外训练分开。[精确正文](https://arxiv.org/html/2405.10286v1)

仅报告，保语义关联、图片真值和采样成本的区别。

### [Fine-Tuning Large Vision-Language Models as Decision-Making Agents via Reinforcement Learning](https://arxiv.org/abs/2405.10292v1)

N268。§4.2–4.4/Eq4.1–4.3/T1 在封闭小游戏里解析离散动作，格式失配时使用原环境合法动作分布。策略梯度用缩放文字推理项与动作条件似然作为经验代理，不能视为所有映射到同一动作的生成路径精确边缘化。§6.2 的系数消融和 §5 任务固定范围；原奖励来自环境，不声称对推理文字可监督或支持外部自动化。[精确正文](https://arxiv.org/html/2405.10292v1)

仅报告，本日只取普通离线与受控模拟决策范围。

### [HW-GPT-Bench: Hardware-Aware Architecture Benchmark for Language Models](https://arxiv.org/abs/2405.10299v1)

N272。§4.1/5–6/Figs1–4 在所述 GPT2 超网样本得到 perplexity、能耗和延迟的量，不同设备以多次观测拟合分位数，测不到的架构走代理。受 13 设备、支持形状、预训预算和权重继承限制，选出的 Pareto 需独立训练和本地压测。[精确正文](https://arxiv.org/html/2405.10299v1)

仅报告，实际候选只靠本地设备证据决策是否部署。

### [UniRAG: Universal Retrieval Augmentation for Multi-Modal Large Language Models](https://arxiv.org/abs/2405.10311v1)

N277。§3/4 分 retrieval 得到相邻图文、生成器融合和多任务评分。保可见候选集合、提示与基模身份，检索 top-k 正确不能由最终回答或多模态覆盖反推。[精确正文](https://arxiv.org/html/2405.10311v1)

仅报告，组合不改变已有检索与生成分责。

### [CAT3D: Create Anything in 3D with Multi-View Diffusion Models](https://arxiv.org/abs/2405.10314v1)

N279。§§3–4/Figs3–5 把指定 camera pose 的条件生成与收集后独立重建分开，部分视角作为共享上下文维持一致。质量由少/单视角工作点限定，生成几何以任务的重建规范解释，算法耗时不含通用产品端到端延迟。[精确正文](https://arxiv.org/html/2405.10314v1)

仅报告，受控一致性证据需和真实几何约束分开。

### [TRANSIC: Sim-to-Real Policy Transfer by Learning from Online Correction](https://arxiv.org/abs/2405.10315v1)

N280。§§3.1–3.4/Fig2 仿真训练基础策略，真实工作台由人选择何时介入，并记下残差，之后由残差策略局部改原动作。§4/T1/Figs3–4 分四个家具装配子任务，接触失败可修正并考虑采集时间。限定所测物体、步骤和操作者，真实部署可靠性另需实证。[精确正文](https://arxiv.org/html/2405.10315v1)

仅报告，保人工介入与学到的修正角色。

### [Analogist: Out-of-the-box Visual In-Context Learning with Image Diffusion Model](https://arxiv.org/abs/2405.10316v1)

N281。原 §§3–4/Fig2 用示范前后对应及待转换输入形成受控图像生成信号，§5 对局部外观与任务成功分评。图像一致性、示范与目标差异限制测试，不采用通用语义推理结论。[精确正文](https://arxiv.org/html/2405.10316v1)

仅报告，保任务和生成版本。

### [Text-to-Vector Generation with Neural Path Representation](https://arxiv.org/abs/2405.10317v1)

N282。§§3–5/Fig2 将 path VAE 和可微渲染指导结合，验证分层 SVG 路径的局部可见性和可编辑性。模型输出的外观分数不证几何、任意字体或可访问格式正确。[精确正文](https://arxiv.org/html/2405.10317v1)

仅报告，生成机制按矢量任务限定。

### [Conformal Alignment: Knowing When to Trust Foundation Models with Guarantees](https://arxiv.org/abs/2405.10301v1)

C354。§§2–4 由可交换校准/测试及指定参考失配风险定义，§5 TriviaQA/Figs3–4 抽样兑现 FDR 与 coverage，单凭模型自报信心阈值会失控。限制是总体选择错误比例和条件假设，既非单题正确也非任意漂移保证。只读普通 QA，不采用影像用例。[精确正文](https://arxiv.org/html/2405.10301v1)

仅报告，保持风险分母、校准样本与业务目标的依赖。

### [PACE: Improving Prompt with Actor-Critic Editing for Large Language Model](https://arxiv.org/abs/2308.10088v2)

R397。v1 已有 actor、critic、修改提示和两个 benchmark 的内部消融。v2 App.D/T4 用相同 0301 基模与单个低质初提示比较重现的 PROmpting、EvoPrompt；后两者默认分别 20、10 个初始提示，本对照约束与其默认工况不同。App.E/T5 同时报告 APE 运行时间，对当前并发和数量有限制，不能从耗时推出端到端 API 总费和不同初始化预算下的胜负。[前版](https://arxiv.org/html/2308.10088v1) · [精确正文](https://arxiv.org/html/2308.10088v2)

仅报告，限制在新对照的相同假设。

### [Incremental Learning of Humanoid Robot Behavior from Natural Interaction and Large Language Models](https://arxiv.org/abs/2309.04316v3)

R400。v2 已有以反馈更新交互示例的机制。v3 T I/II 与附录逐指令表给 GPT‑3.5／GPT‑4 在普通桌面模拟中的初次/最终成功率和成功前交互数，并与受测基准和有无增量例对照。交互次数均值只按成功轨迹计，不能代所有任务的人力预算。未穷尽现实控制，不能外推部署可靠性。[前版](https://arxiv.org/html/2309.04316v2) · [精确正文](https://arxiv.org/html/2309.04316v3)

仅报告，受测普通台架的纠错可验证性增量。

### [ReMax: A Simple, Effective, and Efficient Reinforcement Learning Method for Aligning Large Language Models](https://arxiv.org/abs/2310.10505v4)

R408。v3 已用同 prompt 的贪心完成作 baseline，也有 4 A100 45k 样本测量。v4 §5/T2 换 4 A800 及 33k 长度512，另对照 DPO。Appendix F.3 T5 对同一 v4 池比较贪心截半，区分不重新训练 value、仍有 baseline 生成和 reward 吞吐成本，所有时间都是作者同设置。原 PPO offload 口径或任务奖励不能混算。[前版](https://arxiv.org/html/2310.10505v3) · [精确正文](https://arxiv.org/html/2310.10505v4)

仅报告，取执行对照与新截断边界，不把它写成通用训练速度或归因。

### [Interpreting Key Mechanisms of Factual Recall in Transformer-Based Language Models](https://arxiv.org/abs/2403.19521v3)

R467。只阅新增 App.H/I 与对应 Fig13/15–18，早版已有主体回忆路径。v3 在 Llama2 7B base/chat 新做部分层和 head 的路径对照，旧版的 GPT2／OPT 不重计。受测关系、提示数与读出定义决定结果；ablation 改该任务分数不能单独证真实事实由固定唯一部件存储。[前版](https://arxiv.org/html/2403.19521v2) · [精确正文](https://arxiv.org/html/2403.19521v3)

仅报告，限定受测分析和概率读出。

### [Error-margin Analysis for Hidden Neuron Activation Labels](https://arxiv.org/abs/2405.09580v1)

New #4。[精确正文](https://arxiv.org/html/2405.09580v1) §§2–3/Tables 1–2/App.A.3 用 Google Images 和 ADE20K 参照样本，比较目标类覆盖和非目标误激活。固定层、阈值和负类人口会改变评价。保留标签覆盖率和选择性分开检查的局部读数，神经元的条件相关性不建立概念因果归属。

### [SQL-to-Schema](https://arxiv.org/abs/2405.09593v1)

New #12。[精确正文](https://arxiv.org/html/2405.09593v1) §§III-B/IV-A–C/Figs.1–3/Tables 1–3 用初步生成的普通查询文本识别表、列候选。单独裁切 schema 会漏信息，最终生成纳入完整 schema 和候选线索。Spider 中表召回、执行匹配和 end-to-end 成本是独立口径。结论限固定模型与良性测试库，不涉及真实服务查询。

### [From NeRFs to Gaussian Splats, and Back](https://arxiv.org/abs/2405.09717v1)

New #41。[精确正文](https://arxiv.org/html/2405.09717v1) Figs.2–5/Table 1 比较预训 NeRF 与 Gaussian 表示的双向转换，分开初始转换、额外短程微调以及 RTX 4090 上的渲染帧率。源视图、未见视图与局部编辑再转换的对照限实际场景，读数不认证 3D 真值或通用实时性。

### [Balancing Similarity and Complementarity for Federated Learning](https://arxiv.org/abs/2405.09892v1)

New #106。[精确正文](https://arxiv.org/html/2405.09892v1) §§4.1–4.3.2/§5/Tables 1–2/App.Tables 5–6 将相似与互补信号分别纳入服务器聚合权重。有限非 IID 客户和任务上分别核本地/联合性能、服务器计算和通信。权重设计的准确率读数不建立隐私保证，换任务人口须重校。

### [SynthesizRR](https://arxiv.org/abs/2405.10040v1)

New #165。[精确正文](https://arxiv.org/html/2405.10040v1) §§3–7/App.B–D 先按类别检索语义证据，再以少量任务示例生成和筛选合成文本，分别评估词汇/语义多样性与学生蒸馏。效应依赖检索语料、候选去重和生成模型，语料权利、部署质量或泛化不能由数据数量认证。

### [Revisiting OPRO](https://arxiv.org/abs/2405.10276v1)

New #262。[精确正文](https://arxiv.org/html/2405.10276v1) §§2–4/Tables 1–3 将承担搜索的 Llama 13B 和解题输出评估分开。在指定线性回归与 GSM8K 人口上，对直接指令与 Gemini 等设置发现小模型优化器未稳定兑现搜索收益。评估次数、生成 token 和搜索时间各有成本。观察只说明受测优化器和任务，不能给其他规模或任务普遍结论。

### [Grounding DINO 1.5](https://arxiv.org/abs/2405.10300v1)

New #273。[精确正文](https://arxiv.org/html/2405.10300v1) §§2.1.1–2.1.2/3.1/3.3/Table 5 分开 Pro 和 Edge 的图像骨干、提前融合、文本特征缓存及检测性能。无语言缓存的 Edge，800×1333 对照为 A100 TensorRT FP32 75.2 FPS、Orin NX 5.5 FPS；640×640 对照为 111.6／10.7 FPS，不混算。设备与缓存对象变更后要重测实际响应和检测。未核本窗 API 工件上线。

### [BEIR-PL v2](https://arxiv.org/abs/2305.19840v2)

Replacement #385。[v1](https://arxiv.org/html/2305.19840v1) 已有译自 BEIR 的每任务比较、BM25 和 ColBERT。[v2](https://arxiv.org/html/2305.19840v2) Table 6 增加 PolEval 2022 的三个原生波兰语任务。Tables 4–5 的译文人群与新增表的分母分别保留，不能由译文排序认证原生数据；与本日报的 PL-MTEB 是独立家族和评价配方。

### [Reliability of Black-box Variational Inference v2](https://arxiv.org/abs/2203.15945v2)

Replacement #525。[v1](https://arxiv.org/html/2203.15945v1) §7.2 已有均值场、多元高斯及 HMC 对照。[v2](https://arxiv.org/html/2203.15945v2) §7.2 补具体 real-NVP 与多元高斯等比较。real-NVP 分支因缺少对称 KL 的闭式而用 FASO，不能把结果归到 RABVI 的停止规则。§7.3 补 arK 对照。近似族的后验覆盖和优化收敛是两个检验，较强族也须通过同目标与控制的实际测量。有限拟合或置信区间结果不认证任意后验准确率。

## 5. 缺口与下一步

本窗终态保留项。腾讯混元整源保持停止，取得用户许可或授权原件时定点重开。Z.ai 历史 Research、Seed 自报未见的余量及 MiniMax 早期档缺原件。只在拿到具体同期目录时重开对应行。

[Google Research DP 合成数据文](https://research.google/blog/protecting-users-with-differentially-private-synthetic-training-data/) 作者目录与正文只标 05-16，已到原文快照为 05-17T09:01:25Z。原正文最早公开可能跨两个北京时间自然日，需真实同期发布钟或证据链定位，目录和捕获不相互替代。DeepSeek‑V2‑Lite 可见交付工件的 SFT/RL 角色由厂商模型卡与 v3 B.2 明示材料冲突，恢复需明确映射到权重 SHA 的官方训练状态或相同权重路径的提供方证明。仅隔离这些具体命题，公开权重与技术报告的独立证据在表中。

[后窗公开修订](../25/README.md#4-证据与知识整合)于北京 05-24 从原仓 PDF 移除 Lite Chat 的 RL 文字。该后续编辑补上报告版本脉络，仍不能把具体 Chat 权重 SHA 绑定到训练阶段。这些外部保留项不用于正面证据、Books 或无遗漏断言。详细有界证据见[本窗原件](../_sources/daily-20240518/SOURCE_EVIDENCE.md)。

## 6. 复核

复核者：`/root/week_acceptance`，非报告作者。

结论：通过

- 按北京 05-17 复算 14 个固定来源及 MLSys 2024 表外来源。三份窗口内原榜同内容，Friday 550 个唯一身份及 775 条登记、304 条 OAI 元数据分开。核日期、原榜栏目、精确版、去重、采用命题及 Books 处置，共 42 对候选，其中 24 项深入、18 项标准。DeepSeek v3 与作者公开 PDF 同家族，Base 已公开证据与 Chat 训练阶段冲突分开。
- 回读增补 7 个 New 及 R385 和 R525 的旧／新版。Grounding DINO T5 对两种输入形状和两设备分别给读数。R385 的译制评测已见 v1，v2 追加原生任务。R525 仅采用新增近似族／优化分支和受测反面。抽检排除 N15、N39、N75、N103、N109、N110、N182、N234、N253、N267，R441、R451、R453、R456、R461、R471、R474、R475、R500、R512 及 OpenAI/Reddit、Meta #503/#506。已知风险按身份和范围核处置，普通明确排除分层检查，未重复逐读原榜全部 550 份附件。
- Ch30 `TRAIN-LORA` 写前及实际写后由另一非作者 `/root` 检查。复读了现盘目标域工作点段落与相邻的零初始化、SFT 目标边界。原写前 SHA `1b8e6b5b756f…`，写后 `50767bc31af0…`，当时 index `2837561e770a…` 同一。
- V3、稿件及来源台账的本地链接和锚点、窗口回归与 Git 工作区／暂存区空白检查通过。§5 所列外部保留项按命题隔离，当前可执行项已清。
