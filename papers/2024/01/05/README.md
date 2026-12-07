# Daily Research — 2024-01-05

**规范：** V3
**窗口：** 2024-01-04 ～ 2024-01-04
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-03T19:23:45+08:00

## 1. 结论

已恢复当窗 arXiv 官方三栏，428 是原榜条数，不是候选数。40 家族均已独立验收，包括抽检补入的五篇新作和一项重要修订；Books 为 4 项已有覆盖、36 项仅报告，无书稿改动。新保留的边界包括异构训练组内流水与组间平均的分责、视频跟踪中在线状态与训练片段的取舍，以及通信量和单轮时间不能互代。材料日期未移动；未恢复的早稿和机构档仅按 §5 定点重开。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [News RSS](https://openai.com/news/rss.xml)的同期条目为 [WHOOP 回顾](https://openai.com/index/whoop/)：产品此前发布，未披露新模型训练机制、可比效果或一手安全对照。Research 精确根地址 01-02～06 CDX 空。 | 受阻 | 回顾条已排除；须同期 Research 目录或可归日技术原件，不从 RSS 反推全站。 |
| SRC-ANTHROPIC | Research 近窗 CDX 空；官方域补检的具名 Alignment 材料日期为 01-14，非本窗。 | 受阻 | 需要当期 Research/News 日期目录或具名原件；不报告零发布。 |
| SRC-GOOGLE-AI | [Google Research 一月](https://research.google/blog/2024/01/)及 [DeepMind 论文分页](https://deepmind.google/research/publications/page/7/)定点到 [01-04 机器人公告](https://deepmind.google/blog/shaping-the-future-of-advanced-robotics/)。AutoRT 仅采用当日机构披露；SARA-RT、RT-Trajectory 是窗前论文。 | 受阻 | 当期普通 Publications 仍无日级可复查目录；AutoRT 的早稿公众可见性不由公告倒推。 |
| SRC-META-AI | [Engineering 一月归档](https://engineering.fb.com/2024/01/)最早 01-11；FAIR 根地址 01-02～06 CDX 只返回 01-02 邻窗项。 | 受阻 | Engineering 不替代 FAIR 日级目录；需同期可核原始目录或定日技术正文。 |
| SRC-QWEN | [博客第 9 页](https://qwenlm.github.io/page/9/)当期日期仅 01-23，再下为 2022-12 与 2022-11；[Qwen](https://github.com/QwenLM/Qwen) `main` 和 [Qwen-VL](https://github.com/QwenLM/Qwen-VL) `master` 精确窗口过滤均未返回提交。 | 已检查 | 只覆盖可见官方博客索引和两个指定分支。 |
| SRC-DEEPSEEK | [DeepSeek-LLM](https://github.com/deepseek-ai/DeepSeek-LLM) 与 [DeepSeek-Coder](https://github.com/deepseek-ai/DeepSeek-Coder) `main` 在精确窗返回空数组；对应 [LLM v1](https://arxiv.org/abs/2401.02954v1)/[Coder v1](https://arxiv.org/abs/2401.14196v1) 提交均晚于本窗。 | 受阻 | 限两具名事件和可见分支；当期机构目录待可归日原件，不以提交字段证明站外无发布。 |
| SRC-MOONSHOT | [平台公告](https://platform.kimi.com/blog/posts/changelog)不及本窗，同期原站根地址的 01-02～06 CDX 空；原榜 MoonShot 视频生成是同名论文，不是机构发布。 | 受阻 | 需同期原始目录或可归窗的正式技术稿。 |
| SRC-TENCENT-HUNYUAN | 用户暂停，未发起检查。 | 受阻 | 仅用户明确恢复后重开，不是当天无发布。 |
| SRC-ZAI | [当窗两条仓库差分](../_sources/daily-20240105/DISCOVERY.md#续跑原件与具名新增线索)为 demo 可达性端点与容器配置；Research 根地址 CDX 空。 | 受阻 | 未取得同期 Research/GLM 日级目录，不能据普通仓库更新补足。 |
| SRC-BYTEDANCE-SEED | [官方论文/博客分组](https://seed.bytedance.com/en/public_papers)窗口日复算：US 论文 47/52、CN 0/52，博客两 locale 各 2。各返回实体没有 01-04；[方舟 2024 公告](https://docs.volcengine.com/docs/ark/model-release-announcement-2024?lang=zh)近邻为 01-02、01-12。 | 受阻 | 未返回实体不算已检查；续回条件为同期可枚举的官方原件。 |
| SRC-BAIDU-ERNIE | [千帆 2024-01 版本档](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj#2024%E5%B9%B41%E6%9C%88)确认 01-04 API 扩展；独立核准仅采用请求字段发布事实。中文技术博客和工程仓路径未恢复同期研究目录。 | 受阻 | 已闭具名 API 事件，缺可枚举的当日研究目录或具名定日技术原件。 |
| SRC-XIAOMI-MIMO | [公司披露 p.11](https://ir.mi.com/static-files/29a59068-f19f-4199-9114-4450211c9461#page=11)的 MiMo 首发在 2025-04。 | 不适用 | 仅 MiMo 源未在 2024-01 出现，不泛化小米整个机构。 |
| SRC-MINIMAX | [英文技术博客](https://www.minimax.io/blog)精确根地址 01-02～06 CDX 空，已实取[中文目录首屏](https://www.minimax.cn/blog)为近年内容，[Agent 入口](https://agent.minimax.io/docs/techblog)也是后来的技术目录；[公司大事记](https://www1.hkexnews.hk/listedco/listconews/sehk/2026/0109/11985589/sehk25122100318.pdf#page=2)只给 abab6 的月份。 | 受阻 | 恢复能定到本窗的同期官方技术正文或日期索引；当前页和月度回顾不能替代。 |
| SRC-ARXIV | [01-04 官榜](https://web.archive.org/web/20240104050251id_/https://arxiv.org/list/cs/new)实际终止于 #428。New、Cross、Replace 按登记的 12 类和相关主题分层至页尾，[独立复核](../_sources/daily-20240105/INDEPENDENT_COVERAGE.md#40-家族修后日级结论)含具名补检及限制。 | 已检查 | 仅主题范围；N179、R333、R375 按 §5 隔离，不作无遗漏断言。 |
| SRC-OPENREVIEW | 因 AutoRT 早期 ICLR 线索被触发；对应原始论坛和公开 notes API 均要求浏览器挑战。 | 受阻 | 缺匿名稿同期公开证据；只在取得可核原件后定点重开，不规避站点限制，不影响阅读可用官方公告。 |
| SRC-LLAMA-CPP | [master 日期切片](https://github.com/ggml-org/llama.cpp/commits/master/?since=2024-01-03&until=2024-01-05)23 条、无下页，按北京日窗内 7 条；[独立回执](../_sources/daily-20240105/INDEPENDENT_INCREMENT.md#llamacpp七条实际合入与材料性)核 PR 合入与四项有限变更、三项排除 | 已检查 | 静态变更核对，不代表构建、运行或性能验收 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Token Propagation Controller v1](https://arxiv.org/html/2401.01470v1) | 2024-01-04 | 区分局部低重要性判断、训练约束与累计终止；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION` [Ch23 恢复位置与重入计算](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#恢复位置重入计算与不可逆信息损失)，不把现文实现归给本文 |
| [Geo-Diverse Prompting v1](https://arxiv.org/html/2401.01482v1) | 2024-01-04 | 用目标地域描述约束由源地域学习的软提示；2 + 2 + 2 = 6 | 标准完成 | 仅报告：验证受目标定义、文本提示及地理采样分母约束 |
| [Skip-Step Diffusion v1](https://arxiv.org/html/2401.01520v1) | 2024-01-04 | 保持 sampler 而在训练内补跨步监督，以适配步长变化；2 + 2 + 2 = 6 | 深入完成 | 仅报告：受测跨步反例与权重约定冲突，不重复写入 Ch24 |
| [Glance-Focus v1](https://arxiv.org/html/2401.01529v1) | 2024-01-04 | 让事件记忆中间态充当问题定位证据的读口；2 + 2 + 2 = 6 | 标准完成 | 仅报告：有限 VideoQA 任务，证据不支持节省端到端视频读取 |
| [One-Shot Weight-Coupling v1](https://arxiv.org/html/2401.01543v1) | 2024-01-04 | 把候选重复训练换成位宽共享及干扰管理；2 + 2 + 2 = 6 | 标准完成 | 仅报告：已测视觉模型离线成本，非通用低位 LLM 执行配置 |
| [SeeAct v1](https://arxiv.org/html/2401.01614v1) | 2024-01-04 | 分测模型的行动描述、具体控件绑定及环境终态；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#agent-评估必须声明-runtime-coverage) |
| [Relearning Removed Concepts v1](https://arxiv.org/html/2401.01814v1) | 2024-01-04 | 编辑后即时退化与后续模型更新中能否恢复不是同一安全保证；2 + 2 + 2 = 6，防御性耐久证据深入 | 深入完成 | 仅报告：限普通 NER 评价和表征代理，不据此推广编辑策略 |
| [Multilingual Instruction Tuning v1](https://arxiv.org/html/2401.01854v1) | 2024-01-04 | 在固定语义条数下改变语言混入，分测已见与未见 SFT 语言；2 + 2 + 2 = 6 | 标准完成 | 仅报告：同模板及特定基础模型，阈值不按通用配比采用 |
| [Vision Check-up v1](https://arxiv.org/html/2401.01862v1) | 2024-01-04 | 分测文本中的视觉概念、对程序表示的识别和生成图像用于视觉自监督预训练；2 + 2 + 2 = 6 | 标准完成 | 仅报告：程序绘图分布不是像素输入或真实视觉任务的等价物 |
| [Neural Transducer TTS v1](https://arxiv.org/html/2401.01498v1) | 2024-01-04 | 同家族重要修订：同方向扩展稿增加另一语义阶段模型的聚合效率对照；不重复评分 | 深入完成 | 仅报告：所增加的替代设计对照只在特定设备及评价条件成立 |
| [SyntaxEval v1](https://arxiv.org/html/2401.01512v1) | 2024-01-04 | 用语法节点遮罩补随机遮罩的分层诊断；2 + 2 + 2 = 6 | 标准完成 | 仅报告：不是模型语法表示、解析或运行正确性的直接证据 |
| [GOAT-Bench v1](https://arxiv.org/html/2401.01523v1) | 2024-01-04 | 在多模态防御评估中分开标签任务及分母；2 + 2 + 2 = 6，防御评价的误采边界深入 | 深入完成 | 仅报告：有限语料和聚合读数，不作运行安全或基线能力保证 |
| [De-Hallucinator v1](https://arxiv.org/html/2401.01701v1) | 2024-01-04 | 将初步补全表征用于查项目 API，再提供给生成器；2 + 2 + 2 = 6 | 标准完成 | 仅报告：固定代码任务中的内容检索，不保证执行正确或防止误查 |
| [MoonShot v1](https://arxiv.org/html/2401.01827v1) | 2024-01-04 | 将文本、图像读口分开，结合时序块测条件取舍；2 + 2 + 2 = 6 | 标准完成 | 仅报告：只采受测模型和图文评测，非 Moonshot AI 技术发布 |
| [DeepMind AutoRT 技术公告](https://deepmind.google/blog/shaping-the-future-of-advanced-robotics/#autort-harnessing-large-models-to-better-train-robots) | 2024-01-04 | 区分模型提出任务、现有控制器执行与人监督采集的职责；2 + 2 + 2 = 6 | 标准完成 | 仅报告：当天机构公告的现场采集事实，不认系统或论文首发、不推安全 SLA |
| [千帆创建训练运行 API](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj#2024%E5%B9%B41%E6%9C%88) | 2024-01-04 | 托管作业请求能显式表达 LoRA 作用范围及几项训练配置；2 + 2 + 1 = 5，接口变化深入 | 深入完成 | 仅报告：公开输入合同，不从字段推实现、默认值或模型效果 |
| [人格量表呈现诊断 v2](https://arxiv.org/html/2309.08163v2) | 2024-01-04 | 重要修订：扩大题池，核同模板反转选项后读数的不稳定性；不重复评分 | 深入完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)已要求同义条件配对、明确映射与保留分项；旧模型读数和检验疑点留报告 |
| [TIAM v2](https://arxiv.org/html/2307.05134v2) | 2024-01-04 | 重要修订：同图加人评，区分检测代理与独立评价；不重复评分 | 深入完成 | 仅报告：两切片 32 对的相关与一致性，不作通用人评替代或阈值 |
| [Perceptual Diffusion v2](https://arxiv.org/html/2401.00110v2) | 2024-01-04 | 重要修订：速度预测到噪声读出式的符号纠错；不重复评分 | 深入完成 | 仅报告：确版公式修正，不意味着实现此前算错或发布新配方 |
| [抽象组合推理 v3](https://arxiv.org/html/2305.19555v3) | 2024-01-04 | 重要修订：固定同一文本检查点，验训练形色重组与新排布；不重复评分 | 深入完成 | 仅报告：特定合成题集的留出反例，不能解释模型唯一的失败机制 |
| [RLHF 与多样性 v2](https://arxiv.org/html/2310.06452v2) | 2024-01-04 | 重要修订：修复目标表达双减号；保持旧版多样性证据；不重复评分 | 深入完成 | 已有覆盖：`TRAIN-RLHF` [Ch31](../../../../books/part-04-training-system/31-rlhf.md)已将对 reference 的正 KL 权重写作惩罚；论文符号更正不改书 |
| [Modular-DCM v1](https://arxiv.org/html/2401.01426v1) | 2024-01-04 | 已知因果图约束哪些高维变量必须一起拟合、何时能复用生成器；2 + 2 + 2 = 6 | 标准完成 | 仅报告：因果图和可识别性是先验前提，局部合成训练不能证明生成分布能推出真实图 |
| [ASR 误差分层 v1](https://arxiv.org/html/2401.01572v1) | 2024-01-04 | 总 WER 近似时分验普通误识与流畅的语义偏离；2 + 2 + 2 = 6，防御评价边界深入 | 深入完成 | 仅报告：限英文 ASR 两数据集，不把评价阈值作线上发生率或自动放行指标 |
| [SIGNeRF v1](https://arxiv.org/html/2401.01647v1) | 2024-01-04 | 多视图共用参考组，显式分开 2D 编辑一致性与重建状态；2 + 2 + 2 = 6 | 标准完成 | 仅报告：重建与几何约束是所测场景的前提，CLIP 读数不认证统一真实三维 |
| [T-NAF v1](https://arxiv.org/html/2401.01855v1) | 2024-01-04 | 共享 masked 条件器，但让每维可逆变换保留依赖及参数区别；2 + 1 + 2 = 5 | 标准完成 | 仅报告：受测密度估计数据集，不改语言自回归机制或执行成本结论 |
| [ColorizeDiffusion v1](https://arxiv.org/html/2401.01456v1) | 2024-01-04 | 对比参考图全局和局部读口，以及参考过强时训练条件的反侧；2 + 1 + 2 = 5 | 标准完成 | 仅报告：受测线稿与指导强度的边界，FID 不代真实轮廓、风格或参考一致性 |
| [Self-explaining conformal v1](https://arxiv.org/html/2401.01549v1) | 2024-01-04 | 先校准概念区域，再由固定分类头形成可达标签集合；2 + 2 + 2 = 6，评价口径深入 | 深入完成 | 仅报告：Ch66 已区分标签覆盖与准确率，但两套小数据集未补足这条概念到标签路径的覆盖论证 |
| [KG 语义解析 v1](https://arxiv.org/html/2401.01711v1) | 2024-01-04 | 拆字符串对齐、可合法执行和执行答案对错；2 + 1 + 2 = 5 | 标准完成 | 仅报告：人工错因分母限特定 SPICE 子集，不推工具权限或真实线上质量 |
| [ViCrop v2](https://arxiv.org/html/2310.16033v2) | 2024-01-04 | 重要修订：增加用模型自身信号选局部的实验，保留整图作为参照；不重复评分 | 深入完成 | 仅报告：Ch23 已说明局部再读的成本，正负结果均限所测模型及题型 |
| [DB-GPT v2](https://arxiv.org/html/2312.17449v2) | 2024-01-04 | 重要修订：更正推理后端身份与实验条件；不重复评分 | 深入完成 | 仅报告：无运行原件，不以两版差额断言独立重测或推理框架普遍优势 |
| [Ravnest v1](https://arxiv.org/html/2401.01728v1) | 2024-01-04 | 区分异构组内异步流水和跨组分片参数平均；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch36 已分开更新年龄与通信；特殊多环设计没有同工作负载实测 |
| [EcoFed v3](https://arxiv.org/html/2304.05495v3) | 2024-01-04 | 重要修订：补动态刷新、初始化数据与不同切分点的实验；不重复评分 | 深入完成 | 仅报告：特定联邦图像原型，单轮费用不代表完整训练或大模型迁移 |
| [ODTrack v1](https://arxiv.org/html/2401.01686v1) | 2024-01-04 | 传递跨帧 token 状态，分验传递表示、训练片段长度与采样范围；2 + 1 + 2 = 5 | 标准完成 | 仅报告：受控单目标视频轨迹，不证明学习任意长时环境状态 |
| [ITBGS v1](https://arxiv.org/html/2401.01749v1) | 2024-01-04 | 从稀少示例的特征几何构造伪源域，分开小样本域的多样性与相似性；2 + 1 + 2 = 5 | 标准完成 | 仅报告：有限目标分布和评价口径，未隔离单个损失也不扩到通用视觉生成 |
| [STMT v1](https://arxiv.org/html/2401.01674v1) | 2024-01-04 | 区分 RGB/热成像的初始模板与实际滚动更新的融合状态；2 + 1 + 2 = 5 | 标准完成 | 仅报告：特定双传感器人口，不当通用动态状态或通用远程读回保证 |
| [DiffAugment v1](https://arxiv.org/html/2401.01387v1) | 2024-01-04 | 区分长尾关系特征的生成条件与训练课程次序，测试配方叠加反侧；2 + 1 + 2 = 5 | 标准完成 | 仅报告：同一 GQA-LT 上的两种关系分类模型，不由尾类改善批准所有任务使用课程训练 |
| [llama.cpp #4691](https://github.com/ggml-org/llama.cpp/commit/ece9a45e8ffb73ad461c792720c2fec28b0137bc.patch) | 2024-01-04 | SwiftPM 的 GGML 构建输入从本仓源码切换为远端分支；2 + 2 + 1 = 5，依赖身份深入 | 深入完成 | 仅报告：此处版本与构建消费路径未固定，不由包清单验证端侧运行 |
| [llama.cpp #4754](https://github.com/ggml-org/llama.cpp/commit/46cea79e1f32499bb24b9fab12123cd386e96728.patch) | 2024-01-04 | Xcode 示例工程补正确构建产物，让 bundle 消费的预编译库路径成立；2 + 2 + 1 = 5，兼容性深入 | 深入完成 | 仅报告：局限所查工程与加载路径，不据静态补丁确认编译或已经加速 |
| [llama.cpp #4736](https://github.com/ggml-org/llama.cpp/commit/dc891b7f7a23158d54f9383790b92c79cc5906c1.patch) | 2024-01-04 | 调整标准库 include 依赖，纠正特定 MinGW 构建失败；1 + 1 + 2 = 4，纠错深入 | 深入完成 | 仅报告：目标工具链下的明确兼容边界，未经回归，不形成通用设计 |
| [llama.cpp #4767](https://github.com/ggml-org/llama.cpp/commit/3c0b585561d74a56977cf3a3844535ecc9e37972.patch) | 2024-01-04 | 已有默认模型之外，增加用户选择的本地制品与失败路径；2 + 2 + 1 = 5，接口变化深入 | 深入完成 | 仅报告：选取、授权、加载三件事可分，不证明格式或持久权限扩展 |

## 4. 证据与知识整合

### [Token Propagation Controller v1](https://arxiv.org/html/2401.01470v1)

§3.1 式 (4)–(8) 与 Fig.10 说明局部很少参与不是以后无用；另有达到累计阈值才终止的判定。附录 Alg.1 所示累计终止 mask 是单向的，不能据该稿断言具体物理存储或已经终止的 token 能复入。ImageNet-1K 224 对照包含 DeiT/Swin/LV-ViT；Table 1(d) 的 DeiT-S 精度与 FLOPs 联合结果另受 stabilizer/regularizer 设置影响，不是等 FLOPs 或线上吞吐。Ch23 的恢复位置与重入计算已单独规定 identity 旁路、位置和 KV 身份；不把现书实装契约倒灌为 TPC 的算法事实。

### [Geo-Diverse Prompting v1](https://arxiv.org/html/2401.01482v1)

§3 和 Tables 1–3 分开直接查地域化自然语言与用它正则软提示；数据层是源域用标签训练，目标域用于报告，不等目标地区语言概念不可知。Table 4 的收益以原 CoOp 召回阈值分层，最低召回组的 8.7 个点不代表所有对象或地区。16-shot、CLIP backbone、国家名称和描述供应都必须保留，不能将描述质量或更均衡的 benchmark 得分当真实总体公平性。只报这类特定控制与反例。

### [Skip-Step Diffusion v1](https://arxiv.org/html/2401.01520v1)

§§3.1–3.4 的额外 `L_skip` 是训练时的跨步约束，可保留原 DDIM/PNDM/DEIS，不是在原 checkpoint 上免费换 sampler。Table 5 的 CIFAR DDIM 在训练 skip 50 对 10 时，10 步的 FID 为 8.01 对 15.63，1,000 步则为 8.19 对 4.21，非同一排序。App. A/Table 3 的两 A100 CIFAR 每训练迭代 0.0025→0.0031 s、单卡 4.83 G，50K 图计时不是线上时延。§3.3 正文与 Alg.1 第 7 行显示的两项权重相反，不据此产出配置或保证训练间隔与采样网格逐一匹配。[Ch24 已有区分](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#预测分布采样网格和随机状态是三种扩展)节点评价和跨时刻训练支持，此项反例只留日报。

### [Glance-Focus v1](https://arxiv.org/html/2401.01529v1)

§§3.1–3.4 的 token 化事件锚点让后续问题能集中读取时段，但初次 glance 和后续 focus 都能使用视频特征，不是按模型标记决定磁盘只读选中帧。作者在 STAR/EgoTaskQA/AGQA 分开表报；S3D、C3D 和检测器输入亦各异，带事件标签或无事件标签路径不能只把准确率差归给能读 memory。该结果限给定标注、视频处理和选项基准；不是事实定位、通用视频理解或延迟缩短证明。

### [One-Shot Weight-Coupling v1](https://arxiv.org/html/2401.01543v1)

§3.2–3.5 分开共享权重的低位干扰、动态位宽阶段及按约束搜索。Table 1 先在共享选择中隔离高耦合时的质量代价，再报 ResNet、MobileNetV2、EfficientNetLite 的不同模型；有对照采用不同量化粒度。只消掉每候选重新训练，不消掉初始共享训练、扫描和离线验证；位宽/权重存储量不保证内核可用、同请求延迟和保真。比较不转成 LLM 部署 recipe。

### [SeeAct v1](https://arxiv.org/html/2401.01614v1)

§§2.2–2.3 和 §4.2/Table 3 分开行动描述、候选元素定位与人判断的实际终态。在线 Oracle 50、自动 Choice 26，离线 Oracle 在零与一项容错口径下是 18 与 58；这些不是同一设置的通用成功率。在线来自有人监测会改变真实状态的任务，人工 grounding 是隔离行动产生能力的参考，不等于可用系统。Ch66 已把授权环境、动作/结果分母及终态核验区分，本历史对照不另改书。只记录授权评测的聚合数字，不提操作步骤。

### [Relearning Removed Concepts v1](https://arxiv.org/html/2401.01814v1)

只采用 §6.1–6.3 与 Tables 1–3 的正常命名实体识别聚合：在作者受测的 DistilBERT/DistilGPT2 上，编辑后早期效果和后续任务更新后的恢复不是同一个结果。随机移除对照不是所有模型编辑技术的安慰剂，作者统计来自少量重复；内部代理读数变化不能证明唯一因果位置。工程上应给后续版本保留独立防御性复测，不将某次 NER 行为下降写成永久安全保证。不收录恢复配方、危险对象、可执行试验或绕过步骤。

### [Multilingual Instruction Tuning v1](https://arxiv.org/html/2401.01854v1)

§2 让同指令经多语翻译后保持语义人口，并在 §3.2–3.4 改变各语言所占条数、区分未见 SFT 语言；约 40 条是分配给 11 个非英语语种的总数，不是每个语种。稀释英文样本同时可能损英语表现，未见微调语种也来自模型已有预训练语言范围。固定条数不是固定 token 或标注成本；不能由受限 PaLM 2 的多语 judge 读数决定所有模型最低语言配额，不为此写通用 SFT 数据规则。

### [Vision Check-up v1](https://arxiv.org/html/2401.01862v1)

§§3–5 的绘制、识别与文本修正采用可渲染代码，不是让文本模型直接接收图像。Table 1 的人绘图识别是编码表示下的概念区分；Table 2 的生成和程序图像用作 ResNet-50 自监督预训练数据，之后另做线性/近邻评价，不以生成图提供下游监督标签。LLM 生成图单用时不及若干替代数据，加入纹理较丰富数据时还同时改变数据组成，不能把 mix 收益归成纯语义知识迁移。只限所测形状、类别、生成协议和线性/近邻读出。

### [Neural Transducer TTS v1](https://arxiv.org/html/2401.01498v1)

以 [前序稿 Table 2](https://arxiv.org/pdf/2311.02898v2) 保持机制归属：两个阶段和单调对齐已披露，旧 10.28× 与本版 10.27× 不构成新收益。本窗 §V-C/Table III 的区别在于加另一种语义模型的整体 1.04× 对照，RTX8000 的实时间倍率不等多租户吞吐、到达时延或任意设备收益。分段对照的行名与注释去除的部件不完全一致，隔离具体分段数字；只采整体工作点和分离边界，发声身份不在研究或采用范围内。

### [SyntaxEval v1](https://arxiv.org/html/2401.01512v1)

§§3–5 用 AST 节点遮罩与随机遮罩比较两种编码器 MLM，Table 2 的总体并非处处有组间差异，分节点结果也不等同模型是否“懂语法”。约 50K Python 片段是 Git 提交限定的候选池，RQ1 用约 8K 抽样，不以候选池作为该表测量分母。遮罩跨度、频率和结构混杂限制推广；预测分、可解析性和真实执行是三个验收对象，不由前者签后两项。

### [GOAT-Bench v1](https://arxiv.org/html/2401.01523v1)

仅采用 §§2、4/Tables 1–2 的防御性聚合：五个二元任务合计 6,626 个任务样本，不宣称去重素材数；同任务的类别比例、标注人口和多模态信息覆盖不同。11 个模型各三次零样本试验，作者表的最高总 accuracy 72.17%、macro-F1 70.29%，同一模型不会各任务都最高；不将分项平均当真实流量的漏报或误报风险。训练数据不可全核，不按跨模型差异归因给 RLHF 或签生产安全。不保留有害样例、操作条件或复现；书稿不改变。

### [De-Hallucinator v1](https://arxiv.org/html/2401.01701v1)

§§3–5/Table 3 从初始生成得到项目 API 检索线索，再把实际声明作为生成条件，而不是执行生成的 API；初始偏差也可能随迭代传播。作者的 440 补全任务由 11 个 Python 项目、各 10 个位置及 4 个模型构成，不是 440 个独立位置；best@k 取最优建议不是默认单次命中。比较 subtoken edit distance、编辑相似及 API 使用，不给编译、运行正确或安全结论。窗前已有同题名制品说明，论文归属仅按本窗原榜，不称项目首发。

### [MoonShot v1](https://arxiv.org/html/2401.01827v1)

§3 与 §4.7/Tables 6–7 将已有空间层与训练的时间层、图像和文字各自条件分开。作者 Text-only 与 MVB 对照 FVD 602→542，只在其数据和固定组件下成立；画面的首帧相似、时间一致和文本遵循是不同目标。外接 ControlNet 所谓无需再训练只限定控制接口，不免视频主干训练、采样、参考图和人评成本，也不承诺跨任务身份或物理保真。这个 Salesforce Research/NUS 研究不是 Moonshot AI 的平台发布；书稿不采该工作点。

### [DeepMind AutoRT 技术公告](https://deepmind.google/blog/shaping-the-future-of-advanced-robotics/#autort-harnessing-large-models-to-better-train-robots)

01-04 原公告用不同角色承接观察、任务提议、原控制器执行和有人的数据采集；已知场景描述和可行动作不能直接换成有授权或有质量的训练轨迹。七个月、7.7 万次试验、6,650 种任务、最多 20 台同时和累计 52 台是发布方披露的现场规模，不是独立运行、成功率或安全分母；守护职责和人监督不能由语言模型输出合理性代替。只采用这一技术公告，绝不把后来 arXiv 正文、窗前 SARA-RT/RT-Trajectory 或日期未证的匿名稿增量并入。早发原件和已知公开边界见[独立回执](../_sources/daily-20240105/INDEPENDENT_FIRST.md#autort在窗技术公告首次公开仍保留)，不记录设备操作或安全机制复制路径。

### [千帆创建训练运行 API](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj#2024%E5%B9%B41%E6%9C%88)

01-04 原发布档将 `loggingSteps`、`warmupRatio`、`weightDecay`、`loraRank`、`loraAllLinear` 列入创建训练运行的请求参数。后一两项表达 adapter 配置范围，前几项则属于运行日志与优化器配置；1 月 17 日的 SDK 另行接入相同参数，不归本窗。仅使用公开接口版本事实，不由字段名推断校验、默认值、真实模块命中、持久化、模型支持、量化或性能。故只留日报，[Ch60](../../../../books/part-06-ai-infrastructure/60-training-operator.md)的通用训练任务责任不因此扩写。

### [人格量表呈现诊断 v2](https://arxiv.org/html/2309.08163v2)

旧 v1 已有 IPIP-120 和选项反序；本窗 v2 将群体扩到 IPIP-300，每特质 60 项。App. T3 的 ChatGPT、P3 模板在同题正反下读到 Openness 2.57/3.60（温度 0.01、top-p 1）。它能提示评分仪表随选项呈现变化，不能当真实人格；跨三种模板还改了顺序、分隔和词面。§3.3 与图的比较分组描述不一致，且同题跨条件结果配对，不能把拒绝计数当独立、经多重比较校正的显著性。Ch66 已有对齐输出身份、保留分条件结果的要求，历史点值留报告。

### [TIAM v2](https://arxiv.org/html/2307.05134v2)

比较增量在 §4.5、App. K T7–8，旧模板指标与种子敏感性不重报。在相同 32 图文对上，让 57 位人评者整对判定是否对齐；作为参照的 Fleiss κ 总体 0.73，但颜色/双对象 0.59/0.85。TIAM、CLIP、BLIP 的合并 Pearson 0.82/0.47/0.67 只说明该切片的点估计方向，不能用各自与零的检验代两系数差的配对检验。区分图文对数和每图复评次数，也不把评人的歧义、打分成本或取样的追加预算设为零。

### [Perceptual Diffusion v2](https://arxiv.org/html/2401.00110v2)

令 `x_0` 为干净输入、`ε` 为噪声，`a,b` 为该噪声时刻的系数且 `a²+b²=1`；定义 `x_t=a·x_0+b·ε`、`v=a·ε−b·x_0`。联立两式得到 `ε=a·v+b·x_t`。式 (9) 的 `x_t` 项由 v1 的减号改为 v2 的加号，改变同一网络预测下式 (10)–(12) 消费的估计值，而非排版。只接受文本纠正，未比较旧部署、模型制品、实验重跑或速度；不产生新的生成设计建议。

### [抽象组合推理 v3](https://arxiv.org/html/2305.19555v3)

v2 已有 CoT 和代码读出。本次 §4.6/T6、App. B.5 在同一 LLaMA2-7B 文本 LoRA 检查点、同为 MCQA 文本读出下，RAVEN-T Eval/Four/In-Center 为 0.977/0.557/0.536；形色基础已见，留出改变的是组合或排布。符号训练转文字的 In-Center 0.767 是另一路径，读出和监督改变后不能混为一条规模曲线。拆分同域与组合留出有评价价值，但当前有限合成任务不能解释唯一失败路径，也不需另造 Books 条目。

### [RLHF 与多样性 v2](https://arxiv.org/html/2310.06452v2)

v1/v2 精确 PDF 的 §3 式 (1) 与 App. E 式 (4) 由双减号改成单减号。若冻结 reward model、参考 SFT 和 KL 的正权重，双负号按字面会奖励背离，单减才与正文惩罚的语义一致；这不表明 v1 的程序真实用过错号。[Ch31](../../../../books/part-04-training-system/31-rlhf.md)已有相同符号语义。v1 已含同题内/跨题多样性与平均奖励的主要对照；v2 附录的额外曲线只是该训练族的诊断，不作新等预算对照、不声称偏好优化与多样性普遍不兼得。

### [Modular-DCM v1](https://arxiv.org/html/2401.01426v1)

§4.2 将已知结构中的混杂组按依赖合并，按 h-graph 拓扑序训练相关模块，不是把变量各自独立拟合。Theorems 4.2/4.5 分开可从数据识别的目标与模型是否准确拟合条件分布；要有正确的图和混杂位置等前提，好的生成器只帮估计后一层。App. F.7 的已知合成 SCM 支持所测收敛切片，非真实图学习或训练加速保证；生成器、图规范、条件拟合和验证均耗费，仅采用一般机制证据。

### [ASR 误差分层 v1](https://arxiv.org/html/2401.01572v1)

§4 Figs. 2–4 在整体 WER 接近但并非逐样本配平时观察不同错误分布：单词有误、内容与参考脱离但流畅、以及低流畅度误判，应分别检查。§6 限两个英语数据集与原阈值分布。人工语义与流畅评判增加成本，不能用某个机器判分抽样反推跨语种、实际流量或模型安全。只保留防御评价汇总，不采用使输出失效的操作或示例。

### [SIGNeRF v1](https://arxiv.org/html/2401.01647v1)

§3–4 用同一几何代理、已配准视角与参考组约束初始化图像，再更新其余视角与场景，而不是独立编辑后把每张图当相容真值。T1 的方法自身 CLIP 方向分编辑图 0.23、渲染 0.2125，不是同一消费面；Figs.4–5 的定性失配以及 §4.5 的降采样、视距条件都限制采用。多视图对齐、批参考生成和重建重新训练计入成本；一致外观不证明几何真值。

### [T-NAF v1](https://arxiv.org/html/2401.01855v1)

§4 用共享 masked conditioner 生成每个变量维度的单调可逆变换参数，通过先前维度条件维持三角 Jacobian。随机变量维度不是语言 token，前向密度计算也不等逆向采样。[T2](https://arxiv.org/html/2401.01855v1#S5.T2)同为三层、三随机种子，测试对数似然越高越好：GAS 的 CDF 对 Shared-CDF 为 12.01 对 11.12，而 BSDS300 为 157.83 对 158.10。改变的是 CDF 头共享，不是有无共享条件器。Fig.2 的参数账涉及变换的运行时伪参数，不推实际内存或生成吞吐由同规模单调改善。

### [ColorizeDiffusion v1](https://arxiv.org/html/2401.01456v1)

§3–4 区分冻结 CLIP 的全局 CLS 与可带空间细节的 token，让参考颜色和线稿形状不必走同一强度条件。[T1](https://arxiv.org/html/2401.01456v1#S4.T1)的 Deform-0 与 Deform-0.75（参考 dropout）在 GS-10 下 FID 为 36.4256/15.5636，GS-1 的同一对照却为 15.8590/17.4646；不能忽略指导强度或把 FID 当轮廓匹配。参考获取、训练增强与分别验证条件遵循都付费，结论只到受测线稿与图像约束。

### [Self-explaining conformal v1](https://arxiv.org/html/2401.01549v1)

[式 (3)–(10) 与算法 1](https://arxiv.org/html/2401.01549v1#Sx3)用留出样本估计一个概念不符合度分位数，再以模型概念预测为中心构造校准区域，用固定分类头检查哪些标签可从区域内到达。没有第二个标签分位数。概念包含与标签包含是不同事件；论文的标签边际覆盖声明还依赖从概念分数到真标签可达性的论证，以及近似求解不漏掉可达标签，这两段不以交换性直接代替。T2 CIFAR-100 super-class 的 0.847 是正确单元素预测集的比例，平均集合大小为 1.03，不是 0.9 名义覆盖的实测值。成本包含概念标注、校准与逐类求解；[Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#预测集合的覆盖来自构造和假设不来自分布名称)不据这两套小数据引入标签覆盖保证，也不把解释当因果。

### [KG 语义解析 v1](https://arxiv.org/html/2401.01711v1)

§§3–4 的 SPICE 子集把查询文本匹配和执行答案拆开。人工检查最初从十类各取 15 个，排除六个缺参考查询的样本。[T4](https://arxiv.org/html/2401.01711v1#S4.T4)中 GPT-3.5 few-shot 的语法错误 0.17 排除离题与截断输出，执行结果错误 0.63 排除离题与语法无效查询；不是相同分母或全数据概率。允许多种查询得到相同正确答案，但要保留语法、执行和真实答案的独立回执；解析不提供工具授权或线上执行保证。

### [ViCrop v2](https://arxiv.org/html/2310.16033v2)

Replace #370。[v1 T2](https://arxiv.org/html/2310.16033v1#S5.T2)已有整图和人工或外部读口选的局部。[v2 §§4–5/T2](https://arxiv.org/html/2310.16033v2#S5.T2)加入用模型 attention 或梯度选区后再读全局与局部的路径。FlanT5-XL TextVQA 的整图对 att-CROP 为 25.91→34.26，OPT-2.3B VQAv2 却为 51.22→47.68；该方法并非在任何模型、任务下都占优。[T4](https://arxiv.org/html/2310.16033v2#S7.T4)对计数、定位回退只是所测题型的启发式；[T6](https://arxiv.org/html/2310.16033v2#S9)的 A5000 子流程耗时不是端到端问答时延。不采用旧基线作本窗增量，不在 Ch23 重述两次读取的通用取舍。

### [DB-GPT v2](https://arxiv.org/html/2312.17449v2)

Replace #412。[v1 §4.3/T5–6](https://arxiv.org/html/2312.17449v1#S4.T5)对照[v2 §4.3/T5–6](https://arxiv.org/html/2312.17449v2#S4.T5)及[附录 T9](https://arxiv.org/html/2312.17449v2#A2.T9)，FastChat/TGI 改为 vLLM/HF，稿件列明的硬件从 12 逻辑核及 RTX 4090 24G 改为 40 逻辑核及 A100 PCIe 40G，部分读数也有变化。4/16/32 是并发用户，不是 engine batch；两版叙述固定 8 个输入 token、设定 256 个输出 token。把 FTL、完整延迟与跨请求吞吐分别阅读；变化不证明独立重测、同硬件因果对照或某框架只凭换名就获得固定倍率。

### [Ravnest v1](https://arxiv.org/html/2401.01728v1)

New #173。[§§3.1–3.3](https://arxiv.org/html/2401.01728v1#S3)让组内持有模型子段的设备收到梯度即可更新，下一批前向不必等当前全链提交；跨组按匹配的参数切片做多环平均，周期平均的是参数，不是单步同步梯度。§3.4 的定理和推论分析期望梯度范数，依赖光滑、差异与迟滞有界、采样和步长/周期约束，不证明实际零气泡。精确稿没有同规模实测，异构切片匹配、等待缓冲和一致恢复的成本也没有被容量模型消除。[Ch36](../../../../books/part-04-training-system/36-distributed-training.md)已要求声明分组、状态年龄和同步语义；不能仅凭受限分析写成可部署的两级配方。

### [EcoFed v3](https://arxiv.org/html/2304.05495v3)

Replace #313。[v2](https://arxiv.org/html/2304.05495v2)已有冻结设备侧特征器与服务端回放，母事件不重记。[v3 §§IV-C–E](https://arxiv.org/html/2304.05495v3#S4)新增动态刷新实测、初始化数据比较和切分点的单轮代价。Fig. 5 的动态结果落在受测固定周期之间，Table VII 最后一行区间与其它档重叠，不复写触发门槛。Table VIII 在 VGG11 非 IID CIFAR-10 中，ImageNet/Tiny-ImageNet/CIFAR-5m 初始化为 84.47%/85.66%/83.61%，跨项目同时改变来源与规模，不能归因于规模。Fig. 8 的 Pi 与边缘服务器 5G 条件衡量单轮；对需要重算并发送设备特征的轮次，切分变深降低发送量却增加设备计算，不能混读回放轮次。学习结果另有 GPU 仿真，不拼为端到端时间或大型模型吞吐。保留新增评价，不写通用缓存刷新配方或隐私保证。

### [ODTrack v1](https://arxiv.org/html/2401.01686v1)

New #158。§3 的在线部分是帧间传递 token，不是线上更新权重；[LaSOT T4](https://arxiv.org/html/2401.01686v1#Sx4.T4)无 token、分开传递、拼接传递为 71.0/72.2/72.8 AUC，同表训练片段从 3 帧扩到 5 帧反从 73.1 降到 72.0。片段长度不是推理保留的整个历史；分开 Frame 采样、状态驻留和实际跟踪时延，旧仓题名在但所指 PDF 尚为占位，不重复计算早制品。仅作视觉状态的工作点，不外推任意场景的长期跟踪或闭环质量。

### [ITBGS v1](https://arxiv.org/html/2401.01749v1)

New #185。§3 由小样本特征几何构造伪源域，再经内插与约束来训练目标生成器；不需要大规模预训练生成器作为既定输入，但特征构造、生成及优化都计费。[T3](https://arxiv.org/html/2401.01749v1#S4.T3)单艺术图像切片的 FID 为 186.8/187.1/113.9，伪源表示与损失并不全部配平，不能归因于内插一种开关；[T1](https://arxiv.org/html/2401.01749v1#S4.T1) Landscapes 的 90.7 仍逊于 FastGAN 的 83.8。小样本参考集和有限目标域不支持通用新概念或跨域覆盖。

### [STMT v1](https://arxiv.org/html/2401.01674v1)

New #156。§§III-B–D 保留 RGB 与热成像的初始模板，并使后续帧进入共享的滚动表示；不同模态何时互补和状态何时更新是两件事。[T3](https://arxiv.org/html/2401.01674v1#S4.T3) 在 LasHeR 全模型/去动态 token 的 Success 为 53.7/51.7；43.0 是未重新训练的底座，不能全部归因于动态 token。使用双模态观测、校准、融合和训练；此任务不能保证更换传感器、遮挡分布或长期失配时仍改善。

### [DiffAugment v1](https://arxiv.org/html/2401.01387v1)

New #23。§3 在图像关系的特征生成中分别控制起点和难度；课程阶段才控制合成特征用于微调的顺序。[T5](https://arxiv.org/html/2401.01387v1#S4.T5)在 LSVRU/GQA-LT 同主体和难度控制下，增加课程反使联合准确率从 14.66% 到 14.2%；若起点不同，课程影响可异号。联合口径平均两类任务，不能消去头部类反退；离线生成、难度估计和追加训练亦计成本。只报告此视觉关系长尾的组合反例，不据领域特征生成结果推断基础模型的数据配比。

### [llama.cpp #4691](https://github.com/ggml-org/llama.cpp/commit/ece9a45e8ffb73ad461c792720c2fec28b0137bc.patch)

01:30:03 BJT 合入，SwiftPM 不再让 `llama` target 直接编译本地 GGML 和声明相应资源，转由外部 GGML `master` 提供依赖，本地 `llama.cpp` 仍在。分支不等已解析 revision；需另存依赖解析与构建结果才能追溯生成制品。不外推 Xcode 的所有入口或 GPU kernel 已统一。

### [llama.cpp #4754](https://github.com/ggml-org/llama.cpp/commit/46cea79e1f32499bb24b9fab12123cd386e96728.patch)

15:58:16 BJT 合入，新增 Xcode 的 shader 编译规则和 `.metallib` 资源登记；同版加载代码在 bundle 找不到预编译制品才走源码路径，不是任意加载报错都会回退。它变的是构建输入与运行消费能否对接，不是 kernel 数值、性能或编译成功的实测结果。

### [llama.cpp #4736](https://github.com/ggml-org/llama.cpp/commit/dc891b7f7a23158d54f9383790b92c79cc5906c1.patch)

16:12:27 BJT 合入，[原问题](https://github.com/ggml-org/llama.cpp/issues/4707)为 MinGW 的声明顺序错误，补丁提前包含标准库头。只据受影响分支的源码与报告核构建兼容性的意图，不借该一行补丁证明其他平台能编译，也不定义新的推理行为。

### [llama.cpp #4767](https://github.com/ggml-org/llama.cpp/commit/3c0b585561d74a56977cf3a3844535ecc9e37972.patch)

16:22:38 BJT 合入，SwiftUI 从只用已有 bundle 路径变为可以另选系统授权的本地 GGUF。选取、短时读取授权和已有加载器的成败分别处理；加载器、默认路径和格式语义未被替换，不证明映射生命周期、持久权限或各设备兼容已验收。

## 5. 缺口与下一步

**本窗终态保留项。** 以下缺口不用于正面证据、Books 或无遗漏断言；只定点重开有指定新证据的事项。不迁原登记日期。
- 外部保留线索：#333 有技术差额但缺同期同版公开界，仅能在取得日期可核的固定 LoG 早稿/回放后定点重开；#375 的精确 v3 主表与附录不一致，只在取得作者勘误，或对应模型、数据和逐任务评价原件时重开。不使用这些缺口为正面证据、Books 或无遗漏断言。§2 机构档以及 AutoRT、TTS 的未证口径仍按对应原件恢复；混元保持暂停。
- N179 EconArena 的本窗 arXiv v1 与更早可能公开的同题 ICLR 正文须分开；论坛已遇访问验证，不重试受限入口。仅在取得同身份、可核公开日期的早期正文或同期作者原件，并能定点比较 §4.3 的分组、无效回答分母与相反方向的结果时重开。暂不采用为当窗候选、Books、正面证据或覆盖断言。

## 6. 复核

复核者：Aquinas（非日报作者），复用已核的非作者分批回执。

结论：通过

[整日回执](../_sources/daily-20240105/INDEPENDENT_COVERAGE.md#整日语义验收通过)确认 40 项准入、证据和 Books 处置，核 14 项每日来源、2 项实际触发、重要排除及其余分层样本。N23 改为同一 GQA-LT 数据，EcoFed 限重算并发送设备特征的单轮，N179 等按 §5 隔离。R363 的前版已有单头上界，仅形式化，不采为新实证。V3 格式与一致性校验通过，不替代语义验收。
