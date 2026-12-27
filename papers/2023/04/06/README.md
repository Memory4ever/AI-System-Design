# Daily Research — 2023-04-06

**规范：** V3
**窗口：** 2023-04-05 ～ 2023-04-05
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-25T11:54:05+08:00

## 1. 结论

27 个家族均完成证据审阅、Books 处置和整日独立复核。SAM 的同日公开工件分开图像编码缓存与提示读出；Pythia 按累积语料衡量词频，公开版本变化并不是随机干预。文本到图像的人评排序与自动指标不能互替；XTR 不为重评分回读整篇文档向量，但评分成本估计不等端到端收益。Ch23 与 Ch76 各一段已通过独立写后核验。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [同期 Research index](https://web.archive.org/web/20230405054555id_/https://openai.com/research)实读 20 张卡，最新 03-17；[News RSS](https://openai.com/news/rss.xml)当窗 1 条 AI 安全做法说明，见[原始记录](../_sources/daily-20230406/DISCOVERY.md)。 | 已检查 | 仅所见目录及 News；概述不是可检验新评估或安全保证。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)本窗精确 CDX `[]`。 | 受阻 | 缺同期目录或具名发布。 |
| SRC-GOOGLE-AI | [日窗 Atom](https://blog.research.google/feeds/posts/default?published-min=2023-04-04T16%3A00%3A00Z&published-max=2023-04-05T16%3A00%3A00Z&max-results=50)0；Google Pubs、DeepMind Research 精确 CDX `[]`。 | 受阻 | 博客不代同时期论文目录。 |
| SRC-META-AI | [Meta SAM 公告](https://ai.meta.com/blog/segment-anything-foundation-model-image-segmentation/)与[公共推送](https://data.gharchive.org/2023-04-05-13.json.gz)对齐；[同期旧 FAIR 档](https://web.archive.org/web/20230405065523id_/https://research.facebook.com/publications/)首屏 7 卡的标注日均晚于抓取。[Newsroom](https://about.fb.com/wp-json/wp/v2/posts?after=2023-04-04T00:00:00&before=2023-04-06T23:59:59&per_page=100&_fields=link,date_gmt,title)本窗唯一为选举政策。 | 受阻 | SAM 具名发布已核事实，FAIR 首屏不代同期目录。 |
| SRC-QWEN | [技术博客](https://qwenlm.github.io/)本窗精确 CDX `[]`。 | 受阻 | 缺同期可裁发布。 |
| SRC-DEEPSEEK | [官方主页](https://www.deepseek.com/)本窗精确 CDX `[]`。 | 受阻 | 缺同期可裁发布。 |
| SRC-MOONSHOT | [Kimi Blog](https://platform.kimi.com/blog)本窗精确 CDX `[]`。 | 受阻 | 缺第一方同窗技术记录。 |
| SRC-TENCENT-HUNYUAN | 用户暂停，不访问或补扫替代入口。 | 受阻 | 仅用户恢复后重开。 |
| SRC-ZAI | Research 精确 CDX `[]`；捕获的官方旧仓 Git 图本窗 0。 | 受阻 | Git 图不是机构公开史。 |
| SRC-BYTEDANCE-SEED | [2023 年档](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&page_token=0&count=20&order_desc=true)四路 11/0/0/0、无续页，按 PublishDate 本窗 0。 | 已检查 | 限可见官方年档。 |
| SRC-BAIDU-ERNIE | [旧 Blog](https://ernie.baidu.com/blog/zh/)精确 CDX `[]`；legacy Git 图本窗 0。 | 受阻 | 缺同窗可读取技术博客或具名发布。 |
| SRC-XIAOMI-MIMO | [集团披露](https://www1.hkexnews.hk/listedco/listconews/sehk/2025/0527/2025052700616.pdf#page=3)的 MiMo 技术线始自 2025-04。 | 不适用 | 只限 MiMo。 |
| SRC-MINIMAX | 中、英文官方博客本窗精确 CDX `[]`。 | 受阻 | 缺同期可裁目录。 |
| SRC-ARXIV | [官方 04-05 榜](https://web.archive.org/web/20230405010043id_/https://arxiv.org/list/cs/new)338 New／65 Cross／195 Replace，[原件已保存](../_sources/daily-20230406/20230405.arxiv.20230405010043.html.gz)。DataCite 1,223 条、5 页只辅助检索。 | 已检查 | [独立准入](../_sources/daily-20230406/ADMISSION_INDEPENDENT.md)仅查当窗约定主题，不把注册量当公告覆盖或全学科无遗漏。 |

未触发其他按需固定来源；Pythia 为由当日 arXiv 候选触发的具名工件溯源，未扫周频来源。

## 3. 候选与判断

27 项已形成作者证据（21 个首版 arXiv 家族、1 份官发布工件、5 个重要修订）；代表性排除见[独立准入](../_sources/daily-20230406/ADMISSION_INDEPENDENT.md)。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Empirical Design in Reinforcement Learning](https://arxiv.org/html/2304.01315v1) | 2023-04-05 | 以选择外的重复实验拆开实际调参和理想最佳；2 + 1 + 2 = 5 | 标准完成 | 仅报告：给定迷宫、回报与交互预算的控制反例 |
| [Pythia](https://arxiv.org/html/2304.01373v1) | 2023-04-05 | 用实际曝光前缀测数值与语言任务的词频关联随阶段、尺度变化；2 + 2 + 2 = 6 | 标准完成 | 仅报告：现有 Ch28 检查点论证的限定实例，保版本身份而不采因果阈值 |
| [Blockwise Compression](https://arxiv.org/html/2304.01483v1) | 2023-04-05 | 把位宽验收扩展至非线性和中间值；2 + 2 + 2 = 6 | 深入完成 | 仅报告：受限配置比较；越界公式不能支持可执行处方 |
| [Text-Conditioned Sampling](https://arxiv.org/html/2304.01515v1) | 2023-04-05 | 区分可撤销 token、文字匹配选择与位置依赖的保持；2 + 2 + 2 = 6 | 标准完成 | 仅报告：固定生成器的质量与步数工作点，不作为通用采样规则 |
| [Unsupervised Improvement of Factual Knowledge](https://arxiv.org/html/2304.01597v1) | 2023-04-05 | 训练时分开遮盖频率与错误权重；2 + 2 + 2 = 6 | 标准完成 | 仅报告：改了监督人口与权重，不能从 LAMA 数值批准普遍知识提升 |
| [Verifiable and Reproducible Human Evaluation for Text-to-Image](https://arxiv.org/html/2304.01816v1) | 2023-04-05 | 同批图像上人评 fidelity 和 alignment 的相反排序；2 + 2 + 2 = 6 | 标准完成 | 仅报告：保留明确代理偏差及样本切片，不以此定行业样本量 |
| [REFINER](https://arxiv.org/html/2304.01904v1) | 2023-04-05 | 外部 critic 提出中间步骤修复，普通方程任务可核；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch80 已区分提议与独立验收，不因复现受限分数赋予新权限 |
| [Strong Baselines for Parameter Efficient Few-Shot Fine-tuning](https://arxiv.org/html/2304.01917v1) | 2023-04-05 | 归一化适配与注意力适配的依域差别，参数与反传分账；2 + 2 + 2 = 6 | 标准完成 | 仅报告：ViT 任务的实测否定单一方法排名，不改 Ch30 的冻结／反传区分 |
| [XTR](https://arxiv.org/html/2304.01982v1) | 2023-04-05 | 将首阶段 token 检索的训练与缺项的近似重评分配对；2 + 2 + 2 = 6 | 深入完成 | 整合：`AGENT-RAG` [Ch76 多向量检索](../../../../books/part-07-agent/76-rag.md#多向量检索的数据面要避免搬运高精度向量)，独立 POST 通过 |
| [LLM-Adapters](https://arxiv.org/html/2304.01933v1) | 2023-04-05 | 固定骨干内适配形态对比的方向随骨干反转；2 + 1 + 2 = 5 | 标准完成 | 仅报告：参数及位置未完全配平，不采跨规模结论 |
| [Segment Anything 官方公开工件](https://github.com/facebookresearch/segment-anything/tree/b47d02d68c308672751be29742fcef02a86e2f02) | 2023-04-05 | 图像资产缓存与每次点／框提示的候选掩码分责；2 + 2 + 3 = 7 | 深入完成 | 整合：`MULTIMODAL-REPRESENTATION` [Ch23 从主干表示到密集空间输出](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#从主干表示到密集空间输出)，独立 POST 通过 |
| [Online Distillation with Cyclic Domain Shifts](https://arxiv.org/html/2304.01239v1) | 2023-04-05 | 循环域分别评估适应和再遇旧域；2 + 2 + 2 = 6 | 标准完成 | 仅报告：拼接数据流及有限回放的测量，不作部署建议 |
| [X-TIME](https://arxiv.org/html/2304.01285v1) | 2023-04-05 | 把树路径阈值组织为 CAM 并行匹配与输出规约；2 + 2 + 2 = 6 | 标准完成 | 仅报告：电路／网络模拟，原文倍率互换不采用 |
| [XSGD](https://arxiv.org/html/2304.01295v1) | 2023-04-05 | 将平行合成句训练成跨语提示，再由架构统一读出；2 + 2 + 2 = 6 | 标准完成 | 仅报告：机器翻译与领域标签共同限制迁移 |
| [AMG](https://arxiv.org/html/2304.01452v1) | 2023-04-05 | 分开删注意力头参数和删 key/value 位置；2 + 2 + 2 = 6 | 标准完成 | 仅报告：只取普通 ViT/ImageNet 粒度，不推可部署时延或其他用途 |
| [Imbalanced learning with vision-language models](https://arxiv.org/html/2304.01457v1) | 2023-04-05 | 分开线性读出、局部 decoder 和长尾损失，按类支持分评；2 + 2 + 2 = 6 | 标准完成 | 仅报告：干净的分项反例，不允许由 overall 遮盖尾部 |
| [Learning to Name Classes](https://arxiv.org/html/2304.01830v1) | 2023-04-05 | 仅训练已标注类的名称 embedding，并使其与原类名共同消费；2 + 2 + 2 = 6 | 标准完成 | 仅报告：不同监督权限的性能不合并为统一零样本声明 |
| [SLPerf](https://arxiv.org/html/2304.01502v1) | 2023-04-05 | 改切点和聚合入口会变中间值、梯度通信；2 + 2 + 2 = 6 | 标准完成 | 仅报告：明示负载、跨网与分片差异，不给隐私保证 |
| [GAP](https://arxiv.org/html/2304.01552v1) | 2023-04-05 | 按任务和内循环步生成正定预条件；2 + 2 + 2 = 6 | 标准完成 | 仅报告：普通 few-shot 的代数和测量条件，不转为 LLM 配方 |
| [Feedback Alignment](https://arxiv.org/html/2304.01406v1) | 2023-04-05 | 分开反馈提供的目标信息与梯度的精确对齐；2 + 1 + 2 = 5 | 标准完成 | 仅报告：普通小型分类性能与解释边界，不扩至生物机制 |
| [Slavic ICL](https://arxiv.org/html/2304.01922v1) | 2023-04-05 | 区分跨语指令微调、多语预训和目标语言任务监督；2 + 2 + 2 = 6 | 标准完成 | 仅报告：语言、任务和适配权限有限，不能以平均推通用 ICL |
| [AToMiC](https://arxiv.org/html/2304.01961v1) | 2023-04-05 | 文章段落与候选媒体的测量牵涉不完整相关标注、caption 权限、库规模；2 + 2 + 2 = 6 | 标准完成 | 仅报告：保留量尺和证据权限，不将分数当真实相关性 |
| [ALBA v2](https://arxiv.org/html/2204.02352v2) | 2023-04-05 | 重要修订：异步和同步制约在有限服务台、冷起请求模拟中的差额；不重复评分 | 深入完成 | 仅报告：模型和模拟条件，不代部署验证 |
| [MP-DocVQA v2](https://arxiv.org/html/2212.05935v2) | 2023-04-05 | 重要修订：46K 问答／约 6K 文档，纠正页图分母 60K→48K；不重复评分 | 深入完成 | 仅报告：复现身份，不猜删页机制或榜单变化 |
| [EMO v3](https://arxiv.org/html/2301.01146v3) | 2023-04-05 | 重要修订：两条局部运算按半通道并联的新增对照；不重复评分 | 深入完成 | 仅报告：不能把配置及宽度变化化约为调度顺序 |
| [Latent Diffusion Prior v2](https://arxiv.org/html/2302.08510v2) | 2023-04-05 | 重要修订：新增代理与去成分比较，限定特定图文评估；不重复评分 | 深入完成 | 仅报告：无独立几何真值，不改世界状态论证 |
| [CXL 测量说明 v2](https://arxiv.org/html/2303.15375v2) | 2023-04-05 | 重要修订：旧通道对照上界和删除的写入比例不能沿用；不重复评分 | 深入完成 | 仅报告：修订既有口径，不构成新的 CXL 性能结论 |

## 4. 证据与知识整合

[首批证据底稿](../_sources/daily-20230406/DISCOVERY.md#首批确版正文证据)保留确版位置与比较口径。下面只采用机制和反侧，不引用推广性的发布承诺。

### [Empirical Design in Reinforcement Learning](https://arxiv.org/html/2304.01315v1)

§§2.2–2.7、3.2：固定 ESARSA 任务与交互预算，不同 trial 的回报形状仍可显著不同；用一批新 seeds 复测调出的参数，只回答已选参数性能，不能消除哪档参数会被选到的不确定性。分别记录部署可负担的搜索和反复执行整个搜索的结果，不编造通用 seed 下限或新 RL 算法。

### [Pythia](https://arxiv.org/html/2304.01373v1)

v1 §3.3/Figs. 4–5、App. C.2：deduplicated suite 按每个 checkpoint 实际见到的数据前缀计数，分别测有限算术和 4-shot TriviaQA。早期或较小模型即使见过高频项，也可能没有相应行为；相关差常随阶段和规模变，但模型容量、训练与题的难度不能被同样的曝光口径自动隔离。[同窗公开说明](../_sources/daily-20230406/DISCOVERY.md#pythia-同家族早期材料)追记了统一 batch、早期 checkpoint、LR 下限与实现同时改变，不冒作同一天重训权重首发或任一因素单独提升。Ch28 把每个检查点的行为与聚合曲线分开；此处留该实测人口。

### [Blockwise Compression](https://arxiv.org/html/2304.01483v1)

v1 §§3.1–3.4/Tables 2–4：算子和中间值分别配置精度，Tables 2–3 给精度矩阵与子集。Table 4 的 BERT-base MNLI-m 基线、INT8、INT4/8 为 `83.61`、`82.14`、`80.08`；仅嵌入/FFN 量化的 INT8/FP32 行不代全低位。§3.3.3 的平方根关系有直接数学反例，保留为实现缺口，不用它证明数值正确、与浮点等价或硬件加速。

### [Text-Conditioned Sampling](https://arxiv.org/html/2304.01515v1)

v1 §§3.1–3.2/Tables 5–6：选定试图返工的 token，并按空间频率在不同位置施加保持权重。TCTS 加 FAS 的 FID-30K `16.69→15.39`、MID-L `27.82→27.79`，两指标不同向。16 步完整策略对 50 步 Uniform 的相对时间 0.45，额外 scorer 每步仍付费，不把跨步配置称为单步、同 NFE 或完整服务提速。

### [Unsupervised Improvement of Factual Knowledge](https://arxiv.org/html/2304.01597v1)

v1 §§3–4/Tables 1–2：同 Wikipedia/词表条件的 TREx MRR，均匀、只加权、只改遮盖、兼用为 `0.578/0.592/0.616/0.625`，兼用在 CoLA 反退。可变组实际平均遮盖约 19%，不能排除监督人口或密度的作用；统计矩阵约 2 小时及 11 GB 也须计费。只采指定 BERT 型训练与评估，不外推所有语言模型。

### [Verifiable and Reproducible Human Evaluation for Text-to-Image](https://arxiv.org/html/2304.01816v1)

v1 §§4–5.3/Table 2：同 COCO 题目下，CogView2 和 SD 的 FID `29.57/32.19`，人工 fidelity 却 `2.19/3.09`；CLIPScore 更高也不一定带来更高的人评 alignment。COCO 和 DrawBench 的 fidelity α `0.41/0.13`，提示和标注人口不同。保留真实分母、评估维度、人工代价和小样本不稳；不将任何一项当通用 ground truth。

### [REFINER](https://arxiv.org/html/2304.01904v1)

v1 §§3/5/6.1：训练 critic 定位普通任务的中间错误，并以其反馈促使 generator 再输出；固定 generator 的方程 EM 由不在推理用 critic 的 `39.8` 至完整 `47.2`，oracle 的 `66.0` 还用三轮。加入较噪反馈能退步；中间准确、最终准确、修订次数及反馈成本分别报告，不把过程评分当真实内部解释。

### [Strong Baselines for Parameter Efficient Few-Shot Fine-tuning](https://arxiv.org/html/2304.01917v1)

v1 §§5–6/Fig. 7：只调 LayerNorm 或缩放 softmax 前权重的比较随预训练来源和域改变。大域移在末层适配可退，加入较早层可能恢复；墙钟随是否需要穿过冻结主干的反传而变，不能由可训参数量代替激活、梯度费或专用质量回归。

### [XTR](https://arxiv.org/html/2304.01982v1)

v1 §§3–5/Table 7：首阶段选 token 的训练，使打分能用已经找到的 token；缺项以同 query token 的第 k′ 名近邻得分估补。同 scorer 的 MS MARCO dev 上 T5-ColBERT 和 XTR MRR@10 `27.7/37.4`，XTR 不估补是 `22.6`。4000× 是假设下的重评分 FLOPs 估计，不含编码、查索引、向量搬运与请求时间，不能代服务预算。

### [LLM-Adapters](https://arxiv.org/html/2304.01933v1)

v1 §§3.3–3.4/Table 1：同 LLaMA-7B 骨干的 LoRA／串行适配平均 `59.0/53.9`，换 BLOOM-7.1B 为 `26.5/38.1`；位置、参数量和有些任务下适配形态改变，即使用两张 3090 也不是严格同费用。不从 7B 监督和 175B zero-shot 比例引出模型替换结论。

### [Segment Anything 官方公开工件](https://github.com/facebookresearch/segment-anything/tree/b47d02d68c308672751be29742fcef02a86e2f02)

公开主支 [原小时记录](https://data.gharchive.org/2023-04-05-13.json.gz) `28222107583` 绑定 b47d02d。确版 predictor 设置图像时清旧状态、保存尺寸并编码；同图每次以点、框或可选上轮低分辨率掩码驱动读出，质量分和多个掩码都不是独立验证。未下载训练数据、权重或运行，不拿后日论文中的实验来补这份工件。

### [Online Distillation with Cyclic Domain Shifts](https://arxiv.org/html/2304.01239v1)

v1 §§III–IV/Table 1：同一 SegFormer 供间歇伪标签，TinyNet 以新样本和历史缓冲更新。拼接两种反复出现的域，用教师伪标签及有限真标签分开读数；无记忆、FIFO 与均匀缓冲的组内比较伴随不同访问／更新策略。历史保留可以改善再遇分域，不能证明新域永远更好；连同教师前向、每个缓冲条目与重放量计费。不采监控或真实驾驶结论。

### [X-TIME](https://arxiv.org/html/2304.01285v1)

v1 §§III–IV：把通向叶节点的特征阈值区间映射到模拟 CAM 阵列，由匹配结果读取叶值，再经互连复制、聚合。256 叶是两个 128 行阵列堆叠的容量工作点；更深更宽需计切分、路由和读写。对照是 SST 周期模拟与 V100 实测的比较，16 nm 面积／功耗基于已有器件和 PDK 推估；摘要和正文互换两个倍率，不采任一倍率、实硅或普遍效能。

### [XSGD](https://arxiv.org/html/2304.01295v1)

v1 §§3–5：以自动翻译的 SGD 平行句做动态遮盖和批内对比，使短提示在相同 NLI 式分类接口迁移。所报六语言意图均值，长度 16 的普通 prompt `90.0` 对对齐提示 `91.4`，但无统一自然目标语训练集。比较保机器生成语言、schema 和提示授权；跨语均值不能推出真实对话质量或原生语料等效。

### [AMG](https://arxiv.org/html/2304.01452v1)

v1 §§III-A–D、IV Table III：注意力头结构化删除投影通道，可减参数；key/value token 选减则改变交互位置，不自动减参数。ImageNet 上 ViT-Small 25% head 剪枝的 top-1 轻微回退（0.1 点），部分 25% token 的小模型配置没有同方向回退。需分理想计算量、离线选层、索引和实际内核；不采个人追踪结果、实现或部署。

### [Imbalanced learning with vision-language models](https://arxiv.org/html/2304.01457v1)

v1 §§3–4：冻结主要视觉特征后增加轻量读出，分开监督目标和多寡类。ImageNet-LT，线性探针整体 `67.38` 对 decoder+Softmax `75.05`，few-shot 为 `18.97/49.10`，冻结零样本同分项仍 `69.64`，说明训练读出获整体增益不代表每个稀类都改善。长尾权重、A100 训练占用与训练次数是另付费用，不能由已知分类推出所有 VLM 更强。

### [Learning to Name Classes](https://arxiv.org/html/2304.01830v1)

v1 §§3–4.3/Table 1：只给有局部真实图像标注的类别学习名称 embedding，另外使用原文本名称。base/new 的组内 Ours 是 `82.7/73.1`，零样本 CLIP* 为 `69.4/74.2`，CoOp `82.6/64.1`；熟悉类变好不意味着真未见类同比改善。应分开学过名称、未学名称与混合候选的竞争，记录新旧类与模板来源。

### [SLPerf](https://arxiv.org/html/2304.01502v1)

v1 §4.2.4/Table 6–7：比较中间激活聚合、额外客户端模型聚合和按阈值减少通信。在 MNIST 把客户端切到第二卷积层可显著减少消息量，而同类改变切点在 CIFAR-10 并不保证减少。指标为一 epoch 实际消息 MByte，不等端到端时延、梯度可恢复性或隐私。按激活／反传、聚合和本地费用分开。

### [GAP](https://arxiv.org/html/2304.01552v1)

v1 §§3–4：从梯度形状/方向构成任务及步依赖的正定预条件，不等以步长缩放所有参数；去掉 SVD 的近似成为常量矩阵。普通 few-shot 去预条件与保留的 1-shot 约 `48.23/54.86`，近似跨域反退较多，且参数只增少许不表示完整 SVD 成本小。受限任务和矩阵假设之外无普遍收敛或更省训练结论。

### [Feedback Alignment](https://arxiv.org/html/2304.01406v1)

v1 的冻结输出权重对照、Fig. 7：普通小网络的固定随机、非线性与目标反馈并不严格等于 BP，网络仍可通过可读出目标信息降低损失；关闭输出更新时隐层可读性与完整预测改善不一致。二值任务与 MNIST 在这组以 one-hot/MSE 建模，不能推任意大模型可去掉反传，更不作生物机制或应用结论。

### [Slavic ICL](https://arxiv.org/html/2304.01922v1)

v1 §§4–6：截开已有多语／英语指令模型的比较与作者固定目标语 QA 数据、只变英语配置的自训对照。已有多语模型多数更好，但 Czech 两个 sentiment 切片出现模型用英语回答、相应落后；作者结果不支持只按预训练语言标签决定在新任务调用。保目标语真实监督、任务与示例权限，以及本机不同样本的推理开销。

### [AToMiC](https://arxiv.org/html/2304.01961v1)

v1 §§4–6：真实文章段落与媒体关联是稀疏 proxy 标注，caption 与正文可见权限不同；作者 R@k 是「取回正例／已标正例」，不是 top-k 中至少一个的 Success@k。Base 的 text-to-media test，使用额外 captions 的 BM25 MRR@10 `0.359`，ViT-G-14 `0.089`，不作同权限对比；放大检索库 native 指标退步。应保留标签不完整、caption 可得性、索引规模与真实关联验证。

### [ALBA v2](https://arxiv.org/html/2204.02352v2)

Replace #444。v1 已有模型与稳定性讨论，v2 §5 补有限服务台模拟的异步／同步冷启及排队峰值，结论随到达、启动、控制器假设变化；不是 GPU 资源真实就绪或线上 SLO。

### [MP-DocVQA v2](https://arxiv.org/html/2212.05935v2)

Replace #502。v2 页图由 60K 改 48K，问答与文档的约数未变，并指向可见工件。该修订有复现分母意义，不证明哪些页被删除、数据划分调整或仓在该日首次公开。

### [EMO v3](https://arxiv.org/html/2301.01146v3)

Replace #511。新增半通道并联与原串联工作点 `78.1/78.4` top-1、`964M/903M` FLOPs；宽度、流路和实现共变。只保留「并联形态不自动减少总费」的实证反侧，不推广到所有硬件与模型。

### [Latent Diffusion Prior v2](https://arxiv.org/html/2302.08510v2)

Replace #528。只采用新增的确版固定组件、153 prompt 与去成分的文本—外观代理比较。在其 Latent NeRF 结果中两种 CLIP feature 得分分别改善，但渲染结果可与文字相似而非独立可测几何，不能据此认证多视点事实。

### [CXL 测量说明 v2](https://arxiv.org/html/2303.15375v2)

Replace #564。只作旧数字的纠正：同类的一通道远端／本地表述上界由 `2.7` 改 `2.5`，同处不再列 `2.6×` 写入差。不是新方法或另一次测量，旧数字不得在该设置沿用；不改变其他范围判断。

## 5. 缺口与下一步

**本窗终态保留项。** §2 的同期目录缺口不用于正面证据、Books 或无遗漏断言。达到 UTC 04-04 16:00 至 04-05 16:00（右端不含）可裁切的第一方原件或可核具名公共事件，再定点重开相关来源。混元仅用户恢复后重开。BCT 的有冲突公式不用于正面证据、Books 或正确性／无遗漏断言；取得确版可复查实现、修订及边界对照才定点重开该命题。

## 6. 复核

复核者：主协调，非本日报及书稿作者

结论：通过

[整日独立复核](../_sources/daily-20230406/FINAL_INDEPENDENT.md)复看窗口和实际原榜、27 项确版证据、五项改版差额和具名排除，确认 Blockwise Compression 的 MNLI-m 定位为 Table 4。[两处 Books 实际写后](../_sources/daily-20230406/BOOKS_POST_INDEPENDENT.md)均通过；不把来源抽查记作全榜逐项审阅。
