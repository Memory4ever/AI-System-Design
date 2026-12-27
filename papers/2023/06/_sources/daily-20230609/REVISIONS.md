# 2023-06-09 Daily：具名 Replace 差额

对应 [当期公告](DISCOVERY.md#公告原件)的 Replace #373–598，窗口为北京 2023-06-08。按版本史找当期版本，使用带页眉版本号的确版 PDF 看实际差额；相似 HTML、文件体积、投稿时戳和版本后缀都不单独证明内容变化或公开归属。以下不重复评分，不重报先行核心。本文件是作者侧记录，非独立签收。

## 有实质差额，提请独核

| 当期位置及比较 | 采纳边界与 owner |
| --- | --- |
| #518 GeLaTo：[v2](https://arxiv.org/pdf/2304.07438v2#page=6)→[v3](https://arxiv.org/pdf/2304.07438v3#page=8)，v3 投稿 06-07 08:23:55Z | v2 已有 tractable proxy/HMM 约束与动态规划，不能重报机制首发；v3 把抽样过程落成 Algorithm 1，扩写 §4 和 Appendix B 的人工评估，并新增 CommonGen 开销表。v3 表 2 同 A100 40GB、每个概念数随机测 100 个 dev 样本：三个概念，无监督 A*esque 472.9 s、GeLaTo beam16 13.5±4.4 s；监督设定 A*esque 8.5 s、GeLaTo beam16 11.1±2.8 s、beam128 49.8±20.8 s。预算顺序会翻转；不是实测并发吞吐，不省 HMM 训练和约束状态成本。HMM 的可计算条件分布不等于精确得到原 LM 条件分布，词项满足与文本质量分验。归 `MODEL-SAMPLING` Ch20；暂只报版本新增的对照。 |
| #515 ImageReward：[v2](https://arxiv.org/pdf/2304.05977v2#page=4)→[v3](https://arxiv.org/pdf/2304.05977v3#page=4)，v3 投稿 06-06 19:13:51Z | v3 新增 §2.3、表 1 和图 3 的模型排序读口。六个受测版本在真实用户提示上，ImageReward 与人工排名 Spearman 1.00、CLIP .60；换到 MS-COCO 2014 时 ImageReward .77，而 zero-shot FID 对该用户提示人工排序为 .09。COCO 和用户提示不同人口，DALL-E 2 的 FID 又取自引文；不把相关性差都归因指标本身。图 3 归一化按各模型、剔除异常点，不能在图上读跨模型绝对分差。v3 表 3 的逐提示 preference 样本与 Recall/Filter 样本也不同。ReFL 与 reward model v2 已有；这里只收评价人口/粒度差额，归 `PLATFORM-EVALUATION-SYSTEM` Ch66。 |
| #537 PTQD：[v1](https://arxiv.org/pdf/2305.10657v1#page=8)→[v2](https://arxiv.org/pdf/2305.10657v2#page=13)，v2 投稿 06-07 02:21:58Z | 页 13 起新附录 A 把校正式列到 DDIM 分支，B 加残余量化噪声的统计检查，C 加视觉结果。主表 1 的 ImageNet LDM-4/250 步/η=1.0/scale=1.5，Q-Diffusion MP FID 9.97、完整校正 6.44、FP32 5.05，是 v1 已有读口，不当成新实测或 deterministic DDIM 验证。附录的统计与 Eq. 推导不授所有步的噪声服从正态，也不把 bit operations 当 wall clock。归 `INFER-TENSORRT-LLM` Ch49 的量化误差与求解器条件。v3 不混入：它在 06-08 01:26:05Z 才投稿，并实际出现在 [Fri 9 Jun edition](https://web.archive.org/web/20230609003346id_/https://arxiv.org/list/cs/new) 的 Replace #574。 |
| #552 TTT-NN：[v1 Figure 8](https://arxiv.org/pdf/2305.18466v1#page=9)→[v2 Figure 8](https://arxiv.org/pdf/2305.18466v2#page=9)，v2 投稿 06-07 06:21:30Z | [v2 作者注](https://arxiv.org/abs/2305.18466v2)明示改图；核对两份 19 页 PDF，除首页版本/署名区，图形差在第 9 页，Figure 7 的 GPT2-Large 保留、Figure 8 的 GPTNeo 1.3B 六任务面板与坐标值确实改变，HTML 正文对比看不见这个改动。图上分别是 50 邻居前/后和逐步增加邻居的 bits/byte，不从柱高百分比读端到端推理收益。方法核心和此前小模型比较已存在；只用 v2 图表讨论该基线的域别/邻居数口径，需另算索引、查询时训练和每请求状态成本。归 `INFER-REQUEST-LIFECYCLE` Ch42；建议在日报标重要纠错，不直接进入书稿。 |
| #415 Z-Code++：[v1](https://arxiv.org/pdf/2208.09770v1#page=7)→[v2](https://arxiv.org/pdf/2208.09770v2#page=14)，v2 投稿 06-07 17:13:29Z | 生成与理解一起预训练、FiE、低资源摘要及 XSum 人评已在旧版。v2 增 Appendix B 的 encoder 消融与 Table 13 GLUE 比较；可比较同一 joint fine-tune/test 协议的 encoder-decoder T5LARGE 平均 87.35 与 Z-Code++ 89.33，不与 dev 的 92.19 拼成同一个增益，encoder-only Z-Code++ 平均 91.23 低于 DeBERTaV3LARGE 的 91.37。结果不是通用生成能力或低成本证明。仅收明确区分 dev/test、训练模型与读口的新增证据，归 `TRAIN-PRETRAINING` Ch28。 |
| #450 Position-guided Text Prompt：[v1](https://arxiv.org/pdf/2212.09737v1#page=5)→[v2](https://arxiv.org/pdf/2212.09737v2#page=5)，v2 投稿 06-07 06:28:18Z | 核心位置提示未变，但 camera-ready 实改 Table 2：14M/220M 的 PTP-BLIP 第一组 R@1 84.2→81.5，对照 BLIP 80.6 不变；下一组 R@1 68.8→64.9。第 6 页 captioning 表也有变化，不能拿旧表的大幅差值描述新版本；没有运行谱系可归因于何种代码/数据改动。只收版本指标纠正，模型机制不重报，归 `MULTIMODAL-REPRESENTATION` Ch23。 |
| #457 Time-Conditioned Object-Centric Video：[v2](https://arxiv.org/pdf/2301.08951v2#page=8)→[v3](https://arxiv.org/pdf/2301.08951v3#page=8)，v3 投稿 06-07 15:54:03Z | v2 已有从无视角标签的多视图视频学习物体潜状态；v3 增 §3 对各种处理困难的分解、Table 1 的 OCLOC 对照及观察集遮挡分割读口，并将统计描述改为 5 seed mean±std，不和旧版 mean±standard error 拼。v3 的 SHOP-C 观察集 ARI-O：proposed 94.9±.4、OCLOC 29.3±.5，而 CLEVR-S 95.9±.3 对已有 MulMON(cond) 的 96.4±.1 并不获胜。限合成静态场景/多视角，不声称真实行动转移或动态通用世界模型，更不是普通相机标定结果。归 `MULTIMODAL-WORLD-MODELS` Ch25，仅收新增对照。 |

## 已有先行核心，关闭本轮再收

| 当期位置及比较 | 证据与停止理由 |
| --- | --- |
| #454 Tracr，[v3](https://arxiv.org/pdf/2301.05062v3#page=9)→[v4](https://arxiv.org/pdf/2301.05062v4#page=18) | v4 §§3、5 重排流程、加图示阅读说明与背景/相关工作；Appendix D 新讲同一 `frac_prevs` 的残差流如何看图。RASP 到权重的编译、toy sorting、以及压缩模型可保持近满分但层状态余弦不吻合，v3 §§4–5 已有（v3 S5.3 Fig. 9，v4 S5.3 Fig. 8）。有表达差额，不作新增机制或新的天然模型解释证据。 |
| #538 TextDiffuser，[v2](https://arxiv.org/pdf/2305.10855v2)→[v3](https://arxiv.org/pdf/2305.10855v3) | 两份 32 页确版 PDF 可读正文/表的差额主要是 v3 新 §7 使用声明、版本戳和换页；没有据此发现模型接口、训练、指标或实际 artifact 权限变化。只记作者范围声明的出现，不签到更改许可证或安全性能，核心不重收。 |
| #553 ADP-DM，[v1](https://arxiv.org/pdf/2305.18723v1)→[v2](https://arxiv.org/pdf/2305.18723v2) | 首次 v1 PDF 超时截断，重取后两版均是 14 页可读完整稿。抽对 §3、表 1–4 的步骤分组、校准与受测质量，文字差主要为署名单位和图表/断页调整；没有发现需要改量化设计或解释的表值。文件大小差异不作技术差额，先行核心不重收。 |
| #567 SQL-PaLM，[v1](https://arxiv.org/pdf/2306.00739v1)→[v2](https://arxiv.org/pdf/2306.00739v2) | 两份 16 页确版 PDF 的可读文本差为首屏标题分行、版本戳和分页标记；页图比较只见标题页及次页极小版面差，方法、Spider 评价和主体图表无可见技术改变。不把后续扩展 v4 混入本次。Google Cloud AI Research/DeepMind 署名是同一事件，只在机构行交叉引用。 |
| #576 APA，[v1](https://arxiv.org/pdf/2306.02231v1)→[v2](https://arxiv.org/pdf/2306.02231v2) | 两份可读稿的变化落在标题日期、Microsoft Research 实习致谢说明和版面位置；未从同一目标及核心实验表发现新结果。 |
| #587 ITI，[v1](https://arxiv.org/pdf/2306.03341v1)→[v2](https://arxiv.org/pdf/2306.03341v2) | 两份 78 页原件可读文本差为致谢人名和版本戳。对 inference-time 读出/真实性表未见证据变化；不以更晚 v3+ 的内容替 v2。 |
| #596 Deductive Verification，[v1](https://arxiv.org/pdf/2306.03872v1)→[v2](https://arxiv.org/pdf/2306.03872v2) | 首页加一句模型/数据下载与评估单位说明，另有版本戳。不是新验证算法或评价变化；来源声明与实验效果分开。 |
| #598 ChatDB，[v1](https://arxiv.org/pdf/2306.03901v1)→[v2](https://arxiv.org/pdf/2306.03901v2) | v2 增工具类相关工作、引用及例子注释，不能把新增相关工作当链式记忆首发。合成商店数据的 Table 2 不变：ChatGPT 11/50，ChatDB 41/50；实验未新增真实库可靠性或执行许可验证。 [同 DOI 登记](https://api.datacite.org/dois/10.48550/arXiv.2306.03901)于 06-07 01:16Z 已 `findable`，结合 [v1 投稿史](https://arxiv.org/abs/2306.03901v1)，首个 arXiv 事件窗前。 |
| #399 Predictive Feature Suppression，[v2](https://arxiv.org/pdf/2204.13382v2)→[v3](https://arxiv.org/pdf/2204.13382v3) | 两版各 26 页；去断行连字后的差额主要为致谢补充和版本排版，核主要实验表、图注和论点无新技术证据。 |
| #404 DevFormer，[v2](https://arxiv.org/pdf/2205.13225v2)→[v3](https://arxiv.org/pdf/2205.13225v3) | 当版继续是电源分配网络去耦电容放置的离线设计任务。补图/改编排、与专家生成器比较的电源噪声量不是 GPU 上的模型放置、通信或推理优化；范围不等价，不因 transformer 或 HBM 标题收录。 |
| #420 InFi、#421 MLink，[InFi v2](https://arxiv.org/pdf/2209.13873v2)→[v3](https://arxiv.org/pdf/2209.13873v3)，[MLink v2](https://arxiv.org/pdf/2209.13883v2)→[v3](https://arxiv.org/pdf/2209.13883v3) | 分别 16/13 页，同族两版的完整可提取文本除页眉版本/日期完全一致；无新增过滤、跨模型推理、指标口径证据。仅做此版本差排除，不追 06-06 提交的先前版本归属。 |
| #525 IconShop，[v3](https://arxiv.org/pdf/2304.14400v3#page=10)→[v4](https://arxiv.org/pdf/2304.14400v4#page=9) | 文字与版面重写较多，但折线/路径 token、文本到向量图标、评估 Table 2–3 的核心设计和结果已经在 v3；仍是图标专用约束和用户选择，未见改变现有通用多模态生成流程的比较。 |
| #532 PALR，[v2](https://arxiv.org/pdf/2305.07622v2#page=6)→[v3](https://arxiv.org/pdf/2305.07622v3#page=4) | 新版 8→5 页、重排图示与引用；20% 用户微调、候选与历史提示、两个推荐数据集的 Table 2 核心比较均已在旧版。不能以压缩篇幅或图示布局当成检索/排名机制新增。 |
| #563 Anisotropy/Outliers，[v1](https://arxiv.org/pdf/2306.00458v1)→[v2](https://arxiv.org/pdf/2306.00458v2) | [作者版本注明修引文](https://arxiv.org/abs/2306.00458v2)，确版正文/实验表未见实质差额。 |
| #573 Learning Multi-Step Reasoning，[v2](https://arxiv.org/pdf/2306.01707v2)→[v3](https://arxiv.org/pdf/2306.01707v3) | 8 页确版切换，正文可读差额是一个网球例题补回 “3” 及版本戳；记录该例说明的更正，不作新的训练方法或测试结果。 |

上述具名 Replace 共 23 条：7 条提请复核的实质修订、16 条不再次入选。这里按实际主题、纠错或差额信号触发，不把剩下的 Replace 版面变成逐篇深审队列。普通排除仍须由非作者按主题、理由抽验；受限和明显无关条目不打开技术原件。

## Cross 的事件身份

[当期 cs 公告](https://web.archive.org/web/20230608010342id_/https://arxiv.org/list/cs/new)的 #337 是 stat.ML→cs.LG，[v1 DOI](https://api.datacite.org/dois/10.48550/arXiv.2306.03968)登记 06-08 00:57:15Z；#346 是 eess.AS→cs.LG，[v1 DOI](https://api.datacite.org/dois/10.48550/arXiv.2306.04186)登记 06-08 01:02:47Z。两个记录均为 arXiv、findable；已看到同日公告，登记只作交叉锚点，不把跨分类发现计作第二次正式发布。
