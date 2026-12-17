# 2023-11-29 独立复核停点

复核者：主对话（非日报作者）。窗口为 2023-11-28 北京时间自然日。本回执仅覆盖下列项，不是整日报验收。

## 首批准入及证据

重取 [05:29:08Z 原榜](https://web.archive.org/web/20231128052908id_/https://arxiv.org/list/cs/new)，SHA-256 `567c4583ee4ccf8f732fa9f40cf80b5de14bef2171e833557030545d74d60f66` 与作者件一致。同期榜 610 New、82 Cross、343 Replace；不能用 1,035 原始条数代替筛选分母。

| 榜位 | 独立核实与限定 |
| --- | --- |
| #48 QDIT | [v1 PDF](https://arxiv.org/pdf/2311.14736v1) Table 1，Mixed 同为 50K 的 HH 底 10% 1.186→1.223，但胜分 1.065→1.051，Alpaca 9K 底 10% 还反退；并不一致提升尾部。 |
| #49 Positional Description | [v1 §3](https://arxiv.org/html/2311.14737v1#S3) Table 6 数字与报告相合；预训练与从头训练的递归草稿外推不同，记作数据格式、训练起点与表示共同约束，不按单变量消融解读。 |
| #53 Reward Model Shift | [v1 §§3–4](https://arxiv.org/html/2311.14743v1#S3) 核对象是同一提示的两回复比较，置信度来自二项偏好分数；近分布准确率先降与远分布同步降不同；只采可靠性，非准备干预或绕过模型的步骤。 |
| #69 AdaDiff | [v1 §4](https://arxiv.org/html/2311.14768v1#S4) SD v2.1-base、512²、Table 1 的三路 COCO 行相合；其他数据 DiffusionDB 相对固定 30 步 1.43→1.52 秒，不能以 COCO 结果作普遍墙钟节省。 |
| #121 AutoEval-Video | [v1 §4](https://arxiv.org/html/2311.14906v1#S4) T3 的混合答案 97.0/87.0 与 GPT-4V 子集 96.6/69.5 均为判分准确；规则编制、人核和问答模型本身表现分别计账。 |
| #127 MBR pruning | [v1 §§3–4](https://arxiv.org/html/2311.14919v1#S4) de-en 100 句、COMET、3 次，193.01→12.96 只测效用，397.82→210.57 才是总时；beam 26.79，不漏生成与 embedding。Bootstrap 会误剪，非排序证明。 |
| #295 TORE | [v1 §§3–5](https://arxiv.org/html/2311.15335v1#S4) T2 两组同为 ViT-B；SUN360 用 8 个 32² 区域，CIFAR100 用 12 个；AME++ 是已更换 decoder 的基线，FLOPs 不是缓存/端到端时延。 |
| #342 Learning to Skip | [v1 §4](https://arxiv.org/html/2311.15436v1#S4) 同平均激活层并非精确相同 FLOPs，Fig.6 随机门较差，Fig.4(c/d) 分属 TPU v3 解码、TPU v4 训练，不将两速或有效层合并。 |
| #396 SpotServe | [v1 §§4–6](https://arxiv.org/html/2311.15566v1#S4) 撤回与设备加入不同，在撤回情形先从剩余宽限期减迁移预算。连环中断或迁移估少时可放弃不可用 KV，丢光权重副本才冷读。核 Fig.6 的 30B P99 比率及过载、Fig.7 的另一 20B 人口/同 SLO 不成立。批准 Ch56 现有抢占段只补外部设备截止与可提交完整步，不重复重并行/一般重算，写后待核。 |
| #433 MoDS | [v1 §§3–4](https://arxiv.org/html/2311.15653v1#S4) Fig.5 同 1K 选择，Fig.6 总 4K 同量但分组不同，Fig.7 用 ChatGPT 判，Table 1 用 GPT-4；不用不等评价人口推普遍教学必要性。 |
| #568 ODE–SDE | [v1 §§3–4](https://arxiv.org/html/2311.15996v1#S3) Theorem 1 设有界光滑域、正则条件及边界和终点；比较两个近似采样分布，不比较到数据分布。T1–3 的 Gaussian mixture，正则权重 0→10 时前者平方距离 0.011599→0.002208，而 ODE、SDE 各自到目标变差。数值只作反例，不授模型规模、实际运行时间或通用训练配方。 |
| #582 OccWorld | [v1 §4](https://arxiv.org/html/2311.16038v1#S4) T1 真值输入的未来 mIoU 11.33→17.14；T2 普通组 S 的 2.02% 是离线碰撞口径，带 † 的 0.76% 来自不同算法口径，均不授权真实车辆闭环。 |

## 后续材料与精确修订

用下载的原榜将 §3 的每条 arXiv 路径映射到唯一榜位；复核下列采用命题和反侧不要求重读无关附件。HTML 缺失时读确版 PDF 或同日取回、可核版本的原件正文。对新稿看关键机制、必要对照和适用条件；已有版本的事件只核父子确版差额。

| 榜位或工件 | 独立复核所得 |
| --- | --- |
| #119 Code Data Cleaning | T3 的 14.2→17.5 和 1.8→2.2 都在 CodeLlama-7B ICL 行，非微调；单测通过与更换示范文本不代表泛化到运行真实服务或净节约。 |
| #348 Selective QA | 覆盖随选择阈值改变，T2 不可作全量正确率；1.2075 和 4.997 分别是组合、ensemble 相对时钟，不是参数比、模型调用比或任何远程服务的性能。 |
| #354 MeshGPT | T2 的 68.37%/73.47% 分别是相对 GET3D 的形状/三角化人评；T1 中 GET3D* 另有简化处理。核邻面编码、有限三角数量与不同人口，不推通用几何或水密。 |
| #394 ABEL | T3 对齐 BERT 和 RetroMAE 两组初始化后仍有小差异；Fig.5 的轮次与教师产生训练成本，不把零目标标注写成无另外监督或在线重排。 |
| #411 UniRepLKNet | T2 膨胀分支 81.6/46.5，同等效核尺寸的非膨胀分支 81.6/46.2；精确折叠是训练后线性分支的变换，不授权其它后端吞吐。 |
| #468 MKS2 | T3 固定 410M 独立比较 2.3M / 12.3M 图像，COQA 升、PIQA 降；参数模块并非按键写入、精确删除的知识库。 |
| #486 PIPE | T1 等 BOP 指 W6/A6 与 150% W4/A6 的无并行对照；另看 §4.3.2 的并行，不把理论位操作或改变设备数写成同设备时间。 |
| #514 EVCap | T4 原 LVIS/删 60%/加 WHOOPS 的 NoCaps 和 Flickr 方向不同；输出名称的外部查询可以改变词表覆盖，但仍经模型融合、生成且需要验证新域。 |
| #555 Sieve-&-Swap | T5 38.02→40.14 CIDEr 与 6.75→7.20 SODA-C 对 YouCook2，配对分母 0.51/0.84M→0.51/0.51M；不将结果完全归因改写语义。 |
| #562 STC | T2 36.42% 是一轮全量微调作分母的总 FLOP 估算；少训练参数不意味着无需先生成中间激活，冻结 GPT2 分类结果不变成生成实测速率。 |
| #597 MAST | [v1 PDF](https://arxiv.org/pdf/2311.16086v1) §§2–3 Thm.1 近似原目标的结论依 Assumptions 2、3、平滑与强凸、sketch 的矩与锚点距离。证明不测实际硬件吞吐或非凸 LLM。 |
| #599 Self-Correcting Diffusion | T2 28.5/54.5/60.0% 为同类对照平均，属性列只有 24/25/31%。两轮增加解析检测并重进采样，不作普遍正确或低耗保证。 |
| #610 Video-Bench | T2 在 MSVD-QA* 与 Activitynet-QA 的模型对照名次反转，带 `*` 为重制，带 † 为重新加权；T3 换评价器不是换被测模型。 |
| #645 Volatility | §§3–4 按模型拆开重复试验：LLaMA 四温、逐条提示；GPT-3.5 两档、批输入。只保零温仍可有结果差异的观测，不采用金融结论或猜测式服务因果。 |
| #63 SinSR；#278 UHGEval | SinSR T1 RealSR 完整模型的 CLIPIQA 升、只蒸馏 MUSIQ 反降；UHGEval T2 的 NUM/DOC 分别给不同词计数，构造集比例不是中文服务整体错误率。两者范围不扩。 |
| #377 Minimax 数据集蒸馏 | [v1 PDF](https://arxiv.org/pdf/2311.15529v1) T1 同 IPC/ConvNet-6 的 DiT 34.2±1.1、方法 37.0±1.0，Full 86.4±0.2；ResNetAP-10 两个小集方法的散布重叠，分类代理不证明数据知识被保真压缩。 |
| #397 VLM 适配；#410 EgoThink | 前者 T1 固定混合系数不是逐目标域 oracle，SUN397 与 Cars 逆向；后者 T3 的 55.3 只是单图各列平均，分开的存在、计数等列不能认作交互或第一人称因果效应。 |
| #416 FreeAL；#466 One More Step；#471 Side4Video | FreeAL T1 是训练集的 transductive 识别，独测见 T2；OMS T2 先验距离/precision 改善同时 FID/recall 变差，另付一步；Side4Video T2 的 ViT-L/14 同批对照与扩侧网不是同训练内存，亦没测流式服务显存。 |
| #538 WorldSense；#608 OODCV；#609 Diffusion-TTA | 分别核 T2 的非零样本 Llama2-FT+1M 人口；OODCV T2 二元答案先验在两切片完全反转，T5 的 GPT-4V 每任务 100 为选难子集，只采防御性评价；TTA T1 单样本与在线 TENT 的 ImageNet-C 12.1 不能当相同状态设定。 |
| #205 视觉公平；#260 算法演化；#266 稀疏遗忘 | 公平 T1 与 T4–5 的合成审计和基础/难标签报告是代理测量；AEL §§3–4 只用普通 TSP 的均值、best-of 和搜索，实际付选择和运行预算，不采其它自动化进攻用途；稀疏遗忘 T2 与 Fig.2–4 的有限视觉测试不替代底层隐私验证。 |
| #341 Functional Diffusion；#434 TexForce；#561 Direct2.5 | T1、§3 及 Fig.3–5 确认用连续函数对象、有限上下文求值；TexForce T1 HPSv2 已统一种子和提示但四行不是单变量；Direct2.5 主表保 2D 联训的 FID 反侧和少量 3D 反有更高 CLIP，不采普遍十秒或拓扑保证。 |
| exllamav2 #189 | 公共 PR HTML `createdTime=2023-11-28T06:52:05Z`，正文的 HF/SentencePiece 调用入口及当窗 09:09/09:36Z 跟帖明确“EXL2 没测”和 Falcon 架构限制。只采提案的独立兼容条件，11-29 的关闭或更后适配不能倒灌，未运行工件。 |
| #724 PlanBench；#929 DynamiCrafter | 对 v3/v4 核 500→600 实例和模型人口，14/600 不能同时等于印刷的 0.23%；DynamiCrafter v1 已有双流，v2 才加量化对照、人评与 T3 反侧，不能把较低 FVD/PIC 写成同项都赢。 |
| #931 Addition；#981 UFOGen；#1003 Concept Sliders | Addition 比对残差干预与 v4 的 row、输出时序、所加单头样本与训练终值；UFOGen v2 未有的 v3 T9 在推理固定一步时讨论训练去噪跨度；Sliders v1 已有年龄那行 CLIP/LPIPS，v2 T4 的干扰统计是增量，不能把全部三项算新证。 |
| #774 DiffusionAD；#819 Role Sensitivity | v2 已有 VisA、图级 AUROC、pixel PRO 和单步；v3 T1–2 新对照与场景不得改写成新单步。角色 v1 仅三专家组／部分 STEM、人文任务，v2 Fig.4 才补中性组、全领域；两版已有 CLIP 变体比较，不当整机制新增。 |
| #827 RealignDiff；#851 WavJourney；#912 C-VQA | 实际父/子 HTML 的新 T2 检查细重排 FID 降而 CLIP 降；WavJourney v1 无 v2 T4 的叙事评分，3.52/2.18 是相关性，节奏 3 为目标不是单调提高；C-VQA v1 无 v2 T3 的具名 62.0/41.0 对照，精选 GPT-4V 子集不与全体模型同排。 |
| #921 h-space；#955 LaMo | [h-space v2 PDF](https://arxiv.org/pdf/2310.09912v2) T2 新 raw/shifted 的 FID 双向，latent 方向测量不验证整体分布或编辑风险；LaMo v3 未列 Freeway，v4 的附录表追加任务和数据质量切片，不能当在线 RL 或算法首发。 |

### Books 写后：Ch56

实际读取 [Ch56 抢占](../../../../../books/part-05-inference-system/56-inference-scheduling.md#抢占先定义状态恢复再选择控制边界) 新段及直接两侧，和 v1 §4.1–4.2 对读。过去的容量内抢占仍负责 KV 的保留/换出/重算；新段只约束云方撤回这一外部时钟：估低耗时可能过期、估高迁移只会提前放弃可提交进度，这两个方向分开；短余量或轻负载仍可重路由，重算或丢尽必需分片副本后的冷读不混。独立写后通过。保持当前 Figs.6/7 数字只在日报使用，不把单一工作负载写成硬 SLO 或通用价格建议。

### 来源实体复取：Seed

直接请求 [官方 2023 年论文端点](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&count=20&page_token=0&order_desc=true)，无 `locale` query，使用 `x-tt-locale: US` 请求头。HTTP 200，`total=12`、`sub_article_list` 11 项，`has_more=false`、`next_page_token` 为空。`ArticleMeta.PublishDate` 转 BJT 的日期前后界为 ID 27 MagicAnimate 的 11-27 和 ID 13 Diffusion Glancing Transformer 的 11-29。11-28 没有可枚举实体，不能据此断言全源零发布；不把现行目录标签视为同期首次公开。缺的第 12 条仅在能获得其身份、链接及日期或完整同期目录时定点重开。

## 定点改判及分层抽核

[另一位非作者的跨源、高信号排除和父子确版回执](./EXCLUSIONS-CALIBRATION.md)已将原作者遗漏信号交回。主对话查：#831 两确版中局部提议的精确公式及后继权重式，复算两个零 logits，新增 v2 纠错但不重收机制；#874 两撤回版不恢复；#922 §2.2 的拒收顺序确有修改，作者评价限生物医学系统，公式尚不能作为通用可执行采样，按范围排除；#143 看 §3 和 T7 独特输入数、噪声时刻与有效 batch，保局部结果；#128 [匿名稿](https://openreview.net/attachment?id=xUzjizyzHg&name=pdf#page=7)已有 DECap 机制和原 TIger 行，arXiv T1–2 新增 TIger-N，采新增对照不重复首发；通用 ICLR 日程不确定此确版的可见时钟，论坛挑战与 API 403 未跨越。

普通排除抽样及扩大补核共 11 项，非逐稿扫全榜：New #7 与 #26 为教育/调查应用不产生 AI 系统机制，#247 是归一化割的小图优化、#322 是配对聚类任务、#148 雷达 SLAM 无学习世界模型、#168 部分自动机的组合复杂度不是 LLM runtime。Cross #611 是商业策略试验、#628 雷达波束、#650 车队传感覆盖、#658 传统聚类。Replacement 的历史差额另见独立回执。对标题含模型机制或防御评价的单独查原件：Cross #679 旧仓已有测试切片（PyPI `bt4vt` 亦自 2023-01 已供），没有此版的匿名效用和分群隐私实测；以论文的新增诊断入表，不把旧测试制品变本窗首发。另对 New #391 ET3D 定点核对下列公开疑点。

#391 [ET3D v1](https://arxiv.org/html/2311.15561v1) 的 T1–2 可见蒸馏将逐制品开销迁入离线训练，并有 FID/CLIP 反侧，但[匿名项目确版](https://raw.githubusercontent.com/et3dProject/et3dProject.github.io/72aee50f42b166bc5b40f79c4b28cb807552563b/index.html)的 11-27 BJT 文件已显示同机制、8ms 和流程图。Git 仓创建及文件时钟不证明当日公开；11-26～28 项目主页 exact CDX 实取为空，也不证从未公开。只等当时可见的确定版本或能确认本窗 T1／T2 相对早稿实质新增的早版正文；不采用裸 8ms 或夸张倍率作通用部署结论。至此按独立证据抽核的数是 12（上述 10 个普通排除、#679 和 #391 两个被重开的项目），不替全榜或未恢复机构作覆盖承诺。

### Books 写后：Ch24

实际读 [Ch24](../../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md) ODE→SDE 原段、新增的高斯混合反例和后继 anchor 重采段，与 v1 T1–3 对照。先讲精确 score 条件下可匹配时间边缘，再讲近似训练时实测的三种平方距离，最后转到另一条条件重采路径；没有把训练权重、步长误差、路径联合分布或生产质量合并。新段不暗示所有任务都应添加该正则，分别量化两路真实目标、代价和步长是评估建议。实际写后独立通过。
