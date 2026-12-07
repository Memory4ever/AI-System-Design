# 2024-01-05 Daily 独立增量准入回执

复核者：Aquinas（非作者）。只核[同榜遗漏主题与端侧触发](DISCOVERY.md#续跑同榜遗漏主题与端侧触发)和具名百度型号。日期为北京时间 2024-01-04，UTC `[2024-01-03T16:00:00Z,2024-01-04T16:00:00Z)`。实读 [CS 原榜](https://web.archive.org/web/20240104050251id_/https://arxiv.org/list/cs/new)正文 860954 bytes，SHA-256 `56af79e76aa835307c3f521ab51545f5b87bac9195749bc2470fda39d673d0cc`，三栏均为 Thu 4 Jan，249/25/154，止于 #428；本批九个 ID 均在 New。未重筛全榜、未重查既有五项修订，不签日级或 Books。

## 九个榜位

以下分数是写前审阅建议，不代正式正文或书稿签收。N39 只取通用理论与非敏感合成证据；N106 只定位防御评价结果与限制，不取或复述诱发方法。

| 榜位／精确原件 | 准入与证据边界 |
| --- | --- |
| N39 [Modular-DCM v1 §4.2](https://arxiv.org/html/2401.01426v1#S4.SS2) | **准入 `2+2+2=6`。** 相比对全部变量联合拟合，按已知半马尔可夫因果图中的混杂组与先后依赖构造模块；需要时将 c-components 归入同一 h-node，再按拓扑序处理，不能对每个变量随意独立训练或把条件读取等同干预。Thm.4.2/4.5 有已知图和潜在混杂位置、可识别干预、以及相应条件分布拟合到位等前提。App.F.7/Fig.28 只给已知随机 SCM 的合成收敛对照，不证一般算力加速、错图下识别或个体反事实。只采模块训练与识别分账，不使用医疗应用或结果。 |
| N106 [ASR Hallucinations v1 §4/Fig.4](https://arxiv.org/html/2401.01572v1#S4.F4) | **准入 `2+2+2=6`，只做防御证据审阅。** 总 WER 不解释错误类型；§4/Figs.2–4 比较整体分数近似时的错误分布，区分与参考语义接近的错误、内容脱离但仍流畅的输出、以及低流畅度误报。不要写成严格等 WER、逐样本配平试验或“由流畅性即可判幻觉”。§6 仅及英文、两份数据，阈值依赖其错误分布；不能代人工质检、跨语种认证或真实流量发生率。只留错误分层和边界，不读取或采用诱发条件、操作路径或样本。 |
| N145 [SIGNeRF v1 §3.2、§4](https://arxiv.org/html/2401.01647v1#S3.SS2) | **准入 `2+2+2=6`。** 现有 NeRF、已配准视角及几何/深度代理一致地参与参考图阵列，先联合生成参考，再用它更新其余视图和场景模型；不同于把独立 2D 编辑逐张当真值。Figs.4–5 给逐视图失配与对照；Table 1 自身 CLIP 方向分 `0.23`（编辑图）与 `0.2125`（重建渲染）不同，后者的背景指标也不是准确几何。§4.5 明载参考拼图降采样、视点与对象远近限制；仍付重建/再训练成本，原流程可选再次更新，不称只需一次且永远正确。 |
| N235 [T-NAF v1 §4–5](https://arxiv.org/html/2401.01855v1#S4) | **准入 `2+1+2=5`。** 维度不是词 token；共享 masked conditioner 产生每维可逆单调变换参数，保持先前维度条件与三角 Jacobian，用同一个 conditioner 替代维度各自单列的网络。Table 2 三 seed、同 3 层，GAS 的 CDF/Shared-CDF `12.01/11.12`，BSDS300 却为 `157.83/158.10`；Fig.2 的参数账含运行时产生的变换伪参数，不可据此免去真实内存或把前向似然记成逆向采样吞吐。限密度估计与头共享的取舍。 |
| N48 [ColorizeDiffusion v1 §3.2–3.4、§4.2](https://arxiv.org/html/2401.01456v1#S3.SS2) | **准入 `2+1+2=5`，不只是换图像应用。** 参考图中没有对应线稿结构的条件偏移会让纹理/参考语义压过轮廓；冻结 CLIP 的全局 CLS 与空间 token 是不同接口，并有针对参考过拟合的消融。正文 Table 1 同一 Deform 组选定高 guidance 列 FID `36.4256/15.5636`（不同训练配置），但 GS-1 为 `15.8590/17.4646`，不能把特定指导强度的改善外推到所有强度。FID 非轮廓遵循、样式身份或配对照片质量，需保定性结构反侧。 |
| N96 [Self-explaining conformal prediction v1，方法、Thm.1/3 与 Tables 1–2](https://arxiv.org/html/2401.01549v1#Sx3) | **准入 `2+2+2=6`。** 不只对最终标签做共形集合：把多个可能解释概念组纳入预测评分，再独立校准标签集。理论分别针对概念集合及标签的边际覆盖，要求校准/测试可交换，不授逐例、各子群、联合覆盖或解释因果真实性。Table 2 所称 label coverage 实际是“输出单元素且正确”的比率，CIFAR-100 super-class `0.847` 与均集合大小 `1.03`；它不是普通标签包含率，不能以 `0.847<0.9` 宣告理论矛盾。新增的是如何把解释的不确定性传到输出，而非多一张准确率榜。 |
| N153 [BAIM v1 §III–IV/Fig.5](https://arxiv.org/html/2401.01666v1#S4) | **排除。** 有层级门控、模块投影与按任务部署的提案；实证止于 10 边缘节点 VAE 图像仿真、freeze/finetune/scratch 的测试损失和生成代理。没把路由、连接代价、跨设备调度和通信/隐私边界独立对照，因此不能选出某个大模型端云执行设计；不否认其玩具域内的质量结果。取得受控通信/资源账或能独立归因给切分/路由的原证再重开。 |
| N167 [KG 语义解析 v1 §3–4/Tables 2–4](https://arxiv.org/html/2401.01711v1#S4) | **准入 `2+1+2=5`，只收评价分层。** 同 SPICE 子集同时看查询字符串匹配和执行答案；人评从 10 类各抽 15 个预测，六个无参考查询样本排除，并拆替代但正确的查询、语法问题、执行结果错误及截断。Table 4 例如 GPT-3.5 few-shot 的 `0.17` 语法与 `0.63` 结果错误是该人工错误表的相对读数，不是全量故障率。能改变“字符串对齐还是执行结果复核”的选择，不推一般工具正确性、执行权限或线上可用。 |
| N223 [Iterative Mask Filling v1 §3–5/Tables 1–3](https://arxiv.org/html/2401.01830v1#S4) | **本次排除，纠正初排理由。** 它并非没做数据选择：Table 2 比较同一生成池的低损样本比例，Table 3 列不同增广器的费用与下游质量。Table 1 把 IMF 增广量升至 400% 时，News 相比 100% `60.67→61.25`，Finance Sentiment 却 `66.56→64.47`；Table 2 保留比例与标签稳定性、有效数据量、选择难度耦合，没见同大小随机选择和独立标签保真/难度分层足以解释差额。实证只限有限分类设置，不能据此改变基础模型语料选择或批准“逐次填充普遍更好”。若补齐配平数据量的选择控制或生成训练证据再定点重开。 |

## llama.cpp：七条实际合入与材料性

实读 [master 主线日期切片](https://github.com/ggml-org/llama.cpp/commits/master/?since=2024-01-03&until=2024-01-05) 的 `commitsRefRoute`：23 条，`hasNextPage=false`，比较 committedDate 后 7 条落窗。七个正式 PR HTML 都实见时间线 `merged commit <SHA> into master` 与 `relative-time[datetime]`，逐个匹配主线 SHA；以下用该公开合入时刻（BJT），不使用作者/提交时刻。REST API 公共限制返回 403，未将其当空集；普通公开 PR 原页已补直接合入证据。静态差分未做真机、构建或性能复现。

| PR／合入北京时间（均 01-04） | 精确差异与判断 |
| --- | --- |
| [#4691](https://github.com/ggml-org/llama.cpp/pull/4691) · 01:30:03 | `ece9a45e` **准入：依赖身份修订。** [`Package.swift` 差分](https://github.com/ggml-org/llama.cpp/commit/ece9a45e8ffb73ad461c792720c2fec28b0137bc.patch)移除 SwiftPM `llama` target 直接编译的 GGML 源文件和 `.metal` 资源声明，依赖外部 GGML 的 `master`，本地 `llama.cpp` 仍在。分支名不是固定 revision；只判 SwiftPM 的制品可追溯性/构建输入，不称已知当时解析的 GGML 版本、所有 Xcode 消费者已迁移或内核变更。 |
| [#4758](https://github.com/ggml-org/llama.cpp/pull/4758) · 01:53:41 | `cb1e2818` **排除。** [精确 patch](https://github.com/ggml-org/llama.cpp/commit/cb1e2818e0e12ec99f7236ec5d4f3ffd8bcc2f4a.patch)只修 `--overlapping-samples` 帮助的 `my`→`may`，默认值与行为不变。 |
| [#4754](https://github.com/ggml-org/llama.cpp/pull/4754) · 15:58:16 | `46cea79e` **准入：资源制品／初始化兼容纠错。** [工程差分](https://github.com/ggml-org/llama.cpp/commit/46cea79e1f32499bb24b9fab12123cd386e96728.patch)加编译 `ggml-metal.air`、生成 `ggml.metallib` 的 Xcode build rule，并更新资源项；[同提交消费代码](https://github.com/ggml-org/llama.cpp/blob/46cea79e1f32499bb24b9fab12123cd386e96728/ggml-metal.m#L260-L308)优先找 bundle 内预编译库，**找不到**才走源码路径，不能写成库加载失败总会回退。只判 SwiftUI 示例的构建产物与载入路径，不称 kernel、数值结果或性能已变，也不与 #4691 合并成一条制品变更。 |
| [#4736](https://github.com/ggml-org/llama.cpp/pull/4736) · 16:12:27 | `dc891b7f` **窄准入：平台构建兼容纠错。** [#4707 原问题](https://github.com/ggml-org/llama.cpp/issues/4707)记 MinGW 头顺序造成声明失败；[精确 patch](https://github.com/ggml-org/llama.cpp/commit/dc891b7f7a23158d54f9383790b92c79cc5906c1.patch)只在 `ggml-impl.h` 把 `stdlib.h` 提前，给受影响工具链确定声明边界。不是新增调度、平台全覆盖或独立回归通过。 |
| [#4765](https://github.com/ggml-org/llama.cpp/pull/4765) · 16:17:09 | `e5804313` **排除。** [精确 patch](https://github.com/ggml-org/llama.cpp/commit/e5804313a1edaf00726ed0b96ecced07accbf50c.patch)只把已有 `slot_id`、`cache_prompt`、`system_prompt` 的说明挪回正确段落；无 server 代码、默认值或新 API。 |
| [#4767](https://github.com/ggml-org/llama.cpp/pull/4767) · 16:22:38 | `3c0b5855` **准入：端侧运行时模型选择接口。** [精确 patch](https://github.com/ggml-org/llama.cpp/commit/3c0b585561d74a56977cf3a3844535ecc9e37972.patch)允许在示例里选单个本地 GGUF，短时获取系统授予的文件访问，调用已有 `loadModel` 并释放权限；未获访问即返回，导入和加载失败分开处理。原 bundle 默认模型仍存在，消费代码仍构建同一 context；不等格式、设备、沙箱授权或持久书签机制扩展，也不证明 mmap 生命周期/错误状态已回归。 |
| [#4751](https://github.com/ggml-org/llama.cpp/pull/4751) · 16:43:24 | `a9192801` **排除。** [精确 patch](https://github.com/ggml-org/llama.cpp/commit/a91928014fcf51fe297823fcff0788de4f14206e.patch)把比较双方的 backend 名称传入 NaN/Inf 失败诊断，便于定位，并不改判定阈值、测试族或后端正确性，不能升格成新评价约束。 |

**百度具名排除：** [千帆官方更新表的 2024-01-04 行](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/flxu4ej5u)确认固定型号 `ERNIE-4.0-8K-0104` 当日更新发布，只述通用能力/效果，未给训练机制、受控对照或实际上下文限制；该行调用文档现重定向到千帆文档首页，同表标 2024-07-11 退役，不能签当下可调用或拿 `8K` 名称补输入/输出口径。只作型号事件记录，不入新增机制，和已准入的千帆训练 API 分开。

交作者：本批九个榜位建议七入两排，七条 llama.cpp 建议四个有限材料性事件、三条排除。必要证据和采用限制已列，正式正文仍由作者落盘；不将本回执升级为全来源、Books 或整日验收。
