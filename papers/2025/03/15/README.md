# Daily Research — 2025-03-15

**规范：** V3
**窗口：** 2025-03-14 ～ 2025-03-14
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-02T17:58:32+08:00

## 1. 结论

按 03-14 北京窗口去重入选 22 个材料家族（19 个首次公开、3 个重要修订事件），必要证据与 Books 判断均已独立复核：19 项仅报告，DiLoCo/Ch36、MoE-Gen/Ch56 和 #587 EPOC/Ch23 三处实际 POST 通过、整合并释放窄写权。五个具名 Replacement 中三项入表、两项不重计。整日复核通过；#325 与部分来源的缺口独立隔离，不冒充完整覆盖。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [03-16 Research Index](https://web.archive.org/web/20250316130241id_/https://openai.com/research/index/)与[官方 RSS](https://openai.com/news/rss.xml) 1,434 项按北京时间复算 | 已检查 | 本窗一条公司法律/治理声明，不入池；限已核两个入口 |
| SRC-ANTHROPIC | [Research/News/Engineering 三档](../_sources/daily-20250315/INSTITUTIONS.md#已取可判切片)解析原 `publishedOn`；Research、News 各一项 | 已检查 | 日期为当地 03-13、北京时间 03-14；原件身份与分账见[具名记录](../_sources/daily-20250315/INSTITUTIONS.md#anthropic-两项具名命中交非作者校准)，不承诺未载入页面 |
| SRC-GOOGLE-AI | [DeepMind Publications 03-11/21、Google Research 3 月 Blog 与 DiLoCo](../_sources/daily-20250315/INSTITUTIONS.md#其他机构的检查范围)已核；Google Research Publications 仅见 03-12/16 两份各 15 卡轮换首页 | 受阻 | 仅 Research Publications 日级切片受阻；不否定已核 DeepMind/Blog 或 DiLoCo 与 CS #80 同核。只用覆盖 03-14 的日期级目录／分页原档或可定位该日的官方具名正文定点重开 |
| SRC-META-AI | [FAIR publication 第 9 页与 Blog 03-14/18 夹档](../_sources/daily-20250315/INSTITUTIONS.md#其他机构的检查范围)；[Subobject 官卡](https://ai.meta.com/research/publications/subobject-level-image-tokenization/)与原榜 #587 v3 同家族 | 已检查 | 官卡 03-13 未披露时区，不代原榜判公开日；#202 与 #587 都不再单开机构项。不覆盖未载入分页 |
| SRC-QWEN | [官方 Blog 第 3 页](https://qwenlm.github.io/blog/page/3/)的 03-06 QwQ 到 03-24 Qwen2.5-VL 相邻卡 | 已检查 | 实读发布流未见本窗项，不作全渠道保证 |
| SRC-DEEPSEEK | [官方 API 更新](https://api-docs.deepseek.com/updates/)的 01-20 R1 至 03-24 V3，另看[开源周官方系统发布目录](https://github.com/deepseek-ai/open-infra-index/tree/main/202502OpenSourceWeek) | 已检查 | 未见本窗新章；普通仓库活动不算新发布 |
| SRC-MOONSHOT | [Kimi 开放平台 Blog](https://platform.kimi.com/blog)的 03-03 到 04-07 有日期的相邻卡 | 已检查 | 限该发布流及具名入口，不作全站保证 |
| SRC-TENCENT-HUNYUAN | 继承用户停查；未访问、无重试 | 受阻 | 只有用户恢复授权后才重开，不作零命中 |
| SRC-ZAI | [官方 Research、Release notes、里程碑及最近历史档](../_sources/daily-20250315/INSTITUTIONS.md#有限历史入口) | 受阻 | 2026-06-28 历史档不覆盖窗口，AutoGLM Rumination 只见月标，缺日级技术原件 |
| SRC-BYTEDANCE-SEED | [Research 04-27 历史目录、论文 `type=1/token=20` 与 Blog `type=2`](../_sources/daily-20250315/INSTITUTIONS.md#其他机构的检查范围)；论文页按北京日复算命中 ID 225、2143，Blog 本窗无 | 已检查 | 225 ClassDiffusion 与当日原榜 #613 v2 同核，目录不单开首发；2143 为 AI for Science 拓扑绝缘体，范围排除 |
| SRC-BAIDU-ERNIE | [技术博客 06-30 历史档与 03-16 具名官宣](../_sources/daily-20250315/INSTITUTIONS.md#有限历史入口)已核 | 受阻 | 4.5/X1 非窗口内；缺 03-14 独立历史技术目录 |
| SRC-XIAOMI-MIMO | [小米 2025 Q1 官方披露](https://www.hkexnews.hk/listedco/listconews/sehk/2025/0527/2025052700617_c.pdf#page=3)明示 4 月才推出首支开源推理模型 Xiaomi MiMo | 不适用 | 本窗早于 MiMo 公开来源生效，非全小米技术渠道的零命中；04-29Z 工件登记只作旁证 |
| SRC-MINIMAX | [现行/历史 Research、MiniMax-01 和 M1 具名发布](../_sources/daily-20250315/INSTITUTIONS.md#有限历史入口) | 受阻 | 最近档不覆盖 2025-03-14，缺 03 月 Research 列表 |
| SRC-ARXIV | [03-14 CS 原榜](https://web.archive.org/web/20250314032211id_/https://arxiv.org/list/cs/new)实取 498 New / 58 Cross / 331 Replacement；[按主题筛 New/Cross，核五条具名 Replacement](../_sources/daily-20250315/DISCOVERY.md#分层筛选与整日复核交接) | 已检查 | 仅覆盖已记录主线和具名版本，不等 887 项逐条审完；#325 首公开另列受阻 |
| 表外：[SANA-Sprint 项目页](https://web.archive.org/web/20250314023312id_/https://nvlabs.github.io/Sana/Sprint/) | 03-14 北京 10:33 历史技术正文与原榜 New #20 v1 同核 | 已检查 | 只计一个家族；档时是可读上界，不是分钟级首发 |
| 表外：[VisualPRM 项目页](https://web.archive.org/web/20250314023203id_/https://internvl.github.io/blog/2025-03-13-VisualPRM/) | 当日 arXiv 公告已证实；项目正文至迟北京 03-14 10:32 可读 | 受阻 | 项目回记 03-13 无时区且历史字段冲突，不能排定首公开归属；§5 终态保留 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [MoE-Gen](https://arxiv.org/abs/2503.09716v1) | 2025-03-14 | 把单卡离线批处理从请求推进改为按模块在 host 累积 token 并重叠传输；3 + 2 + 2 = 7 | 深入完成 | 整合：`INFER-SCHEDULING` [Ch56](../../../../books/part-05-inference-system/56-inference-scheduling.md#expert就绪状态可以驱动层内请求调度) 离线汇合同层 expert 工作，实际 POST 通过 |
| [Scaling Laws for DiLoCo](https://arxiv.org/abs/2503.09799v1) | 2025-03-14 | 固定 compute 下比较副本、超参与 token 预算随规模的变化；2 + 2 + 3 = 7 | 深入完成 | 整合：`TRAIN-DISTRIBUTED-TRAINING` [Ch36](../../../../books/part-04-training-system/36-distributed-training.md#降低同步频率先定义局部更新再定义聚合) 单副本与低频同步的质量/总费分账，实际 POST 通过 |
| [Gumiho](https://arxiv.org/abs/2503.10135v1) | 2025-03-14 | 用早位串行 Transformer、晚位并行 MLP 给 draft 前缀按位置分配成本；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch48 已有前缀截断、候选布局与实际费用；不借局部头配置改长期默认 |
| [Numerical Error Analysis of Large Language Models](https://arxiv.org/abs/2503.10251v1) | 2025-03-14 | 分析 Transformer 前向舍入误差传播与超参敏感条件；2 + 2 + 3 = 7 | 深入完成 | 仅报告：保逐层诊断；相对界有零分母疑点，不能替 Ch17/14 的实际数值回归 |
| [Auditing language models for hidden objectives](https://www.anthropic.com/research/auditing-hidden-objectives) | 2025-03-14 | 以有真值但对调查者盲化的评估检验能否发现风险行为和原因，分模型/数据可见性判读；2 + 2 + 3 = 7 | 深入完成 | 仅报告：Ch66 已分防守诊断与发布证据；四队受控案例不能给审计工具或访问等级排因果优先级 |
| [Token-saving updates on the Anthropic API](https://www.anthropic.com/news/token-saving-updates) | 2025-03-14 | 分开 cache read 与实际输入速率配额、让断点自动匹配可复用的最长前缀；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch62 已分外部入口预算与实际执行，Ch45/70 已分前缀读取、字段与费用；此为特定模型/渠道政策 |
| [MoE-Infinity v3](https://arxiv.org/html/2401.14361v3) | 2025-03-14 | 重要修订 / 不重复评分：新增单卡 DeepSeek-V2-Lite 的 GPU idle、平均和尾部 TPOT 对照 | 深入完成 | 仅报告：Ch54/56 已分动态预取、路由决定与用错预取的 I/O 代价；有限新对照不改变长期默认 |
| [ClassDiffusion v2](https://arxiv.org/html/2405.17532v2) | 2025-03-14 | 重要修订 / 不重复评分：SPL 的权重消融补出文本/主体相似度反侧，并增加评价 | 深入完成 | 仅报告：Ch24 已有较强语义锚可损身份的条件；不重记原损失或采用通用权重 |
| [Subobject-level Image Tokenization v3](https://arxiv.org/html/2402.14327v3) | 2025-03-14 | 重要修订 / 不重复评分：EPOC 把边界概率变成覆盖整图的不重叠分区，区域内容与位置分开编码；新增分割及四个下游训练集的对照 | 深入完成 | 整合：`MULTIMODAL-REPRESENTATION` Ch23 的整图分区与内容、位置分责，[独立 POST 通过](../_sources/daily-20250315/INDEPENDENT.md#ch23-epoc-实际写后复核)，写权已释放 |
| [Faster Inference of LLMs using FP8 on the Intel Gaudi](https://arxiv.org/html/2503.09975v1) | 2025-03-14 | 区分硬件支持的缩放条件和静态校准粒度，给出长上下文、任务与 OOM 分项对照；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch49 已拆格式、校准共享轴及 kernel 落地，Gaudi2 局部对照不改变长期默认 |
| [DiT-Air](https://arxiv.org/html/2503.10618v1) | 2025-03-14 | 比较直接连结的文本/噪声流、分流和共享调制/参数的模型尺寸与质量取舍；2 + 2 + 2 = 6 | 标准完成 | 仅报告：局部参数效率与生成指标反侧，不足以替换 Ch24 的条件读域和独立质量验收 |
| [Compute Optimal Scaling of Skills: Knowledge vs Reasoning](https://arxiv.org/html/2503.10061v1) | 2025-03-14 | 同算量下依目标技能的验证损失重选最优参数/数据点，并与训练数据配比改变分开；2 + 2 + 3 = 7 | 深入完成 | 仅报告：Ch7 已分验证人口、任务和训练配比；此处是条件化选优实证，不固定比例 |
| [SPPO: Efficient Long-sequence LLM Training via Adaptive Sequence Pipeline Parallel Offloading](https://arxiv.org/html/2503.10377v1) | 2025-03-14 | 按训练子序列限制激活搬运量，稳态之外才用阶段边缘的额外序列并行；3 + 2 + 2 = 7 | 深入完成 | 仅报告：Ch38 已按反向消费时限联计流水、驻留与搬运；只保本文边缘并行和全卸载反侧，不改调度默认 |
| [SANA-Sprint: One-Step Diffusion with Continuous-Time Consistency Distillation](https://arxiv.org/html/2503.09641v1) | 2025-03-14 | 先对齐现有 flow teacher 的时间及速度接口，再在同一少步 student 上联合轨迹与分布目标，比较同 checkpoint 的步数档；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch24 已把少步训练目标与采样档/整链质量分开，保本文特定模型及受测档位 |
| [Autoregressive Image Generation with Randomized Parallel Decoding](https://arxiv.org/html/2503.10568v1) | 2025-03-14 | 目标位置作 query，已提交内容作共享 K/V；离散 AR 可改变访问次序并以组内独立近似换轮次；3 + 2 + 2 = 7 | 深入完成 | 仅报告：Ch24 已分位置 query、条件边界和并行提交，本例只保共享 K/V 与局部质量、吞吐对照 |
| [HybridVLA](https://arxiv.org/html/2503.10631v1) | 2025-03-14 | 在同一主干联合训练离散 AR 和连续扩散，部署可只走扩散或用自信度决定是否平均两候选；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch26 已分候选和执行权限、模型推理与控制时钟；不固化本论文阈值或以实机单路证融合 |
| [Exploiting Edited Large Language Models as General Scientific Optimizers](https://arxiv.org/html/2503.09620v1) | 2025-03-14 | 将可验证的模拟反馈在同一优化过程中写进模型权重，而不只追加到上下文；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch80 已给参数写入、独立验证与 reset/rollback 的分工；本例只支持有权重访问的受测任务 |
| [Accelerating Diffusion Sampling via Exploiting Local Transition Coherence](https://arxiv.org/pdf/2503.09675v1) | 2025-03-14 | 在局部区间按先前 latent 更新方向和标定系数替换整次模型求值，与内部层缓存分责；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch24 已区分外推与真实求值；保与 DeepCache 叠用的局部质量、时间反侧 |
| [Attention Reveals More Than Tokens: Training-Free Long-Context Reasoning with Attention-guided Retrieval](https://arxiv.org/html/2503.09819v1) | 2025-03-14 | 用已生成分析 token 的内部 attention 从已读上下文重取原片段，再生成最终答案；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch76 既有候选提议和事实验证分责；不采用 attention 作证据正确性或通用替代检索 |
| [Inter-environmental world modeling for continuous and compositional dynamics](https://arxiv.org/html/2503.09911v1) | 2025-03-14 | 用对象槽上的共享旋转/缩放族表示视频转移，把无标签转移学习与有标签控制适配分开；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch25 已分有界 latent 控制接口与真实环境；此案不认证物理动作、可逆性或闭环迁移 |
| [Collaborative Speculative Inference for Efficient LLM Inference Serving](https://arxiv.org/html/2503.10325v1) | 2025-03-14 | 跨节点的专门 drafter 以置信选择结果影响后续草稿，再把树交 target 验证；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch48 已分多 drafter 的选路、树与 target 提交；不采用异节点置信度或假定同资源净收益 |
| [TokenCarve: Information-Preserving Visual Token Compression in Multimodal Large Language Models](https://arxiv.org/html/2503.10501v1) | 2025-03-14 | 在预填中按注意力及输出奇异分量选片，再对余项合并；以实测分开 visual token、KV、准确率与耗时；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch23 已分选择、合并、层位、位置与回读；不把矩阵秩视作理解无损保证 |

## 4. 证据与知识整合

### [MoE-Gen](https://arxiv.org/abs/2503.09716v1)

New #46；[v1 §4.2–4.4、Fig.6](https://arxiv.org/html/2503.09716v1#S4)。单 GPU 下 attention 微批受 KV 与中间态峰值限制；先逐个完成较小 attention 微批，把结果按同层路由聚到更大的 expert 工作集，专家依次在 GPU 执行，提前传下一份权重，不改 token 的原路由。host 持有卸载的 KV 和模型权重，CPU 可承担一份 self-attention 而不是所有投影或专家；配置搜索同时约束 host/HBM、微批、CPU 比例与复制/计算关键路径。它不是把少量并发的 ready request 尽早跑完，也不是多卡 EP。

§5.2 Table 4 的 C2（单 A5000 24GB、AMD 7453、512GB host）、Mixtral-8x22B 数据集完成含载入：MMLU（512/1）DeepSpeed 23h、G/H 均 18h；GSM8K（512/256）为 115h/12h/8h，但超过 24h 的格子按部分推算，FlexGen*/MoE-Lightning* 还是作者重实现。Table 6 同卡 prompt 512、decode 256，Mixtral-8x7B G/H 195/469 token/s，DeepSeek-V2-236B G/H 均 31：该 DeepSeek 路径的 latent KV up-projection 使 CPU 路径代价过高，实际 CPU 比例取零。Fig.4 警示数据集小或显存余裕时保留 GPU KV 仍合理。分开 host 驻留/等待、PCIe 双向量、临时缓冲和搜索成本，不承诺在线尾延迟、同数值复现或无条件全卸载。

[Ch56「Expert就绪状态可以驱动层内请求调度」](../../../../books/part-05-inference-system/56-inference-scheduling.md#expert就绪状态可以驱动层内请求调度)已有小并发中优先执行 ready 请求、暴露真实缺失的专家，下一节已有跨层 ready set。离线积累跨多个 attention 微批的差额已整合在两者之间，保原路由及完整 CPU/缓冲/链路关键路径；非作者以精确 v1、实际新增段及两肩复核通过。

### [Scaling Laws for DiLoCo](https://arxiv.org/abs/2503.09799v1)

New #80；[v1 §3–6](https://arxiv.org/html/2503.09799v1#S3)。§3.1 按参数规模取默认总 token (D=20N)，固定 N 时 batch 翻倍意味着训练步数减半；比较的是同数目 token 下选优的优化配置，不是各算法走相同梯度轨迹。§4 Table 4：2.4B 时 DP/M=2/M=4 的 eval loss 为 2.326/2.323/2.332；用预测超参实训 10B 的 Table 5 为 2.090/2.086/2.096，更多 replica 仍可能弱于 DP。M=1 可检查无跨副本通信时的两层更新；不同选优配置下的损失差不能隔离外层优化或通信的净效应。Figs.3–4 的同 token 受测配置中，DiLoCo 对较大全局 batch 更耐受，不能当相同 wall-clock 或规模律保证。

§5.1 H/外层学习率消融固定从原选优点取 inner 学习率及 batch，并非每个 H 全部重调；最优外层 lr 随 H、M 变化，受测范围内对 N 相对不敏感。§5.2 的 1/4/16 倍 token 消融转用 Dolma、仍在 C4 验证，不合并为 C4 同数据训练结果；§6 的 4B/10B 是实际 loss 检查，网络时延/带宽与横向扩卡的 Fig.6/12 是 Appendix A 理想化墙钟模型，不当跨站实测。保相同质量下含调参、设备量和网络运行费用的比较。

[Ch36「降低同步频率」](../../../../books/part-04-training-system/36-distributed-training.md#降低同步频率先定义局部更新再定义聚合)已有局部轨迹改变及 inner/outer/H 联合调参；新增单段已整合。M=1 检查的是无跨副本通信时的两层更新，不把不同选优配置的损失差单归外层优化或通信；原 DP 与较少 replica 保留，跨站墙钟只是估算。Ch7 不变。非作者以精确 v1、实际新增段及两肩复核通过。

### [Gumiho](https://arxiv.org/abs/2503.10135v1)

New #246；[v1 §3.2–3.3、Fig.1](https://arxiv.org/html/2503.10135v1#S3)。前缀在首次拒绝截断；论文的概率重分配结论有固定总接受概率等假定，不是给前位加容量总能提速的定理。实现用同一两层 Transformer 串行起草前两个位置，五个 MLP 并行预测后位，另有 FTA，不能把全部主表收益单归于头结构。§4 默认 7B 测试用一张 MI250；Table 1 的 Vicuna-7B、温度 1 跨六任务均值，EAGLE-2→Gumiho 相对普通 AR 的速度倍率 2.37→2.52，平均接受量 4.16→4.23。§4.3 Fig.4（Vicuna-7B/MT-Bench/温度 0）串行头由 2→3 层时接受量提高、速度反退；两种深度分用还失去该实现的头间 KV 复用。训练/头管理/树验证和实际回退都要计费，不以接受量或表中温度 1 推任意抽样路径无偏。

[Ch48「Draft 结构必须同时优化 Coverage 与 Verification Waste」](../../../../books/part-05-inference-system/48-speculative-decoding.md#draft-结构必须同时优化-coverage-与-verification-waste)及其对首个失配、target 验证权的说明已把位置收益、候选覆盖和执行代价分开；本例只保前二串行、后五并行的验证结果，不固化头数/层数，也不新增书稿。

### [Numerical Error Analysis of Large Language Models](https://arxiv.org/abs/2503.10251v1)

New #304；[v1 §2.2、§4.1、§4.4–4.5](https://arxiv.org/html/2503.10251v1#S4)。原模型是因果单头的 pre-norm decoder；采用逐算子的相对舍入模型与足够小的 unit roundoff，将当层求值的舍入与之前层输入扰动分账。§4.5 Lemma 4.29/Theorem 4.30 的组合界还依赖分量级非退化和每层条件，Q/K 权重乘积的谱量与残差消去进入最坏界；不等实际误差按界上限增长。Figs.3–4 将中间数值舍入到指定精度，Fig.4 的 hidden 宽度、序列长、FFN 宽度均为 10，随机矩阵和输入 1,000 次初始化；不是实际模型 kernel、反传或训练 loss spike 证据。

具体反证：§4.4 Remark 4.18 从 `W_k^T W_q` 非奇异推相对分数分母不为零并不充分。两个权重矩阵均为单位矩阵，输入为 `(1,1)`、`(1,-1)` 时双线性分数为零，逐项绝对值分子为 2；将后者改为 `(1,-1+ε)` 且 `0<ε<1`，比值为 `(2-ε)/ε`，权重谱不变，故问题不限于零点。不能将此简化谱界作实现门槛，也不据此否定其它有条件的组合界。[Ch17 的 Norm 与数值策略](../../../../books/part-02-model/17-transformer-layer.md#normalization-控制什么)及 Ch14「数值与实现边界」已区分算子稳定与上游误差；本稿仅报告逐层诊断与限定反证。

### [Auditing language models for hidden objectives](https://www.anthropic.com/research/auditing-hidden-objectives)

机构早期目录直接给了[官方技术 PDF](https://assets.anthropic.com/m/317564659027fb33/original/Auditing-Language-Models-for-Hidden-Objectives.pdf)，晚挂 arXiv 同核。仅审防守评价：§4.1 先做开放调查，再给定一个已观察现象，要求报告根因及同因行为。评分要求两者分开核，后者须识别超过 90% 的预置偏差；能举出异常不等定位根因。Fig.1、§4.2 与 Table 1 的队伍分母为 4：三支有训练资料访问的团队定位根因，唯一仅 API 且无训练资料/权重的团队未定位、同因行为少于 15%；第三队能访问资料，实际对模型只用黑盒，不应误归为「仅 API 无数据」。

§4.1 脚注明有一次调整分组，队伍背景、人数、分配时间也不齐；§5 的非盲复盘显示最快队伍所用的解释性证据在这个构造案例中可由较简单的数据检索复得。§7 的单一受控模型、有限队伍及案例结构不能给权限或工具的因果优先级、检出率或自然部署安全结论。[Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#发布验收要区分评估意识诊断与罕见风险证据)已有可见证据、诊断与放行分责；作为该访问条件下的失败案例仅报告，不记录构造隐目标、攻击或规避流程。

### [Token-saving updates on the Anthropic API](https://www.anthropic.com/news/token-saving-updates)

News 原字段限定北京时间 03-14。[当次官方更新](https://www.anthropic.com/news/token-saving-updates)只为 Claude 3.7 Sonnet 的 Anthropic API 明示缓存 read 不占 ITPM、OTPM 不变；未说读取不收费、写缓存也免额或所有入口都一样。另一个改动是在设缓存断点后自动取此前可复用的最长前缀，官文明确这条也用于 Vertex AI，不能迁移前一项的限速政策。官方现行[限速文档](https://platform.claude.com/docs/en/api/rate-limits#cache-aware-itpm)将未命中/写入与读取分别记账、read 仍可计费；仅用作术语交叉核对，不回填 2025 年的模型或平台矩阵。工具 beta 和编辑工具是另项，历史 release 概览不能单独定其首次开放日，不采宣传比例或厂商定点作服务质量证明。

现行 [Ch62 的入口预算](../../../../books/part-06-ai-infrastructure/62-gateway.md#llm-请求改变传统代理假设)把入口令牌预算与 engine 内存/SLO 判断分开，[Ch45](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#可复用前缀的-admission-与命中口径)分命中、传输及后缀处理，Ch70 分逻辑输入、缓存字段和费用。特定服务的分桶规则是可用 API 事实，不新定义通用网关或 KV 机制；仅报告。

### [MoE-Infinity v3](https://arxiv.org/html/2401.14361v3)

Replacement #583，独立深审通过。v2 已有按请求稀疏激活跟踪、预取和缓存；v2 §7 还说明 vLLM 不宜作该版当时的比较对象，v3 的新测试不倒填 v2。v3 Table 1 新给 DeepSeek-V2-Lite、单 A5000 24GB/PCIe4 的比较：相对表中 vLLM，平均 TPOT 485→155 ms、GPU idle 254→51 ms，同表 Tail 493→169 ms，不擅自把 Tail 命名为 P99。比较的是两个完整系统，非组件消融；§5.1 Fig.7 的 Mixtral 对部分 offload 基线相近。仅保新增对照。[Ch54](../../../../books/part-05-inference-system/54-gpu-memory.md#moe-expert-staging-可以消费时序与跨层激活相关性)已有预测预取、命中与实际等待分验、错搬挤出及按需回退；[Ch56](../../../../books/part-05-inference-system/56-inference-scheduling.md#expert-residency-controller-只能优化-placement不能重写-router)亦把路由与驻留拆开，单卡新数值仅报告，不再写入 Books。

### [ClassDiffusion v2](https://arxiv.org/html/2405.17532v2)

Replacement #613 指 v2，独立深审通过，不取默认页后来指向的 v3；v1 已有语义保留损失。本次只看新评价，尤其 App. H Table 3：SPL 权重 0.01→100，CLIP-T 0.299→0.301、DINO-I 0.677→0.661，不把文本方向微升视为主体相似度同向或最佳权重。§4 新列 TIFA；App. G 加 Prospect 对照；App. K 不保证细粒人脸迁移、组合类别的中心词仍须选择。[Ch24 现文](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#参考的来源提取时刻与注入消费者要一起保留)已在更强语义锚的支路明确文字 proxy 改善会损身份 proxy，v2 的权重对照仅报告，增强这一测量警示，不改默认。

### [Subobject-level Image Tokenization v3](https://arxiv.org/html/2402.14327v3)

原榜 Replacement #587 的当时链接为 v3；[Meta 卡](https://ai.meta.com/research/publications/subobject-level-image-tokenization/)日标 03-13 无时区，同族不重计。[v2 §2.1–3.4](https://arxiv.org/html/2402.14327v2#S2)已有 DirectSAM 单次边界预测与 SeqAE，但其 Phi-2/CLEVR 对照实际用 MobileSAMv2，不是 DirectSAM 的下游实证。v3 §3.2.3 用小型边界网络给出全图概率面，以阈值种子和 watershed 获得不重叠、全像素分区；全覆盖不是真实边界正确。§5.1 不再沿用 v2 的 SeqAE，用区域内像素特征池化承载内容，以归一化框和缩小的框内 mask 分开承载位置/形状。

§4 分割内在对照为 COCONut、ADE20K、PPP、PIN++ 和 SA-1B。Table 1（V100 32GB、30 CPU 核、多进程、每批 10），阈值 0.5 时 EPOC 17.1 FPS、GPU 9.0%，FastSAM 12.2 FPS；这只计 tokenizer 测量，CPU watershed 占大部分时间。§5 的 ImageNet-1K、ShareGPT4V、Pixmo-cap、CLEVR-cap 是下游训练比较，不是对 SAM 做同一组 VLM 试验；Fig.6 丢小区域与随机丢 patch 的策略不同。App. D 保细发丝/小字、区域内细节与最大 1.7B 下游模型限制；不推端到端服务吞吐。

与此前已比对的 Ch23 区域特征池化现文不同，新增的是先以边界图决定整图如何分区，再让同一分区分别承载内容、位置与形状，非额外查询/检测框覆盖。固定 patch、较细区域和原图回读仍成立。[原拟单段](../_sources/daily-20250315/BOOKS_HANDOFF.md#ch23整图分区与区域内容分责)已整合在 T-REN 与 codec 之间；独立复核确认实段与原拟文逐字相同，去掉实段及其空行后整章指纹与写前一致，两侧与 Slow-Fast 均未动。本日窄写权释放。

### [Faster Inference of LLMs using FP8 on the Intel Gaudi](https://arxiv.org/html/2503.09975v1)

New #165，独立标准复核通过。§2.4、§3.1–3.3 区分离线权重量化、线上激活转换和 calibration 阶段；Gaudi 的快速指数偏置路径要求两输入皆用硬件允许的 2 次幂 per-tensor scale，不可授给任意 per-channel。§4.1 Table 4 的 Mixtral-8x7B WikiText2 PPL：BF16 11.344、unit-scale 96.654、per-tensor 11.472，不能采用摘要的普遍低损失。§4.2.4 Table 5 的另一个 Llama 3.1 70B 单 Gaudi2 点，仅线性层 FP8，attention/LM head 不计为 FP8；prefill 2,048→16,384 时 MFU 77.6%→45.1%（分母为 865 TFLOPS 峰值）。Table 6 长序列及大 batch 有 OOM，单卡放入 70B 是容量选择，不是同卡 BF16 端到端速度对照。[Ch49 粒度与校准](../../../../books/part-05-inference-system/49-tensorrt-llm.md#粒度与校准决定谁共享同一份误差预算)已有执行路径、粒度和校准资格，报告只保硬件/任务条件与反侧。

### [DiT-Air](https://arxiv.org/html/2503.10618v1)

New #478，独立标准复核通过。§3.3 的单流拼接、共享 AdaLN 和 Lite 中共享 QKVO 或整个 block 是不同选择。§4.2 Table 2 的 MMDiT/B 在共享 AdaLN 后 902M→631M 参数、val loss 同为 0.422、FID 14.7→15.0；此表只比较调制共享，不证明单流因果。§4.3 Figs.5–6 在 S 级单流的 val loss 较高，到 XXL 差距缩小；模型尺寸只计扩散主干，VAE/文本编码器不在分母。§4.4 Table 3 的 DiT-Air/B→full-share，321M→49M，FID 16.0→14.8 但 GenEval 70.4→58.4；保参数内存、重复层计算、任务和后训练分别计费。仅报告这些工作点，不把 Ch24 的条件读取改成单流优先，不借后来 v2 或 §6 含后训练结果作架构消融。

### [Compute Optimal Scaling of Skills: Knowledge vs Reasoning](https://arxiv.org/html/2503.10061v1)

New #202，独立深入复核通过。[§§4.1–4.3](https://arxiv.org/html/2503.10061v1#S4)在固定训练 FLOPs 的模型族上分别按知识 QA 和代码任务损失拟合最优参数量；在本文工作点上，知识 QA 较偏向参数容量、代码较偏向数据。§4.3.2 Fig.6 分开两种偏移：(a) 用 The Stack 验证集作参照，部分训练配比下不同验证集拟合的最优参数量偏近 50%；(c) 固定 canonical 训练配比，最小 compute 的不同验证集相差超过 30%，最大的三个 compute 点仍超过 10%。检验的是拟合选点，不是参数误差直接转成相同幅度的能力差。Fig.5 的代码:知识约 2.1:1 是最低 `6×10^18` FLOPs 下 hypothesis split 两种拟合最优参数规模的交点；App. G 的 held-out 交点约为 2.7:1。两者均非两项损失同时最低，更不是固定混合率建议。

§7 的配比消融和部分应用分析只覆盖最低算量，App. I 的 SWE-Bench Oracle 部分选点越出采样参数范围，未计入主平均。代码是此论文的推理代理，不代表全部推理任务。[Ch7「Loss 曲线不能直接推出具体能力」](../../../../books/part-01-worldview/07-scaling-law.md#loss-曲线不能直接推出具体能力)要求同 checkpoint 固定验证人口及任务 scorer，邻节「数据质量改变“D”的含义」另管训练混合。仅报告错用验证集时的选点幅度，保原局部算量 sweep、目标切片和外推复核，不新增 Books 段。

### [SPPO: Efficient Long-sequence LLM Training via Adaptive Sequence Pipeline Parallel Offloading](https://arxiv.org/html/2503.10377v1)

New #363，独立深入复核通过。[§§4–7](https://arxiv.org/html/2503.10377v1#S4)把一个长训练序列切成子序列；后部的因果 attention 要读前缀，不能把子序列当彼此独立的 micro-batch。§5 将前缀 K/V 留在 GPU，其余激活按子序列部分搬到 host，搬运量受相邻计算能覆盖的 D2H 时间以及反向回取约束；若上轮还没搬完，当前激活和搬运缓冲会同时占 HBM。§6 不把额外序列并行贯穿稳态，在较少子序列带来大 bubble 的情况下，只在首尾空档附近再切并行，另计通信。

§7 Table 4/Fig.10 的 Ampere 80GB 集群上，32 GPU/GPT-7B 相同并行策略的可比点比 Megatron 快 1.13–1.29×；其超过 896K 后的 OOM 是容量反侧，不计成速度倍率。Fig.11(a) 的 GPT-13B/512K 全卸载相对不卸载只有 0.91×；并不是搬运总能被覆盖。摘要/导言的 4M 上限口径不等于 §7 Table 4 列出的比较，也不据吞吐或 Fig.1 的总 token 口径作完整训练收敛结论。[Ch38「分块、保存与重算怎样共同选择」](../../../../books/part-04-training-system/38-pipeline-parallel.md#分块保存与重算怎样共同选择)及紧邻重排段已有生命周期、搬运截止及链路竞争；本例保留为报告内可选受测工作点，链路不足或短序列仍保原重算/不卸载分支。

### [SANA-Sprint: One-Step Diffusion with Continuous-Time Consistency Distillation](https://arxiv.org/html/2503.09641v1)

New #20；[窗内项目快照](https://web.archive.org/web/20250314023312id_/https://nvlabs.github.io/Sana/Sprint/)已经有同核机制和对照，与 arXiv 合记，独立标准复核通过。[v1 §§3.1–3.3、§4.3](https://arxiv.org/html/2503.09641v1#S3)重参数化 flow teacher 的时刻、输入及速度，不为这一步重训 teacher；这不免除模型制备或 student 蒸馏。Table 3 的两步消融，纯 sCM、纯 LADD、联合的 FID 为 8.93、12.20、8.11。Table 2 独立比较给 0.6B 同模型 4→1 步：单 A100 BF16、batch=1 时延 0.32→0.21 s，同表 FID 6.48→7.04、GenEval 0.76→0.72；吞吐另按 batch=10，不能将导言中单 Transformer 或另一 GPU 的倍率代作整表。保留多步质量档及真实时延回归，[Ch24「并行与少步生成必须声明依赖、轨迹和状态边界」](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#并行与少步生成必须声明依赖轨迹和状态边界)不增配方段。

### [Autoregressive Image Generation with Randomized Parallel Decoding](https://arxiv.org/html/2503.10568v1)

New #454，独立深入复核通过。[v1 §3.2、App. C Alg. 1–2](https://arxiv.org/html/2503.10568v1#S3)：训练将内容及位置一同置换后按该顺序 teacher forcing；每个目标的 query 来自固定 MASK embedding 加其二维 RoPE，guide 不写成内容 K/V。推理可让几个 query 同时读之前已生成 token 的缓存；本轮样本供下一轮编码消费，不能在本轮相互作为条件。这是把组内依赖近似掉，不是全串行最新条件下的等分布重排。普通 causal 层与 guided 层间的 K/V 共享是另外的执行选择，不能把它的全部性能差归于组长。

§4.5 Table 6 的 ImageNet-1K 256²、A800-80GB/BF16/batch 64，XL 固定 CFG=6 时 256→64 步，吞吐 10.52→38.64 it/s，FID 2.07→2.10，显存 4.49→4.50 GB；32 步另换了 CFG，不纳入这组固定比较。Table 5 的去共享 K/V 配置有小幅质量改善、速度与显存反退，但对照行还变参数量，不单归因于 K/V 开关；§5 未测文本生成图像。[Ch24「从一个位置改为一组位置」](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#从一个位置改为一组位置谁来承担组内依赖)已有位置 query 和同轮不回读实际样本的近似；本例保离散实现及受测对照，不另立机制，保逐位置模式及缩组回退。

### [HybridVLA](https://arxiv.org/html/2503.10631v1)

New #490，独立标准复核通过。[v1 §§3.2–3.3、§4.1–4.3](https://arxiv.org/html/2503.10631v1#S3)在同一 VLM 的训练序列内嵌入带噪连续动作并同时监督离散 AR；部署融合模式仅在 AR 动作 token 平均置信度高于阈值时对两候选取平均，否则只取扩散。Table 2 的十项 RLBench、7B/4090D BF16 对照，扩散单路→融合均值 0.66→0.74、推理 9.4→6.1 Hz，但 Wine at rack 从 0.70 降到 0.50；Table 4 真机每任务 20 rollouts 只测扩散路径，不验证融合。信心不是校准后的安全概率，推理频率不是传感至执行 deadline。[Ch26「Action Chunk 是控制闭环的时间契约」](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#action-chunk-是控制闭环的时间契约)已有 provisional trajectory 与独立控制器；这里只报告两候选受测取舍，不新增部署默认或安全结论。

### [Exploiting Edited Large Language Models as General Scientific Optimizers](https://arxiv.org/html/2503.09620v1)

Cross #500，[DOI](https://api.datacite.org/dois/10.48550/arXiv.2503.09620) 于窗内完成登记，不把 03-08 提交日作首公开。[v1 §4.1–4.4、§5 Table 2](https://arxiv.org/html/2503.09620v1#S4)在外部模拟器评估候选后，让同次搜索的后续模型读取经权重编辑留存的反馈；模拟结果仍来自外部评价器，写权重不能把反馈推广为通用事实。Llama 3 8B 的线性方程回归，去编辑→完整方法，找到最优解的优化步数 `33.7 ± 10.1 → 5.1 ± 1.0`。App. F 的停止条件是正确解、连续无改善判停或总迭代上限；App. I 引用的 Table 10 则是另一项 TSP 的单 A100 80GB、每样本平均时延，同底座 vanilla `21.9 s`、完整方法 `28.9 s`。步数、时延及是否找到可行解分开，不能合称净加速，且需权重访问。

[Ch80「从修改当前答案到修改参数与程序」](../../../../books/part-07-agent/80-reflection.md#从修改当前答案到修改参数与程序)已把 episode 内参数写入、旧能力回归及 reset/rollback 与纯语言反馈分开。此论文不验证跨任务共享修改后的权重、失败回滚或同质量总成本；接口收益仅报告，权重不可写或任务反馈不足时保原外部可追溯状态与独立判分。独立标准复核通过。

### [Accelerating Diffusion Sampling via Exploiting Local Transition Coherence](https://arxiv.org/pdf/2503.09675v1)

New #41，独立标准复核通过。[精确 v1](https://arxiv.org/pdf/2503.09675v1) §§3.1–3.3、Alg. 1–2：对同一轨迹上相邻 latent 增量的方向相似性做局部近似。在设置的区间和周期内，用上一步增量乘时间缩放与预先估计的系数来代替一次完整求值，不等复用模型内部特征或在线逐跳验真实误差。Alg. 1 的时间缩放行写 `r`，式 (6) 与 Alg. 2 写 `t`，不据此补成可复制实现。§4.1 一般速度倍率按求值步数；Table 1 另列 SD v2/DDIM 的 DeepCache→加 LTC 的 10→8 步档，表中耗时 264→208 ms、ImageReward −0.2246→−0.2739。主 Table 1 将 10/20 步档的跳步条件写作 `t mod r = r−3`，附 Table 6 同组数值却写 `t mod r = r−1`；仅用耗时和质量实列，不据冲突的条件列还原执行。§5 明示极少步时相关性减弱，超参须随生成过程调；不采摘要实时项。[Ch24「同一路径上的目标、条件与数值修正」](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#同一路径上的目标条件与数值修正)已有历史外推、真实求值及误差费用分账；仅留本例的叠用对照，保校准成本、较短跳步或全求值。

### [Attention Reveals More Than Tokens: Training-Free Long-Context Reasoning with Attention-guided Retrieval](https://arxiv.org/html/2503.09819v1)

New #91，独立标准复核通过。[v1 §4 Alg. 1–2、§5 Tables 1–2](https://arxiv.org/html/2503.09819v1#S4)把当前分析 token 对旧上下文的多层 attention 聚合到标点切片，先剔除跨分析 token 高命中频率的片段（潜在 attention sinks），再按剩余片段的聚合 attention 排序，取原片段放回上下文来答题；KL 变体在完整和仅问题条件下比较同一分析位置的词分布来选查询位置。它不是外部索引，也不能用 attention 分数替代因果或事实证据。Table 2 单 A100 的 Llama-3.2-3B/Deduction，总分 CoT 47、用随机词取证 65、全部 CoT token 74、KL 选 CoT token 79；随机查询也改善，不能把全部增量归于分析语义。Table 1 的 Qwen2.5-3B/HotpotQA 则 CoT 59、Attrieval 56，保多头读数、两种条件执行及再答的开销。[Ch76 候选与事实分账](../../../../books/part-07-agent/76-rag.md#廉价语义过滤只缩小候选不认证事实)已承载验证边界；本例仅报告不需外部索引的局部取证与失败条件。

### [Inter-environmental world modeling for continuous and compositional dynamics](https://arxiv.org/html/2503.09911v1)

New #137，独立标准复核通过。[v1 §§3.1–3.3/4.3、§6 Tables 1–3](https://arxiv.org/html/2503.09911v1#S3)从视频帧对反推对象槽中的共享旋转/缩放参数，用受限可组合算子推进槽；映射外部指定动作到这些参数的适配器另用动作标签。ProcGen out-of-play Table 1 未见环境的 ActionACC 是监督线性读出的 `8.30 → 14.62`（Genie→WLA），不等无标签控制成功率；Table 3 的 1X Android 记录比较中 PSNR 21.16→20.82，动作相对于随机的 Δt PSNR 0.78→1.13，帧保真和动作敏感性并不同向。§7 的随机性未建模，录像预测不是真机闭环。[Ch25 有界 latent action](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md#latent-action-可以压缩想象但不能替代物理细节)已有表示与可验证观察分责；仅报告该代数族和适配条件，不批准任意动力学或真实控制。

### [Collaborative Speculative Inference for Efficient LLM Inference Serving](https://arxiv.org/html/2503.10325v1)

New #339，独立标准复核通过。[v1 §4 Alg. 1、Fig. 5、§6](https://arxiv.org/html/2503.10325v1#S4)区分任务到 drafter 的路由、逐位共享置信选出的草稿结果、树上的 target 验证；被挑中的 token 可影响下一轮草稿但不取得真实提交权。§6.1–6.2 的实物是异构消费 GPU 与四张 A100-80GB，消费 GPU 节点间 100 Mbps，集群到验证服务器为 10 Gbps/sub-ms；固定 256 输入、128 输出，draft 与 verification 均 greedy。离线 LLaMA 配对相对各工作点最强基线，平均端到端时延（`ms/token`）下降 17.9–27.1%；这是整套配置的平均每 token 开销，不是请求尾延迟，也没有隔离额外 drafter 资源、网络和调度。§6.4 正文把数列称为吞吐，邻图标题却标 acceptance ratio，不采用其倍率作消融结论；不由 greedy 实测认证随机采样精确性。[Ch48 多 drafter 共享树](../../../../books/part-05-inference-system/48-speculative-decoding.md#多个-drafter-可以非破坏地嫁接到共享-speculation-tree)已有提议与提交、切换和驻留费用。本例仅报告跨节点候选交付的受测边界，不默认启用融合。

### [TokenCarve: Information-Preserving Visual Token Compression in Multimodal Large Language Models](https://arxiv.org/html/2503.10501v1)

New #421，独立标准复核通过。[v1 §3.3、§4.6 Table 4](https://arxiv.org/html/2503.10501v1#S3)在预填第二与第三语言层之间，把第二层视觉 attention 输出的奇异分量贡献与 attention score 联合排序；先剪选，再把部分低分项按相似度并到高分项。秩是代理，不等原图支持或答案保留。单 V100 32GB 用 `torch.profiler` 对 100 条 TextVQA 样本计时，576→128 项的平均耗时为 1.124→0.911 s，64 项为 0.845 s。Table 4 另列 KV 占基线 36%／26.9%、准确率 58.1／57.0（576 项为 58.2）；准确率与 Table 1 的 TextVQA 值一致，原文未明说这三项准确率也在计时的 100 条上重测。§5 保留原位置 ID 的 RoPE 仍付计算，不能把 token 或 KV 比例代作整请求时延。[Ch23 固定预算](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#固定预算要先分配信息责任再选择具体-token)已有前层费用、位置与选合分责；只报告局部测量及精度反侧，细节任务保持原 token 或回读。

## 5. 缺口与下一步

- 无未完成的可执行工作。已核准[原榜主题与分层抽检停点](../_sources/daily-20250315/DISCOVERY.md#分层筛选与整日复核交接)，不扩到 887 项逐项审阅。
- 本窗终态保留项 不用于正面证据、Books 或无遗漏断言；按下列证据定点重开。
- **#325 VisualPRM 首公开归属**：[原榜和 DOI](../_sources/daily-20250315/INDEPENDENT_FINAL_ITEMS.md)支持当日 arXiv 公开，[项目档](../_sources/daily-20250315/DISCOVERY.md#原榜两项的早公开边界)只证明北京 03-14 10:32 已可读。回记 03-13 无时区且与历史页机器字段冲突；空初始化树不证早发。不入候选、不记来源零命中。只凭可定位北京日界的项目部署快照、原始团队公告，或能确证更早公开的独立同核正文重开；受限路径不重试。
- **机构入口限制**：[来源停点](../_sources/daily-20250315/INSTITUTIONS.md#整日来源停点)列出各自重开条件：Google Research Publications 需覆盖 03-14 的日期级目录、分页原档或可定位该日的官方具名正文；Z.ai 需窗口 Research 目录或具名日级技术原件；ERNIE 需窗内历史技术目录或官方日级报告；MiniMax 需 3 月官方技术目录或本窗具名技术正文。混元为用户停查，未访问、无重试，仅用户解除后才重开。

## 6. 复核

复核者：[主协调 Codex（非作者，整日验收）](../_sources/daily-20250315/INDEPENDENT_DAY.md)。

结论：通过

核对实际日界及原件、可查来源与保留项、分层排除、22 项候选的证据及 Books 处置、三处已写与写后回执。V3 通过；不扩大已查范围。
