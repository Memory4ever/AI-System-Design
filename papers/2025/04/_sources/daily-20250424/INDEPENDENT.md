# 2025-04-24 首批独立准入

复核者：Mencius（Codex，本日非作者）。只校准 [DISCOVERY 首批](DISCOVERY.md#首批准入交接)、两条具名官发与所列抽样；本窗为北京 04-23（UTC `[04-22 16:00, 04-23 16:00)`）。[实际 CS 原榜回放](https://web.archive.org/web/20250423094601id_/https://arxiv.org/list/cs/new) 2,089,731 B、SHA-256 `1a2b15e7656fc6f538f1a81d379a60620fc01f9097905412ec62be567f122b66`，北京 17:46:01；页头 Wednesday, 23 April 2025，374 New、35 Cross、281 Replacement。逐项对了下列 11 个 New 的榜位、身份、完整题摘与精确 v1 摘要，两端完整摘要文本均一致；原榜支持 arXiv 公告日，不用初稿提交日证明早公开，也不把 690 项算审阅量。

| 原榜／原件 | 独立校准与正式证据边界 |
| --- | --- |
| #9 [D²MoE v1](https://arxiv.org/abs/2504.15299v1) | **3+2+2=7，深入。** 位宽可渐进构造的专家权重与热点 bit 优先 I/O 调度联动，改变端侧内存、载入等待和质量取舍。核位宽选择、运行时重构及按工作负载的精度回归；吞吐与峰值内存是分别报告的最大改善。 |
| #12 [RAGDoll v1](https://arxiv.org/abs/2504.15302v1) | **3+2+2=7，深入。** 资源放置和动态 batch 支持检索/生成跨请求交错，不取消同请求的检索依赖。核单 GPU 与其它设备的资源账、索引及生成共同驻留、检索质量和平均时延对照，不用均值证明 tail 或 SLO。 |
| #34 [KeDiff v1](https://arxiv.org/abs/2504.15364v1) | **3+2+2=7，深入。** v1 标题拼作 `KeDiff`，摘要称 `KeyDiff`，同一 ID；选择依据 key 相似度而非 attention score，可与优化 attention 路径并用。所称最优是 key 多样性选择目标，不是 task loss 或被删 token 的真实重要性；核保留预算、估算开销和任务反侧。 |
| #79 [LithOS v1](https://arxiv.org/abs/2504.15465v1) | **3+3+2=8，深入。** TPC 放置、kernel atomization、资源定容与功率控制各改善不同约束；atom 间调度不等任意指令级抢占，性能隔离不等安全隔离。分别核 MPS 与最佳对手、纯推理与混合训练/推理、容量与节能的性能代价。 |
| #80 [Adaptive Parallel Reasoning v1](https://arxiv.org/abs/2504.15466v1) | **3+2+2=7，深入。** 端到端 RL 同时训练父子线程组织与合流，不是独立生成再投票。Countdown 的等上下文、等总 token、等时延是三个账，核运行时线程同步与占用，不跨任务宣称收益。 |
| #83 [Bigram Subnetworks v1](https://arxiv.org/abs/2504.15471v1) | **3+2+2=7，深入。** 当前 token 的 bigram 对照提供隔离 first-layer MLP 到 next-token readout 的证据。核实际 mask、任务定义、同预算消融和完整模型受影响范围；小比例子网在简化任务的必要/充分性不等长上下文预测或完整语言能力。 |
| #229 [WALL-E 2.0 v1](https://arxiv.org/abs/2504.15785v1) | **2+2+2=6，标准。** 从探索轨迹提取规则、图结构并编码供前瞻优化，区别于只让 LLM 直接预测。核 Mars/ALFWorld 模拟边界、规则不准时的规划与实际执行权；training-free/RL-free 不等零环境交互或调用。 |
| #296 [StreamRL v1](https://arxiv.org/abs/2504.15930v1) | **3+3+2=8，深入。** 异构解耦后，流式生成消除部分阶段空等、长度排序与分派处理另一类长尾空等；区分同步打破生成阶段边界与异步重叠。查策略/权重版本、跨设备流量、成本与有效样本，不用吞吐代验训练语义。 |
| #342 [LiveCC v1](https://arxiv.org/abs/2504.16030v1) | **2+2+2=6，标准。** 用时间戳交错 ASR 字词与视频帧作密集训练监督；区分预训闭合字幕与 SFT WhisperX、原始资源成本及未来帧可见性。LiveSports-3K 是自设 benchmark 和 LM 评分，须与独立视频 QA 与实际实时性分账。 |
| #373 [MMInference v1](https://arxiv.org/abs/2504.16083v1) | **3+2+2=7，深入。** 视频时空 Grid、模态边界、按 head 离线找 pattern 与输入驱动的动态稀疏并由重排/kernels 执行；不是修改 VLM 权重。核实际稀疏质量、重排与搜索费用；1M 的 8.3× 只按论文相同 prefill 计时边界审，不自动等 TTFT 或 E2E。 |
| #374 [TTRL v1](https://arxiv.org/abs/2504.16084v1) | **3+2+2=7，深入。** 以目标无显式标签数据上的多数票作 RL reward 更新模型，区别于同模型 inference-time voting 与真实标签 verifier。核测试分布适配/评估切分、错误多数强化、原模型先验、训练采样与后续推理费用；不把目标域无标签写成无监督来源。 |

## 两条官方事件

- **[OpenAI gpt-image-1 Images API](https://openai.com/index/image-generation-api/)：2+2+1=5，标准准入。** 解析原 [RSS](https://openai.com/news/rss.xml) 1,435 个 item，精确 URL 的 `Wed, 23 Apr 2025 10:00:00 GMT` 为北京 18:00。原官文 Safety/Pricing/Get started 的差额是既有模型转为可调用 Images API，公开了调用侧审核配置、内容凭证、文本/图像计费与部分组织验证条件；Responses 当时未交付。项目可核部署及治理接口，不把案例/销量当新模型架构，不从同源 guardrails 推出策略行为完全相同或安全保证。费用与可用性只以原事件为准，不采现行参数。
- **[TensorRT-LLM v0.20.0rc0](https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v0.20.0rc0)：2+2+1=5，标准准入。** 精确 Release 原 HTML 266,684 B，SHA-256 `2dabc21159c163e78fa93f835190b56a61fd970daa75cbcf163310449688e676`。发布时间字段 `2025-04-23T15:42:36Z` 为北京 23:42:36，不取邻接 tag commit 时间；原页标 Pre-release。Highlights 分别复核 `trtllm-serve` 的多模态接入、`trtllm-bench` 当时仅图像、unfused RoPE MLA，以及不等价的 experimental Triton LLM API backend 条目。可核服务/评测支持边界和 MLA 可选执行路径，不把 bench 限制移给 serve、不用 support 宣称安装、加速或 GA。已有原 HTML，未重试受限 API；按需源 `SRC-TENSORRT-LLM` 实际触发。

## 代表排除、日期保留与防御范围

- **三种代表排除成立。** New #8 [边缘扩散综述](https://arxiv.org/abs/2504.15298)整理压缩、采样和软硬件协同，题摘没有新受控运行路线；#285 [RAG 与推理综述](https://arxiv.org/abs/2504.15909)指出中间监督和成本风险问题，但提供分类/建议而不是新测量；#220 [3D 分子扩散](https://arxiv.org/abs/2504.15773)有具体 Clifford 表示，实证是 QM9 无条件分子生成，按暂缓的科学领域范围排除，不能据此否定其技术创新。三项实读原榜完整题摘，不外推其余未抽检项目。
- **#353 [π0.5 v1](https://arxiv.org/abs/2504.16054v1)：有差额，日期保留，未算第十二个 v1。** 原榜和 exact v1 完整题摘一致；异构跨机体／语义子任务/动作共训练与新家庭迁移不是纯命名。定点实取[作者站原档 04-22 17:48:11Z](https://web.archive.org/web/20250422174811id_/https://www.pi.website/blog/pi05) HTTP 200、解压 297,406 B，确有该 VLA 正文与 `/download/pi05.pdf` 链，`article:published_time` 和 JSON-LD `datePublished` 都仅 `2025-04-22`。这个直接快照给出北京 04-23 01:48:11 的公开上界，但不是发布时间或更早下界；窗前临界的档案定位只给同一份窗内快照，不据此排除窗前公开，不将 PDF 链视为已核窗前 PDF 字节。只待定日更早的同核心官稿/同期原件或带时区的作者公开发布记录，日期未定前不评分、不移动归属。
- **Anthropic 安全/政策：防御治理观察，不入技术候选。** [官方短文](https://www.anthropic.com/news/detecting-and-countering-malicious-uses-of-claude-march-2025)实际 `publishedOn=2025-04-23` 无时区，三月是观察期。只按引言及防御总结核日常分类、已公开的聚合分析和人工调查/账号处置分工；这说明既有检测后的防守流程，未证明新防御机制、独立受控效果、低误报或安全保证。未读取案例附件、操作内容或载荷用于本次校准；技术排除不依赖补造北京时间。

本批 **13 项准入：11 个 v1 + 2 条官发，9 深入／4 标准**；π0.5 保留不计入。只签首批准入，不签必要正文证据、Books、来源完整性或整日。不用 Catchup、不访问混元、不重开其他日期；未改日报、作者发现稿、Books、State 或 Git 索引。

## 首批十三项正式证据与 Books 比差

复核范围：本日非作者，复用上述已核的日期与准入；读回 [作者必要证据](EVIDENCE.md) 与 [日报 §3/4](../../24/README.md)，直接对 11 个精确 v1 的受影响方法、评价与反侧、两条官发当期正文；五个 Books 未决位查实际 owner 段。未运行 artifact，不复做原榜、不扩源、不签整日或写稿 PRE。

| 材料 | 正式回读及作者应同步的处置 |
| --- | --- |
| [D²MoE](https://arxiv.org/html/2504.15299v1#S3.SS3) | **支持。** §3.1–3.4、§5.1/5.3/5.4：专家路由与每专家 token 位宽选择分责，嵌套量化低位宽基底与额外残差、scale 搬运；计算前反量化 FP16，不冒全链低位整数乘法。Bit-router 与 MWQ 的 C4 人口分别 2,048/128 个 2,048-token 片段；两种设备／模型的吞吐和内存极值不可合并，少请求反量化摊销更差。Ch54 `INFER-GPU-MEMORY` [SliceMoE 位片驻留段](../../../../../books/part-05-inference-system/54-gpu-memory.md#L674)确实承载按精度需求分片驻留、逐出、搬运与质量回归，学习 router 是本文有限实现，支持已有覆盖，不写默认精度回退。 |
| [RAGDoll](https://arxiv.org/html/2504.15302v1#S4.SS4) | **支持证据；Ch56 有窄差额可另提 PRE。** §4.2–4.4 的离线配置搜索按两阶段耗时平衡，在线 backlog 调两种 batch，权重／KV／workspace 与索引 partitions 共享容量，在各自批间重配；同一请求的检索依赖未消失。§6.1/6.4 Table 2：去 pipeline 会令两阶段同 batch，不能独归为并发开关；换 FlexGen 的 70B 相对差额更小，Poisson 合成到达及 on-disk 负载不等通用 P99／质量。Ch56 `INFER-SCHEDULING` [现多阶段 DAG 段](../../../../../books/part-05-inference-system/56-inference-scheduling.md#L316)已有有界队列、资源类型与 overlap，但没把两个 batch 形状与同级驻留在批边界同时协调写实；这个控制合同只归 Ch56，不在 Ch54/76 重写。 |
| [KeyDiff](https://arxiv.org/html/2504.15364v1#S3.SS3) | **修正后支持仅报告。** §3.2–3.3、§4.2–4.3 Table 2、App. A.2/B.2：从所有单位 key 的均值构造 anchor 是推导的松弛；§3.2/Fig.3 及后续主评估采用未归一化 keys 的均值作 anchor，打分仍是 cosine，不能把两者记为同一算法或精确求原组合目标。作者稿“保留 sink/recent”应明确为比较基线的设置（Sink 固定前四，SnapKV 保最近 32），不要列为 KeyDiff 本路径的固定保留承诺。2K–8K 与 LongBench 长度分布只支持局部压缩/质量，非通用无损；Ch45 已有相关性代理与真实语义用途分界。 |
| [LithOS](https://arxiv.org/html/2504.15465v1#S4.SS4) | **支持证据；Ch63 有窄差额可另提 PRE。** §4.3/4.4/4.7、§5/6、§7.1/7.4：借空闲 TPC 可能产生优先级反转，已运行 atom 不可回收；dispatcher 的 outstanding 上限、预测计时和后续 atom 重新分配才是联动。原 v1 用 Prelude 判断 block 范围，不以访问／重写原 PTX 为前提，不将 [Ch63 已有 PTX offset 分支](../../../../../books/part-06-ai-infrastructure/63-gpu-scheduler.md#L177)的实现套回 LithOS。A100 SXM4 40 GB／MPS 原型，REEF/Orion 由作者重建。Fig.19 HP 尾时延改善伴 BE 吞吐代价；Fig.20 别作独立硬抢占对照。唯一 `PLATFORM-GPU-SCHEDULER` 增量是合法 launch 小单元作为可借还的空间配额消费者，不宣称 MIG/故障隔离、任意 kernel 或硬期限。 |
| [Adaptive Parallel Reasoning](https://arxiv.org/html/2504.15466v1#S4.SS4) | **支持仅报告。** §3.2/3.3 是从头训练 Countdown 策略，用符号 solver 产生 SFT traces，再用 RL 调整父子轨迹；§4.3/4.4、App. A.7 的最长顺序路径与总 tokens、墙钟及 GPU·s 不可互换。实际 RTX A6000 八卡，主线程占一张，其余七张供并行子线程，子线程多时会共享设备；固定十子线程的 RL 前后 83.2%→83.3%，约束收益归因。不是给任意现成 LM 增加工具便获益，不改 Agent 通用任务划分与合流。 |
| [Bigram Subnetworks](https://arxiv.org/html/2504.15471v1#S6.SS3) | **支持仅报告。** §3.1/4.2/5.1/6.3、App. A.1：OSCAR 上冻结模型参数，mask 不训练 embedding／unembedding／LayerNorm；比较同尺寸同参数块分布随机 mask 和直接拟合 full LM 的 mask，消融看 held-out loss；第一层旋转来自 ridge 映射，连随机 checkpoint0 的第一 MLP 也能集中，不是只由真实预训练解释。局部必要性、方向证据及不足以证明唯一、充分完整电路，符合 Ch5 干预边界。 |
| [WALL-E 2.0](https://arxiv.org/html/2504.15785v1#S4.SS5) | **支持仅报告。** §§3.1–3.2/4.2–4.5 与 App. F：探索反馈、规则生成和剪枝、预测不符时执行规则覆盖、MPC 再选动作分工；用规则覆盖不证明规则正确，不能叫不需交互的学习。Mars reward 与几何均值 score、ALFWorld 成功率不是同指标；表 3–5 与随机环境限制保留，限定仿真，不迁移实体权限或安全保证。 |
| [StreamRL](https://arxiv.org/html/2504.15930v1#S4.SS1) | **支持证据；Ch36 有窄差额可另提 PRE。** §4.1/Fig.5(b) 的同步分支中完整样本已可交给 reference、KL、reward，消费者按就绪样本合批；它没有改变本轮权重或 optimizer 提交。Fig.5(d) 的异步分支相对一步异步基线不增加额外滞后，而非无任何滞后。§5.2–5.3 长度预测供路由和排序，不删除样本或给 reward；§7.3 的 H20/H800 比的是费用归一吞吐，§7.4 的 Qwen2.5-32B PPO 是另一个内部数据边界。Ch36 `TRAIN-DISTRIBUTED-TRAINING` [Rollout/Update 段](../../../../../books/part-04-training-system/36-distributed-training.md#L2387)已保身份、租约与权重传输，尚缺同步更新内「样本就绪可交、版本仍同批」的两个提交边界；勿写进异步算法 owner 或移入倍率。 |
| [LiveCC](https://arxiv.org/html/2504.16030v1#S8.SS2) | **修正后支持仅报告。** §3.1/3.2、§5.2/5.4、§8.2/9.1：原有短 ASR 片段均匀分时间，SFT 换 WhisperX 词对齐，交错视觉输入和生成文字、间歇停顿不同 EOS。作者稿“作者构建的模型裁判”改为“作者用提示让 GPT-4o-08-06 对照 ASR 评价语义/风格，且 GPT-4o-08-06 输出又是比较基线；交换两侧顺序，仍不是独立人标或另训裁判”。Table 5 与等整 clip 的模型相比，首响应等待输入不同，不替代同视野、生成预算及完整时延对照。 |
| [MMInference](https://arxiv.org/html/2504.16083v1#S3.SS2) | **支持证据；Ch43 有窄差额可另提 PRE。** §2.3/2.4、§3.2–3.3、§4.2–4.6、App. C.4/E.3：无／K 断点直接处理，Q 断点只置换 Q，2D 断点置换 Q/K/V 并单构跨模态索引与 mask；重排不是改 token 的逻辑位置，索引近似也非稠密等价。Fig.8 文本索引不迁至视觉，受测同视觉跨段有支持；Table 2 的 VideoChat-Flash 组合 NExT-QA 81.2→79.8，均分 56.8→56.7，不能写零损；端到端 prefill 与 microkernel 不合并。Ch43 `INFER-PREFILL` [选择与打分坐标段](../../../../../books/part-05-inference-system/43-prefill.md#L307)已有 Qwen 位置选择与打分规则分开，未区分跨模态 Q-only／QKV 重排消费者；不另建 KV 淘汰或模型结构 owner。 |
| [TTRL](https://arxiv.org/html/2504.16084v1#S4.SS3) | **支持证据，建议仅报告当前协议。** §2.1/2.2、§3.1–3.3、§4.1–4.3：抽取答案、多次生成的多数伪标与其后的 RL reward 分责；每个目标 benchmark 先用其无标签题适配后再报 greedy pass@1，Avg@64 是另外的解码统计；Fig.3 另试其他数学基准，不得抹掉此交叉评估，也不把目标同题分当无监督 held-out。AIME24 小模型不获同等收益，难度与高熵不收敛是限制。Ch33 `TRAIN-GRPO` [已有同源多数与独立验收](../../../../../books/part-04-training-system/33-grpo.md#L1952)实际区分 consensus 与 correctness，Ch31 亦已区分 sharpening 与 capability；同人口复用留在日报为具体评价协议，未见须另写一段的更新机制。 |
| [OpenAI gpt-image-1 Images API](https://openai.com/index/image-generation-api/) | **支持仅报告。** 当期正文 Safety/Pricing/Get started：Images API 已开放，Responses 尚待、部分组织可能需要验证；输入与输出各有计费，C2PA 是来源元数据，不能替代内容真值或治理效果。只作部署合同观察，不把既有能力二次推出当架构首发。不扩到生成危险内容或规避审核。 |
| [TensorRT-LLM v0.20.0rc0](https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v0.20.0rc0) | **支持仅报告。** 精确预发布 Highlights 将 #3590 serve 多模态与 #3490 bench 当时仅图像分开；#3610 是 MLA 的 unfused RoPE，Triton LLM API backend 另标 experimental。读的是 release 可见声明，未验证模型配置、可运行性、数值等价或收益，不改 Ch49 的执行验收原则。 |

待作者在实际稿修正 KeyDiff 和 LiveCC，才将两项必要正文投影视作已核；其它 11 项支持上述限定的正式证据。四个窄 Books 差额均是比差结论，不是逐字 PRE，不授写权；TTRL 建议收为仅报告。来源后段、具名 Replacement、`π0.5` 日期保留及整日仍由作者／主协调另行处理；README 中 arXiv 行的“首批待独立准入”已不符现有回执，可更新为实际剩余。未改本日作者稿、Books、State 或 Git 索引。

## Mencius 正式回读：两处证据修正及四处长期差额

复核者：Mencius（Codex，本日非作者）。独立实读 [当前 EVIDENCE](EVIDENCE.md)、[正文 §3/4](../../24/README.md)、本日 11 个精确 v1 的必要机制、反侧和两条官发原文，复用先前准入与日期，不把前段回执当自己的原件阅读。本批 **11 项证据支持、2 项待精确改文后再核投影**；批次不是 DAY。正文 13 个材料名和版本原件逐项对应，表中拟处置/段末“尚待”仍由作者同步。

### 四个拟补点：三项窄拟、一项已有覆盖

- **RAGDoll，`INFER-SCHEDULING` Ch56：有窄差额。** [现文 316](../../../../../books/part-05-inference-system/56-inference-scheduling.md#L316)已讲 resource-typed DAG、bounded queue、CPU/GPU overlap；1334–1343 已讲外层 ready/admission 与内层 batch、pin/release 分责，1874 有统一内存带宽门。可在 316 后只补 **离线联合定点、在线各阶段按积压选不同批量，且相同内存层的索引分区、权重、KV 和工作区的载入/释放须经各自批间边界**，重点是两个服务率与共享驻留必须相容，不是再介绍流水。v1 §§4.2–4.4 的配置搜索和 backlog 调节分开；两个 worker 分别加锁，不能写成每批全局原子搬迁或已证明最优。§6.4 Table 2 去流水同时强制同批量，70B 的 FlexGen 替换反侧显示低层 I/O 会吃掉重叠。必要条件：同请求仍须先有检索结果，同质量/索引版本且分账 CPU/HBM/SSD、搬运、预取和排队；重新放置或质量不合时保固定预算/较保守串行，不授 P99。Ch54/76 不重写。
- **LithOS，`PLATFORM-GPU-SCHEDULER` Ch63：有窄差额。** [现文 159–179](../../../../../books/part-06-ai-infrastructure/63-gpu-scheduler.md#L177)已有互补 compute contexts、功率与带宽不隔离、有限队列及 PTX offset 的合法拆分。只拟接在现有两段 atom 化约束之后、重放分支前：空闲 TPC 可借给**后续合法小 launch**，高优先级入队后停止继续借用，待在途 atom 结束再改变后续放置；预测、较低 stream priority、限 outstanding 是同一合同，不是硬抢占。在 v1 §§4.3–4.4/Fig.9、Alg.1，Prelude 保原 grid 并只进入指定 block 范围，不照搬 Ch63 的 PTX offset 实现。切分合法性、共享 L2/HBM、尾部支付以及 Fig.19 的低优先级吞吐退步应同段保留；不能授地址/故障隔离、闭源 kernel 全可拆或硬 deadline。
- **StreamRL：改判已有覆盖，不建议再拟 Ch36。** v1 §4.1/Fig.5(b) 支持固定本轮策略、完整样本先交 reference/KL/reward，消费者动态合批，optimizer 仍等本轮完整数据；Fig.5(d) 不增加相对一步异步基线的额外滞后，非零滞后。**Ch36 2387 后局部未展开，但 `TRAIN-RLHF` Ch31 [1773、1776](../../../../../books/part-04-training-system/31-rlhf.md#L1773) 连续两段已经分别写了字段齐备即分任务派发、权重另路激活，以及生成策略冻结时提前计算并等待全批 optimizer/非线性操作。** 这是本拟采用命题的实际覆盖，不能因换到 Ch36 复述就算新机制。7B H20/H800 的费用归一吞吐、长度 ranker 和 32B 一步陈旧 PPO 内部数据保历史报告，不新添两段或承诺收敛；如确需导航也不重复实体知识。
- **MMInference，`INFER-PREFILL` Ch43：有窄差额。** [Ch43 353](../../../../../books/part-05-inference-system/43-prefill.md#L353)已分 support-preserving regroup 与额外裁剪，[501](../../../../../books/part-05-inference-system/43-prefill.md#L501)已有每 head 离线选结构、在线取索引；Ch22 463 已有位置编码之后的物理重排/因果 mask。仅建议在 Ch43 稀疏 Prefill 的 MInference 段之后、engine 约束前补 **模态断点沿哪个轴出现决定重排哪个消费者**：Q 断点只分组 Q 行；2D 断点还需要 K/V 成对分组、按模态对构造读取域与 mask；无断点/K-only 在这篇的实现中不需要同类重排。保原位置、跨模态可达集合和按原 Q 写回，不能利用排完的物理顺序直接套三角 mask；每模态末段近似选索引仍会丢证据。v1 §3.2/Algs.2–3、§4.5/Figs.7/16 的 kernel 内索引式加载不等额外开销为零，8.3× 是 1M 的 prefill 对照、12× 是 kernel，质量有 NExT-QA 反退；mask、选择、metadata、回退和两类质量分别计。不要把这段写成长上下文架构或 KV 淘汰。

### 其余证据及投影边界

- **KeyDiff 待作者纠正。** §3.2/Fig.3 表示主路径用原 keys 的均值搭 anchor，仍以 cosine 评分；§3.3 Eq.10 的排序最优是将子集均值换成固定的全体单位 key 均值后的松弛，不是原组合问题的精确最优；§4.3 Table 2 单列 normalized mean 等比较，不混主路径。Sink 前四与 SnapKV 最近 32 是基线，不是 KeyDiff 固定保留。修后仅报告，Ch45 不增。
- **LiveCC 待作者纠正。** v1 §8.2/Table 4 是提示 GPT-4o-08-06 对 ASR 参考做语义/风格成对评判，同时比较基线也是 GPT-4o-08-06 产出；交换次序不会变成独立裁判、不能写为新训的裁判或人类真值。保持 CC 粗时标、WhisperX 对齐、输入帧/输出文本分工及 §9.1 不同输入等待条件，修后仅报告。
- **TTRL 不另拟书。** v1 §3.1、Table 1 的逐 benchmark 适配再测是目标人口上的测试时适配；与 Avg@64、Fig.3 另报跨数学题集评价都要分开。小模型 AIME 失败是边界，不认定唯一失利原因。`TRAIN-GRPO` Ch33 [650](../../../../../books/part-04-training-system/33-grpo.md#L650)已经明确“不把 transductive 适配叫未见输入泛化”，[1952–1954](../../../../../books/part-04-training-system/33-grpo.md#L1952) 亦有多数共错及独立行为验收；对拟长期命题支持已有覆盖，也可把该论文设计仅报告，不能把“同目标题适配”写成新 held-out 正证据。
- **其余六项支持前段的具体证据/Books 处置。** D²MoE §3.3 的残差与 scale、FP16 还原及两种 C4 用途，Ch54 [674](../../../../../books/part-05-inference-system/54-gpu-memory.md#L674)已有“位片缺失改变实际算术”与独立精度回归；APR §3/4/App.A.7 保最长顺序路径不是总工作，八卡尾部分支不等费用相同；Bigram §3.1/6.3 的冻结参数 mask 与 OSCAR 1.2M held-out 干预分开，不授完整电路；WALL-E §4.2/4.5 的两个环境指标和规则/KG 反侧不转实体执行；OpenAI 只签当时 Images 接口与治理配置，Responses 尚未交付；TensorRT-LLM 只签精确 rc 多模态 serve、bench 当时仅图像及 unfused RoPE 选择，未运行，不当安装/性能证据。

以上只签正式证据批次及实际 Books 比差，三项可准备确切拟文并另走 PRE/POST，均未获本回执的写入批准。`python3 scripts/validate_research.py --report papers/2025/04/24/README.md` 实跑通过，不能替代两处作者修正或日级。日报还是进行中；未检查其它来源新批或 `π0.5` 新材料，未改作者稿、Books、State 或索引。

## 四项修正及处置投影回核

复核者：Mencius（Codex，本日非作者）。定点回读 [当前 EVIDENCE](EVIDENCE.md)、[日报 §3/4](../../24/README.md#3-候选与判断) 及实际 Books 锚，**两处正文精修、两项已有覆盖均通过**：

- **KeyDiff：仅报告，通过。** 现文按 v1 §3.2–3.3 分出原始 keys 均值加 cosine 的实际路径、全体单位 key 均值下的 Eq.10 固定参考松弛及 §4.3 的 normalized mean 对照；没有将排序最优外推为原组合目标，已把前四 sink 和最近 32 限为基线设置。
- **LiveCC：仅报告，通过。** 现文按 v1 §8.2/Table 4 说清 GPT-4o-08-06 经提示作 ASR 参考下的语义／风格成对评审，同版本也产生比较基线；换序不是独立评估，未写成作者另训裁判。仍将 §9.1 的不同输入等待与同视野下的完整时延分开。
- **StreamRL：已有覆盖，通过。** §3/4 与证据一致，`TRAIN-RLHF` [Ch31 1773、1776](../../../../../books/part-04-training-system/31-rlhf.md#L1773)实文分别承载按字段就绪交付、权重异步接收/激活，以及策略冻结时提前消费但全批更新仍有提交前沿；不在 Ch36 重述。
- **TTRL：已有覆盖，通过。** §3/4 与证据一致，`TRAIN-GRPO` [Ch33 650](../../../../../books/part-04-training-system/33-grpo.md#L650)明确分开目标人口适配与未见输入泛化；本次 v1 的逐 benchmark 适配/再测、Avg@64 与 Fig.3 的跨题集评价没有混账，具体设置留日报。

V3 实跑通过。首批的两项证据修正不再待审；请作者同步 §4 两处待回核措辞及 §5/6 的「11 项＋2 待回核」状态。此回执不包括 Ch43/56/63 PRE/POST、来源新批或 DAY。只追加本文件，未改作者稿、Books、State 或索引。

## 三处实际逐字 PRE

复核者：Mencius（Codex，本日非作者）。整份 [BOOKS_PRE.md](BOOKS_PRE.md) 实读，审阅稿 SHA-256 `574be3f555971e0c9cee1c70b37838714303260970914d5bf9fea042a221a88e`；实看各段两肩和当前章节 SHA-256。只审各自唯一插点的一段；不动旧 marker、其它章节文字、章末、目录或索引。这是写前审查，不是实际写后或 DAY。

- **Ch56 `INFER-SCHEDULING`：差额成立，当前逐字 PRE 未通过，改一处。** 写前 SHA-256 `447e692543b233da1fd57a3e3059e8b7ef30d0b0f17de3283784b439e729b3c9`。实读 313–316 的降级取舍和 RAG/Agent DAG、背压、状态提交段，以及 318–322 从稳定取舍转入工作负载的原文；只在 316 后、318 前插入，左侧 bounded queue/失败边界与右侧总结都保留。[RAGDoll v1 §4.2](https://arxiv.org/html/2504.15302v1#S4.SS2) 是索引/张量驻留在各自批间重组及独立锁；[§4.3](https://arxiv.org/html/2504.15302v1#S4.SS3) 的生成端预取另在执行中持续异步入队，和实际计算重叠；§4.4 以离线 profile 支持线上按 backlog 分别选批。把拟文 **「在各自批间安排放置与预取」**替换为 **「在各自批间调整驻留，生成阶段另以异步预取重叠搬运与计算」**，其它原文可保留。单卡多层驻留、同请求检索依赖、非全局原子搬迁、I/O 反侧与不保证尾部 SLO 的限定均准确；改后提交拟案新 SHA，未批准当前 Ch56 字节版写入。
- **Ch63 `PLATFORM-GPU-SCHEDULER`：当前逐字 PRE 通过。** 写前 SHA-256 `6198b3a7ec99998ac3c3c392b31b34510954e01bdf73256164ae3763d3543e33`。实读 177/179 的合法时间切分、有限队列、合并和代价，保 181 的原 marker；在该 marker 后、183 “若不能拆出合适的停点”前插一段，右侧 183/185 的可重放性与读写范围审核整段原样保留。[LithOS v1 §§4.3–4.4/Fig.9、Alg.1](https://arxiv.org/html/2504.15465v1#S4.SS3) 支持用保原网格的合法 atom 承载空间分配，需求回归时不续借后续 atom、原在途工作收尾。该 Prelude 与现文 PTX offset 只是相邻替代实现，不混实现。拟文保预测、排队、拆分资格和低优先级代价，不给任意线程抢占、故障保证或共享 L2/HBM 隔离；只批准该段和 `SF-2025-ARXIV-2504-15465`。
- **Ch43 `INFER-PREFILL`：当前逐字 PRE 通过。** 写前 SHA-256 `36ee58b39a00070fec0f8b5aed98c4d04bb2a74ac639c7155d5f0c26f243d1bc`。实读左边 501 的每 head 离线模式/在线索引分工和净收益边界；只在 501 后、503 “动态稀疏只定义”前插一段，右侧 503/505 的 page/batch/数值合同与风险回退不动。[MMInference v1 §3.2/Fig.3/Algs.2–3](https://arxiv.org/html/2504.16083v1#S3.SS2) 支持无断点/K-only 不走同一模态重排、Q-only 按行与 2D 额外成对重排 K/V，按模态对建读取域；拟文正确分开物理排列不能改变原位/因果和实际索引近似会删证据。布局、mask、输出回写、回退与独立定位/视频问答验收齐备，未冒充 dense 等价、零费或通用加速；只批准该段和 `SF-2025-ARXIV-2504-16083`。

本次仅 Ch63 / Ch43 在所列写前版本与唯一插点可按签收稿落正文；Ch56 改文后定点复核。未改原拟文、书稿、日报、State 或 Git 索引，无 POST 或整日结论。

## Ch43 实际 POST、Ch56 修订 PRE、Ch63 局部重签

复核者：Mencius（Codex，本日非作者、非写稿人）。[实际拟案](BOOKS_PRE.md) SHA-256 `6982137853b89f3a077c4f5bc224a92d8c55ab036ab1743171995ab8d0653ffd`；仅在内存把 Ch56 已要求的短句换回旧句，完整稿恢复上一版 SHA-256 `574be3f555971e0c9cee1c70b37838714303260970914d5bf9fea042a221a88e`。因此 Ch43/63 拟文及其它插点说明没有变化。

- **Ch43 `INFER-PREFILL`，MMInference：实际 POST 通过。** 实读 [实际正文第 503 行](../../../../../books/part-05-inference-system/43-prefill.md#L503) 和完整两肩：501 原 MInference 的离线选模式、在线索引及当前净收益边界；505 原 page/layout、batch identity、FP8 修正与 507 回退。新增保持 [v1 §3.2](https://arxiv.org/html/2504.16083v1#S3.SS2) 的 Q-only/2D 轴分工、K/V 成对和原因果/回写，没把物理排列混同稀疏支持，也没为消费侧签发等价或加速。批准段连 `SF-2025-ARXIV-2504-16083` 全文逐字相符，段与 marker 均只出现一次。实际全文件 SHA-256 `1edb786179e2f2bbc809f73300c8e03fb81e83bba8e84e6002e8aefc38b2efc2`，与 [作者实际写后记录](EVIDENCE.md#mminference) 一致；在内存仅去掉新段与后空行，恢复写前 SHA-256 `36ee58b39a00070fec0f8b5aed98c4d04bb2a74ac639c7155d5f0c26f243d1bc`。限定该路径 `git diff --check HEAD` 实跑退出 0、无输出。可同步该项为整合，不代表整日。
- **Ch56 `INFER-SCHEDULING`，RAGDoll：修订稿逐字 PRE 通过。** 当前章节写前 SHA-256 `447e692543b233da1fd57a3e3059e8b7ef30d0b0f17de3283784b439e729b3c9`，与上次一致。[第 316 行](../../../../../books/part-05-inference-system/56-inference-scheduling.md#L316) 左侧 DAG、资源类型、背压与状态提交，右侧 318–322 的稳定取舍与工作负载段均实读。只在 316 后、318 前原唯一空位插入修订稿整段及 `SF-2025-ARXIV-2504-15302`；两者当前均未写入。逐字修法明确分出 [v1 §4.2 的批间驻留](https://arxiv.org/html/2504.15302v1#S4.SS2)、[§4.3 生成期连续异步预取](https://arxiv.org/html/2504.15302v1#S4.SS3) 和 §4.4 的两阶段按积压选批，不暗示全局原子搬迁、不取消同请求检索依赖或承诺尾部 SLO。其余拟文不变，可按此 SHA 落稿。
- **Ch63 `PLATFORM-GPU-SCHEDULER`，LithOS：当前版本插点局部 PRE 通过。** 实际章节 SHA-256 `dcf98fe434dfce8b86a7d3060e33f61e12efb63394e63e78dfa08b609f2d2bde`，不同于上一回执的全文件 SHA。不归因，不重审或覆盖其它改动。实读 [177/179 的合法切分、有限队列、合并与代价](../../../../../books/part-06-ai-infrastructure/63-gpu-scheduler.md#L177)、181 处唯一原 `SF-2026-ARXIV-2605-26461` marker，及完整 183/185 的可重放资格和读写边界；原 marker 后至「若不能拆出合适的停点」前仍是唯一空位，拟文和 `SF-2025-ARXIV-2504-15465` 尚未出现。签收同一 LithOS 段在该处的窄插入，保空间借还、已提交工作收尾、低优先级和共享 L2/HBM 的条件；不把它与右肩的重放授权混写。以这次记录的实际 SHA 作为下一次写前对照，保留全部并行改动。

仅追加本回执。Ch56 / Ch63 不预签 POST，本日不签 DAY；未改作者稿、Books、State 或 Git 索引。

## Ch56 与 Ch63 实际写后复核通过

复核者：Mencius（Codex，本日非作者、非写稿人）。逐字比较 [BOOKS_PRE.md](BOOKS_PRE.md) 的两处批准段落（SHA-256 `6982137853b89f3a077c4f5bc224a92d8c55ab036ab1743171995ab8d0653ffd`），读回两段正文、完整相邻段落及 marker，按[作者写后记录](EVIDENCE.md#ragdoll-与-lithos-实际写入)独立实算整章哈希。分别只在内存移除新增段及紧随空行，复算写前 SHA，未写回章节。

### Ch56 RAGDoll：实际 POST 通过

`INFER-SCHEDULING` [Ch56 L318](../../../../../books/part-05-inference-system/56-inference-scheduling.md#L318) 与批准段逐字一致，`SF-2025-ARXIV-2504-15302` 唯一。左侧 L316 的 operator DAG、backpressure 和状态提交仍在；右侧 L320–324 的调度取舍、工作负载区分未改。精确 v1 §§4.2–4.4 支持各阶段按积压选批、各自批间调整索引或张量驻留、生成阶段另以异步预取重叠，未取消同请求的检索依赖或承诺尾部 SLO。写后 SHA-256 `f159340432d3719e28c89cab8be7f6f5bc471f4127807d4c8611865ee5dca371`；逆向恢复 PRE 写前 SHA-256 `447e692543b233da1fd57a3e3059e8b7ef30d0b0f17de3283784b439e729b3c9`。

### Ch63 LithOS：实际 POST 通过

`PLATFORM-GPU-SCHEDULER` [Ch63 L183](../../../../../books/part-06-ai-infrastructure/63-gpu-scheduler.md#L183) 与批准段逐字一致，`SF-2025-ARXIV-2504-15465` 唯一。实读左侧 L177/L179 的时间复用和合法拆分、L181 原 marker，及右侧 L185/L187 的调用可重放资格、读写边界。精确 v1 §§4.3–4.4 的空间借用只调整后续小 launch，已提交工作仍须完成；保原网格语义的实现未被写成左段 PTX offset 或右段安全重放，也未承诺抢占、带宽或故障隔离。写后 SHA-256 `9f4faee8de33c1f3e345ba1197dcdae47cc96d25712fae48fbfef551ffd32080`；逆向恢复局部重签时的 PRE 写前 SHA-256 `dcf98fe434dfce8b86a7d3060e33f61e12efb63394e63e78dfa08b609f2d2bde`，保留该基线的全部并行改动。

仅上述两章的 `git diff --check HEAD` 通过。可将这两处同步为实际整合；本回执不重核 Ch43、不签整日，也未改日报、书稿、State 或 Git 索引。
