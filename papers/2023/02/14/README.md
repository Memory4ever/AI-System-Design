# Daily Research — 2023-02-14

**规范：** V3
**窗口：** 2023-02-13 ～ 2023-02-13
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-26T10:05:31+08:00

## 1. 结论

本窗纳入 12 个 v1 家族和五项重要修订，已过独立准入校准。可读 256k 不等同于长示例在任务上有益；ASR 使用读音辅助修正的收益以额外推断时间为代价。五项更版分别补了类条件扩散、工业检索蒸馏、提示的 base-to-new 泛化、冻结编码器配对库的规模/超参对照，以及对象幻觉指标定义的部分纠错。原榜 443 行与 DataCite 574 项登记范围不同，均不计作全文审阅量。机构历史目录的缺口按 §5 隔离；Ch24 反向状态单段已按独立 PRE 写入，独立 POST 已通过。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [官方 News RSS](https://openai.com/news/rss.xml) 1,492 项按 UTC `[02-12 16:00, 02-13 16:00)` 裁为 0，官方 Research 精确 CDX 200 空。 | 受阻 | RSS 切片已查；Research 需可读同期目录/本窗具名原件。 |
| SRC-ANTHROPIC | 官方 Research/News 的当窗 CDX 空；[Research 最近 03-09](https://web.archive.org/web/20230309171557/https://www.anthropic.com/research) 与 [Claude 官方发布](https://www.anthropic.com/news/introducing-claude) 都不在本窗。 | 受阻 | 需要当窗可读同期目录或具名公版正文。 |
| SRC-GOOGLE-AI | [Google Blog Atom](https://blog.research.google/feeds/posts/default?published-min=2023-02-12T16%3A00%3A00Z&published-max=2023-02-13T16%3A00%3A00Z&max-results=50) 为零，Pubs 精确页与原年度载荷通配 CDX 均空，Availability 询 Pubs 超时；旧 [DeepMind Blog 最近 02-16](https://web.archive.org/web/20230216145333/https://www.deepmind.com/blog) 在次日以外。ViT-22B 当窗原稿已由 arXiv 找到，机构重发不另计。 | 受阻 | Atom 已查；Pubs/DeepMind 的日级目录不由当前索引或邻页代替。 |
| SRC-META-AI | [同窗 Newsroom](https://about.fb.com/wp-json/wp/v2/posts?after=2023-02-12T16%3A00%3A00Z&before=2023-02-13T16%3A00%3A00Z&per_page=100&_fields=link%2Cdate_gmt%2Ctitle) 一条地区负责人任命；[FAIR 同窗首页](https://web.archive.org/web/20230213124414id_/https://research.facebook.com/publications/) 实取十卡，标签未见 02-13。 | 受阻 | 动态后续分页不能由首页或 Newsroom 代验。 |
| SRC-QWEN | [阿里云通义具名发布](https://www.alibabacloud.com/en/press-room/alibaba-cloud-unveils-new-ai-model-to-support?_p_lc=1) 04-11，开放 Qwen 模型亦晚于此。 | 不适用 | 只限本清单 Qwen 路线。 |
| SRC-DEEPSEEK | 官方站对应精确窗的 CDX 为空，[DeepSeek-Coder 具名资料](https://github.com/deepseek-ai/DeepSeek-Coder)只是后发边界。 | 受阻 | 缺本日可核的历史研究目录或具名技术发布。 |
| SRC-MOONSHOT | Kimi 官方 Blog 精确 CDX 空；当前 [官方项目帮助](https://www.kimi.com/en/help/new-user-guide/overview) 不是当年原始目录。 | 受阻 | 缺本日可核的历史研究目录或具名技术发布。 |
| SRC-TENCENT-HUNYUAN | 用户要求暂停，本窗未访问。 | 受阻 | 只在明确解除暂停时重开。 |
| SRC-ZAI | Research 精确 CDX 空，[GLM-130B 原仓当窗默认分支](https://api.github.com/repos/THUDM/GLM-130B/commits?since=2023-02-12T16%3A00%3A00Z&until=2023-02-13T15%3A59%3A59Z&per_page=100) 实返 200 空列。 | 受阻 | 默认分支不代当年技术目录或论文原发。 |
| SRC-BYTEDANCE-SEED | [现行官方年度接口](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&page_token=0&count=20&order_desc=true) 类型 1–4 各一页，`total=0; has_more=false`。 | 已检查 | 限本次接口回填内容，不当历史完整。 |
| SRC-BAIDU-ERNIE | [ERNIE 原仓默认分支当窗查询](https://api.github.com/repos/PaddlePaddle/ERNIE/commits?since=2023-02-12T16%3A00%3A00Z&until=2023-02-13T15%3A59%3A59Z&per_page=100) 实返 200 空列；旧 Blog CDX 空。 | 受阻 | 仓库变更切片不代同期技术发布。 |
| SRC-XIAOMI-MIMO | [官方首代项目披露](https://www1.hkexnews.hk/listedco/listconews/sehk/2025/0527/2025052700616.pdf#page=3)首个开源推理语言模型目录晚到 2025-04。 | 不适用 | 只限本清单 MiMo 路线。 |
| SRC-MINIMAX | 中英官方 Blog 精确 CDX 重试均为 200 空；[公司沿革](https://ir.minimax.io/corporate-information/company-profile)仅确认窗前已存在。 | 受阻 | 无同期可核研究目录或具名技术原发；不按项目未成立处置。 |
| SRC-ARXIV | [同期 CS replay](https://web.archive.org/web/20230213210638id_/https://arxiv.org/list/cs/new)页头 `announced Mon, 13 Feb 23`，New #1–226、Cross #227–258、Replace #259–443；[窗内 DataCite 与主题停点](../_sources/daily-20230214/DISCOVERY.md#原榜边界)，[独立准入](../_sources/daily-20230214/ADMISSION_COORDINATOR.md)。 | 已检查 | 按主线主题收窄；不把原榜行数作逐篇审阅或全球首次的证明。 |

按需会议补证：BEST 同家族 [AAAI 技术日程 #2319](https://aaai-23.aaai.org/wp-content/uploads/2023/01/Updated_AAAI-23-Technical-Schedule-FEB09.pdf#page=33)及[海报日程](https://aaai-23.aaai.org/wp-content/uploads/2023/01/Sunday-February-12-Poster-Session-Schedule-1.pdf#page=1)；夏威夷 02-12 的 09:30 oral / 18:00 poster 是北京时间 02-13 的 03:30 / 12:00。仅证同窗同家族的安排，不是实际发言、海报或正文公开顺序。

## 3. 候选与判断

[主线程独立首批回执](../_sources/daily-20230214/ADMISSION_COORDINATOR.md)核过 12 个 v1、5 项重要修订以及代表排除，非日级终审。日期按实际 arXiv 公告，不用提交或档存时间代替。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [EvaLM v1](https://arxiv.org/abs/2302.04931v1) | 2023-02-13 | 分开长输入可读性和多示例任务增益；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MODEL-LONG-CONTEXT` [Ch22](../../../../books/part-02-model/22-long-context.md)明确长度预算和实际读取/质量分开验收；不追加此实现参数。 |
| [Invariant Slot Attention v1](https://arxiv.org/abs/2302.04973v1) | 2023-02-13 | 按 slot 的参考系更新 K/V 与重建，使姿态与外观可分别表示；2 + 2 + 2 = 6 | 标准完成 | 仅报告：局部二维对象分解的选择，对 slot 数及对象场景敏感，不推为任意多模态表征的几何合同。 |
| [Code Language Models for APR v1](https://arxiv.org/abs/2302.05020v1) | 2023-02-13 | 防御性软件正确性测评中，给出错误行也可能降低修复率；2 + 1 + 2 = 5 | 标准完成 | 仅报告：普通 Java 缺陷下的评测反例，不是对运行语义或安全性的认证。 |
| [PATCorrect v1](https://arxiv.org/abs/2302.05040v1) | 2023-02-13 | 文本和音位共同决定编辑长度与并行解码，改变语音后处理取舍；2 + 1 + 2 = 5 | 标准完成 | 仅报告：英语 1-best 后处理，额外语音表示成本不能从 NAR 名义中省掉。 |
| [BEST v1](https://arxiv.org/abs/2302.05075v1) | 2023-02-13 | 手、上身姿态的联动量化给掩码预测提供离散目标；2 + 1 + 2 = 5 | 标准完成 | 仅报告：离散伪标签在孤立手语任务的对照，不授开放视频语义或额外 RGB 无成本。 |
| [ICDA with PVI filtering v1](https://arxiv.org/abs/2302.05096v1) | 2023-02-13 | 用下游条件预测的相对增益筛选 ICL 合成样本；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`TRAIN-DATA` [Ch27 合成与回归](../../../../books/part-04-training-system/27-data.md#synthetic-data从先生成再打分到-specification-compilation)把生成与任务验证分开，不把此过滤器当真值。 |
| [Example-Based Sampling v1](https://arxiv.org/abs/2302.05116v1) | 2023-02-13 | 以最优传输把无序点分配到栅格，换取卷积可用性；2 + 1 + 2 = 5 | 标准完成 | 仅报告：二维采样器与近似邻域，不能推任意稀疏 3D 拓扑或低成本采样。 |
| [NL to Planning Goals v1](https://arxiv.org/abs/2302.05128v1) | 2023-02-13 | 分开目标翻译、目标验证与求解；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`AGENT-PLANNING` [Ch79](../../../../books/part-07-agent/79-planning.md)将目标与完成证据显式化，不用可执行替代符合意图。 |
| [HIR v1](https://arxiv.org/abs/2302.05206v1) | 2023-02-13 | 将自产输出与反馈重新标成可达指令再做监督更新；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受限任务的可核答案与自产监督，不把已覆盖的反馈条件 SFT 扩成通用 RL 替代。 |
| [Mixed-Precision PTQ v1](https://arxiv.org/abs/2302.05397v1) | 2023-02-13 | 无标签校准的下游输出误差决定分组位宽，受候选格式和效率预算约束；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`INFER-TENSORRT-LLM` [Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md#校准人口与重构目标不能互相代替)已有代表性校准输入、下游响应敏感度和 artifact 分验。 |
| [ViT-22B v1](https://arxiv.org/abs/2302.05442v1) | 2023-02-13 | 并行层、QK 归一化和分片线性通信共同支撑规模化；2 + 2 + 2 = 6 | 标准完成 | 仅报告：此 TPU/图像训练配方缺逐改动完全隔离的 22B 对照，不作规模律或服务结论。 |
| [Star-Shaped DDPM v1](https://arxiv.org/abs/2302.05259v1) | 2023-02-13 | 非 Markov 前向与尾部统计耦合，改变反向过程的充分状态；2 + 2 + 2 = 6 | 深入完成 | 整合：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24 DDPM](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#ddpm从可采样的加噪过程得到训练目标)已实写一段，[PRE](../_sources/daily-20230214/SSDDPM_PRE_INDEPENDENT.md)通过，[实际 POST](../_sources/daily-20230214/SSDDPM_POST_INDEPENDENT.md)通过。 |
| [PFGM++ v2](https://arxiv.org/abs/2302.04265v2) | 2023-02-13 | 重要修订：补同类条件配置下中间维数 vs 高斯极限；不重复评分 | 深入完成 | 仅报告：新增作者图像比较不能支持改写扩散训练稳定性。 |
| [PROD v2](https://arxiv.org/abs/2209.13335v2) | 2023-02-13 | 重要修订：新增非公开工业检索数据上的蒸馏对照；不重复评分 | 深入完成 | 仅报告：新对照不提供生产效果或新蒸馏机制。 |
| [PLOT v2](https://arxiv.org/abs/2210.01253v2) | 2023-02-13 | 重要修订：同 RN50/16-shot 的 base-to-new 组合对照；不重复评分 | 深入完成 | 仅报告：验证有限组合，不要求改变 multimodal prompt 约束。 |
| [ASIF v2](https://arxiv.org/abs/2210.01738v2) | 2023-02-13 | 重要修订：较小编码器与图库规模对照、超参迁移反例；不重复评分 | 深入完成 | 仅报告：版本增加敏感性证据，不足以把图库作为跨域统一校准。 |
| [ObjMLM v2](https://arxiv.org/abs/2210.07688v2) | 2023-02-13 | 重要修订：部分更正 CHAIR-i 的分母与原定义归属；不重复评分 | 深入完成 | 仅报告：残留叙述与公式相冲突，书中不采用该稿冲突口径。 |

## 4. 证据与知识整合

### [EvaLM v1](https://arxiv.org/abs/2302.04931v1)

[EvaLM v1 §§3.1–3.3、4.2/4.4、Table 2](https://arxiv.org/html/2302.04931v1#S4.T2)：循环位置与分段编码配合 8k 预训练/MSIT 和 16k 的 MSIT+。1.3B 结果中 vanilla、单示例 IT、MSIT 的跨任务最佳 accuracy 均值是 57.0、56.9、59.4，平均对应输入 7,337、8,141、12,558 token；350M 的 MSIT 与 vanilla 均为 53.9。报告在一张 80GB A100 可编码 256k，§4.4 的 PG-19 PPL 与 ICL 任务准确率是两条证据，不是 256k 示例效用或固定成本单变量对照。

### [Invariant Slot Attention v1](https://arxiv.org/abs/2302.04973v1)

[Invariant Slot v1 §§4.1–4.2/5.2–5.3、Table 2](https://arxiv.org/html/2302.04973v1#S5.T2)用注意力权重估位置和尺度、把 slot 相对格点送进 K/V 和解码；每个 slot 新维度的 K/V 并非免费。加旋转在 MultiShapeNet 全量 FG-ARI 69.8→77.7，但固定四对象子集 86.5→80.7；作者还观察到过分割，不能把图像内的局部等变当真实几何恢复。

### [Code Language Models for APR v1](https://arxiv.org/abs/2302.05020v1)

[APR v1 §§III.B、IV.B / Table III](https://arxiv.org/html/2302.05020v1#S4.SS2)新增 HumanEval-Java 以减轻传统公开基准的训练重复风险；相同模型有/无错误行对照，PLBART-base 正确修复 72→36，论文比较的是一般编译和功能测试，不意味着数据绝无泄漏、任何定位提示都有害，或能认证安全。

### [PATCorrect v1](https://arxiv.org/abs/2302.05040v1)

[PATCorrect v1 §§3.2–3.3、4.1、Tables 2/4](https://arxiv.org/html/2302.05040v1#S5.T2)将 1-best 转成音位输入，联合文本预测编辑长度后并行解码。LibriSpeech/Common Voice 来自 Conformer/Jasper/QuartzNet；联合测试 WER 由 FastCorrect 25.32% 到 cross-attention 24.72%，仍高于 AR 的 22.82%；单 GPU LibriSpeech 后处理是 22.25→36.92 ms/句（同表 AR 246.74）。不是整条 ASR 服务延迟；该表的设备型号/精度/并发未逐行披露。

### [BEST v1](https://arxiv.org/abs/2302.05075v1)

[BEST v1 §§3.1–3.3 / Table 6](https://arxiv.org/html/2302.05075v1#S4.T6)将左右手与上身联合编码、两手共享手部码本，随机遮手或上身后预测其离散目标；MSASL1000 的 P-I 从分开 VQ 55.87 到耦合 58.82，P-C 从 52.16 到 54.87；另有 RGB 融合，不能给纯姿态归因。AAAI 的安排同窗，不称最早正文唯一渠道。

### [ICDA with PVI filtering v1](https://arxiv.org/abs/2302.05096v1)

[ICDA v1 §3.2 / Table 2](https://arxiv.org/html/2302.05096v1#S5.T2)比较有无输入时同意图标签的对数概率再按类筛样本；OPT-66B 增广下，RoBERTa-Large 的 BANKING 10-shot 86.08→88.64（M 档），HWU full-shot 同档 92.13→92.12。生成、训练有输入/无输入的评价器及阈值选择均计费；不能从 few-shot 推广到充分标注，也不能把判别器的效用当标签真实性。

### [Example-Based Sampling v1](https://arxiv.org/abs/2302.05116v1)

[点集扩散 v1 §§3.2、4.1–4.2](https://arxiv.org/html/2302.05116v1#S3.SS2)在非分层样本上用最优传输一对一分配栅格，保存偏移让 CNN 消费近似空间邻接；Fig. 2 等在二维单位方形，对原采样器和 Leimkühler 做频谱/几何比较，训练点数 64/256/1024、另验 576/4096，部分异向基线重构使用新 2D 频谱损失，不能视作所有预算匹配。匹配及生成费用都在，边际谱改善不保度量全等。

### [NL to Planning Goals v1](https://arxiv.org/abs/2302.05128v1)

[NL-to-goal v1 §§III–V / Table II](https://arxiv.org/html/2302.05128v1#S5.T2)将目标翻译与 planner 分开，分别评格式、物理可行和不附加谓词。Blocksworld 明确堆叠严格 98.67%，歧义仅 14.50%；ALFRED-L 取指定数量在 2 改 3 时 96→74%。仅普通文字/积木和家务抽象任务，plan 能执行不等于用户意图被正确编码或执行安全。

### [HIR v1](https://arxiv.org/abs/2302.05206v1)

[HIR v1 §§4.2–4.3/6.1–6.3](https://arxiv.org/html/2302.05206v1#S6.T2)将自产子输出按实际达到的指令重标并离线监督，仍要采样、任务可核反馈和重标；在 FLAN-T5-large 的 BigBench 12 项中 5 对象跟踪 17.0（有真值 SFT）→61.2，但 Word Sorting 24.7→3.4，算法/标签和调参不是通用同预算胜负。

### [Mixed-Precision PTQ v1](https://arxiv.org/abs/2302.05397v1)

[PTQ v1 §§3.2–3.4、4.1–4.2](https://arxiv.org/html/2302.05397v1#S3.SS2)以逐量化器扰动后的网络输出 SQNR 建敏感度，按允许的 W4A8/W8A8/W8A16 和连接约束贪心分配；BERT Table 3 相同 bit-operation 相对预算 `r=0.5`，RTE 49.82→67.14，FP32 68.23；五组各 256 张图的实验只支持所测校准抽样更稳健，不授实际设备时延或全局最优。

### [ViT-22B v1](https://arxiv.org/abs/2302.05442v1)

[ViT-22B v1 §§2–4、Table 2](https://arxiv.org/html/2302.05442v1#S4.T2)将 Attention/MLP 同层并行以合投影，QK 归一化限制 logits，JAX/TPU 上对行列分片做异步通信重叠；224px frozen ImageNet 线性评价 e/14 89.26→22B 89.51，但 IN-R 94.33→94.27。层结构、训练配置、数据和尺度合在一起，不是固定预算下单机制归因或线上加速。

### [Star-Shaped DDPM v1](https://arxiv.org/abs/2302.05259v1)

[SS-DDPM v1 §§2.3–2.7、Fig. 3、§4.3](https://arxiv.org/html/2302.05259v1#S2.SS5)：给定干净样本，多个噪声时刻条件独立；消去干净样本后，反向单一当前状态通常不充分。对自然参数可分解为 `A_t f(x0)+b_t` 的指数族，固定维度加权尾统计可逐步累积；高斯匹配特例中与相应普通 DDPM 的联系在尾统计过程，不是原星形样本的联合分布相同。Fig. 3 的只看当前状态反例和 Beta 在 CIFAR-10 1,000 步最好 FID 3.17 是不同证据；不把 Beta 路径的互信息调度匹配或固定状态当作免采样、高于任意高斯模型或跨数据域无损。[Ch24 实际段落](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#ddpm从可采样的加噪过程得到训练目标)只补指数族充分尾统计及其训练、推理状态区别，[独立 PRE](../_sources/daily-20230214/SSDDPM_PRE_INDEPENDENT.md)已通过，[实际 POST](../_sources/daily-20230214/SSDDPM_POST_INDEPENDENT.md)已通过。

### [PFGM++ v2](https://arxiv.org/abs/2302.04265v2)

[PFGM++ v2 Table 1](https://arxiv.org/pdf/2302.04265v2)较 [v1](https://arxiv.org/pdf/2302.04265v1)新增 CIFAR-10 类条件 35 NFE 的子表：`D=2048` 对高斯极限最小 FID 1.74 对 1.79，均未给该行 Top-3 均值；不等同多次平均、训练稳定性或运行时延。

### [PROD v2](https://arxiv.org/abs/2209.13335v2)

[PROD v2 §5.7 / Table 7](https://arxiv.org/html/2209.13335v2#S5.T7)较 [v1](https://arxiv.org/html/2209.13335v1)新增私有 Bing-Rel/Bing-Ads；在同为 6 层学生、同用 12 层 DE/CE 教师的 12DE→12CE 与完整 PROD 对照，MRR@10 分别 43.81→44.37、24.07→24.82；Bing-Rel R@100 的 85.79 不及无蒸馏 12DE 的 85.81。没有新的线上随机对照或可复现数据。

### [PLOT v2](https://arxiv.org/abs/2210.01253v2)

[PLOT v2 App. A2.5 / Table A3](https://arxiv.org/html/2210.01253v2#A2.T3)较 [v1](https://arxiv.org/html/2210.01253v1)新增 CoPLOT 对 CoCoOp 的 base-to-new 对照，RN50 / 16-shot 同设定的 11 项均值 Base 75.7→75.9、New 64.6→67.6、调和 70.2→71.8，不是每个数据集都改善；原 adapter 扩展不重报。

### [ASIF v2](https://arxiv.org/abs/2210.01738v2)

[ASIF v2 Fig. 7 / Table 2](https://arxiv.org/html/2210.01738v2#Ax1.T2)较 [v1](https://arxiv.org/html/2210.01738v1)新增较小冻结编码器随成对图库增大仍有收益的有限对照；CIFAR-100 上 Pets 调参 60.9，CIFAR-100 本域 64.9，ImageNet1K 调参 63.3。须计参考库及超参验证，不能据此定一个通用阈值；可计算相似度不等看到统一语义空间。

### [ObjMLM v2](https://arxiv.org/abs/2210.07688v2)

[ObjMLM v2 §3.1](https://arxiv.org/html/2210.07688v2#S3.SS1)把生成中提到的对象数重新归为 [CHAIR 原式](https://arxiv.org/html/1809.02156)的分母；[v1](https://arxiv.org/html/2210.07688v1#S3.SS1)明确已用这个分母但误称为改进。v2 同节文字仍声称以全部真值对象为分母，和公式冲突；相关结果行未显示按另一口径统一重算。只引用定义更正，不为冲突口径下的模型排序背书。

## 5. 缺口与下一步

本窗终态保留项（不用于正面证据、Books 或无遗漏断言）：

只在取得所列原件后定点重开；不用空档存、邻日目录、仓库默认分支或暂停状态作零命中。

- OpenAI Research、Anthropic Research/News：需要覆盖 UTC `[02-12 16:00, 02-13 16:00)` 的可读研究目录/当日分页，或有日期与版本的具名官方原发。RSS 空切片、Anthropic 03-09 的邻页不填该缺口。
- Google Pubs、旧 DeepMind Blog：需要 Google Pubs 同期日级载荷或可核截图和链接的发布记录；DeepMind 需当窗历史 Blog 项/正文。已查 Google Atom 及 02-16 的 DeepMind 邻页，不用它们代替上述原件。
- Meta FAIR：实际首页十卡后，需同一窗的后续分页原始响应或不在十卡内的具名 FAIR 发布与可核日期。Newsroom 的任命公告不补研究目录。
- DeepSeek、Kimi、Z.ai、ERNIE、MiniMax：各需当窗历史官方研究目录/发布 API 的可读页或具名原发，不能将 §2 的后发项目或默认分支空记录替代论文/技术发布。
- Hunyuan：按用户指示暂停，未访问；仅在用户明确解除暂停时重开。

## 6. 复核

复核者：本对话协调者（非日报与 Books 新段作者）
结论：通过

[日级独立终审回执](../_sources/daily-20230214/FINAL_INDEPENDENT.md)复核实际 12 项 v1、五项重要修订、公告及来源窗口、分层排除、Books 处置与唯一新增段。已采用的 [首批准入](../_sources/daily-20230214/ADMISSION_COORDINATOR.md)和 [Ch24 实际 POST](../_sources/daily-20230214/SSDDPM_POST_INDEPENDENT.md)可按各自范围复用。V3 仅作接口复核，不消除外部保留。
