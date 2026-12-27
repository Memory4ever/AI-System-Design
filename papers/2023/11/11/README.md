# Daily Research — 2023-11-11

**规范：** V3
**窗口：** 2023-11-10 ～ 2023-11-10
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-19T17:21:21+08:00

## 1. 结论

Prompt Cache 的片段可省首 token 时间，但位置稳定不等于预编码状态已看到实际前文；PIM 即时量化改变了副本驻留期限，吞吐与容量只是模拟。日报共 18 条，15 个家族采其限定证据，三条保留原日期但隔离。Ch20 已落实并独立复核有限参考支持上的权重估计；其余以已有覆盖、仅报告或具名保留结束。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [官方 RSS](https://openai.com/news/rss.xml)解析 1,481 项，按 `pubDate` 转北京时间无窗内公告；[同期 Research 首屏载荷](https://web.archive.org/web/20231109180942id_/https://openai.com/research/_payload.js)实读 20 条，日期 2022-05-28～2023-10-03；[专项 API 回放](../_sources/daily-20231111/CALIBRATION.md)另核三份可读、第四份 503。 | 受阻 | RSS、首屏和三条 API 专项不代额外分页或全天。取得可枚举续页或具名同期技术正文后定点补查。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)同窗 exact CDX 200 空，按模型和可靠性查。 | 受阻 | 需当窗官站列表或可证日期具名研究。 |
| SRC-GOOGLE-AI | [Google Research 月档](https://research.google/blog/2023/11/)及 [DeepMind Publications p8](https://deepmind.google/research/publications/page/8/)跨本日，所见行为模拟按领域排除。 | 受阻 | 已处理所见月档与 DeepMind 切片；缺 Google Research 同期论文目录或具名原件。 |
| SRC-META-AI | [旧域 FAIR 同窗页面](https://web.archive.org/web/20231110055241id_/https://research.facebook.com/)两次实取，均只有六张旧精选论文卡与三条旧新闻，Publications 精确 CDX 空；[Fairness 原页](https://ai.meta.com/research/publications/step-by-step-to-fairness-attributing-societal-bias-in-task-oriented-dialogue-systems/)仅标 11-10、[同稿 arXiv](https://arxiv.org/abs/2311.06513v1)晚于本窗。 | 受阻 | 需同窗 FAIR 可枚举研究目录，或能确认具名论文公开可见性与 BJT 归属的同期原件；不以首页或日期精度强判零。 |
| SRC-QWEN | [官方仓](https://github.com/QwenLM/Qwen)时间线见 10-17 INT8 和 11-30 72B/1.8B；Qwen/Qwen-VL [源窗新开 PR](../_sources/daily-20231111/DISCOVERY.md#daily-来源定点补查)均为 0。[官方 Hugging Face 六个模型仓](../_sources/daily-20231111/CALIBRATION-PASCAL.md#日期隔离改后复点与新普通项)的 7B、14B、VL 及其 Chat 主线已读完，共 221 条记录，按提交时钟筛本窗为 0。 | 受阻 | PR 与这六个现存主线的提交切片已查，不等公开推送记录或所有制品。仍缺同期官网技术公告、API 服务发布记录，或已有切片之外可定日的具名制品。 |
| SRC-DEEPSEEK | [Coder 主干近窗确版差分](https://github.com/deepseek-ai/DeepSeek-Coder/commit/cae2ab3765bc307c2dd641ebf78e6474fc38adb5.patch)仅补用法，无新增分数、权重或匹配实验；官网 exact CDX 空。 | 受阻 | 不重收权重，不将用法当新评测；缺官网同期研究实体。 |
| SRC-MOONSHOT | [Kimi Blog](https://platform.kimi.com/blog)和 [官方仓](https://github.com/MoonshotAI)按长上下文/Agent 定点；组织仓 API 403。 | 受阻 | 需同期目录或带日技术发布，不以接口失败报零。 |
| SRC-TENCENT-HUNYUAN | 按用户授权保持暂停，未访问该来源，#193 不据原榜恢复该项目。 | 受阻 | 仅用户解除暂停才复取。 |
| SRC-ZAI | [GitHub PR 切片](../_sources/daily-20231111/DISCOVERY.md#daily-来源定点补查)五项，核 #258 开帖与后续主线事件，WebSocket 提案未证产品发布；Research exact CDX 为空。 | 受阻 | GitHub 具名切片已查；Research 同期目录或正式发布原件仍缺。 |
| SRC-BYTEDANCE-SEED | [2023 官方接口](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&count=20&page_token=0&order_desc=true)以 US locale 取 11/11、无下页；日期夹在 10-20 与 11-18，源窗无命中。 | 已检查 | 只限可枚举目录，不证明所有旧团队制品迁入。 |
| SRC-BAIDU-ERNIE | [ERNIE Blog](https://ernie.baidu.com/blog/zh/)按技术主题；[作者仓源窗新开 PR](../_sources/daily-20231111/DISCOVERY.md#daily-来源定点补查)为零。 | 受阻 | 已查 PR 切片，需同期技术目录、模型卡或运行时发布说明。 |
| SRC-XIAOMI-MIMO | [发行人 2025 第一季业绩公告](https://www1.hkexnews.hk/listedco/listconews/sehk/2025/0527/2025052700616.pdf#page=3)首个开源 MiMo 推理模型为 2025-04。 | 不适用 | 不外推非 MiMo 工作。 |
| SRC-MINIMAX | [Blog](https://www.minimax.io/blog)同窗 exact CDX 200 空，按当期 ABAB 与训练/效率主题。 | 受阻 | 待当窗官方历史入口或具名原件，无档不报零。 |
| SRC-ARXIV | [同期榜及发现账](../_sources/daily-20231111/DISCOVERY.md)：276 New、40 Cross、196 Replace，按相关主题定点查漏并核具名早稿与精确版差。 | 已检查 | 只关闭所列主题和事件，不以 512 个位置充当逐篇审阅总数；不可得的历史附件或日期证据见 §5。 |
| SRC-OPENREVIEW | 具名按题名和身份核 `odate`／公开可见性；[Quantizable Transformers](https://openreview.net/forum?id=sbusw6LD41)、[World Model Backbones](https://openreview.net/forum?id=GDYuzX0rwj) 与 #116 已有 11-03 note，[DDIM-GMM](https://openreview.net/forum?id=fud9JxIiEq)公开 note 为 10-14。 | 受阻 | 早期固定附件、编辑轨迹按 §5 各自恢复，只读现行同题 PDF 不证明初显版本所含表格。 |

## 3. 候选与判断

现有十七项记录，含三项日期隔离；[首批非作者核查](../_sources/daily-20231111/CALIBRATION.md)仍可复用，后续材料及涉及新证据的结论见 §5。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Prompt Cache v1](https://arxiv.org/html/2311.04934v1) | 2023-11-10 | 结构定义的片段 KV 复用以跨模块语义近似交换首 token 时间，3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：`INFER-PAGED-ATTENTION` [Ch47](../../../../books/part-05-inference-system/47-pagedattention.md)已定义独立文档块的近似共享与回退。 |
| [LooGLE v1](https://arxiv.org/html/2311.04939v1) | 2023-11-10 | 把依赖证据分布与输入长度刻意分开测，2 + 2 + 2 = 6 | 受阻 | 暂缓：同题 ICLR 稿含相同任务与实验，保留原 arXiv 事件日，不作本窗正面证据。 |
| [Prompt Sketching v1](https://arxiv.org/html/2311.04954v1) | 2023-11-10 | 将后续固定模板片段的分数计入当前变量筛选；保原技术审阅 2 + 2 + 2 = 6，不计为本窗新增机制 | 受阻 | 暂缓：先前公开实现及同题论坛已核，未证本窗确版评测差额，不作正面证据或 Books |
| [PIM JIT Quantization v1](https://arxiv.org/html/2311.05034v1) | 2023-11-10 | 训练低精度副本从持久驻留改为消费前成形，3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：`TRAIN-ZERO` [Ch39](../../../../books/part-04-training-system/39-zero.md)已分高精度权威、暂存生命周期及读前依赖；只留模拟比较。 |
| [dINT PTQ v1](https://arxiv.org/html/2311.05161v1) | 2023-11-10 | 分辨校准长度、双量化缩放和保小值的数值路径，2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [LCM-LoRA v1](https://arxiv.org/html/2311.05556v1) | 2023-11-10 | 将已有少步一致性蒸馏保存为可与同基座既有风格更新组合的权重增量，2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Preference Agreement in RLHF v1](https://arxiv.org/html/2311.04919v1) | 2023-11-10 | 固定人类比较样本数后，高一致过滤与保留难例使 reward model 学到不同质量信号，2 + 2 + 2 = 6 | 标准完成 | 仅报告：摘要评测对照不确立跨人群过滤阈值。 |
| [DiffNAS v1](https://arxiv.org/html/2311.04950v1) | 2023-11-10 | 用 teacher blocks 先评估低成本骨架再重训，并与近 MAC 预算的随机骨架对照，2 + 1 + 2 = 5 | 标准完成 | 仅报告：不足以改写一般扩散步预算或上线时延假设。 |
| [Chameleon v2](https://arxiv.org/html/2310.09949v2) | 2023-11-10 | 重要修订：更正合成向量原始容量，新增多检索节点尾延迟估算；不重复评分 | 深入完成 | 仅报告：规模模型与容量勘误，不认证实机尾部或服务 SLO。 |
| [C3M v1](https://arxiv.org/html/2311.05014v1#S5.T1) | 2023-11-10 | 同底座下比较纯概念瓶颈与混合概念监督的任务和概念测量；2 + 1 + 2 = 5 | 标准完成 | 仅报告：受限分类人口和噪声标签，不验证一般因果归因。 |
| [Rationalizers v1](https://arxiv.org/pdf/2311.05085v1#page=13) | 2023-11-10 | 用另一路作答的一致性决定是否生成解释，原答案仍交付；分别核对原错样本的抑制覆盖与审阅次数；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)已把验证、部分覆盖与产品动作分开。 |
| [Model-Based Minimum Bayes Risk v1](https://arxiv.org/pdf/2311.05263v1#page=6) | 2023-11-10 | 冻结候选与效用，在已采样的唯一参考支持上用模型概率替代频数估计；2 + 2 + 2 = 6 | 深入完成 | 整合：`MODEL-SAMPLING` [Ch20 参考支持与概率估计分账](../../../../books/part-02-model/20-sampling.md#mbr-reference-support-and-weight)，窄差额已落实，独立写后通过。 |
| [DDIM-GMM v1](https://arxiv.org/html/2311.04938v1#A8.T8) | 2023-11-10 | 保留确版和原拟评分 2 + 1 + 2 = 5；较早公开的会议家族亦有同机制，未证两组具体工作点是本窗新增 | 受阻 | 暂缓：仅保留原 arXiv 公告日和确版差额条件，不作正面证据、覆盖或 Books。 |
| [δ-Shapley v1](https://arxiv.org/pdf/2311.05346v1#page=6) | 2023-11-10 | 只比较部分联盟规模下的边际贡献，估值目标本身随计算取舍变化；2 + 1 + 2 = 5 | 标准完成 | 仅报告：不等任何给定训练终点上的因果影响，Ch27 不改。 |
| [DeeLM v1](https://arxiv.org/pdf/2311.05296v1#page=7) | 2023-11-10 | 句向量只开放解码器尾层的双向读取，收益随任务与开放层数变化；2 + 1 + 2 = 5 | 标准完成 | 仅报告：STS 对照不能替代真实检索验收，Ch76 不改。 |
| [Efficient Compression through Low-Dimensional Learning Dynamics v1](https://arxiv.org/pdf/2311.05061v1#page=14) | 2023-11-10 | 将新增的宽线性分解压到窄子空间，局部准确率相近但全模型训练内存并不同比下降；2 + 1 + 2 = 5 | 标准完成 | 仅报告：限小 ViT 的一个线性层，不采训练提速口径，Ch16 不改。 |
| [Exploiting Neural-Network Statistics for Low-Power DNN Inference v1](https://arxiv.org/html/2311.05557v1#S5) | 2023-11-10 | 不缩位宽而改变编码，互连翻转率与 SRAM 读出的位概率需要分别优化；2 + 1 + 2 = 5 | 标准完成 | 仅报告：限边缘 CNN 与指定电路，不能外推至 GPU/HBM 或整机能耗，Ch54 不改。 |
| [Do Personality Tests Generalize to Large Language Models? v1](https://arxiv.org/html/2311.05297v1#S3) | 2023-11-10 | 同向计分后的正反题差异和量表的因素结构分别验收，不能把看似同一问卷当同一种心理量尺；2 + 1 + 2 = 5 | 标准完成 | 仅报告：Ch66 已分答题格式、测量效度和实际行为。 |

## 4. 证据与知识整合

### [Prompt Cache v1](https://arxiv.org/html/2311.04934v1)

§2.3、§3–4：固定位置的文本模块独立生成 K/V，复用时拼接并为私有新片段计算状态。位置相容不是相同完整因果前缀；被缓存历史先前看不到别块，不能用位置修正补回跨模块 Attention。§5.4 的 4090/Llama 7B 3K 样例在已缓存的合成条件由 900→90ms TTFT，后续约 32ms/token 不变。§5.5 的 16-bit KV 估算 70B 每千 token 约 2.5 GB，物化、驻留、H2D、缓存命中及隔离边界仍要算；不外推 GPU、batch 或净吞吐，没有复现。作者 Books 写前建议为已有覆盖：`INFER-PAGED-ATTENTION` [Ch47 独立文档块的近似复用](../../../../books/part-05-inference-system/47-pagedattention.md)已经明确完备 prefix 才可精确等价、位置处理不能恢复跨块上下文；本稿的 PML 是该约束的历史实例，不补写成现代默认 cache。

### [LooGLE v1](https://arxiv.org/html/2311.04939v1)

§3 隔离证据散布问题和短依赖问题，§4 Tables 4–5 并列词面、语义、模型判分和人工核验。长文摘要中 GPT4-32K 不保证超过 GPT4-8K，尚混上下文处理与服务配置；检索对局部问答不代表全局依赖保真。作者用 post-2022 文档降低泄漏疑虑，不等于可证明训练隔离。这里仅保留确版证据，未证明相对早公开稿的本窗差额，不作本窗正面证据或 Books。

### [Prompt Sketching v1](https://arxiv.org/html/2311.04954v1)

§§2–4 中 Var/BeamVar 候选在跨模板固定文本时也计似然，区别 API 顺次求解与单纯保证输出合法。Table 2 Llama-2 Chat 13B 的 GSM8K BeamVar 0.353 对传统 CoT 0.276，但 AQuA BeamVar 0.255 低于 CoT 0.2908。搜索宽度、分数访问、模板构造，以及统计长度归一化成本均存在，不能视黑盒同调用预算或保证未来约束可满足。此为保留的技术观察：[窗前公开 BeamVar 实现和 ICLR 同题公示](../_sources/daily-20231111/DISCOVERY.md#先核两个既有家族)已核；待确版评测差额，不以本窗采用或写入 Ch51。

### [PIM JIT Quantization v1](https://arxiv.org/html/2311.05034v1)

v1 §§2–4 的方向性格式会让正反传所需的行向和列向副本同时占用容量。保留高精度 master，在消费者前物化所需方向，依赖 HBM bank 映射和 PIM/GPU 重叠时间。Fig.10–12 是性能模型，BF16→MX6 的 **训练吞吐下降估计** 平均 1.6%、mega-lm-8.3B 最高 5%；MX4 的 2.4% 是该组平均，并非训练质量或全设定上限。以只常驻一个低精度方向的基线比较，MX6 平均容量优势 6.7%，不借双副本口径。§5.6 的 FP32 master 量化更慢，计算不足以遮蔽时需提前两层准备，临时驻留不是零。训练状态的权威/副本/读取约束已见 [Ch39](../../../../books/part-04-training-system/39-zero.md)，[Ch54](../../../../books/part-05-inference-system/54-gpu-memory.md)只承接硬件模型与实测的边界，本次不改书。

### [dINT PTQ v1](https://arxiv.org/html/2311.05161v1)

§§3–4 使用权重与 activation 共同误差来选缩放，再分别考察长度和近零量化格。Fig 1 中 OPT-6.7B 与 LLaMA-7B 的 activation 随长度行为并不相同；Table 2 的 7nm 1GHz MAC 对照为 dINT4×INT8 面积 44.57 对 INT8×INT8 的 86.33 平方微米、功耗 0.0624 对 0.1595 mW，并非 GPU kernel 或系统倍率。§5 的质量是模型/任务/量化选择下的局部证据，不把质量对照和 MAC 综合结果相乘。仅保 Ch49 的历史分支。

### [LCM-LoRA v1](https://arxiv.org/html/2311.05556v1)

§3 Table 1 的 SDXL 3.5B 全量参数对 197M LoRA 可训练参数不是 GPU 峰值显存精确比；Fig 3 用已训练的风格增量与蒸馏增量组合、无需再训该合成物，但 baseline scheduler 与合成 scheduler 同时变化，图片示例不隔离所有收益或证明跨无关基座泛化。[同窗公开的固定作者报告](../_sources/daily-20231111/DISCOVERY.md#先核两个既有家族)已含这两个证据块，和当日 arXiv 同一正文事件，不重复候选，也不声称制品首发。本稿仅报告 Ch24 的受限历史对照。

### [Preference Agreement in RLHF v1](https://arxiv.org/html/2311.04919v1)

[§3.1](https://arxiv.org/html/2311.04919v1#S3.SS1) 用同一 TL;DR 来源的标注一致率构造四组，各取 2,000 对比较；高、低一致组还优先取重复标注较多的样本。§4 Table 2 的最优 checkpoint 中，分布采样的专家相关性 coherence/relevance 为 .54/.74，对高一致组 .35/.51；但事实 consistency 方向反转为 .35 对 .75。下游 Fig. 5 是 T5-small 对 TL;DR 的 ROUGE，并非同一人群的人类偏好验收；不能把结果仅归因为质量差异或单一阈值。只保留对 [Ch31](../../../../books/part-04-training-system/31-rlhf.md) 的局部反例，不把随机或分布采样写成通用最优。

### [DiffNAS v1](https://arxiv.org/html/2311.04950v1)

[§§4–5.3/Table 1](https://arxiv.org/html/2311.04950v1#S5.SS3) 用定宽 teacher 的中间表示独立评估候选 block，所搜的小骨架随后需重训并把监督从中间层推向原去噪目标。CIFAR-10 比较近 MAC 的 S2(linear) 与 Random(linear)，DDIM-50 FID 4.56 对 5.41，但 DPM-20 为 4.69 对 4.62，排名不保序；同一 S2 去掉联合蒸馏的 DDIM-50 FID 为 5.24。训练每个子块、搜索与最后重训须分账；MAC 降低不等墙钟，采样步数、质量与硬件均不能移植。仅报告特定骨架和训练预算。

### [Chameleon v2](https://arxiv.org/html/2310.09949v2)

[v1 表 3](https://arxiv.org/html/2310.09949v1#S6.T3)与 [v2 表 3](https://arxiv.org/html/2310.09949v2#S6.T3)的十亿条 SYN-512/1024 原始容量由 4096/8192 更正为 2048/4096 GB，等于向量数乘维数乘 4 bytes 的十进制值；PQ+ID 的 40/72 GB 不变。v2 图 10 新加由单 FPGA 样本最大值加 LogGP 网络构成的规模估算，SYN-512 无 batching 的 median +54.5%，batch 64 +7.9% 是作者模型内对照，并非真实多节点尾延迟；不能与 §6.3 的旧曲线合成新服务倍率。Ch76 已区分原向量、压缩码与检索质量/费用的验收，本次仅报告该勘误与受限估算；[实稿独立复核](../_sources/daily-20231111/CALIBRATION.md#四条实稿旧候选与来源窄核)已核。

### [C3M v1](https://arxiv.org/html/2311.05014v1#S5.T1)

§§4–5 先给任务形成可读概念预测，再混合表示、人工及模型生成的概念标签与对应任务目标。CEBaB 转换切片 Table 1，同 RoBERTa 的基础分类／纯概念瓶颈／概念 MixUp 任务 macro-F1 为 82.64／79.29／81.91，后两者概念 macro-F1 为 92.23／98.5；数字是六次均值，概念测量的样本与任务监督不能互换。混合恢复部分任务 macro-F1的幅度是局部的；生成标注与双目标训练都有费用，标签可预测也不证明原底座已经按人定义的概念作因果决策。Table 1 的对照不改 Ch5 的可读性、干预和实际用途分责。本窗原榜 New #52；检到的同题会议书目属后发，不以目录显示的年份当早正文。

### [Rationalizers v1](https://arxiv.org/pdf/2311.05085v1#page=13)

§7.3 让 GPT-3.5 审阅模型先独立回答并比较原模型的答案；不一致时抑制生成解释，仍向用户传递原答案。CSQA 测试集中 321 个原错项，单次审阅抑制 166 项，五次投票抑制 187 项；OBQA 为 102／110 个（155 原错项）。这是错项的解释抑制数，既不是全题准确率，也没有覆盖正确答案被误拒解释的分母，更不等同修复答案或推出解释忠实于内部机制。增加审阅次数会增加调用，错误相关性仍存在。以原榜 New #87 确定本窗，后发 2024 ACL 论文不倒灌 v1；Ch66 不因局部抑制率改变放行条件。

### [Model-Based Minimum Bayes Risk v1](https://arxiv.org/pdf/2311.05263v1#page=6)

§§2.1、3–4 式 (5)–(8)、(10)–(12) 与 Table 2 把两个近似分开：用有限抽样决定**有哪些完整序列可当参考**，然后才决定**每条参考分多少权重**。普通经验估计按采样频次，论文的 MBMBR 对已采样的去重参考，用完整序列的模型概率在这个支持上重归一；没有恢复样本之外的概率质量，也没有把候选之间的效用评比较改成单条序列 MAP。理论 KL 比较是相对于原模型分布的条件结论，不保证给定有限池的任何效用或人工偏好变好。Table 3 的 WMT’19 德→英、fairseq、采样 16 次（唯一参考数可更少）：nucleus 的 BLEU 31.90→32.43，但 ancestral 为 27.75→27.43，固定候选条件也不能把结果归作跨译种普适。模型打分、候选采样和成对效用全付费；无同预算 Serving 指标。原榜 New #154；同题 OpenReview 正式 Note 为 2024-06-07（北京），并不拿后稿结果替本窗。已在 [Ch20 的 MBR 段](../../../../books/part-02-model/20-sampling.md#mbr-reference-support-and-weight)写入同一支持的两种参考计权与采样反例，不改线上默认；独立写前见 [#154 回执](../_sources/daily-20231111/BOYLE-SCOPED-REVIEW.md#154-独立证据与-ch20)；[独立写后](../_sources/daily-20231111/CALIBRATION-PASCAL.md#154-ch20-实际写后及-15-窄复点)已通过。

### [DDIM-GMM v1](https://arxiv.org/html/2311.04938v1#A8.T8)

**确版留档，归属隔离。** §3 冻结去噪器、以混合核替代 DDIM 的单高斯反向核，只匹配文中边际的前两阶矩。Tables 8–9 的 ImageNet 256²、无分类器引导尺度 2.5、η=0、10 步，DDIM→ORTHO-VUB 的 FID 为 10.15→6.94、IS 为 196.73→207.85；Table 6 的分类器引导尺度 1、η=0、100 步，FID 为 10.78→11.24。两种工作点不拼成同条件效果，步数也不是墙钟。这两组数在现行同题会稿可见，不能倒填到 10-14 初显附件。仅保留北京 11-10 New #33 的原日期，不作本窗正面证据，Ch24 不改，恢复条件见 §5。

### [δ-Shapley v1](https://arxiv.org/pdf/2311.05346v1#page=6)

Def. 9、式 (11)–(12) 只对指定联盟规模区间计边际贡献，截断后不是同一 Shapley 值的无偏估计。Table 1 与 Fig. 1：Digits 的全范围 Monte Carlo 基线为 817 s，mid 为 139 s、与该基线估计排名的 Spearman ρ=.98，low 为 82 s、ρ=.90；Adult 的 mid 为 1021→153 s、ρ=.87。受测的是作者收敛口径下的估值时间和排名，不是生产数据删除、给定 checkpoint 的真实影响或 LLM 重训成本；新用途仍须重新验证效用和排序。[Ch27](../../../../books/part-04-training-system/27-data.md#以最终参数为目标的-data-influence-是-endpoint-relative-attribution)已分开反事实重训与代理目标，仅报告这个工作点。北京 11-10 New #182，未用来稿日替代公告。

### [DeeLM v1](https://arxiv.org/pdf/2311.05296v1#page=7)

§3/Fig. 3、§§4.2–4.5：LLaMA2-7B 用 AnglE 与 LoRA 训练句向量，前 31 层保持因果，末层取消因果掩码。与同为 AnglE 的因果对照相比，Table 3 的 C-STS Spearman 表值 48.64→49.74；Table 2 的常规 STS 平均仅 85.96→86.01，STS13 反降 90.56→90.32；Table 5 从第 27 层后就改为双向时，常规平均也只到 85.86。局部收益不保证多开双向层更好，也不证明生成质量、因果 KV 可复用或真实召回。[Ch76](../../../../books/part-07-agent/76-rag.md)已区分表示读出、检索实测与索引重建费用，保留此对照，不改书。北京 11-10 New #165；同名 OpenReview 记录是后续 CoRR 转入，NAACL 版不回填 v1。

### [Efficient Compression through Low-Dimensional Learning Dynamics v1](https://arxiv.org/pdf/2311.05061v1#page=14)

§4.2/Table 1：在 CIFAR-10 的六层小 ViT 中，只把最后一个 MLP 块的末线性层换成深线性分解，再压窄中间层。原模型／宽分解／压缩分解三组准确率为 84.72／84.90／84.89%，模型参数为 25.20／44.10／23.80M，训练内存为 7.110／7.811／7.090 GB。压窄能在此处保住宽分解的准确率并减少参数，但与原模型相比训练内存变化很小。时间栏表注称达到 99% test accuracy，而该组表内准确率远低于 99%，未确认停止口径，不采训练提速。线性理论不外推到全网或预训练；[Ch16](../../../../books/part-02-model/16-feed-forward-mlp.md#相同预算也不等于相同训练行为)已有宽度、参数和训练行为分账。北京 11-10 New #74，作者组的月级回顾不改日。

### [Exploiting Neural-Network Statistics for Low-Power DNN Inference v1](https://arxiv.org/html/2311.05557v1#S5)

§§2.2、4–5：对量化后的张量作可逆等宽编码，优化的是数据搬运和读取行为，而非再降低量化精度。互连看翻转率，单端读的双口 SRAM 看位概率，互补读的单口 SRAM 没有同一收益。Table 1 未剪枝 ResNet50 权重相对随机参考，XOR-MSB 使两项分别变动 −23.8%／−31.9%，加去相关后为 −31.9%／+0.03%；不能拼成同一配置的最佳结果。Fig. 10 的最高 39% 是 EfficientNet B0 的特定编码组合相对 int8 基线的 MAC 能量节省，来自 40 nm 门级回标仿真，不是实硅或端到端功耗。[Ch54](../../../../books/part-05-inference-system/54-gpu-memory.md#生命周期还会改变片上-memory-的保护成本)已有物理存储与预算分账，此结果不移植到 GPU/HBM 或语言模型。北京 11-10 New #252，不随后发 IEEE 题录改日。

### [Do Personality Tests Generalize to Large Language Models? v1](https://arxiv.org/html/2311.05297v1#S3)

§§3–3.2、Figs. 2–3。50 道 IPIP 题先统一正反计分方向，再比较两组差值：GPT-4 平均偏差约 0.6，作者检验不显著；Llama 2 70B-chat 与 GPT-3.5 均约 1.5（各 p<0.005）。GPT 的答题码和 Llama 2 的合法答案 token 归一后的期望分是不同读出，不能从差值排「人格」。另用 100 个 persona 提示的 BFI-2 答案做五成分旋转，没重现该人类样本的清晰块结构；它不证明模型没有内在特征，也不能外推被测格式之外的行为。[Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)已把量尺偏差和真实构念分验，留作这份历史反证；原榜 New #166，对应 OpenReview 为北京 11-29 公开，10-01 字段仅为创建。

## 5. 缺口与下一步

本窗没有剩余可执行的普通待办。以下是本窗终态保留项：缺的是指定原件或可确定的日期证据，不支持本窗正面证据、Books 或无遗漏断言。保留原候选日期，只有对应证据到达才定点重开。

- **表中三条隔离。** LooGLE #34 保留 11-10 的公示事件，只在可核的早版 Tables 3–5 或可定日本窗差额出现时重开。Prompt Sketching #42 的早期固定代码与早论坛已核，只查可定日的 Table 2 新增实测。DDIM-GMM #33 公开论坛为北京 10-14，确版附件及编辑记录 403、历史地址索引为空；只在取得相应早附件或可证明本窗独有的 Tables 6/8–9 配对对照时复开。三项原始证据留档，但不纳入当窗采信。
- **表外具名早稿。** #19 的 DISA Fig. 8、#43 的 10-22 会务 Tables 3–4、#68 的 Supplement B/Table 6、#116 的 11-03 DG-SCT Tables 6/9、#183 的 Table 7、#215/#275/#276 的早版下游表、#264 的 MiniGrid 旧对照、Cross #280 的 BayLearn 海报 Table 4，分别缺可绑到已公开时点的实稿或本窗独有的证据。保留已核早期机制，不再把同题、公示或当前文件倒填成新结果；参见[具名恢复账](../_sources/daily-20231111/DISCOVERY.md)及[独立后批](../_sources/daily-20231111/CALIBRATION-PASCAL.md#同日-new-与-cross-余项及机构停止范围)。
- **重要修订保留。** #358 PPI 只核有明确公开时窗的 Science 补件 App. G 方差与 40 对 35 标签的反例，现官方附件 403；#365 当前 v3 的 GPT-4 实验脚注晚于原榜，只在有 11-10 同期正文和真实评测钟时再采；#414/#420 分别只核带公开时间的 OPT Table 3 与 S5 Table 9；#425 的早期固定附件 403，只恢复 11-03 版本的 Figure 4 或可定日的本窗独有对照。[相邻确版与限制](../_sources/daily-20231111/DISCOVERY.md#具名修订的相邻确版对照)。
- **机构只定点重开。** OpenAI 的当前 RSS、同期首屏和三条专题均已处理，须取得可读同期续页、无过滤列表或具名公开原文才扩其切片；Anthropic、Google Pubs、FAIR、Qwen、DeepSeek、Moonshot、Z.ai、ERNIE 和 MiniMax 仅重开 §2 所列同窗官方目录、可定日技术原件或独立发布制品。Qwen 已核的六仓提交不替 API 发布；FAIR 公平性页缺可约束北京日期的同期原件。混元保持暂停，只有用户恢复后定点查，不写零命中。

## 6. 复核

复核者：Pascal、Boyle、Heisenberg、主对话（分工复核非各自所写的候选、证据或实际书稿，见回执）
结论：通过

- 核同期原榜三分组和哈希、UTC 半开窗及 §2 的实际机构停止边界；复用 [CALIBRATION](../_sources/daily-20231111/CALIBRATION.md)、[后批独立复核](../_sources/daily-20231111/CALIBRATION-PASCAL.md)和[日期与版本抽检](../_sources/daily-20231111/BOYLE-SCOPED-REVIEW.md)。按条检查了保留候选和三条冻结日期的隔离结果，重开有具体版差、设计反证、早信号与纠错的项目；其它明确排除按机构、New/Cross、Replacement 及用途抽检。只核范围，不展开受限内容；不宣称逐篇阅读 512 项或各机构无遗漏。
- 非作者实际核对 [Ch20 的唯一新增段](../../../../books/part-02-model/20-sampling.md#mbr-reference-support-and-weight)与两侧：唯一参考支持、模型权重和最终效用不同，不许由更贴合原分布或点估计推出等费用普遍获益。Ch47、Ch39 等已有覆盖不重写。新增尾层、分解内存、物理编码和构念测量的对照均为仅报告；关键反侧、分母及早公开限制留档。
- §5 的原件缺失没有用于本窗结论、Books 或覆盖背书。已验收的是该窗可执行流程和保留项处理，不是声称所有外部档案齐全。
