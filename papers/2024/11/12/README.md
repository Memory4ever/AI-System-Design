# Daily Research — 2024-11-12

**规范：** V3
**窗口：** 2024-11-11 ～ 2024-11-11
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-02T18:56:00+08:00

## 1. 结论

当天最有用的两个系统分支，分别是把词表层拆成流水线上的可调度 pass，以及用在途 KV 的成对镜像支持 P/D 角色切换。前者有 A100 实机训练对照，后者只有经设备数据支撑的系统模拟；两种证据不可等同。另有端侧架构搜索、低比特布局、tokenizer 编码规则、SFT 事实泛化、VLM 导航等具体对照。

原榜实收 667 个唯一 ID，这是完整原榜的容积，不是项目候选数量。主题筛选、早件去重和版本判决见[筛选记录](../_sources/daily-20241112/screening.md)。10 个候选家族均完成对应证据审阅：7 个 arXiv 首次公开、1 个 Seed 官方技术发布、2 个有明确增量的 arXiv 修订。Ch38、Ch55 已分别纳入流水线词表层成本和 P/D 改派状态条件；其余仅报告或已有书稿覆盖。不能核实的早稿差分不作为正面证据。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/) 与[官方 RSS](https://openai.com/news/rss.xml)，只看目标 2024 年 11 月模型、Agent、训练/推理和评估；近邻记录 11-13，不含 11-11。 | 已检查 | RSS 非全站历史镜像。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)、[News](https://www.anthropic.com/news) 及 [system cards](https://www.anthropic.com/system-cards) 目标日主题定点；[评估方法](https://www.anthropic.com/research/statistical-approach-to-model-evals) 实为 11-19。 | 受阻 | 未恢复可按日核对的历史 Research 目录。 |
| SRC-GOOGLE-AI | [DeepMind](https://deepmind.google/research/publications/) 与 [Research](https://research.google/pubs/) 窄查模型、训练系统及多模态，查得[当日 GenSelfie](https://research.google/blog/generating-zero-shot-personalized-portraits/)；技术演示不准入。 | 已检查 | 用户暂停项不检查；现行目录不证明全历史召回。 |
| SRC-META-AI | [FAIR](https://ai.meta.com/research/) 和当日 [HOI-Swap 目录](https://ai.meta.com/research/publications/hoi-swap-swapping-objects-in-videos-with-hand-object-interaction-awareness/)；已存在 6 月作者稿，11-11 不重计。 | 受阻 | publications 总入口返回非清单响应，未恢复完整当日分类目录。 |
| SRC-QWEN | [Qwen Blog feed](https://qwenlm.github.io/blog/index.xml) 2024 年 11 月；最邻近 [Qwen2.5-Coder 全系列](https://qwenlm.github.io/blog/qwen2.5-coder-family/) 是北京时间 11-12，非本窗。 | 已检查 | 无具体窗内材料缺口。 |
| SRC-DEEPSEEK | [官方站](https://www.deepseek.com/) 按 11-11 模型、训练及推理机制定点；[R1-Lite](https://www.deepseek.com/en/news/r1-lite-preview/) 是 11-20。 | 受阻 | 现行站点未恢复连续 2024 研究目录，非 0 次发布断言。 |
| SRC-MOONSHOT | [Kimi 平台更新史](https://platform.kimi.com/blog/posts/changelog) 的 11-04 与 12-02 边界、[官方 GitHub](https://github.com/MoonshotAI)、[Mooncake 原始时间线](https://github.com/kvcache-ai/Mooncake/blob/main/README.md)，限定长上下文与 Agent 机制；Transfer Engine 发布是 11-28。 | 受阻 | 组织 API 403，网页替代可达，但更新史不是完整研究目录。 |
| SRC-TENCENT-HUNYUAN | 用户暂停整源及不可拆分材料；未扫描官网、仓库或替代入口。 | 受阻 | 用户明确恢复后仅重开该源当日。 |
| SRC-ZAI | [官方 Research](https://www.zhipuai.cn/zh/research)、[release notes](https://docs.z.ai/release-notes/new-released) 与[作者组织](https://github.com/THUDM) 日期和 GLM/Agent 主线窄查。 | 受阻 | 现行目录不足以恢复完整本日发布清单。 |
| SRC-BYTEDANCE-SEED | [论文目录](https://seed.bytedance.com/en/public_papers) 2024 降序过滤，读 0/20 游标（下一页已是 10-02 及更早），Blog 读 0/20 到头；在窗命中 [SeedEdit](https://seed.bytedance.com/en/public_papers/seededit-align-image-re-generation-to-image-editing)。 | 已检查 | 官网发布与 arXiv 公告分账；只保同家族作者稿必要证据。 |
| SRC-BAIDU-ERNIE | [ERNIE 技术页](https://ernie.baidu.com/blog/zh/) 转现行首页；读[研究目录](https://ernie.baidu.com/zh/research/) 和[官方千帆 2024-11 完整月切片](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj#2024%E5%B9%B411%E6%9C%88)，条目在 11-7 与 11-12 之间无 11-11。 | 已检查 | 千帆产品史不等于 2024 研究页存档；未把其它年份同月日混入。 |
| SRC-XIAOMI-MIMO | [团队站](https://mimo.xiaomi.com/) 与[首个 MiMo 项目](https://github.com/XiaomiMiMo/MiMo/blob/main/README.md)；所列 MiMo 源家族晚于本窗。 | 不适用 | 不以其他小米研究代替 MiMo。 |
| SRC-MINIMAX | [英文](https://www.minimax.io/blog)、[中文](https://www.minimaxi.com/blog)、[Agent](https://agent.minimax.io/docs/techblog) 与在窗主题检索，邻近旧 [abab 发布](https://www.minimax.io/news/3-billion-interactions) 和后来的 [MiniMax-01](https://www.minimax.io/news/minimax-01-series-2) 均不移动日期。 | 受阻 | 未恢复连续 2024 技术档案。 |
| SRC-ARXIV | [11-11 官方 cs 公告归档](https://web.archive.org/web/20241111023832id_/https://arxiv.org/list/cs/new)：三段实际 377/39/251，尾 item 667；主题查询、补检、确版和去重见[收据](../_sources/daily-20241112/provenance.md)。 | 已检查 | 早稿修订边界另列，667 不等于初筛数或召回。 |
| SRC-OPENREVIEW | 按需，[标题 API](https://api2.openreview.net/notes/search?content=title&term=Recycled%20Attention&limit=5) 核公开稿及具名日期信号，非全站扫描。 | 已检查 | 指定暂停项不访问；少数早件历史 PDF 的可取性及同核修订边界见 §5。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Balancing Pipeline Parallelism with Vocabulary Parallelism](https://arxiv.org/html/2411.05288v1) | 2024-11-11 | 沿 PP ranks 拆词表层并约束其 passes，打破只平衡 transformer 层数的瓶颈；2 + 2 + 2 = 6 | 深入完成 | 整合：`TRAIN-PIPELINE-PARALLEL` [Ch38 · Stage Balance](../../../../books/part-04-training-system/38-pipeline-parallel.md#stage-balance-比平均-layer-数更重要)。 |
| [AcceLLM: Accelerating LLM Inference using Redundancy for Load Balancing and Data Locality](https://arxiv.org/html/2411.05555v1) | 2024-11-11 | 把在途 KV 的双份就地状态作为 P/D 分时改派、均衡 decode 的成本；2 + 2 + 2 = 6 | 深入完成 | 整合：`INFER-PD-DISAGGREGATION` [Ch55 · 阶段专用硬件与可改派余量](../../../../books/part-05-inference-system/55-pd-disaggregation.md#阶段专用硬件与可改派余量)。 |
| [MicroScopiQ: Accelerating Foundational Models through Outlier-Aware Microscaling Quantization](https://arxiv.org/html/2411.05282v1) | 2024-11-11 | 用结构化剪枝释放组内槽承高精度 outlier，重组由专用数据路支付；2 + 1 + 2 = 5 | 标准完成 | 仅报告：特定 accelerator 的实现取舍；Ch49 已讲平均位宽到物理布局的通用契约。 |
| [PhoneLM: an Efficient and Capable Small Language Model Family through Principled Pre-training](https://arxiv.org/html/2411.05046v1) | 2024-11-11 | 在目标设备先对相近参数量架构实测、再投入完整预训练；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Xiaomi 14 / mllm 单栈局部选择，尚非跨设备稳定排序。 |
| [FineTuneBench: How well do commercial fine-tuning APIs infuse knowledge into LLMs?](https://arxiv.org/html/2411.05059v1) | 2024-11-11 | 对记住训练问法、新事实改写和更新既有事实分账；旧 API 的更新泛化不能由训练命中保证；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`TRAIN-SFT` [Ch29](../../../../books/part-04-training-system/29-sft.md#sft-能否注入知识)。 |
| [LBPE: Long-token-first Tokenization to Improve Large Language Models](https://arxiv.org/html/2411.05504v1) | 2024-11-11 | 固定训练词表仍可改编码顺序，以新的长 token 暴露和压缩率交换兼容性；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`MODEL-TOKENIZER` [Ch11 · BPE](../../../../books/part-02-model/11-tokenizer.md) 的 merge rank、最长匹配和原文分母。 |
| [End-to-End Navigation with Vision Language Models: Transforming Spatial Reasoning into Question-Answering](https://arxiv.org/html/2411.05755v1) | 2024-11-11 | 几何先提出可行动作，再由通用 VLM 对投影到画面的编号候选取舍；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-EMBODIED-VLA` [Ch26](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#vlm-conditioned-controller) 持有语义与动作安全分责；此模拟案例不替换控制链。 |
| [SeedEdit: Align Image Re-Generation to Image Editing](https://seed.bytedance.com/en/public_papers/seededit-align-image-re-generation-to-image-editing) | 2024-11-11 | 弱 T2I 生产多种图像修改对，再用逐轮编辑模型重制数据，以保持/改动双目标选择数据；2 + 2 + 2 = 6 | 标准完成 | 仅报告：官方首发提案，相关稿的双支与迭代收益不能单因果归因，非新生成范式。 |
| [AIOS: LLM Agent Operating System — v3](https://arxiv.org/html/2403.16971v3) | 2024-11-11 | 重要修订，不重复评分：同 agent/frame/model 对比 FIFO、RR 的整体时间与 p90 等待，补资源队列边界。 | 深入完成 | 仅报告：单 workload 的运行策略修订，不改 Agent 平台控制平面。 |
| [Eigen Attention: Attention in Low-Rank Space for KV Cache Compression — v2](https://arxiv.org/html/2408.05646v2) | 2024-11-11 | 重要修订，不重复评分：补低秩 × H2O 的实际容量–质量对照，以及单卡端到端长窗低 batch 的退步。 | 深入完成 | 已有覆盖：`INFER-KV-CACHE` [Ch45 · Token × Feature 二维](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#压缩预算从单轴推进到-token--feature-二维)。 |

## 4. 证据与知识整合

### [Balancing Pipeline Parallelism with Vocabulary Parallelism](https://arxiv.org/html/2411.05288v1)

§3–5：普通 PP 可让末段独占 vocabulary projection / loss；即便搬掉若干 Transformer block，末段这个单块仍可能比其他 stage 大。作者沿词表维拆分并分发到各 PP 设备，将对应正反向装入可排序的 vocabulary passes。输出词表 softmax 的跨设备归约形成同步；两种算法减少 barrier，后者用额外运算换更短状态存活和较少等候。需要保精确聚合关系，不能任意提前或省略归约。

§6.2–6.5、图 11–14：GPT-like pretraining、32k–256k vocabulary、8–32 张 A100 SXM 80GB（最多 4 节点，RoCE RDMA）的同设置比较，包括 Megatron-LM 首末聚集、按 FLOP 重新分层、interlaced 与 Vocab 变体。大词表下重排层失去平衡，V-Half 中 32 卡/256k 的原方案 OOM；Vocab 仍有首段额外 embedding 常数成本。小词表或较慢通信下不能外推加速；分布式词表 pass 不等于 stage 内 TP，也不擅自处理任意 tied 权重和 optimizer identity。[Ch38 Stage Balance](../../../../books/part-04-training-system/38-pipeline-parallel.md#stage-balance-比平均-layer-数更重要) 已在概念段和例子之间补全局 loss、hidden gradient 与可延期权重梯度，原普通末端或 stage 内 TP 仍可作退路。

### [AcceLLM: Accelerating LLM Inference using Redundancy for Load Balancing and Data Locality](https://arxiv.org/html/2411.05555v1)

§4.1–4.2：两个配对实例共享一份活跃请求的逻辑历史；首次 prefill 仍逐层向 decode 端交接，另保原 prefill 端副本，并按 decode 增量回写。输入少时两端都解码（单实例不同相位不并跑），新 prefill 到达可改回；镜像容量不足时退为部分 KV 副本和多数固定 decode 实例。这样改变的是可改派状态可得性，不是减少全部网络字节，也不规定 crash 的一致性/恢复。

§5.1–5.3/工作负载表及轻重负载反例：模拟 Llama 2 70B 的 H100/Ascend 910B2 多请求，后者提供硬件测量以校准模拟，采用作者的长度分布、带宽与传输假设；轻负载 TTFT 并未一律胜 vLLM，高压下要为主请求让出镜像内存。无真实集群 tail SLO、故障恢复或净 HBM/NVLink 兑现结论；precision/evaluator 中与调度质量无关的项不作模型质量评价。[Ch55 阶段专用硬件与可改派余量](../../../../books/part-05-inference-system/55-pd-disaggregation.md#阶段专用硬件与可改派余量) 的 ThunderServe 段后已补同一在途请求的 KV 回写、水位及「不是双 writer」边界。

### [MicroScopiQ: Accelerating Foundational Models through Outlier-Aware Microscaling Quantization](https://arxiv.org/html/2411.05282v1)

§4.2–4.4、§5.5：弱权重位置被剪除以装高精度 outlier 的额外部分；MAC 以对齐块处理，per-group permutation/scale 恢复对应，再由共享 ReCoN 汇合。同格式排列并不是全部成本：计入 metadata 的有效位宽随 outlier 密度和 micro-block 粒度变化。§6.1、§6.4–6.5 的模型量化对照、accelerator 建模、Fig. 11 的组大小及 ReCoN 冲突支持这一工程取舍；稀疏性不够时剪除损失和重组争用会更重。速度、能耗不代表任何 GPU 的通用 kernel，也不是既有 TensorRT-LLM 实现。本次保留报告案例，不重复 Ch49 的 layout/metadata/ISA 门槛。

### [PhoneLM: an Efficient and Capable Small Language Model Family through Principled Pre-training](https://arxiv.org/html/2411.05046v1)

§2–3.1：先对训练量相同的 100M/200M 形状做损失与目标 SoC 速度测量，看到不同参数量速度重叠、同尺寸速度也会分散；再对 1.5B 结构组合用 Xiaomi 14 CPU 实测，0.5B 不采用同一 ahead-of-pretraining 搜索。§4.4：Snapdragon 8 Gen 3、Android 14 performance mode、mllm、CPU 四性能核、量化权重（线性与 embedding 4-bit、RMSNorm FP32，activation FP32）；32–1024 token 输入、生成 100 token、五次平均，拆 prefill/decode。训练质量比较同时变化模型/数据，不能把能力差唯一归 shape 搜索，也没有跨设备、功耗或热稳定的匹配对照。仅留在当日报告，不改写通用端侧原则。

### [FineTuneBench: How well do commercial fine-tuning APIs infuse knowledge into LLMs?](https://arxiv.org/html/2411.05059v1)

§2.1–2.4、§3 图 2–4：1,075 问题的四种覆盖中，把原 QA 记忆、改写、依赖事实的派生问法和更新旧知识分开；GPT-4o judge 对齐回答而非字符串全等。有些 OpenAI 模型在 30 epoch 几乎记住原问法，却把不同时间的问法也答成原答案；代码更新改写与临床 vignette 的条件不同。Gemini 当时 API 在同组训练不充分记忆，是被测版本与设置的结果。§3.5/§4：数种 SFT 格式并未在 Latest News 改善泛化；缺少与 RAG 的直接替代对照，不能宣称某种 API 或路线永久失效，也不能作医疗事实来源。Ch29 开头的 wording/旧知识冲突和外部实时知识机制已承载实际设计判断。

### [LBPE: Long-token-first Tokenization to Improve Large Language Models](https://arxiv.org/html/2411.05504v1)

§II 区分 vocabulary 构造与 encoding：在预分词边界内，以最长合法 unit span 优先，替代普通 BPE 根据训练 merge rank 的选择；仍使用同一训练词表。§III-A–B 控制 32K character vocabulary，在 468M/1.2B/6.7B 上训练和测任务；§III-C 的长度分布、Table VI 压缩率和等语料对照分账，表明优势不都能由相同 token 预算看出。共同词表不等同一切分、状态或监督轨迹；5B continued pretraining 的对照不是零成本热换，且 Pile/所测架构不能外推所有语言和 vocab。Ch11 已提醒 merge-rank 不是最长匹配且 byte/token 应分账；本项是同一词表切换编码顺序的受限实例，未推翻书稿的不兼容边界。

### [End-to-End Navigation with Vision Language Models: Transforming Spatial Reasoning into Question-Answering](https://arxiv.org/html/2411.05755v1)

§3.1–3.5：以 depth/pose 得到可通行范围、离散候选和探索偏好；将候选编号投到 RGB，VLM 对当前动作集选编号。不是让 VLM 直接输出已认证的 motor command。§4.1–4.3：Habitat ObjectNav/GOAT 仿真，对照基线提示、无 nav/无编号和禁用 allow-slide，SR/SPL 分开。关闭滑动后的显著退步表明候选过滤没有建模真实机器人体积/形状、卡住也没有通用回退；不能以 sim 任务成功率论实机安全。Ch26 已区分 VLM semantic grounding、几何/动作决策以及独立 controller 的 commit；本项作为有限案例补证。

### [SeedEdit: Align Image Re-Generation to Image Editing](https://seed.bytedance.com/en/public_papers/seededit-align-image-re-generation-to-image-editing)

本窗是官网 11-11 公开弱 T2I 生成配对到编辑对齐的技术命题，非证明 arXiv 正文在同一天公告。[2411.06686v1](https://arxiv.org/html/2411.06686v1) §2 将此命题拆为不同再生成 seed/约束、样本过滤、共享权重 source/target 两支的 causal attention、迭代用现有 editor 产对后再训练；其中双支等细节不是从 11-11 页面反推。

§3/表 1：同作者 SDXL 与自研 DiT，分别测仅生成图为主的 HQ-Edit 和真实图 Emu Edit，指令由 CLIP direction/GPT judge、保持由 CLIP 相似度估计。作者承认真实图 OOD 的主观结果仍不令人满意，Emu Edit 上自研分支保持分数也不一律最高；无同等样本生成/训练预算的因果分解，更不保证多次编辑保真。仅报告该代技术边界，不回填 3.0 或用该案覆盖 Ch24 的统一 diffusion/flow 契约。

### [AIOS: LLM Agent Operating System — v3](https://arxiv.org/html/2403.16971v3)

不把 v2 已公布的 SDK、系统调用或 FIFO/RR 当新机制。v3 §3、Fig. 3/Table 1 分开 AIOS 模块执行与中央队列调度；§4.3/Table 4 则用 Llama-3.1-8B、ReAct/HumanEval 的 no AIOS、FIFO、RR 对照，FIFO 总时间较短，RR 在平均/总时间付出切换成本但改善 p90 等候。§4.4 的 250–2,000 个 active agents 由重复 164 条样本构造，不是独立的真实任务人口；system calls/s 和 waiting 并不是可审计 side effects、权限隔离、生产任务成功率。Ch84 的模型请求/Agent run/外部副作用三责不变，本次只保调度策略的版本实证。

### [Eigen Attention: Attention in Low-Rank Space for KV Cache Compression — v2](https://arxiv.org/html/2408.05646v2)

v1 §5.2/Fig. 3 已有低秩与低比特量化，不重计。v2 §5.2/Table 4 新增低秩 × H2O：Llama-2-7B/Llama-3-8B 用 0.6× feature 缓存 × 保留 0.4× token 达 0.24×；平均 zero-shot accuracy 0.62/0.65，低于 0.4× H2O 的 0.64/0.67，结果是容量与精度的选择而不是无损。Table 6 新增单 A100 Llama-3-8B 的端到端边界：batch=1，8,192 输入与不同输出长度时都变慢；batch=32、2,048 输入与 4,096 输出时基线 OOM 而低秩路径能跑。Table 6 不是联合 H2O 的性能，也没有 serving 并发或 SLO 数据。Ch45 已讲 token 数、每位置 feature rank 和计量执行路径，不改长期知识。

## 5. 缺口与下一步

以下为本窗终态保留项，不用于正面证据、Books 或无遗漏断言；只在取得所列历史原件或授权安全条件实际变化时定点重开。

- `SRC-TENCENT-HUNYUAN`（全源及不可拆分项）和指定 Google/OpenReview 项按用户边界隔离；不作为来源、候选或 Books 正证，用户明确恢复后仅重开受影响项。
- [Whale-X 早期公开稿](https://openreview.net/forum?id=SH3DTbytqF) 与 [Recycled Attention 早期公开稿](https://openreview.net/forum?id=8qYuxV4lRu) 的书目信息和摘要可用；PDF 直链/替代具体访问见[筛选记录](../_sources/daily-20241112/screening.md)。原始 PDF 的必要对应节无法打开，因此不采用 11-11 新增 retracing 不确定性实验/refresh 控制的首次性判断；取得带版本的早 PDF 或档案正文只重开相应差分，不重审同核首次。
- 未恢复完整历史研究清单的入口见 §2。若取得目标日发布原件或当日官方 archive，仅复查该入口的主线主题；当前窄查不支持全站无遗漏。

不属于本窗：Qwen2.5-Coder 全系列按 +08:00 为 11-12；早稿家族的日期及同日再发布判断见筛选记录。

## 6. 复核

复核者：主任务独立日级复核（非报告作者）；两处 Books 写后回读由独立于书稿写入者的日级作者完成。

结论：通过

核对 10 个候选的当日原榜归属、精确版本证据和 Books 处置，并抽检 Seed 目录日期、DNS 的对照缺口、原有 BPE 预算证据与早公开的同核排除。AIOS 只采新增的受控排队对照；Eigen 采用 v2 的 H2O 交叉对照及低 batch 反例，不重计 v1 已有的低秩量化。Ch38、Ch55 仅因明确的书稿命题加深核验：Ch38 独立回读指出需区分解锁末层反向的必要 passes 与可延期权重梯度，修正后再次通过；Ch55 回读确认状态副本水位和模拟边界。V3 与空白检查不替代上述语义复核。
