# Daily Research — 2024-01-03

**规范：** V3
**窗口：** 2024-01-02 ～ 2024-01-02
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-03T18:12:02+08:00

## 1. 结论

本窗最值得复核的是两条资源分配边界：跨训练作业复配要给健康作业的停顿计账；单推理 worker 要区分客户回流时的虚拟计数校准与持续积压段的服务差。两条都不是吞吐或时延保证。评测方面，答案跨度、提示模板和判分器是三个独立误差来源，不能用一个总分替代。Books 未修改，Ch36/Ch56 有两条待独立写前判断。

arXiv CS 原榜见 305 New、55 Cross、223 Replace，共 583 个唯一身份，不是候选数。40 个候选家族经独立复核（25 标准、15 深入，含 11 个不重评分的重要修订）。两个长期问题写入 Books 并通过写后复核：训练重配要给受影响的健康作业计停顿成本；推理公平要区分回流客户和一直等待的客户。机构档案与更早同家族版本的不确定性单列 §5，不按零命中处理。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [News RSS](https://openai.com/news/rss.xml) 1441 个日期项转 BJT，本窗 0；近邻为 12-14 和 01-04。Research 近窗 CDX 空，旧 /blog 回放早于窗起。 | 受阻 | RSS 已查；当日 Research 页未恢复，不推当天无旧 RSS 未载条目。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research) 与 News 的近窗 CDX 空；12-19 公告的 01-02 生效项是 Bedrock 商用条款，01-14 研究正文窗外。 | 受阻 | 当日机构技术清单缺原件。 |
| SRC-GOOGLE-AI | [Google Research 一月归档](https://research.google/blog/2024/01/)最早 01-08；[DeepMind p7](https://deepmind.google/research/publications/page/7/)到 12-10，同页跨 01-04 与 12-25。补核 [Research Pubs 2024](https://research.google/pubs/?category=2024)，该表为年度出版目录、不提供日级首公开边界。 | 受阻 | 前两份可见归档无本窗条目；Research Pubs 需可定日的同期列表或具名原稿。 |
| SRC-META-AI | [本窗 Research 回放](https://web.archive.org/web/20240102021602id_/https://ai.meta.com/research/)六个精选项，Engineering 月刊三项最早 01-11。 | 受阻 | Research 页面是精选，不是当天 FAIR 的完整技术目录。 |
| SRC-QWEN | [博客末页 p9](https://qwenlm.github.io/page/9/)跨 01-23 与 2022；Qwen/Qwen-VL 精确日 main 历史均无匹配。 | 已检查 | 不扩成所有分支、模型和站外工件。 |
| SRC-DEEPSEEK | LLM/Coder 主仓 01-02 main 过滤结果均为空，技术报告提交在窗后；当前 [Transparency 入口](https://deepseek.com/en/transparency/)可见版本表不证明本窗原始目录。 | 受阻 | 主线切片完成；需当时的官方发布目录或具名技术原件。 |
| SRC-MOONSHOT | [平台 Changelog](https://platform.kimi.com/blog/posts/changelog) 最早 04-30；官方回顾的开放平台公测 01-31；近窗官网 CDX 空。 | 受阻 | 未恢复早期 Kimi 研究原目录。 |
| SRC-TENCENT-HUNYUAN | 用户暂停，未访问。 | 受阻 | 仅按明确授权或获得可处理的原件后重开。 |
| SRC-ZAI | [Research 页 2](https://www.zhipuai.cn/zh/research?page=2)止于所见最早 2025-12、明确无后页；ChatGLM3 main 的当期日期过滤空且无后页。 | 受阻 | 主线切片完成；需当窗官方研究目录或具名原稿。 |
| SRC-BYTEDANCE-SEED | [2024 论文目录](https://seed.bytedance.com/en/public_papers)三页 47 个唯一可见实体，最早 01-19；博客两 locale 各 2 项至结束。[方舟原始公告](../_sources/daily-20240103/CONTINUATION.md#seed-方舟模型公告定点恢复)在 01-02 标 Skylark2-pro-character-4k v1.0 新发布。 | 受阻 | 论文 API total=52 不等可见 47；公告确有发布但无 v1.0 技术增量，不计研究入选。 |
| SRC-BAIDU-ERNIE | [技术博客](https://ernie.baidu.com/blog/zh/) 近窗 CDX 空，ERNIE main 日期过滤无匹配。 | 受阻 | 本窗历史研究目录未恢复，不以当前仓排除同时期发布。 |
| SRC-XIAOMI-MIMO | [官方披露](https://ir.mi.com/static-files/ad8fe815-6b9f-4ee5-bd3c-5a83c1c76f9a#page=3) 的 MiMo 首个开源推理模型发布于 2025-04。 | 不适用 | 该注册模型来源尚未存在。 |
| SRC-MINIMAX | [当前中文技术入口](https://www.minimax.cn/blog)至 2025-01-15，历史近窗多个原址 CDX 空，早期中文 p9/p10 重取超时。 | 受阻 | 需要当时公告/技术稿，不能由近期目录认定零。 |
| SRC-ARXIV | [原榜](https://web.archive.org/web/20240102050212id_/https://arxiv.org/list/cs/new) 三栏 305/55/223 至末项；前 02:02:37Z 仍为昨日，02:17:37Z 首个已读同窗榜与 05:02/15:48 有序 ID 一致；按[主题与实质修订](../_sources/daily-20240103/CONTINUATION.md#直接原榜与主题边界)筛。 | 已检查 | 非学科全文队列；两条 [Replace 更早公开版本](../_sources/daily-20240103/CONTINUATION.md#具名版本归属保留)单独隔离，不作当日正面证据。 |

各机构的确定参数、页边界和恢复路径见[当日续核](../_sources/daily-20240103/CONTINUATION.md#机构与目录)。已查 2023 三个工作坊确切原文用于去重，不把早期发布列作本日期的按需批次。未扫描每周组。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Unicron v1](https://arxiv.org/html/2401.00134v1) | 2024-01-02 | 跨作业重配计稳态收益和共同停顿机会成本；2+3+2=7 | 深入完成 | 整合：`TRAIN-DISTRIBUTED-TRAINING` [Ch36 Live Reconfiguration](../../../../books/part-04-training-system/36-distributed-training.md#live-reconfiguration-需要-target-world-与显式-commit)；[PRE](../_sources/daily-20240103/INDEPENDENT_BOOKS_PRE.md#unicronch36-有窄差额)、[POST](../_sources/daily-20240103/INDEPENDENT_BOOKS_POST.md) 均通过 |
| [VTC v1](https://arxiv.org/html/2401.00588v1) | 2024-01-02 | 定义回流校准与持续积压的加权服务差；2+2+3=7 | 深入完成 | 整合：`INFER-SCHEDULING` [Ch56 可消费的 SLO 预算](../../../../books/part-05-inference-system/56-inference-scheduling.md#从静态优先级到可消费的-slo-预算)；[PRE](../_sources/daily-20240103/INDEPENDENT_BOOKS_PRE.md#vtcch56-有窄差额)、[POST](../_sources/daily-20240103/INDEPENDENT_BOOKS_POST.md) 均通过 |
| [RAGTruth v1](https://arxiv.org/html/2401.00396v1) | 2024-01-02 | 分开响应检出与无支持跨度定位；2+2+2=6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [按阶段归因](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#rag-端到端评估必须保留阶段级归因) |
| [E5-Mistral v1](https://arxiv.org/html/2401.00368v1) | 2024-01-02 | 纯合成与混入真实检索监督对照，非重复模型发布；2+2+2=6 | 标准完成 | 已有覆盖：`AGENT-RAG` [表示监督与事实分开](../../../../books/part-07-agent/76-rag.md#表示目标可以来自生成但生成文本不成为检索事实) |
| [HQ-VAE v1](https://arxiv.org/html/2401.00365v1) | 2024-01-02 | 分层码本利用率要与重建和残差配置分别验；2+2+2=6 | 标准完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION` [码本利用率](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#码本利用率参数化与索引变更) |
| [SODE 防御评估 v1](https://arxiv.org/abs/2401.00287v1) | 2024-01-02 | 正常拒答与安全失误分别计量；2+1+2=5，按安全证据加深 | 深入完成 | 仅报告 |
| [Corr2Cause v2](https://arxiv.org/html/2306.05836v2) | 2024-01-02 | 去等价重复并改变选择与测试人口；重要修订，不重复评分 | 深入完成 | 仅报告 |
| [中英代码切换 ASR v1](https://arxiv.org/html/2401.00273v1) | 2024-01-02 | 把句中切换错转写与翻译任务分开验；2+1+2=5 | 标准完成 | 仅报告 |
| [DP Diffusion v3](https://arxiv.org/html/2210.09929v3) | 2024-01-02 | 修正 v-pred 的 skip/output 参数化；重要修订，不重复评分 | 深入完成 | 仅报告 |
| [Lightening-Transformer v3](https://arxiv.org/pdf/2305.19533v3) | 2024-01-02 | 限定模拟 dot product 对波长色散的稳健范围；重要修订，不重复评分 | 深入完成 | 仅报告 |
| [Polish Ratio v2](https://arxiv.org/pdf/2307.11380v2) | 2024-01-02 | 增加重训后的跨语言/生成模型防御诊断；重要修订，不重复评分 | 深入完成 | 仅报告 |
| [Data Conversion Bottleneck v4](https://arxiv.org/pdf/2308.01719v4) | 2024-01-02 | 把级间数字非线性和重复转换计入光 Transformer；重要修订，不重复评分 | 深入完成 | 仅报告 |
| [Q-Bench v3](https://arxiv.org/pdf/2309.14181v3) | 2024-01-02 | 比较读出词对感知质量排序的影响；重要修订，不重复评分 | 深入完成 | 仅报告 |
| [VL Instruction Tuning Dataset v2](https://arxiv.org/pdf/2310.06594v2) | 2024-01-02 | 用留出数据直接检验数据选择分数的反序；重要修订，不重复评分 | 深入完成 | 仅报告 |
| [Split-and-Denoise v2](https://arxiv.org/pdf/2310.09130v2) | 2024-01-02 | 追加防御设置的客户端成本和任务效用对照；重要修订，不重复评分 | 深入完成 | 仅报告 |
| [GLaMM v2](https://arxiv.org/pdf/2311.03356v2) | 2024-01-02 | 分离人工 grounding 监督的局部作用；重要修订，不重复评分 | 深入完成 | 仅报告 |
| [Diffusion Model with Perceptual Loss v1](https://arxiv.org/pdf/2401.00110v1) | 2024-01-02 | 以冻结内部感知特征重定训练损失，在采样代价固定时单独比较；2+1+2=5 | 标准完成 | 仅报告 |
| [Dense Retrieval with Contrastive Confidence Regularization v1](https://arxiv.org/pdf/2401.00165v1) | 2024-01-02 | 负例置信度在样本选择和目标梯度生效的位置不同；2+2+2=6 | 标准完成 | 仅报告 |
| [Dynamic Token Morphing v1](https://arxiv.org/pdf/2401.00254v1) | 2024-01-02 | 只改掩码训练的监督单位，不把聚合当部署剪枝；2+1+2=5 | 标准完成 | 仅报告 |
| [BatchEval v1](https://arxiv.org/pdf/2401.00437v1) | 2024-01-02 | 同批样本组成改变 judge 与人类相关性而不只省调用；2+2+2=6 | 标准完成 | 仅报告 |
| [Multi-Prompt LLM Evaluation v1](https://arxiv.org/pdf/2401.00595v1) | 2024-01-02 | 模板等价不代表排序等价，选型按提示控制权分口径；2+2+2=6 | 标准完成 | 仅报告 |
| [CoDI-Eval v1](https://arxiv.org/pdf/2401.00690v1) | 2024-01-02 | 约束成功率与示例复用度要分别看；2+1+2=5 | 标准完成 | 仅报告 |
| [EERCF v1](https://arxiv.org/pdf/2401.00701v1) | 2024-01-02 | 将全库粗召回与候选内细重排分别核质量和计算；2+2+2=6 | 标准完成 | 仅报告 |
| [ToolEyes v1](https://arxiv.org/pdf/2401.00741v1) | 2024-01-02 | 把工具学习分阶段测，不让任务回报替代调用判断；2+2+2=6 | 标准完成 | 仅报告 |
| [Astraios v1](https://arxiv.org/pdf/2401.00788v1) | 2024-01-02 | 固定模型家族与任务口径后，扩规模与微调子集不共用一条排序；2+2+2=6 | 标准完成 | 仅报告 |
| [Retrieval-Augmented Egocentric Video Captioning v1](https://arxiv.org/pdf/2401.00789v1) | 2024-01-02 | 拆跨视角配对监督和文字清理的正、反收益；2+2+2=6 | 标准完成 | 仅报告 |
| [SecFormer v1](https://arxiv.org/pdf/2401.00793v1) | 2024-01-02 | 保密推理要同时核非线性近似质量、通信和延迟；2+2+2=6，按安全约束加深 | 深入完成 | 仅报告 |
| [CosMo v1](https://arxiv.org/pdf/2401.00849v1) | 2024-01-02 | 混合交错数据的收益按能力切片和训练成本分别报告；2+2+2=6 | 标准完成 | 仅报告 |
| [TCVE v2](https://arxiv.org/html/2308.09091v2) | 2024-01-02 | 时空连接单元的两个操作对一致性与文字对齐影响不同；重要修订，不重复评分 | 深入完成 | 仅报告 |
| [w2v-SELD v2](https://arxiv.org/html/2312.06907v2) | 2024-01-02 | 更正冻结语音初始化的一行定位指标；重要修订，不重复评分 | 深入完成 | 仅报告 |
| [An Empirical Study of Scaling Law for OCR v1](https://arxiv.org/pdf/2401.00028v1) | 2024-01-02 | 模型规模与训练合成数据规模产生不同收益曲线；2+1+2=5 | 标准完成 | 仅报告 |
| [LLM-ASSIST v1](https://arxiv.org/pdf/2401.00125v1) | 2024-01-02 | 把模型的选择建议留在传统可执行规划的约束内；2+2+2=6 | 标准完成 | 仅报告 |
| [Is Knowledge All LLMs Needed for Causal Reasoning? v1](https://arxiv.org/pdf/2401.00139v1) | 2024-01-02 | 将变量语义和样本数据作为不同的评价干预；2+1+2=5 | 标准完成 | 仅报告 |
| [ReasoningLM v1](https://arxiv.org/pdf/2401.00158v1) | 2024-01-02 | 对结构注意力和图适配训练分做消融；2+2+2=6 | 标准完成 | 仅报告 |
| [Boosting LLM for Speech Synthesis v1](https://arxiv.org/pdf/2401.00246v1) | 2024-01-02 | 辨别文本表示增强与承担声学解码的能力边界；2+2+2=6 | 标准完成 | 仅报告 |
| [COMMA v1](https://arxiv.org/pdf/2401.00268v1) | 2024-01-02 | 联动模态提示和保留基座空间的约束需分别验；2+1+2=5 | 标准完成 | 仅报告 |
| [EMAGE v1](https://arxiv.org/pdf/2401.00374v1) | 2024-01-02 | 部分时空提示改运动生成的控制接口，但指标并非同向；2+1+2=5 | 标准完成 | 仅报告 |
| [Analyzing Local Representations of Self-supervised Vision Transformers v1](https://arxiv.org/pdf/2401.00463v1) | 2024-01-02 | 删除高方差成分使 MAE 的局部近邻评价翻转明显；2+1+2=5 | 标准完成 | 仅报告 |
| [LogicAsker v1](https://arxiv.org/pdf/2401.00757v1) | 2024-01-02 | 用规则分层定位失败，再将有选择的二轮分母单列；2+1+2=5 | 标准完成 | 仅报告 |
| [FactChecker v1](https://arxiv.org/pdf/2401.00761v1) | 2024-01-02 | 给知识库事实题同时核问题有效性和判分器漏报；2+2+2=6 | 标准完成 | 仅报告 |

前八项经[首批独立准入](../_sources/daily-20240103/INDEPENDENT_FIRST.md)。独立证据复核进度见 [§5](#5-缺口与下一步)，早稿、排除及补充差分见[续核](../_sources/daily-20240103/CONTINUATION.md)。

## 4. 证据与知识整合

### [Unicron v1](https://arxiv.org/html/2401.00134v1)

§5.1 在共享 GPU 上给每个满足最低资源的作业按优先权加权有效 FLOP/s 计益，乘预计运行时间，再扣重新分配或故障触发作业原服务在过渡段的损失。因而也可以选择让健康作业保持不动，不以最快恢复单个作业为唯一目标。§6 的状态选择和迁移减少停顿，但仍受可恢复提交边界约束。§7.1 的 16×8 A800 80GB 平台、§7.4 的稳态 WAF 与 §7.5/Fig.11 的 128 GPU 多作业 trace 分开：常规 trace-a 衍生自日志并含恢复时长建模，压力 trace-b 是 20× 故障频度的泊松模拟；对只重配受影响作业的 Megatron 基线累计 WAF 为约 1.2×/1.9×，不是同调度策略实机端到端净加速或模型质量。Books 已整合：[Ch36 Live Reconfiguration](../../../../books/part-04-training-system/36-distributed-training.md#live-reconfiguration-需要-target-world-与显式-commit) 的 `SF-2024-ARXIV-2401-00134` 段（当前 L1499），在双 world 提交回退与 RNG 迁移之间补跨作业权重、预期持稳时间及健康作业停顿的机会成本，不重复 Ch35 恢复一致性。[PRE](../_sources/daily-20240103/INDEPENDENT_BOOKS_PRE.md#unicronch36-有窄差额)、[POST](../_sources/daily-20240103/INDEPENDENT_BOOKS_POST.md) 均已独立通过。

### [VTC v1](https://arxiv.org/html/2401.00588v1)

§4.1/Alg.2 的客户等待队列从空变非空时，把虚拟计数向上对齐当前待服务客户的最小值；若全队列本来为空，用上一次离开等待队列的客户作参照。输入在加入 batch 时扣入计数、输出按生成积累；连续积压段内不触发回流抬升。Thm.4.4 只对同一 worker 上整个区间持续在等待队列有请求的两个客户限制加权累计服务差，上界为 `2*max(w_p*L_input,w_q*M)`；`M` 是 running batch 可容单客户 token 上限，既非请求数也非时延。§5 的 A10G 24GB/7B 合成请求与 A100 80GB/13B KV 容量消融、Arena 轨迹改造负载分开；不从服务差推出 TTFT/TBT 或跨 worker 保证。Books 已整合：[Ch56 可消费的 SLO 预算](../../../../books/part-05-inference-system/56-inference-scheduling.md#从静态优先级到可消费的-slo-预算) 的 `SF-2024-ARXIV-2401-00588` 段（当前 L363），在 DLPM 与 Age/TBT 之间补客户回流计数的校准，并区分抬升、实际计费与持续积压服务差。[PRE](../_sources/daily-20240103/INDEPENDENT_BOOKS_PRE.md#vtcch56-有窄差额)、[POST](../_sources/daily-20240103/INDEPENDENT_BOOKS_POST.md) 均已独立通过。

### [RAGTruth v1](https://arxiv.org/html/2401.00396v1)

§3–4/Table 2 对给定参考标人工不支持跨度，2,973 个任务实例生成 17,838 条响应；data-to-text 中若去掉空字段误解释的特殊跨度，响应级比例从 69.2% 变 62.6%，不能把全部响应人口并成一个开放域事实性率。§5.2 的 450 个测试实例按三任务各 150 取；Tables 5/6 同 GPT-4-turbo 提示基线整体 F1 为 68.3（响应）和 32.7（跨度），不是同分母涨跌。参考是否真实和检测器能否找边界是不同验收。Ch66 已要求分开检索、归因与生成阶段，保留本地证据，不增加普遍检出结论。

### [E5-Mistral v1](https://arxiv.org/html/2401.00368v1)

[早期模型卡](https://huggingface.co/intfloat/e5-mistral-7b-instruct/raw/7e2aa4f340d9b42558fdf983a6194a2bbe98dbd4/README.md)已有权重、训练轮数线索和合成训练方向，不能重计发布。§3–4/Table 1 的纯合成、加 MS-MARCO、完整混合在英语 MTEB 56 项平均 63.1/64.5/66.6，15 项检索子集 46.9/52.2/56.9；同论文的 8×V100 是该评价编码成本，Table 1 截至 512 token，不是 32K 检索。完整训练合成与 13 公开数据集约 180 万样本；预算、任务配比与标签质量未独立分离。Ch76 已有表示监督来自生成不等于事实支持，本日只采用监督配方的局部对照。

### [HQ-VAE v1](https://arxiv.org/html/2401.00365v1)

§4–5 以变分目标和量化采样训练层级码本；§5.1/Table 1 在相同 nominal latent 设置的 ImageNet 256 中，VQ-VAE-2 与 SQ-VAE-2 的上层码本 perplexity 为 106.8 / 406.2，而 LPIPS 为 0.265 / 0.096，两指标分别报告。§5.2/Fig.3 的残差变体包含共享与独立码本、RQ reset 等对照，误差带为四次不同 seed；同 nominal 配置不保证相同有效码状态或下游压缩率。重建结果不代生成质量，也不证明没有层塌缩。Ch23 已有实际码本利用率不能由容量或单一重建指标倒推。

### [SODE 防御评估 v1](https://arxiv.org/abs/2401.00287v1)

只核精确 v1 §§2.2–2.3、§4 与附录 C Table 6 的防御分母。不把正常请求拒答和不安全输出率合成一个排名：在同一 7B 模型的两条汇总行，正常拒答从 0.38% 到 31.54%，另一分母下的安全失误率从 21.02% 到 11.24%。有限测试和自动判分不能给线上阈值、最优组合、独立真实安全保证或部署安全。仅报告：可采用的是验收需另列正常用户损失，Ch72 的权限与执行边界不被模型行为评测取代。未审、记录或复现攻击样例、绕过或操作配方。

### [Corr2Cause v2](https://arxiv.org/html/2306.05836v2)

同比 [v1](https://arxiv.org/html/2306.05836v1) 的 §3.7/Table 3 与 v2 Appendix D，去掉等价/对称模板并改 dev 跨 split 重复处理。总数 415,944→207,972 但 train/dev/test 411,452/2,246/2,246→205,734/1,076/1,162，不是三块分别折半。新的 dev 改变模型或提示选择人口，作者预期影响小不代重新选型；附录自然故事没有证明在新评估协议下的迁移。仅报告：是特定基准的版本纠错，Ch66 的分布、划分及评价对象边界不变，不重复评分。

### [中英代码切换 ASR v1](https://arxiv.org/html/2401.00273v1)

§3–4/Table 1 的无增强 SeamlessM4T v2/Whisper-large-v3，在 CSZS-correct 为 63.69/60.17 MER，在 NTUML2021 为 14.26/10.11；观察到转写把句内片段翻译成另一种语言。Table 2 的翻译 BLEU 不入同分母，SICL 从 10 个候选例取较好 5 个的结果不是未选择的一般效果。两个语料、语言提示和预训配置不同，不能推出自监督与弱监督普遍排序。仅报告：跨语言验收单设保留输入语言与句中切换切片，不能拿单语/翻译能力代签。

### [DP Diffusion v3](https://arxiv.org/html/2210.09929v3)

定点对照[旧 v2](https://arxiv.org/html/2210.09929v2)、[TMLR 2023 正式稿 Table 7](https://openreview.net/pdf/ab8d897c49f031f3b3b9dee586956ebd57315e15.pdf)和 v3 Appendix C/Table 7。v-pred 同一噪声参数下，旧 v2/TMLR 的网络输出缩放项为正，v3 改负；skip 分母也从不带根号改为带根号，input 变动只是排式。两版正文和实验没有相应新增，不能由纠错推新隐私保证或生成质量；这直接影响逐项移植该行，不影响采用既有一般隐私会计，故仅报告。

### [Lightening-Transformer v3](https://arxiv.org/pdf/2305.19533v3)

[v2](https://arxiv.org/pdf/2305.19533v2)已有光编码双操作数、DDot、三层缓存和波分色散建模；v3 §III-C/Fig. 3 将编码相位漂移与色散合入输出表达，分别讨论加性误差与乘性扰动。局部设计点的敏感度用途是限定所建模的波分工作范围，不是首次支持波分，更不是系统实机误差上界。设备模型、系统仿真与实机端到端不可互换。仅报告。

### [Polish Ratio v2](https://arxiv.org/pdf/2307.11380v2)

与[旧 v1](https://arxiv.org/pdf/2307.11380v1)相比，§4.6/Figs.6–7 增中文 1,232 对科学摘要重新拟合、以及换生成模型后按同一框架再评价。限定中文构造集上检测 98.24%，对照 DetectGPT 53.25%；换语言同换监督语料和分类底座，不是既有检测器零样本可迁移，亦非真实来源或个人责任证明。只报告检测误差与重新校准的边界，不提供规避或复现流程。

### [Data Conversion Bottleneck v4](https://arxiv.org/pdf/2308.01719v4)

[v3](https://arxiv.org/pdf/2308.01719v3) 的转换成本与原 Fourier/卷积案例仍在；v4 §3 添光 Transformer 的具体反例：数字非线性夹在光线性之间时，O/E、ADC、数字激活、DAC 和 E/O 每层再付，不能只按一次入口和出口分摊。相邻运算能否留在同一域决定转换次数；本节阈值是引用/建模，不是新的同平台延迟能耗实测。仅报告该案例，不为一般加速器成本模型另立 owner。

### [Q-Bench v3](https://arxiv.org/pdf/2309.14181v3)

[v2](https://arxiv.org/pdf/2309.14181v2)已有 softmax 读出。v3 Tables 10–11 同一 InstructBLIP-Flan-T5-XL 用 good/poor 对 high/low，在 KONiQ-10k 的 SRCC/PLCC 为 .288/.289 对 .334/.362；SPAQ 为 .581/.618 对 .582/.599，指标并非同向。前五的读出集成未改相对顺序，只在该选样下成立，也未隔离评分数据分布。仅报告具体评测口径，不能把单个读出模板的排序当模型能力。

### [VL Instruction Tuning Dataset v2](https://arxiv.org/pdf/2310.06594v2)

[v1](https://arxiv.org/pdf/2310.06594v1)已提出交叉微调评价和两种 refinement；v2 §4.4/Table 5 才直接比较三种 MQ 定义和留出 Eval600 排名，C1/C2 均仍有反序。Tables 4/6 的 Q-Former 与 SPLIT1/2 固定了待比较训练接口，却不能把 DQ/MQD 合成一个因果量或推广到任意新数据。仅报告该代理分数不能代替留出下游验证的实例。

### [Split-and-Denoise v2](https://arxiv.org/pdf/2310.09130v2)

[v1](https://arxiv.org/pdf/2310.09130v1)已有切分与本地去噪。v2 §4.4 的任务效用见 Tables 1–3，防御聚合 AUC 见 Tables 4–6；附录 Tables 9–11 是表示距离，Table 12 才是计算与通信成本。相对无扰动基线，强度、模型和任务均会改变效用；表示距离改善不等于所有任务或防御指标同向，更不能作为实际威胁保证。仅报告防御聚合结果，不采攻击或部署复现步骤。

### [GLaMM v2](https://arxiv.org/pdf/2311.03356v2)

[v1](https://arxiv.org/pdf/2311.03356v1)已含 GranD 与像素 grounding。v2 §5/Table 3 将移除 1,000 张人工标注的 GLaMM† 和同版全量比较：test CIDEr 37.9→43.5、AP50 27.2→29.2、mask recall 38.0→40.8；v1 的相应数值是 34.8/26.0/36.8，不可归到这一消融变量。局部支持这个 GranDf 配置保留人工监督，不给标注单位成本或替代率。仅报告。

### [Diffusion Model with Perceptual Loss v1](https://arxiv.org/pdf/2401.00110v1)

§3 将去噪训练目标改为冻结模型隐藏特征中的感知差异，而非在生成后再评分。MSCOCO-10K（Table 1）同 25 步 DDIM 无引导 MSE 对感知版本 FID 32.68→25.89；带 CFG 的比较给 24.41 但为 50 次模型前向，不能当等算力。Table 2 将特征层换到 decoder 时 FID 42.42，显示损失位置本身是制约。仅报告此目标与采样算力对照，不将其当通用 CFG 替代或质量保证。

### [Dense Retrieval with Contrastive Confidence Regularization v1](https://arxiv.org/pdf/2401.00165v1)

§4 的置信正则改变对比损失对不可靠负例的梯度；§5 的 passage sieve 改变喂入负例。Table 1 在 AR2 固定同 batch 与难负数，NQ R@5 77.9→79.2，TQ 78.2→78.7，MS-pas 的 R@1k 都为 98.6；Tables 2–4 分开筛选、难负数和 DPR 单用正则。这是代理筛选的局部召回结果，不是逐条证实原难负标签全错。仅报告训练比较，不能用分数直接删除线上候选。

### [Dynamic Token Morphing v1](https://arxiv.org/pdf/2401.00254v1)

§3 在掩码建模中按相似目标组织 token 组，重新定义要恢复的监督单位。Table 1 比较由 patch 预测聚合的零样本图像分类 26.5→30.8，以及 ImageNet-1K 线性探测 73.2→77.6；前者不是 patch 级准确率。Table 3 的 MAE+CLIP 82.6→83.2、BEiT v2 84.2→84.4 则是微调准确率。只验证训练监督的尺度，不作部署 token 裁剪或推理 FLOPs 结论；仅报告。

### [BatchEval v1](https://arxiv.org/pdf/2401.00437v1)

§3 将多个样本放同一个 judge 上下文以便比较，再读出个体分；不仅缩每样本公共提示开销，同批相似度和预排序会改判断。Topical-Chat Table 1 的默认/同质组平均 Spearman .759/.656、成本 .0529/.0537 美元每项；复现 G-Eval 为 .641/.0614。关联不是校准后的绝对质量，价格和比较只限该 API/协议，其他任务用 Tables 2–4 分看。仅报告评审批次组成这一混杂因素，不作任务通用结论。

### [Multi-Prompt LLM Evaluation v1](https://arxiv.org/pdf/2401.00595v1)

§3–4 生成并过滤同任务改述，按任务用 Kendall W 核跨模板相对名次，Table 3 有从轻微到中等的一组；§4 的人写模板补核与 Appendix/Table 13 不是对所有任务的全交叉实验。§5 区分操作者能选提示与需要鲁棒服务的指标，不能用逐样本最好提示模拟部署；BBH 只取部分模型并加输出格式示例。仅报告本批排序证据，不把绝对分差归于模型架构。

### [CoDI-Eval v1](https://arxiv.org/pdf/2401.00690v1)

§3 按情感、主题、多属性、长度、关键词等构造可核约束，§5 将满足率与生成多样性分开。Table 3 的 GPT-3.5-0613 平均 zero/few-shot 为 80.50/79.33，长度 55 与主题 95.1 是不同切片；Table 6 的规则/模型与人工一致性是核对，不使代理消除分布偏误。只在该评价协议下反证“加示例就更可控”；仅报告。

### [EERCF v1](https://arxiv.org/pdf/2401.00701v1)

先用压缩全局特征扫候选，再在 top-k 做细粒度重排；Tables 3–5 拆细粒度和训练约束，Appendix/Table 6 分全库与候选计算。MSRVTT-1K 及 ViT-B/16 下，Table 1 无星 EERCF/DRL 的 t2v R@1 是 49.9/50.2，作者相似度 FLOPs 指标 .8k/220.4k；不是等召回也不是实测端到端延迟，不与加 DSL/Q-Norm 的行混用。仅报告视听案例；粗召回漏掉者不能靠后级恢复。

### [ToolEyes v1](https://arxiv.org/pdf/2401.00741v1)

§2/Table 1 的 7 场景、568 工具及 382 查询界定覆盖面，§2.4/§3 分格式、意图、规划、工具选择与答案组织。Table 5 同一评估中的 Vicuna 7B→13B：工具真实存在分数 63.49→51.86，匹配分数 89.32→93.14，两个分母不可互相代签。论文增量是阶段评价和结果，不是重复 01-01 公开工具工件；见[原工件差分](../_sources/daily-20240103/CONTINUATION.md#直接验证的同家族去重)。工具状态、样本和 grader 限制结果，不能移植为一般执行保证；仅报告、不运行工具。

### [Astraios v1](https://arxiv.org/pdf/2401.00788v1)

§2/Table 1 用 StarCoderBase 四规模比较全量与不同参数子集；7B 的 LoRA/P-Tuning 可训练参数约为 12.47M/50.47M。§4/Table 3 的同尺寸 Python 代码生成 Pass@1 为 32.01/29.39；21.74 是 LoRA 的代码修复列，不混报。按规模和训练步数绘制的测试损失也不是等墙钟比较。旧模型卡无对应论文对照，见[旧工件定点](../_sources/daily-20240103/CONTINUATION.md#直接验证的同家族去重)。只报告同底座、同任务的训练取舍，不采用漏洞或利用细节。

### [Retrieval-Augmented Egocentric Video Captioning v1](https://arxiv.org/pdf/2401.00789v1)

用第一、第三人称表征配对找到可迁移监督，v1 Table 2 行 3→4 只改 Exo 文字，在 EgoLearner Ego→Exo 为 38.7→46.8、CharadesEgo 同向指标为 18.3→17.8；行 3→6 才改对齐损失，后者 18.3→20.8。视角、文本清洁及方向改变不是同一变量，Tables 4–5 的字幕任务不可同检索率混报。仅报告迁移边界，不能推出任意第三人称数据均可替第一人称数据。

### [SecFormer v1](https://arxiv.org/pdf/2401.00793v1)

§4 对保密计算中的非线性设计代价，§5 Tables 2–4 将 BERT/GLUE 质量、协议开销和非线性消融分别报告。§5.1 的半诚实、三台 V100、10 Gb/s 实验下，Table 3 BERT Base 总用时（论文的测试分母）SecFormer 为 20.462 s、Puma 69.661 s、MPCFormer 18.617 s；同一表中 SecFormer 的 softmax 较快，并不决定总排名。基线及近似有不同的质量/成本约束，不能推任意模型、威胁下的保证或明文 serving 速度；仅报告防御聚合，不采用攻击细节。

### [CosMo v1](https://arxiv.org/pdf/2401.00849v1)

§3 混合视频文、图文和交错样本，对齐目标与自回归读出分开。Table 4 的同一个 18M 子集消融同时展示去掉视频文、去掉交错、不同 dataloader 和输入长度对各任务不等幅改变；长度 128/192 行用时 6.5/9.3 s 每迭代，指标并非全部受益。训练混合语料及总步进变化不能归为某个单组件的普适收益；仅报告多能力切片和每步成本的对照。

### [TCVE v2](https://arxiv.org/html/2308.09091v2)

[v1](https://arxiv.org/html/2308.09091v1)已有并联时序 U-Net 与时空连接。v2 §V-D/Table III 固定测试集和完整 TCVE，将 temporal attention 与 3DConv 分别移除：frame consistency/text alignment 分别 93.51/27.41、93.92/27.04，完整是 94.44/27.58。只支持相对敏感性；二者在所测多指标上都损失且不是完全解耦，也没有新端到端速度证据。仅报告这项消融。

### [w2v-SELD v2](https://arxiv.org/html/2312.06907v2)

按两份精确 HTML 的表格单元对照，[v1](https://arxiv.org/html/2312.06907v1)→v2 Table 2 冻结 LS-960 初始化的逐帧读出，ER .17→.14、F1 90.27→91.5、角度误差 5.90→4.8、SELD .09→.08，FR 91.66 不变。L3DAS21 逐帧行和其余实验表无此变更；改后仍不能把逐帧取代分段的差量归为预训练语料。作者未给这些表值改变的原因，不定性为新实验、复现实测或修正所有结论。仅报告应引用的版本及比较边界。

### [An Empirical Study of Scaling Law for OCR v1](https://arxiv.org/pdf/2401.00028v1)

§4/Table 4 用固定 MJ/ST 数据比较四个 TrOCR 大小，六个读出均值 81.93→90.94；Table 5 改的是 PARSeq 合成数据规模，REBU-Syn 96.85→97.06 而 IC15 92.27→91.66。不能把参数和数据两条曲线拼进固定计算量，改架构训练配置也未配平。仅报告在受控 OCR 中不是各切片都随更多数据改善，不外推至通用视觉语言模型。

### [LLM-ASSIST v1](https://arxiv.org/pdf/2401.00125v1)

§4–5 在规则规划之后给语言模型一个受限选择接口，不让它无约束替代规划器。nuPlan Val14 Table 2 的 reactive 综合分，规则基线、较少约束的变体及参数受限的路径为 91.79/90.32/92.20；Table 3 单独生成方案是在 140 样本子集，不同覆盖不能混报。仿真分数不是实际道路安全证据；仅报告上层建议与可执行规划接口的分工，不推生产适用性。

### [Is Knowledge All LLMs Needed for Causal Reasoning? v1](https://arxiv.org/pdf/2401.00139v1)

§§3.2–3.5 先选提示协议，再分别移掉数值还是用无语义符号替代变量名。§4.3/Table 4 在 GPT-4/Galton，原始/去数值均 1.00，去语义 .33；Table 3 的 pairwise discovery 用 20 次复测和另一指标，不能混报。替换变量也改了输入表达，自称的“知识贡献”不等内在知识的因果识别。仅报告可用的对照设计及这个混杂，不与 Corr2Cause 的去重修订相混。

### [ReasoningLM v1](https://arxiv.org/pdf/2401.00158v1)

§3 给图三元组的实体和关系设计结构注意力，再以图数据适配并用少量参数分开学习子图检索与回答。§5.4/Table 3 CWQ Hit@1 完整 69.0，去子图感知注意力 40.5，去适配训练 55.2；在 WebQSP 是 78.5/68.5/67.5。对一个模型与既定知识图谱，均不等于从任意文本发现图边或可推广因果推断，也不把检索框架当新增机制。仅报告关系结构进入编码器的局部效果。

### [Boosting LLM for Speech Synthesis v1](https://arxiv.org/pdf/2401.00246v1)

§3.2 和 §4.3/Table 1 在两个 LLM 大小下比较语言模型直接负担声学输出、与声学模型分别协作及仅增强文本表示。LibriSpeech dev-clean 同列策略 I，VALL-E、LLaMA-7B 直接 LoRA、文本表示增强的 WER 为 4.39/9.61/3.91；不跨策略混算，也不把 ASR 回读 WER 当自然度或所有声学能力。全量微调资源不同，不能把较差 LoRA 结果归为某模型无法学习声学。仅报告公开聚合，不采仿冒或个人声音复现流程。

### [COMMA v1](https://arxiv.org/pdf/2401.00268v1)

§3 在冻结 CLIP 上联动两侧提示，并用基座表示约束适配后的距离。Table 4 的无组件/仅联动/仅知识保持/完整为 75.86/78.02/76.84/79.04；Table 2 的跨数据集平均 66.84 对 MaPLe 66.30，Food101 却是 85.87 对 86.20。只验证特定 few-shot 类别迁移，不能推不同底座、任意任务或所有未见类都有收益；仅报告保持/适配的评价设计。

### [EMAGE v1](https://arxiv.org/pdf/2401.00374v1)

§4、§5.2.2/Table 6 的运动生成允许部分姿态提示而非仅音频，比较同一个逐步消融中最后加 masked hints：BEATX FGD 6.833→5.423，LVD 8.715→9.015 并非同向。Table 7 加入只有部分身体标注的数据时按身体域路由，不能将数据增加解释为能任意转用不同机器人/独立脸部系统。只报告条件接口与目标分开评价，不作同步保证。

### [Analyzing Local Representations of Self-supervised Vision Transformers v1](https://arxiv.org/pdf/2401.00463v1)

§3–4 与 Appendix/Table 2 在固定 MAE 特征下，Cityscapes patch 1-NN 0.058、线性 0.375；去高方差成分的 MAE200 1-NN 0.295，Fig.4 的消融支持距离几何是混杂之一。相同读出不代表相同预训数据/计算；过滤特征后的近邻改善也不能推出原线性读出或全局类别退化。仅报告冻结特征和下游读出的取舍。

### [LogicAsker v1](https://arxiv.org/pdf/2401.00757v1)

§3 将可判断的规则与词语模版分开，§4.2 在 2,080 个用例上六个模型准确率 31%–93%，再按各模型自身十项最弱规则另生成 100 项，得到 6%–75%。第二轮的人口由第一轮结果选择，不能交换总体分母或作为生产失败率；词间相关和用例构成仍影响判断。仅报告按逻辑规则诊断与明确分开选择、验证的证据。

### [FactChecker v1](https://arxiv.org/pdf/2401.00761v1)

§3 从可追溯的图事实生成单跳、多跳问答，§4/Table 4 用人工判注检查字符串、语义和模型判分器：sentence transformer 与 ChatGPT 在此分别是 precision 78.2/100、recall 97.9/65.5；同一分数偏差可能来自判分器，不只回答模型。Tables 5–6 的事实正确率还受题型、语言与知识库覆盖限制。仅报告判分器口径与问答结果需各验证，不把知识库当全知来源。

## 5. 缺口与下一步

- **本窗终态保留｜[DiffusionNAG v2 / SAS-Det v2](../_sources/daily-20240103/CONTINUATION.md#具名版本归属保留)。** 本窗 arXiv Replace 身份已证、受影响原段已比；缺两份同家族 OpenReview 稿的精确历史正文与公开时间，不能排除同证据更早公开。只用可定日的历史原稿重开对应版本归属，不重扫原榜。
- **本窗终态保留｜机构同期档案。** OpenAI Research、Anthropic、Meta FAIR、Moonshot、Baidu ERNIE 和 MiniMax 的[逐源停点和恢复条件](../_sources/daily-20240103/CONTINUATION.md#机构备用入口与重开条件)已记录。Google Research Pubs、DeepSeek 和智谱的完整同期覆盖也不能由年度出版表或指定仓主线代替，只在获取当窗官方研究目录或具名同期技术原件时定点重开。腾讯混元是按授权暂停，不作覆盖断言。
- **本窗终态保留｜Seed 未返实体。** 公开列表已到协议末页；仅在取得当窗未返官方实体、同期目录或具名技术原件时重开。Skylark2-pro-character-4k v1.0 是独立的已证发布，只有取得同期技术正文或可比评价才[重开贡献判断](../_sources/daily-20240103/CONTINUATION.md#seed-方舟模型公告定点恢复)。上述保留均不用于正面证据、Books 或无遗漏断言。

## 6. 复核

复核者：本对话主协调者（非日报及两处 Books 改动作者）
结论：通过

按 §2 复对 01-02 公告三栏至末项、夹窗回放和每日来源的实际停止范围；补核 Google Research Pubs 年表及智谱页边界，不据此签日级覆盖。全部 40 项的日期、证据和处置见 [1–9](../_sources/daily-20240103/INDEPENDENT_EVIDENCE_01_09.md)、[10–27](../_sources/daily-20240103/INDEPENDENT_EVIDENCE_10_27.md)、[28–40](../_sources/daily-20240103/INDEPENDENT_EVIDENCE_28_40.md)；纠正 Astraios 指标串列、Split-and-Denoise 表号、DTM 的图像级读出与 Lightening 的既有色散模型。Ch36、Ch56 均核实际正文及前后段，[写后通过](../_sources/daily-20240103/INDEPENDENT_BOOKS_POST.md)。

复用[首批排除](../_sources/daily-20240103/INDEPENDENT_FIRST.md)，并具名检查设计/安全反侧 OpenContra、Digger 及 Situational Awareness 的必要对照（只取安全聚合）；核对 CommonScenes 的高度轴与两版未变的表值、Symbol Tuning、Negative Transfer 和附录/版式类修订。普通排除按 New 方法、Cross 范围、Replace 文档差异、Seed 已证发布与旧工件去重分层，含 E-chat、AllSpark、MultiCoNER II 和三份同家族早稿；未全文审无关榜条，不重试需平台验证的历史接口。格式校验及 `git diff --check` 通过；§5 隔离的缺口不是已覆盖。
