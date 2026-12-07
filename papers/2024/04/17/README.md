# Daily Research — 2024-04-17

**规范：** V3
**窗口：** 2024-04-16 ～ 2024-04-16
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-03T11:45:06+08:00

## 1. 结论

本窗最值得保留的不是“无限上下文”，而是两种跨块状态的区别：Megalodon 把 CEMA 与归一化统计量带过 chunk 边界，TransformerFAM 则把更新的 latent slots 交给下一块、仍由同一层 Attention 读出；都保留局部可精确访问的表示，但不能恢复所有远处 token。LoongServe 处理的是另一层问题：保持 Attention 对历史的访问，以并行度和 KV 放置的弹性换取不同阶段的资源效率。这三份证据不能互相代签模型召回、系统吞吐或生产 SLO。

独立窗口内有 27 个候选家族（22 个首发/发布家族，5 个实质修订）；15 项标准、12 项深入证据核验见 §4，未运行模型或复现基准。Books 落地 4 个窄差额（Ch22 两项、Ch24 和 Ch56 各一项），两项已有具体覆盖。原始目录边界、首发不确定材料与暂停项另列，不能当成无遗漏结论。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [RSS](https://openai.com/news/rss.xml) 检查北京时间 04-12～04-20 邻接项；[Changelog](https://developers.openai.com/api/docs/changelog) 四月段与 [Batch API 首帖原始日期](https://community.openai.com/t/batch-api-is-now-available/718416.json) 定点核 | 已检查 | Batch API 一件；Changelog 标 04-15，首帖 17:19 UTC 后换算至北京时间 04-16 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)、[News](https://www.anthropic.com/news) Alignment 切片及官方域对 04-14～04-19、Claude/Agent/模型研究定点，见[入口记录](../_sources/daily-20240417/DISCOVERY.md#2-机构每日入口与时间证据) | 受阻 | 未恢复能证明完整性的 04-16 档，未见本窗具名原件 |
| SRC-GOOGLE-AI | [Research Blog 四月八卡](https://research.google/blog/2024/04/)、[DeepMind p9](https://deepmind.google/blog/page/9/) 春季相邻段与 [Publications](https://research.google/pubs/) 定点 FAM | 已检查 | 当页 minimum cut 不进主线；Google 作者的 TransformerFAM 按 arXiv 原稿计一次 |
| SRC-META-AI | [Blog p8](https://ai.meta.com/blog/?page=8) 的 04-15 案例到 04-18 Llama 3 卡段；Megalodon 以原稿归属 | 已检查 | 本段未见独立博客增量，不把 04-18 卡拖入本窗 |
| SRC-QWEN | [历史 Blog p8](https://qwenlm.github.io/blog/page/8/) 与 [CodeQwen1.5](https://qwenlm.github.io/blog/codeqwen1.5/) 作者帖子；[Base](https://huggingface.co/Qwen/CodeQwen1.5-7B) / [Chat](https://huggingface.co/Qwen/CodeQwen1.5-7B-Chat) 核身份 | 已检查 | 一件作者发布；不替代两仓历史公开可见性 |
| SRC-DEEPSEEK | [Research](https://www.deepseek.com/) 首查，按 Coder/VL/MoE 及 04-16 定点 [VL](https://github.com/deepseek-ai/DeepSeek-VL#2-release)、[V2](https://github.com/deepseek-ai/DeepSeek-V2#2-news)、[官方日志](https://api-docs.deepseek.com/updates/) | 受阻 | 项目记录夹在 03-11～03-14、05-06，历史当日目录不可恢复 |
| SRC-MOONSHOT | [平台 Blog](https://platform.kimi.com/blog) 可见最早 05-29；[组织索引](https://github.com/MoonshotAI) 按 Kimi/长上下文/Agent 定点 | 受阻 | 无本窗历史目录，不用后来 K2 系列产物倒推 |
| SRC-TENCENT-HUNYUAN | 保持暂停，未进入主入口或等效入口 | 不适用 | 授权范围外 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research) 首查，[模型日志](https://docs.z.ai/release-notes/new-released)与 [GLM-4 项目记录](https://github.com/zai-org/GLM-4#project-updates) 核日期边界 | 受阻 | 04-16 历史切片未得；`0414` 并非 2024 年首发证据 |
| SRC-BYTEDANCE-SEED | [论文目录](https://seed.bytedance.com/en/public_papers)、[Research](https://seed.bytedance.com/en/research) 类型 1/2 offset 0/20/40 按毫秒日期字段检查，停止依据见[来源记录](../_sources/daily-20240417/DISCOVERY.md#2-机构每日入口与时间证据) | 受阻 | 返回数与 total 不一致；HQ-Edit 目录日与公告日分开，正文首公开待可判依据 |
| SRC-BAIDU-ERNIE | [技术 Blog](https://ernie.baidu.com/blog/zh/) / [项目](https://github.com/PaddlePaddle/ERNIE) 以及官方域的 2024-04-16、训练/架构/推理检索 | 受阻 | 以当前 ERNIE 4.5/ERNIEKit 列表不能排除旧日期发布 |
| SRC-XIAOMI-MIMO | [官方 repo](https://github.com/XiaomiMiMo/MiMo)、[初代论文](https://arxiv.org/abs/2505.07608) 的 2025 起始边界 | 不适用 | 目录在本窗未存在 |
| SRC-MINIMAX | [英文](https://www.minimax.io/blog)、[中文](https://www.minimaxi.com/blog)、[Agent 技术博客](https://agent.minimax.io/docs/techblog) 和 [项目索引](https://github.com/MiniMax-AI) 的长上下文/模型主题；回查 [abab6.5](https://www.minimax.io/news/abab65-series) | 受阻 | 具名公告是 04-17，不是本窗；历史目录边界见 §5 |
| SRC-ARXIV | [当日 CS 公告原件](https://web.archive.org/web/20240416042920id_/https://arxiv.org/list/cs/new) 的 New、Cross-lists、Replacements 同日组；按[主题切片和停点](../_sources/daily-20240417/DISCOVERY.md#1-arxiv-公告入口与停止点)语义筛选及版本局部对照 | 已检查 | 原件 657/57/498 是宽列表行数，不是已筛摘要或候选；HQ-Edit 属已确认公告但首公开仍受阻 |
| 补检：[Hugging Face 作者 Card/元数据](https://huggingface.co/) | 定点核 CodeQwen Base/Chat 身份和 HQ-Edit 的[作者数据集](https://huggingface.co/datasets/UCSC-VLAA/HQ-Edit)日期层 | 已检查 | `createdAt` 不是公开或镜像首抓 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [LoongServe](https://arxiv.org/html/2404.09526v1) | 2024-04-16 | 从固定实例并行转为按迭代重配序列分片，保留原 KV 可见性且支持阶段内弹性；3 + 2 + 3 = 8 | 深入完成 | 整合：`INFER-SCHEDULING` [Ch56 P/D 两池边界](../../../../books/part-05-inference-system/56-inference-scheduling.md#pd-两池边界可以暂借容量但-decode-必须保有否决权) |
| [Megalodon](https://arxiv.org/html/2404.08801v1) | 2024-04-16 | 将局部精确注意力和可跨块的 CEMA、时间统计量同时纳入状态与训练通信设计；2 + 2 + 3 = 7 | 深入完成 | 整合：`MODEL-LONG-CONTEXT` [Ch22 Hybrid 与迁移](../../../../books/part-02-model/22-long-context.md#hybrid-与迁移明确两类状态怎样共同承担历史) |
| [TransformerFAM](https://arxiv.org/html/2404.09173v1) | 2024-04-16 | 块滑窗丢弃原历史时，逐层复用 Attention 同时更新并读取历史 latent slots；2 + 2 + 3 = 7 | 深入完成 | 整合：`MODEL-LONG-CONTEXT` [Ch22 Hybrid 与迁移](../../../../books/part-02-model/22-long-context.md#hybrid-与迁移明确两类状态怎样共同承担历史) |
| [CATS](https://arxiv.org/html/2404.08763v1) | 2024-04-16 | 在 gate 后确定可变支持集，让实际 up/down 访存跳过小响应通道；2 + 2 + 3 = 7 | 深入完成 | 已有覆盖：`MODEL-FFN` [Ch16 条件 gate 与可执行稀疏](../../../../books/part-02-model/16-feed-forward-mlp.md#从条件-gate-到可执行稀疏) |
| [σ-GPTs](https://arxiv.org/html/2404.09562v1) | 2024-04-16 | 拆开原坐标和预测顺序，训练有序条件后用动态拒绝决定并行 proposal 的提交前缀；2 + 2 + 3 = 7 | 深入完成 | 整合：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24 历史可复用条件](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#可复用的历史必须先排除标签与未完成状态) |
| [Impact of Preference Noise](https://arxiv.org/html/2404.09824v1) | 2024-04-16 | 同样的翻转率可来自不同标签噪声机制，决定置信过滤有没有选择信号；2 + 2 + 3 = 7 | 深入完成 | 已有覆盖：`TRAIN-DPO` [Ch34 标签噪声观测模型](../../../../books/part-04-training-system/34-dpo.md#标签噪声需要观测模型而不只是一个比例) |
| [OpenAI Batch API 发布](https://community.openai.com/t/batch-api-is-now-available/718416) | 2024-04-16 | 异步任务标识、独立限额和有限取回窗口改变非实时负载的 API 契约；2 + 2 + 2 = 6 | 深入完成 | 仅报告：核新增公开契约边界，不推内部调度 |
| [Code with CodeQwen1.5](https://qwenlm.github.io/blog/codeqwen1.5/) | 2024-04-16 | 在同一小型 code family 提供长文件/仓库 workload 的模型与分开评测，区分声明窗长、任务效用和泄漏风险；1 + 2 + 2 = 5 | 标准完成 | 仅报告：仓库级构造不是本文首创，训练消融未披露 |
| [Multimodal Speculative Decoding](https://arxiv.org/html/2404.08856v1) | 2024-04-16 | draft 不必复制视觉支路，保留目标模型独占视觉条件及验证权；2 + 2 + 2 = 6 | 标准完成 | 仅报告：LLaVA greedy 局部 workload，不推任意模态与采样 |
| [Blockwise Parallel Drafts](https://arxiv.org/html/2404.09221v1) | 2024-04-16 | 用小语言模型重排独立 drafting heads 的候选格，提高 greedy 验证前缀；2 + 1 + 2 = 5 | 标准完成 | 仅报告：前缀测量不等同整体墙钟 |
| [Adaptive N-gram Parallel Decoding](https://arxiv.org/html/2404.08698v1) | 2024-04-16 | 用交互内动态 n-gram 和全局后备组合替代单个静态 draft 来源；2 + 1 + 2 = 5 | 标准完成 | 仅报告：逐 token greedy 验证和有限请求对照，不授并发 SLO |
| [Prepacking](https://arxiv.org/html/2404.09529v1) | 2024-04-16 | 用 prompt 边界 mask 和位置重置维持语义，在 padded dense prefill 减掉长度异质空耗；2 + 1 + 2 = 5 | 标准完成 | 仅报告：测 padded 基线，不等 varlen kernel 的新增收益 |
| [Self-Selected Attention Span](https://arxiv.org/html/2404.09336v1) | 2024-04-16 | 用任务监督教模型提出所需 span，再把 span 实解成稀疏读取；2 + 2 + 2 = 6 | 标准完成 | 仅报告：算术/摘要限定，不替代任意请求 KV 回读 |
| [When Hindsight is Not 20/20](https://arxiv.org/html/2404.09129v1) | 2024-04-16 | 拿掉外部停机反馈后，反思与仅聚合多次答案的收益在两个任务翻转；2 + 2 + 2 = 6 | 标准完成 | 仅报告：有限任务反例，不提供可观测正确率的一般触发器 |
| [RankCLIP](https://arxiv.org/html/2404.09387v1) | 2024-04-16 | 从单配对 contrastive target 扩展到同模态/跨模态列表排序一致；2 + 1 + 2 = 5 | 标准完成 | 仅报告：特定训练与评估对照，不能把相似排名当真语义关系 |
| [LoRAP](https://arxiv.org/html/2404.09695v1) | 2024-04-16 | 将低秩近似和结构剪枝分别给 MHA 与 FFN，指出统一压缩策略的限制；2 + 1 + 2 = 5 | 标准完成 | 仅报告：质量/压缩对照不足以认证执行收益 |
| [Kashin Quantization](https://arxiv.org/html/2404.09737v1) | 2024-04-16 | 先分解为受幅度约束的因子，再按聚集值量化，从权重表示层改变误差选择；2 + 1 + 2 = 5 | 标准完成 | 仅报告：存储/困惑度不是低比特 kernel 或服务收益 |
| [Tango 2](https://arxiv.org/html/2404.09956v1) | 2024-04-16 | 将缺事件、时序错置作为合成反例，给音频扩散偏好训练明确失败模式；2 + 1 + 2 = 5 | 标准完成 | 仅报告：合成 pair 是弱偏好，受音频/评委覆盖限制 |
| [Ctrl-Adapter](https://arxiv.org/html/2404.09967v1) | 2024-04-16 | 适配冻结空间控制特征给不同图/视频骨干，显式支付视频时间对齐；2 + 2 + 2 = 6 | 标准完成 | 仅报告：有限验证骨干，不能从适配器宣称任意控制迁移 |
| [KALM](https://arxiv.org/html/2404.09248v1) | 2024-04-16 | 将语言知识转为状态—动作轨迹离线监督，而不是让语言输出直接拥有控制权；2 + 1 + 2 = 5 | 标准完成 | 仅报告：模拟轨迹不等真实状态或通用控制 |
| [MMInA](https://arxiv.org/html/2404.09992v1) | 2024-04-16 | 对相同子任务区分单跳与多跳前几跳成功，揭示仅看任务终点掩盖的组成失效；2 + 2 + 2 = 6 | 标准完成 | 仅报告：站点快照与任务设置绑定，不授自动执行资格 |
| [Join-aware Multi-Table Retrieval](https://arxiv.org/html/2404.09889v1) | 2024-04-16 | 联合重排表—问句覆盖与表—表可连接性，独立返回高相关表可能不足以回答；2 + 1 + 2 = 5 | 标准完成 | 仅报告：单键和候选库条件，不把预测 join 当真 schema |
| [PiSSA v2](https://arxiv.org/html/2404.02948v2) | 2024-04-16 | 重要修订：新增 NF4 残差冻结和 BF16 adapter 的实证对照；不重复评分 | 深入完成 | 仅报告：不把权重重构误差当通用质量或吞吐 |
| [PIM-GPT v2](https://arxiv.org/html/2310.09385v2) | 2024-04-16 | 重要修订：保留硬件分工但替换已报 GPU/CPU 能效区间；不重复评分 | 深入完成 | 仅报告：纠正版本，混合模拟与基线实测不能进入生产结论 |
| [In-Context Learning through the Bayesian Prism v2](https://arxiv.org/html/2306.04891v2) | 2024-04-16 | 重要修订：区分训练 task-family 支持上的 Bayesian 模拟和未见任务外推；不重复评分 | 深入完成 | 仅报告：合成元任务非开放 LLM 同一机制证明 |
| [The Curse of Recursion v3](https://arxiv.org/html/2305.17493v3) | 2024-04-16 | 重要修订：修正有限样本 Gaussian 递归的 Wasserstein 风险矩系数；不重复评分 | 深入完成 | 仅报告：版本纠错，不授任意合成数据崩塌定量界 |
| [BooookScore v4](https://arxiv.org/html/2310.00785v4) | 2024-04-16 | 重要修订：为 Mixtral 两种归并流程补可对应的长度/复述率证据，保留旧连贯分排序；不重复评分 | 深入完成 | 仅报告：勘误及评价口径补充，不作真实偏好因果 |

## 4. 证据与知识整合

### [LoongServe](https://arxiv.org/html/2404.09526v1)

§4.1 在 prefill 的序列并行 KV 流转过程中，让后续 decode 子组顺手保留所需 token 分片，把本来要在阶段末执行的搬迁变成已有通信的副作用；不是零通信。§4.2 让多个 master 处理不同请求的本地子层，新增 token 的 KV 可留在有空间的参与者，旧分片由分布式 Attention 继续读取；不用为每次扩容先整请求搬迁，decode 缩容仍可能需要搬迁。§5 将选择分组、放置、batch 与序列长度/预计 KV 需求放在同一迭代计划里，运行时还支付 RPC、同步、部分结果合并与 fabric 成本。

§7 用 LWM-1M-Text（Llama-2-7B 结构），单节点 8×A800 80GB/NVLink 及两节点 InfiniBand，Poisson 到达并重抽 ShareGPT、L-Eval、LV-Eval 的长度；比较固定并行、chunked prefill 和分离配置。部分 baseline 只适配短输入；静态与弹性消融有特定 P90 goodput 门槛。原文峰值只属于受测队列；不推任意精度、并发、负载或尾延迟，未披露条件不补造。Ch56 在固定 P/D 角色借容量之后补上「借用已有 KV 通信，在同一请求跨阶段改变实际分片归属」；不替换稳定负载或低带宽下的静态分池。Decode 扩缩容的其余实现留在本报告。

### [Megalodon](https://arxiv.org/html/2404.08801v1)

§3.1–3.5、Fig.2–3 与附录 B：复值衰减允许有界的旋转和遗忘；chunk 内做 normalized gated Attention，跨 chunk 传每层 CEMA 尾状态与 timestep norm 的累积统计量，不逐 token 传远处原始 KV。保留新状态的目的是继续同一递推和归一化，不是把有限状态变成随机访问历史。§4.1、Fig.4 在 256×A100、4M global batch tokens 比较 7B 与使用 FlashAttention2 的 Llama2-7B：4K 较慢，32K 方向翻转；对照是架构和并行配方整体，不分配给某个算子独享，具体幅度不外引。§4.3 Fig.5 的最长 2M 是书文本 PPL，不是精确检索。推理精度、到达/并发与生产 SLO 未据此宣称；未复现。

Ch22 已比较压缩状态与显式近窗，但原 Gecko 段只用 Megalodon 作短任务对照；现补其本块/跨块状态差异，区分训练通信形态与长程召回。需要完整回读或短窗不抵其状态成本时，保留原 Attention/外部检索。

### [TransformerFAM](https://arxiv.org/html/2404.09173v1)

§2.1–2.2、Fig.2、Alg.2：相对 BSWA 只读有限原历史块，每层将上块 FAM latent 作为一个额外输入段，块 Attention 同时消费局部真实 tokens、有限历史段与上块 latent；更新的 slots 继续传给下一块。Attention 投影复用原结构，不等零训练：§3.1 的 Flan-PaLM 1B/8B/24B 有 50k LoRA steps，附录 B.1 也用了 prompt tuning 取得初始 FAM（少量学习参数）；默认块 1024、FAM 64。§3.2 的 passkey 实验单列 1B、5k 专项训练及 2–18K 训练填充；§3.3 Fig.4 与 §3.4 Table 3 的长任务和槽位消融只支持受测范围，超过 64 槽还有回落。不能把递推可继续、slot 数固定或 passkey 成功写成无限无损回读。

Ch22 已与 Megalodon 并列：FAM 的远端记忆是同一 Attention 可读的可更新 latent 槽，CEMA 与归一化统计则是状态算子；前者增加 slot 读写、初始化与块串行依赖，并非前者由后者演进。高保真溯源时保留显式窗口、原文索引和独立质量验收。

### [CATS](https://arxiv.org/html/2404.08763v1)

§4.1–4.3 在校准样本按层取 post-SiLU 门值绝对幅度分位阈值，运行时支持集随 token 而变，不是固定宽度 TopK。完整 gate 已付费，之后只取对应的 up 列和 down 行；融合门值乘法与稀疏访存才把置零转为可能的 decode 收益。§5 Table 1–2、Fig.3–4：Mistral-7B/Llama2-7B 的八个 harness 任务与 ReLUfication/原 dense 比；RefinedWeb 解码单 L40S、batch 1、beam 1、从首个生成 token 到末 token，50 条样本几何平均。它没有计 prefill/队列，70%/90% 的质量差也不是任意 token 受保护；精度随所测 BF16/FP16/FP32 实现设置，不能逆推出跨所有精度的服务加速。

Ch16 已具体区分 gate/input/intermediate 支持的产生时点、只保零和真正跳过 up/down，并有原生 gate → 选列/行与阈值校准、支持集误差及 dense 回退边界。CATS 给出另一校准与 kernel 工作点，不需要重复该论证或新增硬件 owner。

### [σ-GPTs](https://arxiv.org/html/2404.09562v1)

§2.1–2.4：因子按一条排列照常依次条件化；每个位置显式携带当前 token 的原位置及待预测 token 的原位置，训练见多种排列后可以从非连续已知 token 条件出发。批量 proposal 是对尚未给定位置分别估计条件分布，不能作为同轮联合分布；用有序条件验证且第一个拒绝后的同排列 token 不提交，否则它们依赖未被接受的内容。尝试多排列要追加验证和状态重排预算，不能直接授予任意排列一致性、同固定左到右 checkpoint 的精确分布，或流式合同。

§3 Table 2–5、§3.8 与缓存附录：WikiText-103/OpenWebText 上以 GPT-2 尺度测试，纯随机序训练更费且左到右 PPL 明显落后；先近左到右后逐步换随机排列的 curriculum 只在受测比较改善。burst 的求值步数不是墙钟。Ch24 在 target-free 可见性论证之后、D-RoPE 之前补了「保 causal AR，以双原位置告知当前和目标，并行候选不等于联合采样」的差额。固定顺序 AR 与 diffusion 是条件和代价不同的选择；原文 burst 配方不写入书稿。

### [Impact of Preference Noise](https://arxiv.org/html/2404.09824v1)

§4–5 将独立随机翻转、按对内 proxy reward gap 随机选、对 proxy 分数加 Gaussian 噪声分开，用 T5-XXL proxy reward 为 TL;DR 和 Anthropic-Helpful 提供参照，比较 DPO 对 SFT 的 proxy win rate；不是直接重采人类偏好。Fig.2 的标准口径含 5–10 个种子，Fig.3/5/7 显示受测更强 KL 并不修复，置信过滤对独立随机翻转不能降低噪声率，对另外两类有时有效但严阈值因样本损失反伤。混合噪声未检验，阈值和均值不作为通用对齐放行。Ch34 已区分固定独立与依 gap 的错误发生方式、概率可识别与数据校准；这里是作用方向的有限实证，不替换 Ch34 的观测模型和 rDPO 假设。

### [OpenAI Batch API 发布](https://community.openai.com/t/batch-api-is-now-available/718416)

这是公开 API 契约变化，虽为 6 分仍作定向深入。采用原始 staff 帖及 [JSON 首条](https://community.openai.com/t/batch-api-is-now-available/718416.json)：`2024-04-15T17:19:47.059Z` 即北京时间 04-16，而 [Changelog](https://developers.openai.com/api/docs/changelog) 的 April 15 是原页日期。宣布给非实时请求 24h 的完成窗口、更高限额及相对普通 completions 的半价口径；[4 月 23 日后续说明](https://openai.com/index/more-enterprise-grade-features-for-api-customers/)确认是非紧急异步 workload，非另一个首发。任务→状态→结果制品的接口由 [官方 Batch 指南](https://developers.openai.com/api/docs/guides/batch)支持，现行指南的 endpoints、细状态和配额不倒灌成 2024 年最初支持集。适合异步评估和批量离线生成；任务提交成功和逐条成功是两件事，失败/过期处理与结果关联仍由消费方验收。限额和价格不证明内部 continuous batching，也不是已测吞吐或单位 GPU 成本。

### [Code with CodeQwen1.5](https://qwenlm.github.io/blog/codeqwen1.5/)

采用 04-16 作者发布正文的 Introduction、Basic/Long Context Coder 及作者 [Base](https://huggingface.co/Qwen/CodeQwen1.5-7B) / [Chat](https://huggingface.co/Qwen/CodeQwen1.5-7B-Chat) model cards。作者描述 Qwen1.5 上的 7B 专门化、约 3T code-related tokens、92 语言与 64K 声明窗口；仓库级长样本预训练不是首创，[DeepSeek-Coder 已公开相近仓库级构造](https://github.com/deepseek-ai/DeepSeek-Coder)。作者在长上下文代码测试、短 HumanEval/MBPP 与 LiveCodeBench 使用不同任务口径，且明确提醒 LeetCode 预训练数据污染的可能性。Base/Chat、长窗支持、具体跨文件任务和独立新题效果不互相替代，没披露等预算消融或所有制品的同日首公开；只保留这次可核验的产品和评测边界。

### [Multimodal Speculative Decoding](https://arxiv.org/html/2404.08856v1)

§3–4、Fig.2 与附录 A：目标始终是有视觉编码和 adapter 的 LLaVA-7B；115M text-only draft 不读图像 prefix，但为相同目标生成提议，greedy 时验证首个失配并用目标预测继续。LLaVA-eval、COCO-caption、ScienceQA，draft block 3/5 的对照含文字 base/chat、微调文本及有图 draft；图像 draft 在 caption 有局部优势，证明不需要给所有负载统一配置。MBSU 是带宽上限视角，block efficiency/生成 token-rate 不是包含视觉 prefill、并发及尾延迟的完整服务测量；硬件配置或未披露字段不据此泛化。仅保留 Ch48 的有限历史案例，不从 greedy 的等价推出 sampling 已验。

### [Blockwise Parallel Drafts](https://arxiv.org/html/2404.09221v1)

§4–7 与附录 B–C：约 1.5B 的 decoder-only 模型有最多九个 jointly trained 独立 drafting heads，长位置上的候选更容易重复，且低质量头不保证提高可接纳长度。小神经 LM 进行局部重排，n-gram 做候选 lattice 的全局重排，真实目标 greedy 校验保持输出路径；对 LAMBADA、SQuAD 与长短摘要的证据是单位串行调用的平均有效 token，而非硬件墙钟。额外 scorer、候选搜索和验证的成本不为 block efficiency 所涵盖，不替换 Ch48 的收益判定。

### [Adaptive N-gram Parallel Decoding](https://arxiv.org/html/2404.08698v1)

§3 按可用上下文逐层查 n-gram，失败回退到更宽来源/更短匹配，候选从已知交互和预建统计取得，目标模型仍逐项验证；不需要另训 neural draft，但 CPU 检索或候选表、错猜和目标校验不免费。§4 Table 1 与消融采用 LLaMA/Alpaca、代码模型及 ChatGLM 等不同组合，7B 单 RTX 3090、13B 四 RTX 3090，回报随任务和 tokenizer 显著变。保持的是所实现的逐步选择口径，不等证实任意 stochastic sampler、并发量化或服务 SLA。

### [Prepacking](https://arxiv.org/html/2404.09529v1)

§3、Fig.3 将异长 prompts bin pack 到较紧凑的行，每一原 prompt 保留独立 causal mask 并重置 position，拆回各自 prefilled KV，不能让一个请求看到另一个请求。§4 用单 NVIDIA A6000 48GB 与 1.3B–13B 多架构模型，比较 Hugging Face pad-to-max、逐个处理与按长度调序；以 MMLU、SamSum 等数据提供输入形状，不是在测这些任务的正确率。异质长度与较大 batch 才更可能摊销 packing；等长、现成 varlen kernel、真实排队或 KV 调度没有获得同样的加速证明，仍保按 workload 分测。

### [Self-Selected Attention Span](https://arxiv.org/html/2404.09336v1)

§3 Fig.3 的选择步仍会看全历史，之后读取预测的较短 span；学习的是任务指定的监督与位置表达，mask 交给定制 CUDA 读取。§4–5 在专门标注/LoRA 的算术和新闻摘要上比较质量与稀疏率，A100 上的 kernel/解码收益并非对任意 token 或真实长文上下文有效。选错会使必要证据不可见；历史保留、选择器开销、硬件读取和准确率应分验，不能从局部计算省下推导在线淘汰这些 KV。

### [When Hindsight is Not 20/20](https://arxiv.org/html/2404.09129v1)

§3–6、Table 1 和 Fig.2–4 用 GPT-3.5-16k、四份回答，在迭代中不提供正确性或 stop oracle；对照 standard 与相同探索候选但不做批判的聚合。TruthfulQA 改善，人工评价的 HotpotQA 受测切片约四个百分点反退；难度和「初答中有多少正确」有交互，后者在试验靠事后标注/构造得到，不是部署可无标签看到的触发器。多样采样与反思调用都付费，不把两套评委、延迟或任务分布合成泛化结论；保 Ch80 的可验证反馈路径。

### [RankCLIP](https://arxiv.org/html/2404.09387v1)

§3 的两类 listwise consistency 以同 batch CLIP 相似序列作为排序信号，在同模态、跨模态加入关系监督，而不是为任意未配对样本提供真相关标注。§4–5 以同 CC3M 上训练的 CLIP/ALIP 为对照，Table 1–5、Fig.2 区分 zero-shot 分类、分布偏移、检索与两分支消融；检索增量弱于部分分类。排序开销和先验相似失准仍在，不能从 CC3M 的质量趋势推任何大数据分布或多模态 grounding。

### [LoRAP](https://arxiv.org/html/2404.09695v1)

§3–4、Fig.4、Table 2–5：用校准激活加权的低秩近似压 MHA，对 Q/K 与 V/O 区别分配；FFN 做结构化 channel pruning，再可选 LoRA 恢复。BookCorpus 校准、LLaMA 7B/13B、WikiText2/PTB 和常识任务在相同压缩比例比较；作者 A40 的短 WikiText2 局部计时另列，不把 MAC/PPL 当运行时加速。最低 importance 权重的局部反例依赖排名定义、模型和保留比例，不通用于所有剪枝。

### [Kashin Quantization](https://arxiv.org/html/2404.09737v1)

§2–5、Fig.3–4、Tables 2–3：过完备表示压低系数幅度，矩阵变体对可聚集的因子做量化；代价是更多系数、分解收敛及存储/还原。OPT 测困惑度、BERT/RoBERTa 测 GLUE；OPT 存在未收敛层，被切回常规 4/8 bit，口径是混合层选择不是任意网络的统一低 bit。没有等算力完整 serving/kernel 证据，不把离线表示效果写入 Ch49 的硬件执行结论。

### [Tango 2](https://arxiv.org/html/2404.09956v1)

§4–5 的 Audio-alpaca 用同一文本构造缺事件或次序变化的较差候选，并以两 CLAP checkpoint 按相似阈值筛选，再从 Tango 用 diffusion-DPO 优化。AudioCaps 的 Tables 3–5 分多个事件/时间提示，与 Tango、AudioLDM2 及消融比较；人工评估仅涵盖部分基线，也不是完整时序真值。模型更贴合受测事件/次序分组，不证明 CLAP 就是人偏好、每个生成事件严遵时间，或与外部环境动力学相关。

### [Ctrl-Adapter](https://arxiv.org/html/2404.09967v1)

§3–5、Fig.2、Tables 2–5：冻结原 ControlNet 和目标扩散骨干，adapter 匹配输入/输出尺度及空间和时间特征通道，图像支跳过时间层；部分实验用不从相异噪声尺度途径输入 latent 的分支或稀疏帧条件。作者在 COCO/SDXL 与 DAVIS 2017/I2VGen-XL 等有限配置比较质量、空间控制和组合条件；FID/光流误差及局部交付不证明时序或未见骨干普适，不能把同一 ControlNet 连任意生成模型当免训练部署。

### [KALM](https://arxiv.org/html/2404.09248v1)

§4–5、Fig.2、Fig.5、§6：以配对目标和模拟轨迹给 Llama-2-7B-chat 做双向语义/数值 grounding，生成有条件的额外离线轨迹交给 BC/CQL 一类控制策略；不是把语言输出直接交给执行器。MuJoCo CLEVR-Robot 对比原离线数据，三种子测试并用微调消融；方法组另有合成轨迹量，不能从与原始数据比较唯一归因于某条监督。只有有限环境和目标变化，模型 rollout 不是真实环境回执，不授权转移到真实控制。

### [MMInA](https://arxiv.org/html/2404.09992v1)

§3.4、§4 Tables 3–4：同一类子任务单独运行时能通过，放进多跳组合反而在早段失败；据此逐跳分测，不把最终任务分数默认解释为多个独立成功率相乘。作者还比较了语言/多模态模型、启发式模型和小组人类参照；14 个站点、专门任务/提示与可变环境绑定，页面、版本、上下文通信和当时权限都能混杂。只使用评估层结论，不复用自动操作流程或从单站点表现推出开放工作流可靠性。

### [Join-aware Multi-Table Retrieval](https://arxiv.org/html/2404.09889v1)

§3–4 学习表/列同问题或子问题的相关性，并对候选表间可连接性打分；MIP 选择要覆盖问题且能成连通子图的一组表。比较独立表检索及端到端生成 SQL 的答对率，§6 明确局限于单列 join key 类型与候选召回，且单独存在调度/优化开销。该工作支持把连接路径列入检索预算，不证明推断 join、访问资格或表内证据已经真实有效，也不把数据库执行器替换成 LLM。

### [PiSSA v2](https://arxiv.org/html/2404.02948v2)

同家族 [v1](https://arxiv.org/html/2404.02948v1) 初始主奇异分量机制已在 [04-06](../06/README.md#3-候选与判断)。本窗 v2 §4.2、Fig.2 才以 QLoRA/LoftQ 为对照，固定 NF4 基座与 BF16 adapters，把 PiSSA 留在低 bit 外的主分量和可学习 adapter 捆一起实证；NF4 合成权重相对原权重的平均矩阵核范数误差以及 MetaMathQA、GSM8K/MATH 读数分别归档。变化支持量化误差受分解影响，不区分初始化、冻结残差和后续学习的全部贡献，不授 kernel 或任意低比特收益。

### [PIM-GPT v2](https://arxiv.org/html/2310.09385v2)

[v1](https://arxiv.org/html/2310.09385v1) 已有 GDDR6 PIM 的近数据乘加和 ASIC 非 VMM 的分责；本窗 v2 §5.1–5.3、Fig.9 显著调低了相对于 GPU 和 CPU 的既报能效，但没有换成实芯片结果，不能继续沿用 v1 的能效范围。证据绑定作者对至多 1.4B 的八个 GPT 工作点、PIM 时钟级模拟、ASIC 合成估算及 T4/CPU baseline。无可核部署并发、SLO 或完整可比精度，不采定量幅度与生产效率结论；机制差额不在本窗重新认领。

### [In-Context Learning through the Bayesian Prism v2](https://arxiv.org/html/2306.04891v2)

[v1](https://arxiv.org/html/2306.04891v1) 已给多函数任务和先验/后验预测解释。v2 增 §5–6 与 Appendix D：在有意有限的任务族支持上，解释分布内行为与分布外任务的条件不同；例如单项式族的小 `K` 与大量族比较中，未见家族损失随支持变宽而靠近已见族，完整族上训练的模型只是某些 Bayesian 对照的 proxy。噪声线性回归的 checkpoint 对照还可先泛化、后靠近有限训练支持，不保证加训单调提高 OOD。限定为合成 meta-ICL，不输入人类问答、真实数据先验或内部通用 Bayesian 算法结论。

### [The Curse of Recursion v3](https://arxiv.org/html/2305.17493v3)

同窗 Replacement 的 v3 §4.2 Eqs.4–5 对 [v2](https://arxiv.org/html/2305.17493v2#S4.SS2) 的单维 Gaussian 递归矩量作实质勘误：期望的 `3/2` 改为作用于整个 `Σ 1/M_i`，方差首项与跨代乘积项系数也变。v3 文本/评价仍限定在有限样本的参数递归；这是原式不能沿用的版本证据，不把印刷修正当本项目已验证推导，不计算跨域崩塌步数或定义普适合成比例。真实数据混合策略和此简化过程的适用性仍须另验。

### [BooookScore v4](https://arxiv.org/html/2310.00785v4)

[v3 旧对照](../../03/22/README.md#3-候选与判断) 的 Mixtral-8×7B 已覆盖 2048-token chunk 的两种工作流；精确 [v3 Table 2](https://arxiv.org/html/2310.00785v3#S5.T2) 的两行 novelty/repetition 是空的。v4 §5 Table 2 明记用 tiktoken 计长度，更新两行长度并首次在表中补出 novel/repeated trigram 数，仍保同样的 81.5/64.5 连贯分；不能再把旧缺报或旧长度当 v4 事实。图 1 和 §2 把有既往摘要上下文的合并说明清楚，附录 A.1 的限制仍在；差异是这份多指标对照的可读性与测量口径，不证明重训、重新运行或新合并算法。n-gram 和自动连贯分不证明摘要事实完整性或更符合人偏好，不改 Ch66 主张。

## 5. 缺口与下一步

本窗终态保留项不用于正面证据、Books 或无遗漏断言。

- [HQ-Edit arXiv v1](https://arxiv.org/abs/2404.09990) 当日 New 公告成立，但 [Seed 目录](https://seed.bytedance.com/en/public_papers) ID 215 标 04-15，作者 [数据集 API](https://huggingface.co/api/datasets/UCSC-VLAA/HQ-Edit) 又标 `createdAt=2024-04-13T09:52:03.000Z`。二者无法证明带同一核心技术说明的早期内容何时变为公开；公开 GitHub 历史查询返回限额错误，[作者项目页](https://thefllood.github.io/HQEdit_web/) 当前未显示足以裁决的首公开日期。不用于确定窗候选或 Books。若取得可归属且已公开的作者稿/项目内容快照、带可见性记录的初始公开 commit 或带版正文的作者公告，只重启这件材料的首公开核验；不修改既有归属。不要重复请求当前卡片。
- Anthropic、DeepSeek、Moonshot、Z.ai、Seed、百度、MiniMax 的历史全量档未恢复。可接受的重开材料是这些机构的可验证 04-16 日期切片、作者具名原件或同时证明材料身份及发布日期的存档。Seed 还可由真实历史目录的完整分页原件弥补。只从找到的源定位技术增量，不把受限入口当当天零命中；不重新扫描暂停来源。

## 6. 复核

复核者：`root`（未撰写原稿的独立复核角色）。
结论：通过

按当日三组榜及机构原件检查候选身份、公开归属、各项证据和 Books 处置；抽检 minimum cut、创意/编程任务、AdaInfer 等重要排除和版本信号。按新异步接口而非分数提高 Batch API 的审阅层级，保留 2024 公告与现行文档界线；将 Megalodon 未充分绑定条件的速度幅度收回，保留长短工作点的反向差异。复核 PIM-GPT、递归矩量及 BooookScore 版本差额，未按重发再计分。HQ-Edit 的当日 arXiv 公告与未证明的早期公开分开。书稿由主会话写入，报告作者作为非写作者独立查验 Ch22 两段、Ch24 双位置段及 Ch56 主动 KV 留存段实际正文、前后衔接、原文与引用，通过。
