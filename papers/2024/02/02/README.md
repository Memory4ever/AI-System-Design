# Daily Research — 2024-02-02

**规范：** V3
**窗口：** 2024-02-01 ～ 2024-02-01
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-04T11:30:01+08:00

## 1. 结论

本窗收 31 个材料家族，7 项深入、24 项标准审阅；1 项整合、2 项已有覆盖、28 项仅报告。KVQuant 说明量化轴会改变 RoPE 前后误差，已整合到 Ch45，独立写后通过。可容纳长度不是已验长程质量；同均值负载不是同瞬时队列与失败风险；packing 提高设备填充率也不自动保持训练目标中每个样本的权重。五项重要修订不重复评分；OLMo 的模型发布不与窗外论文重复计入。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [官方 RSS](https://openai.com/news/rss.xml)可复用实体的 01-31/02-13 邻接无本窗 item；[API Changelog](https://developers.openai.com/api/docs/changelog#february-2024) 实有 02-01 的 `gpt-3.5-turbo-0125` 上线记录，和 [01-25 提前公告](https://openai.com/index/new-embedding-models-and-api-updates/)分开 | 已检查 | 只支持这一发布和 RSS 可见范围；日志没有另给模型机制或对照，不为同快照重复计候选 |
| SRC-ANTHROPIC | [01-31 Research](https://web.archive.org/web/20240131175852id_/https://www.anthropic.com/research) 和 [02-02 News](https://web.archive.org/web/20240202053334id_/https://www.anthropic.com/news) 可读实体均以 Sleeper Agents 为最新研究卡片 | 已检查 | 限实际可读快照卡片；不代表完整发布数据库 |
| SRC-GOOGLE-AI | [DeepMind Publications P6](https://deepmind.google/research/publications/page/6/)、[Google Research 二月博客](https://research.google/blog/2024/02/)；[Bard](https://blog.google/products-and-platforms/products/gemini/google-bard-gemini-pro-image-generation/) 与 [Imagen 2](https://blog.google/innovation-and-ai/products/google-imagen-2/)原页 JSON-LD 均为 `2024-02-01T15:00:00+00:00`；核本窗可见产品事件及 [DeepMind 02-01 论文条目](https://deepmind.google/research/publications/49666/) | 受阻 | 可证 Bard 上线、ImageFX 与消费产品 SynthID 覆盖声明，不推训练机制或防规避性能；研究目录的首公开与历史覆盖缺口见 §5 |
| SRC-META-AI | [Meta Publications P19](https://ai.meta.com/global_search/?page=19) 可见日期从 02-12 跳至 01-30 和 01-25，定点覆盖邻接 | 已检查 | 限出版卡片，不外推全部 FAIR 项目或 Blog |
| SRC-QWEN | [Blog P8](https://qwenlm.github.io/blog/page/8/) 的 [Qwen1.5 02-04](https://qwenlm.github.io/blog/qwen1.5/) / [Qwen-VL 01-25](https://qwenlm.github.io/blog/qwen-vl/) 邻接在原件一致，均窗外 | 已检查 | 只覆盖官方博客可见范围 |
| SRC-DEEPSEEK | [官方站](https://www.deepseek.com/)未定位同期逐日目录；官方 DeepSeek-LLM、DeepSeek-MoE、DeepSeek-Coder 三仓主线当窗查询均 200 空数组 | 受阻 | 空提交不是发布档；需同期具名公开原件 |
| SRC-MOONSHOT | [Kimi Blog](https://platform.kimi.com/blog)最低可见 05-29，[平台日志](https://platform.kimi.com/docs/changelog)最低可见 2024-04，且记 Blog 2024-05 上线 | 受阻 | 需同期可读旧站、官方研究/发布页；后来 Blog 尚不存在不等机构无发布 |
| SRC-TENCENT-HUNYUAN | 用户维持暂停，未访问 | 受阻 | 待用户授权重开，不记零 |
| SRC-ZAI | [官方 Research](https://www.zhipuai.cn/zh/research)未定位本日历史索引；ChatGLM3 主线当窗查询 200 空；LongAlign 另以 arXiv 核实 | 受阻 | 需 02-01 同期厂商公告，仓不替代 |
| SRC-BYTEDANCE-SEED | [官方 2024 列表](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2024&count=20&page_token=0&order_desc=true)复用已读完整公开游标实体，US 论文 47/52，CN 论文无实体，US/CN 博客各 2；重跑时间窗与原榜 arXiv ID 交集均无命中 | 受阻 | 待未返回实体或当日官方原件；目录不能认零 |
| SRC-BAIDU-ERNIE | [PaddlePaddle/ERNIE 主线](https://github.com/PaddlePaddle/ERNIE)本窗查询 200 空；产品更新表不能替代早期技术发布 | 受阻 | 需同期可按日的技术档 |
| SRC-XIAOMI-MIMO | [官方里程碑](https://www.mi.com/global/about/)列 MiMo 项目于 2025 年发布，[官方项目仓](https://github.com/XiaomiMiMo/MiMo)对应后来技术项目 | 不适用 | 仅限注册表中的 MiMo 项目 |
| SRC-MINIMAX | [中文博客](https://www.minimaxi.com/blog)和同批可复用 [中文 p9 API](https://www.minimaxi.com/api/news?page=9&locale=zh)末页实体，5 条、`hasMore=false`、最低 2024-10-23 | 受阻 | 需具名同期技术原件或同期归档，不用现站缺项当历史零 |
| SRC-ARXIV | [官方 02-01 原榜重放](https://web.archive.org/web/20240201020529id_/https://arxiv.org/list/cs/new)缓存 530 个不同 ID，New 1–290、Cross 291–332、Replace 333–530；[首批](../_sources/daily-20240202/CALIBRATION.md)、[实际停点](../_sources/daily-20240202/BOUNDARIES.md) | 已检查 | 按主题读取而非逐篇审完；RAPTOR 首公开性质未证，单列 §5 |
| SRC-OPENREVIEW | 针对 [RAPTOR](https://openreview.net/forum?id=GN921JHCRw) 和 [Robust agents learn causal world models](https://openreview.net/forum?id=pOoKI3ouv1)，论坛提示验证；正式会议稿能对身份，不能代早稿日期 | 受阻 | 需要早期公开的精确版本与日期或等效公开记录，不绕过 |
| 表外：[Ai2 OLMo](https://allenai.org/blog/olmo-open-language-model-87ccfc95f580) | 仅追该具名家族，不扫 Ai2 Weekly。Ai2 公告标 02-01，合作者 [Jonathan Frankle 的同期发布说明](https://www.databricks.com/blog/ai2-olmo-is-here)标 `2024-02-01T15:45:00+0000`（北京 23:45），正文链接 7B 权重和同日 Ai2 公告 | 已检查 | 不把合作方发文时刻当所有资产开放的统一时点；软件、权重与论文分开 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Infini-gram v1](https://arxiv.org/html/2401.17377v1) | 2024-02-01 | 后缀数组按需估计非固定阶 n-gram，并与参数预测互补；2 + 2 + 2 = 6 | 标准完成 | 仅报告：PPL 与显式出处的有限证据，不将查表推广成生成/草稿的通用替代 |
| [Real-World LLM Serving Workload v1](https://arxiv.org/html/2401.17644v1) | 2024-02-01 | 用采集并可控重放的请求时序、长度和失败揭示同均值不同可靠性；2 + 2 + 3 = 7 | 深入完成 | 已有覆盖：`INFER-SCHEDULING` [Ch56](../../../../books/part-05-inference-system/56-inference-scheduling.md) 已写过载、超时、全部请求人口及回放边界；校园流量例只留本报 |
| [LongAlign v1](https://arxiv.org/html/2401.18058v1) | 2024-02-01 | 将变长 SFT 的 padding、样本隔离与 loss 权重分开；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`TRAIN-SFT` [监督目标与样本权重](../../../../books/part-04-training-system/29-sft.md) |
| [KVQuant v1](https://arxiv.org/html/2401.18079v1) | 2024-02-01 | 低比特 KV 的 K/V 轴、RoPE 顺序及稀疏例外须共同定义给实际 consumer；3 + 2 + 2 = 7 | 深入完成 | 整合：`INFER-KV-CACHE` [Ch45 分组与物理布局](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#inner-dimension-grouping-把量化误差与物理读取布局绑在一起)；独立写后通过 |
| [Chain-of-Abstraction v1](https://arxiv.org/html/2401.17464v1) | 2024-02-01 | 先生成带插槽的推理骨架再处理可独立工具依赖；2 + 2 + 2 = 6 | 标准完成 | 仅报告：固定数值/检索工具的解耦不能覆盖副作用、权限和一般 DAG |
| [Scavenging Hyena v1](https://arxiv.org/html/2401.17574v1) | 2024-02-01 | 迁移权重与逐步换注意力算子是一种跨架构蒸馏分支；2 + 1 + 2 = 5 | 标准完成 | 仅报告：70M 实验不能认证长序列或生产替代 |
| [ReCoE v1](https://arxiv.org/html/2401.17585v1) | 2024-02-01 | 编辑一条事实后将原子回忆、逻辑传播与推理答题分开评判；2 + 1 + 2 = 5 | 标准完成 | 仅报告：合成反事实协议的局部反例 |
| [Neighboring Perturbations v1](https://arxiv.org/html/2401.17623v1) | 2024-02-01 | 把添加正确事实和抑制相邻幻觉分开，测试编辑副作用；2 + 1 + 2 = 5 | 标准完成 | 仅报告：邻域集合和评测模板不能替代真实知识版本验收 |
| [Deductive Beam Search v1](https://arxiv.org/html/2401.17686v1) | 2024-02-01 | 以可从已提交前提推出为局部验证条件，并对照搜索费用；2 + 2 + 2 = 6 | 标准完成 | 仅报告：verifier 是分类器而非证明器 |
| [Simple World Models v1](https://arxiv.org/html/2401.17835v1) | 2024-02-01 | 约束时序潜状态的信息量，检验简洁状态对长程预测与控制的关系；2 + 1 + 2 = 5 | 标准完成 | 仅报告：有限模拟环境不认证任意可控或鲁棒世界模型 |
| [UniTouch v1](https://arxiv.org/html/2401.18084v1) | 2024-02-01 | 以视觉锚对齐多个触觉传感器且保留传感器身份；2 + 2 + 2 = 6 | 标准完成 | 仅报告：感知嵌入不能代理闭环决策或新硬件兼容 |
| [Motion Guidance v1](https://arxiv.org/html/2401.18085v1) | 2024-02-01 | 通过可微运动估计对扩散编辑施加空间位置目标；2 + 1 + 2 = 5 | 标准完成 | 仅报告：估计器适用范围和编辑预算限制迁移 |
| [Contrastive In-Context Learning v1](https://arxiv.org/html/2401.17390v1) | 2024-02-01 | 同一输入附偏好与反例，将对比产生的评判条件用于回答；2 + 1 + 2 = 5 | 标准完成 | 仅报告：站点评分是偏好代理，不是正确性标签 |
| [STAR v1](https://arxiv.org/html/2401.17582v1) | 2024-02-01 | 矩阵乘加速后重新测 softmax 的瓶颈，采用 RRAM 非线性单元与向量级流水；2 + 2 + 2 = 6 | 标准完成 | 仅报告：仿真及硬件假设不能为 GPU 或量产签验 |
| [AEROBLADE v1](https://arxiv.org/html/2401.17879v1) | 2024-02-01 | 以生成器相关 autoencoder 的重建误差作无需再训练的审计信号；2 + 1 + 2 = 5 | 标准完成 | 仅报告：不是跨分布的真伪判定或出处证明 |
| [EnCLAP v1](https://arxiv.org/html/2401.17690v1) | 2024-02-01 | 用离散音频 codec 与音文全局表征互补，给 caption 训练增加 masked codec 辅助目标；2 + 1 + 2 = 5 | 标准完成 | 仅报告：封闭音频描述评测不替声学理解验收 |
| [Monolingual or Multilingual Instruction Tuning v2](https://arxiv.org/html/2309.08958v2) | 2024-02-01 | 原榜 R410；四语人工对照收窄多语言 LLM-as-judge 证据解释，重要修订，不重复评分 | 深入完成 | 仅报告：系统排序相关不能为单条答非所问或脱离目标语言背书 |
| [FedKSeed v3](https://arxiv.org/html/2312.06353v3) | 2024-02-01 | 原榜 R454；补有限 seed 无反传方案对 FedZO 的比较及训练收敛曲线，重要修订，不重复评分 | 深入完成 | 仅报告：受限收敛对照，不推广为生产端上、隐私或任意 seed 保证 |
| [Ai2 OLMo 模型与资产发布](https://allenai.org/blog/olmo-open-language-model-87ccfc95f580) | 2024-02-01 | 把数据、权重、分步 checkpoint、训练及评估工具做成可分别检查的研究资产；2 + 2 + 2 = 6 | 标准完成 | 仅报告：公开清单不是第三方全量训练复现；不纳入窗外论文对照 |
| [GEAR v2](https://arxiv.org/html/2307.08775v2) | 2024-02-01 | 原榜 R389；增加工具选路的检索基线和选择器规模对照，重要修订，不重复评分 | 深入完成 | 仅报告：选路命中不认证实际执行，语言/标注和工具集合的差异保留 |
| [Associative Transformer v3](https://arxiv.org/html/2309.12862v3) | 2024-02-01 | 原榜 R412；补少层视觉 Transformer 横向对照与记忆/注意力单块消融，重要修订，不重复评分 | 深入完成 | 仅报告：只限视觉及合成关系任务，不推模型记忆、推理加速或 KV 兼容 |
| [GRASP v2](https://arxiv.org/html/2311.09048v2) | 2024-02-01 | 原榜 R444；同协议加入人审和问法敏感性对照，重要修订，不重复评分 | 深入完成 | 仅报告：模拟片段二分类不校准现实物理规划或行动 |
| [Arrows of Time for Large Language Models v1](https://arxiv.org/html/2401.17505v1) | 2024-02-01 | 对照有限模型在同数据正/反顺序的预测差，分离信息论等价与实际可学性；2 + 1 + 2 = 5 | 标准完成 | 仅报告：方向效应与训练语言、容量和 token 化绑定 |
| [Fréchet Distance for Offline IR v1](https://arxiv.org/html/2401.17543v1) | 2024-02-01 | 稀疏人工标签下用检索结果与已知相关分布的聚合距离辅助比较；2 + 2 + 2 = 6 | 标准完成 | 仅报告：跨查询集合代理，不替逐查询相关性、排序或生成正确性 |
| [QFX v1](https://arxiv.org/html/2401.17544v1) | 2024-02-01 | 学习定点小数点位置，把逐元素层及少项表示一并映射到 HLS 资源；2 + 2 + 2 = 6 | 标准完成 | 仅报告：特定 BNN/FPGA 的 DSP↔可编程逻辑交换；不与低精累加器工作合并 |
| [Task-Oriented Diffusion Model Compression v1](https://arxiv.org/html/2401.17547v1) | 2024-02-01 | 由任务识别可跳过的 U-Net 深度，再独立优化少步时间表；2 + 2 + 2 = 6 | 标准完成 | 仅报告：两个图到图模型的权衡，不替编辑意图或开放域生成质量 |
| [ReSLLM v1](https://arxiv.org/html/2401.17645v1) | 2024-02-01 | 在发起检索前对异构资源选路，利用历史片段弱监督替部分人工标签；2 + 2 + 2 = 6 | 标准完成 | 仅报告：资源检索指标不代理最终答案或在线查询成本 |
| [Document Structure in Long Document Transformers v1](https://arxiv.org/html/2401.17658v1) | 2024-02-01 | 将文档结构的可探测性、显式输入及证据任务收益分开验证；2 + 1 + 2 = 5 | 标准完成 | 仅报告：探针读得出不等生成正确使用结构 |
| [Global-Liar v1](https://arxiv.org/html/2401.17839v1) | 2024-02-01 | 同任务并列披露快照、时间、地域分层和拒判口径，捕获版本回退与取舍；2 + 2 + 2 = 6 | 标准完成 | 仅报告：冻结评估样本与拒判分母，不外推所有地区或现版 API |
| [M2-RAAP v1](https://arxiv.org/html/2401.17797v1) | 2024-02-01 | 将视频数据重写、离线关键帧、时间建模及检索头依次拆测；2 + 2 + 2 = 6 | 标准完成 | 仅报告：省在线解码不等省端到端数据准备或视频时序充分 |
| [SpeechComposer v1](https://arxiv.org/pdf/2401.18045v1) | 2024-02-01 | 用共享模态段与可组合的任务边界将语音和文本任务纳入一个序列目标；2 + 2 + 2 = 6 | 标准完成 | 仅报告：组合任务的负迁移和评价边界，不外推低延迟或全任务替换 |

## 4. 证据与知识整合

### [Infini-gram v1](https://arxiv.org/html/2401.17377v1)

§2–3、图 2–3：按 tokenizer 和文档边界构建后缀数组，以二分查找找到匹配前缀的连续区间并计数；从最长可用历史 backoff，将经验概率与同 tokenizer 的神经 LM 混合。§3.2–3.4 的 1.4T RedPajama 建索引是单台 80 CPU / 512G RAM、56 小时，表 1 的 SSD 平均查询时间不是全服务延迟；分片内并行与预取仍有费用。§5 表 2–4 分开 Pile 与 time-shifted Wikipedia，PPL 改善依赖语料覆盖，训练与索引数据的污染口径另验。§5.5 没有给自由生成质量普遍改善，不能把最长字符串匹配当作语义证据或一定正确的草稿。

### [Real-World LLM Serving Workload v1](https://arxiv.org/html/2401.17644v1)

§III-A/E 的观察是 2023 年 11–12 月校园范围内 ChatGPT/GPT-4 的接口、对话时间戳和输入输出长度，不可见原请求内容或服务内部根因。§IV-A/B 用到达分布的参数与输入长度采样建立合成负载，输出仍由被测模型生成；图 16 只展示 A800/13B 的镜像负载，图 17 只展示 A6000/7B 和 13B 的参数扫描，不能当同设置跨板比较或原服务复演。把秒级突发、长度、KV 预算和 timeout（含排队或执行超过 30s）一同看；吞吐/尾延迟与失败率须分别出示，超时丢弃还改变了成功人口。[Ch56](../../../../books/part-05-inference-system/56-inference-scheduling.md) 的 SLO-aware Admission、Drop 及闭环回放已分开过载、超时、拒绝和全人口；这里补的是历史负载实例，不另加服务机制或统一容量阈值。

### [LongAlign v1](https://arxiv.org/html/2401.18058v1)

§3.3 式 2–4 和附录 B：按长度分组或 packing 减少填充；packed attention 用序列偏移隔离样本，与 loss 归一无关。每条序列的目标 token 在权重 mask 中为 `1/N`，其余为 0；在当前全局 batch 用 pack 数 `K` 与原序列数 `M` 再乘 `K/M`，以 `K/(M*N)` 逐 token 加权后按 pack 平均，才等价于对原序列均权。v1 §4.2 表 2/图 4 是长指令数据与 needle 对照；§4.3 表 3 看下游质量、图 5 看 8×A800 80GB 训练耗时；§4.4 表 4 另列 Llama-2-13B-64k 的扩展结果。§4.3 正文写 Llama-2-6B-64k，表 3 和图 5 标 Llama-2-7B-64k，保留各处原标识，不据此追认精确配置。ChatGLM 的 naïve/sorted 两组因显存截到 56k，不能把耗时当完全同长对照。LongBench-Chat 与 MT-Bench 为 GPT-4 评分，needle 为定位检索测试。Ch29 已覆盖按 token 与按样本归一的目标差异，也已明确 packing 不决定注意力边界；保留局部实验，不加通用配方。

### [KVQuant v1](https://arxiv.org/html/2401.18079v1)

§3.1–3.7、附录 D–I/L/O：缓存放入按通道量化的 pre-RoPE Key，读出查表/合入异常项后在 Key matvec 按位置旋转；V 按 token 量化。旋转把成对通道的幅度按位置混合。LLaMA-7B 在 Wikitext-2 上，表 8 的按通道 int3 从 post-RoPE 的 PPL 6.99 降到 pre-RoPE 的 6.34；表 18 的按 token int3 则是 pre 14.68、post 10.87，但同表 int4-gs128 是 pre 5.76、post 5.77。不能脱离量化轴、位宽和分组来判断旋转顺序。per-layer Fisher 敏感度影响码本，低位 Q-Norm 另有粒度差异。表 2 的 Wikitext-2、表 3 的 50 样本 passkey、表 5 的 A6000/LLaMA-7B/batch 1/4-bit K/V matvec 和 packing 基准必须拆开。表 6 的 128K–10M 是容量估算，不等真实长文能力、端到端吞吐或 10M 运行；不混用 [02-08 的 v2](../09/README.md) 表 2 更正后的数值。

### [Chain-of-Abstraction v1](https://arxiv.org/html/2401.17464v1)

§3/§4–5 将数学/检索的推理链训练成抽象骨架和需填的工具结果，减少模型对外部结果的同步等待并给出任务级对比。对照只覆盖可填充的数值与 Wiki QA 工具；当后继选择本身取决于前一步结果，不能先独立完成整个计划。未复现外部 API 可靠性，也不以该 benchmark 替代工具权限或有副作用调用的提交协议。

### [Scavenging Hyena v1](https://arxiv.org/html/2401.17574v1)

§3.2–3.4 与表 1–2 分开 Pythia 70M teacher、从头训 Hyena、对齐 hidden 的蒸馏、蒸馏后继续训练。逐步换 attention 为长卷积可复用历史训练，而非直接部署兼容；评估的 FP32 小模型任务和 PPL 显示有限差异，不能代真实长上下文质量、现代 fused attention 对照或在线吞吐。原教师训练开销、过渡层及学生额外训练都要算。

### [ReCoE v1](https://arxiv.org/html/2401.17585v1)

§3–5 把合成反事实及其相关多跳问题绑定，分别检查显式上下文、参数编辑及关键事实回忆与逻辑一致性。编辑中直接问原子事实能答，不保证新事实沿推理链传播；对照依赖构造问法、CoT 与模型规模。不能把产生的新事实当真实证据，也不能把该协议的一致性差异当通用编辑正确率。

### [Neighboring Perturbations v1](https://arxiv.org/html/2401.17623v1)

§4–7 将旧答案、新增答案和邻近错误候选分开，PEAK-CF 的 hard/random 对照说明邻域难度会改变 additivity 指标；同时保留原有效知识与压住邻域误答是两个目标。固定模板下的编辑与邻域指标不能代多上下文真实知识验收，也不把所有变更错误归因于同一个参数区域。

### [Deductive Beam Search v1](https://arxiv.org/html/2401.17686v1)

§2.2–3.2 每步扩展多条推理候选，以当前上下文是否支持推论作为筛选而非只排序最终答案。表 2 多任务与表 3 的 GSM8K 100 题切片应分读，计入评价 token；模型反馈与 verifier 误判会放大搜索偏差。所以显示的是若干任务上质量/搜索成本的工作点，不是演绎正确性证书。

### [Simple World Models v1](https://arxiv.org/html/2401.17835v1)

§2–3 用潜变量转移的简洁性约束和防 collapse 条件限制状态信息，§5–8 分开预测 horizon、外观扰动与控制，附录 D 报告五个 seed 的有限实例。较好的 latent 预测需要任务仍能从该状态读出相应信息；简洁不是环境因果完备，也不能用模拟结果保证现实控制。

### [UniTouch v1](https://arxiv.org/html/2401.18084v1)

§3.1–3.3 固定视觉表示作为配对锚，在同一嵌入里学习各触觉域，用传感器 token 处理域差异。§4.1–4.7 表 1–3 及消融分别检查触觉材料识别、零样本和 grasp stability 分类；共享空间不等新 sensor 已适配，分类正确也不意味着执行动作后闭环安全。作品的跨模态生成仅是额外接口例证。

### [Motion Guidance v1](https://arxiv.org/html/2401.18085v1)

§3.2–3.3 将源到候选图像的可微运动估计接回扩散更新，以方向/位移约束编辑而不另训生成模型；§4.3–4.5 的定量对照与附录 A4 的失败样例分别看。位移不是可验证几何，遮挡、重复纹理和估计器失效会把梯度落在错误目标；多次 estimator 评估也不是免费 guidance，图像编辑不能代运动控制证据。

### [Contrastive In-Context Learning v1](https://arxiv.org/html/2401.17390v1)

图 2 和表 1–2 对比标准正例 few-shot、加入偏好反例及先归纳差异再回答；负例有人类低评分与模型生成两种，合成实验中的正负不等于真伪。图 3 将 prompt 长度作为另一变量，不能假定等 token 花费。StackExchange/Reddit 的高票答案相似度及评判规则不能外推为任意偏好、人审或事实正确。

### [STAR v1](https://arxiv.org/html/2401.17582v1)

§II–III、表 I、图 3：把近似 softmax 与 crossbar 矩阵乘改为可在向量粒度配合的两类执行，表 I 是 BERT-base、CNEWS、长 128 的 softmax 电路对照，图 3 另算单位功耗计算效率。RRAM 由 NeuroSim、CMOS 由设计工具估计，不是硅片功耗或通用推理 p99；序列分布、ADC 精度、精度损失和数据搬运均须绑定。

### [AEROBLADE v1](https://arxiv.org/html/2401.17879v1)

§4–5，图 2 与表 1/3：生成器相关的 AE 对同分布生成图像更易重建，从重建误差得到审计分数，并分别比较 AP 与固定 5% FPR 的 TPR。自编码器适配程度和实际输入分布影响判定；图 6 的受限扰动检查不证明系统健壮，更不能把模型相似的 AE 与图像出处等同。人工复核保留。

### [EnCLAP v1](https://arxiv.org/html/2401.17690v1)

查 §2.1–2.2、§3.1–3.3 和消融：EnCodec 的离散序列提供时序内容、CLAP 提供全局条件；mask codec 的训练目标与 BART 生成 caption 的评价分开。在 AudioCaps/Clotho 的参考描述指标中有局部改进，不证明对超长环境声、边缘实时成本或审计所需的因果事件顺序有增益。

### [Monolingual or Multilingual Instruction Tuning v2](https://arxiv.org/html/2309.08958v2)

与 [v1](https://arxiv.org/html/2309.08958v1) 的预算约束、机译 Alpaca 和 LoRA/FFT 主设计分开。v2 §3/附录 B.2–B.3 表 2/3 给出四种语言、12 个 LoRA 系统、600 输出的人类比对。四语的高 Pearson 值是系统级汇总，不是逐样本一致或 FFT 人审；表 2 的反例还保留 GPT-3.5 对答复语言不符未惩罚。多语 LoRA 的相对性与全量调参的混合结果不得合并。只采用该附加评估，不重收原设计。

### [FedKSeed v3](https://arxiv.org/html/2312.06353v3)

与 [v2](https://arxiv.org/html/2312.06353v2) 对照，seed 复用和累计标量更新是旧机制；v3 §4.2.1 图 4 加了 Natural Instructions 上 FedKSeed 与受限、部分模拟 FedZO 的收敛比较，附录 F.2 图 10 补 LLaMA-3B 的测试损失走势。证明只在受限 FedZO 特例及平滑、矩/梯度差异等假设下讨论收敛；不推出任意有限 seed 集合或低精度扰动都等效。§5.3 表 3 仍按轮记通信，设备端的模型基座、同步重建、前向评估和总轮数另付费；没有由 seed 代梯度带来的端到端隐私担保。

### [Ai2 OLMo 模型与资产发布](https://allenai.org/blog/olmo-open-language-model-87ccfc95f580)

[发布方正文](https://allenai.org/blog/olmo-open-language-model-87ccfc95f580)区分 7B/1B 权重、Dolma 数据与数据代码、训练/评估工具及阶段 checkpoint；[共同作者 23:45 BJT 公告](https://www.databricks.com/blog/ai2-olmo-is-here)明示当时在发布 7B 并链接其模型卡。可复查训练轨迹与评估是资产接口贡献，不等独立复现呈现的效果。具体 commit 元数据只证明提交，非仓的历史公开标记；`v0.2.3` 软件 tag 与窗外论文分别处理，不采用后来 [v2 纠正的横向模型对比](../09/README.md)作本次模型发布优劣判断。

### [GEAR v2](https://arxiv.org/html/2307.08775v2)

比 [v1](https://arxiv.org/html/2307.08775v1)：小模型选路、大模型执行、语义/输出模式打分与 4→10 工具原有。v2 §5.2、附录 E 表 11 新增 4 工具下 BM25 与小样本 KNN 对照；报告的 BM25 多语输入处理受限，不能用其跨语失分代表普遍检索劣势。§6.2 图 5 是两类任务的模型规模比较，区分工具可用性、功能重叠和正确选路，预算仍含打分及工具请求。图 3 的工具重叠反例不等并发执行、权限或真实任务成功率。

### [Associative Transformer v3](https://arxiv.org/html/2309.12862v3)

与 [v2](https://arxiv.org/html/2309.12862v2) 的低秩显式先验、受限 bottleneck、balance loss 和 Hopfield 回读区分。v3 §4.2–4.6 表 1/3/4、图 3 在小视觉任务和单块实验拆开组件、参数和 FLOPs；混合模块最好不能归到 Hopfield 一项，更不能把较少参数当实际吞吐。测试时冻结 learned prior，不是用推理流写长期记忆；§4.7 的 Sort-of-CLEVR 不推出跨任务逻辑能力，另计迭代回读和训练选择开销。

### [GRASP v2](https://arxiv.org/html/2311.09048v2)

比 [v1](https://arxiv.org/html/2311.09048v1)：两层 Unity 协议及部分开放式提问已有；v2 §4.2–4.4、§5 表 2/图 3 与附录 E–G 加入模型问法与 level 2 人类对照。提示方式能改变形色 grounding，但不能据此全盘弥合物理合理性测试与人类的差距。二分类和开放回答的随机率、响应解析、物理正反例均不同；局部接近随机是受测模型与刺激的反证，不是所有视觉模型均无时间或因果表征。

### [Arrows of Time for Large Language Models v1](https://arxiv.org/html/2401.17505v1)

§1.3、§2 表 1–3：同一联合分布可双向分解，不表示容量有限的模型会同样学得两个方向；受控对照对语料反转再训练，另外有单一希腊文反向 BPE 对照（附录 A.6）。§3 稀疏 toy 例证只说明计算复杂度可能产生方向差，不能解释所有自然语言；下一词 PPL 差也不能直接指导模型下游任务或上下文设置。

### [Fréchet Distance for Offline IR v1](https://arxiv.org/html/2401.17543v1)

§2.3、§4–7、表 1–5：在 MS MARCO/TREC DL 用查询集合上候选排名结果和有限已标相关项的 embedding 一二阶统计建立辅助分数，并用完整标注和置换口径复验相关性。它不是逐查询指标，分布近似、抽样与 encoder 会改变数值；无明示标签的排名不因此被认证，不跨样本量直接比较绝对分数。

### [QFX v1](https://arxiv.org/html/2401.17544v1)

§3.1–3.3 在训练中模拟定点舍入/溢出并学二进制点，另用少数非零位把有关乘法换成移位和加法。§4 表 3–5 是 CIFAR-10/ImageNet 准确率；图 2–3 和表 6 是 Ultra96 v2 的 FracBNN 资源。后表逐元素层的 DSP 可为零但 LUT/FF 增加，整板设计仍有地址计算 DSP，二者不可混报。复用必须重验每层导出数据类型和舍入/累加契约；不证明 GPU kernel 或其它网络提速。

### [Task-Oriented Diffusion Model Compression v1](https://arxiv.org/html/2401.17547v1)

§3.2–3.4 和 §4 表 1–5：先定可沿 skip connection 跳过的深度，再在固定步数搜索时间间隔，区分不训练、少量微调和组合。表 3 的 RTX 3090/50-step 深度比较与图 3 的减少步数组合不是同一指标；相对于原生成的 PSNR 接近不证明编辑已满足真实意图。需要付搜索/微调费，任务或调度更换时重新验收。

### [ReSLLM v1](https://arxiv.org/html/2401.17645v1)

§3.1–3.3、§4–5 表 4/5、图 4：query 先评分候选资源，名字、说明、相似片段可用于描述；SLAT 从旧日志与教师弱标签学资源排序，不等把实际搜索结果作为在线证明。TREC 的不同基线、输入结构与未提供对话结果须分开；该工作不测扇出后合并生成的正确性或净服务时延。

### [Document Structure in Long Document Transformers v1](https://arxiv.org/html/2401.17658v1)

§3–5、表 2/3：先在 LED/LongT5 用原模型、isolated-node/随机权重控制测试隐式结构，再以结构 token 或结构 embedding 注入深度和类型，检查 QASPER 与 Evidence Inference 的不同指标。共享数据构成或探针读出强不保证模型在下游使用同一信息；把证据定位与答案评分分开，不推任意格式、上下文长度或 retrieval recall。

### [Global-Liar v1](https://arxiv.org/html/2401.17839v1)

§2–4，图 1–2、表 1–3、附录 D：按历史 API 快照、时间切片和地域检查准确率/一致性；预截点主对照为 300 条标签平衡陈述。对 `unclear` 计错、剔除和强迫二选不是同一分母；新版回退和分层受限实体是验收反例，不把同一快照在当前 API 上可再调用写成事实，也不把少量地区样本外推成普遍地区差。

### [M2-RAAP v1](https://arxiv.org/html/2401.17797v1)

§3.2–3.5、表 3/4/6 和图 6：在图文基座上逐阶段分开过滤/修订、离线关键帧、时间模块与视频特征增强。关键帧节省重复读取和解码并在作者 MSRVTT 配置改善检索指标，但不能把不计离线提帧、自动标注的训练时间当总开销，也不认证短暂动作、顺序变更或开放视频理解。中英文训练集与测评分别读。

### [SpeechComposer v1](https://arxiv.org/pdf/2401.18045v1)

§3.1–3.3 将音频/文字 token 与任务边界组织成同一解码序列，并对组合任务分段计算监督。§5/6 表 3 分列语言模型 PPL、识别 WER、合成可懂度和自动听感；同统一模型在受测合成项改善，不代表识别优于专家，语音增强也有劣于专家的反例。组合任务曾见训练不稳，另验错误传播、用户同意、数据/身份使用与实时费用；报告不采可操作的音色仿冒细节。

## 5. 缺口与下一步

以下为本窗终态保留项，不用于正面证据、Books 或无遗漏断言；仅按具名条件定点重开。

- **归属隔离：** [RAPTOR](https://arxiv.org/html/2401.18059v1)有 02-01 N280 arXiv 事件，不用它证明首发；[ICLR 正式页面](https://proceedings.iclr.cc/paper_files/paper/2024/hash/8a2acd174940dbca361a6398a4f9df91-Abstract-Conference.html)只对齐家族，与 [OpenReview](https://openreview.net/forum?id=GN921JHCRw)的早版公开日仍未闭。[DeepMind 02-01 日期级条目](https://deepmind.google/research/publications/49666/)可证目录记录，[正式会议正文](https://proceedings.iclr.cc/paper_files/paper/2024/file/44a2b9f7bf9aec3f1fa333ad875b0ee0-Paper-Conference.pdf)不能证早稿属性或当窗增量，02-16 arXiv 只是后来提交。两项只在获得正常可访问的早稿公开时间、对应正文及差分时重开，不入 Books。
- **OLMo 事件区分：** 模型发布已经合作者同期原件限定于本窗；[软件 release v0.2.3](https://github.com/allenai/OLMo/releases/tag/v0.2.3) `2024-01-31T18:36:09Z` 是另一事件，不另增家族数。[论文 v1](https://arxiv.org/abs/2402.00838v1)提交 `2024-02-01T18:28:55Z` 已出窗，本日不改论文或修订归属，不用软件事件给后续文献提前归期。
- **来源限制：** 对 §2 未恢复入口，只在有同期官方可读日目录、具名当窗发布或 Seed 未返回的实体时定点重开；混元持续暂停，不记零，不扫描 Weekly 或使用 Catchup。

## 6. 复核

复核者：主会话（非本日报作者）
结论：通过

核全部 31 项的日期、准入、确版证据和 Books 去向，其中原榜 30 项、当窗 OLMo 模型发布 1 项。核了 BurstGPT 图 16/17 的不同展示设备与负载、LongAlign v1 表 2/3/4 及图 5 的四种证据范围、有效 token 权重经 pack 与样本分母校正的条件。核五组重要修订的相邻版，区分语言人审、FedKSeed 收敛、GEAR 检索基线、Associative Transformer 组件对照及 GRASP 人评新增与旧机制。

独立复算 arXiv 的三栏及首尾 530 个位置，只按主题和影响证据的具名版本读；抽查 N12/N31/N201 普通排除及 R437/R504/R514/R452/R458 的父子版，安全线索只核范围。原件互证 Bard 发布与 OLMo 合作者时间；不从有限机构目录推出无遗漏。RAPTOR 与 DeepMind 具名条目因早期版本或归属未闭，隔离在 §5。

实际读取 Ch45 新增段和直接两侧的完整原段，逐一对回 KVQuant v1 表 8/18、表 5/6 和 QK 消费机制：保留按 token 的反侧与 int4-gs128 例外，只把局部内核与估算容量作为限定证据，不承诺同请求延迟或长程质量。独立写后通过。V3 结构与一致性校验、Git 空白检查通过，不代替语义复核。
