# Daily Research — 2023-08-30

**规范：** V3
**窗口：** 2023-08-29 ～ 2023-08-29
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-16T11:20:07+08:00

## 1. 结论

11 个家族经确版审阅与独立复核。EdgeMoE 的约束是外部存储权重的读入与驻留，FwdLLM 是端侧前向梯度的参数维度与方差，UniPT 则在冻结骨干外做侧路训练。LongBench 只收论文及评测增量，Phind v2 只采确版制品与复现边界，SynthID 只采有限客户的图像标记和检测试用。没有 Books 写入。

arXiv 同期各原榜未恢复；DOI 注册两页共 1,232 条唯一记录，主题词定位 148 条线索，均不是本日候选数。学科与机制抽检及外部保留范围见 §5–6。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [官方 RSS](https://openai.com/news/rss.xml)，相邻 Enterprise 为 08-28、Teaching with AI 为 08-31 | 已检查 | 公开索引范围内无窗口内增量 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)、[Alignment](https://alignment.anthropic.com/)，以及 [Cloud 合作方发布](https://cloud.google.com/blog/products/compute/announcing-cloud-tpu-v5e-and-a3-gpus-in-ga) | 受阻 | 08-08 后无同日研究原件；合作引用不替代机构存档 |
| SRC-GOOGLE-AI | [八月 Google Research](https://research.google/blog/2023/08/)的 SayTap 与 [旧论文](https://arxiv.org/abs/2306.07580v1)，[DeepMind SynthID](https://deepmind.google/blog/identifying-ai-generated-images-with-synthid/)与 [Vertex 公告](https://cloud.google.com/blog/products/ai-machine-learning/vertex-ai-next-2023-announcements) | 已检查 | SayTap 是旧成果传播；TPU 专门公告的 BJT 边界另见记录 |
| SRC-META-AI | [出版第 24 页](https://ai.meta.com/results/?content_types%5B0%5D=publication&page=24)，相邻标日 08-25 和 08-30 | 受阻 | 缺同期完整研究档，目录不是日发布流水 |
| SRC-QWEN | [Chat 提交日志](https://huggingface.co/api/models/Qwen/Qwen-VL-Chat/commits/main)、[base 提交日志](https://huggingface.co/api/models/Qwen/Qwen-VL/commits/main)及 4 个固定文件差量 | 已检查 | 运行依赖与输入 guard，不是新权重或新分词规则 |
| SRC-DEEPSEEK | [作者仓最早制品](https://huggingface.co/api/models?author=deepseek-ai&sort=createdAt&direction=1&limit=2)从 10 月开始 | 受阻 | 缺同期研究文本 |
| SRC-MOONSHOT | [Kimi Blog](https://platform.kimi.com/blog)和[组织入口](https://github.com/MoonshotAI) | 受阻 | 现代目录止于 2024-05-29，未恢复同期原件 |
| SRC-TENCENT-HUNYUAN | 维持暂停 | 受阻 | 未访问，另需授权 |
| SRC-ZAI | [研究目录](https://www.zhipuai.cn/zh/research)、[LongBench 论文发布的作者提交](https://github.com/THUDM/LongBench/commit/f77be4c3e82dc6fadaab548066b85edfc9227fd1) | 已检查 | 学研合著确版，不能替代同期机构全档 |
| SRC-BYTEDANCE-SEED | [2023 目录接口](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&count=20&page_token=0&order_desc=true)、[MagicEdit v1](https://arxiv.org/abs/2308.14749v1) | 已检查 | 目录 08-28 并无同期公开证明，记录 08-29 确定论文事件 |
| SRC-BAIDU-ERNIE | [2023-08 平台日志](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj#2023%E5%B9%B48%E6%9C%88)止于 08-25 | 受阻 | 平台可见范围不代研究发布 |
| SRC-XIAOMI-MIMO | [注册项目仓](https://github.com/XiaomiMiMo/MiMo)属 2025 系列 | 不适用 | 仅指注册项目 |
| SRC-MINIMAX | [技术目录](https://www.minimax.io/blog)及[披露](https://www1.hkexnews.hk/listedco/listconews/sehk/2026/0109/sehk25122100270.pdf) | 受阻 | 缺同期日期原件 |
| SRC-ARXIV | [两页 DOI 与确版入口](../_sources/daily-20230830/DISCOVERY.md#arxiv-登记与同期边界)，CS/十二分类逐案回放 | 受阻 | DOI 切片辅助 New，不覆盖 Cross/Replacement |
| 表外：[llama.cpp](https://github.com/ggml-org/llama.cpp) | 窗内主分支 9 提交、训练和 Baichuan PR | 已检查 | 只据合入差量，不等同正式版本或端到端测试 |
| 表外：[Phind](https://huggingface.co/Phind) | v2 权重树、确版卡与 UTC 讨论 | 已检查 | 模型卡是自报；讨论是公开上界及复现反侧 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [SynthID 图像水印试用](https://deepmind.google/blog/identifying-ai-generated-images-with-synthid/) | 2023-08-29 | 生成侧写像素水印、检测侧给三级判读；2 + 2 + 1 = 5 | 标准完成 | 已有覆盖：PLATFORM-SECURITY [Ch72 内容来源证据](../../../../books/part-06-ai-infrastructure/72-security.md#内容来源证据声明统计与归属分别负责)，分层内容溯源不等于通用认证 |
| [LongBench v1](https://arxiv.org/html/2308.14508v1) | 2023-08-29 | 论文公开、21 任务及长度平衡的 LongBench-E 对照；2 + 2 + 2 = 6 | 深入完成 | 仅报告：版本化评测证据，不将旧公开套件作新首发 |
| [EdgeMoE v1](https://arxiv.org/html/2308.14352v1) | 2023-08-29 | 专家分量化，按路由预测读盘预取并限制驻留；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：MODEL-MOE [Ch21 Router 与 Placement](../../../../books/part-02-model/21-moe.md#router-选择-expertplacement-决定这次选择能否低成本执行)，区分路由与专家预取，原型数字不移植 |
| [FwdLLM v1](https://arxiv.org/html/2308.13894v1) | 2023-08-29 | 缩小前向梯度估计维度，按方差约束扰动计算量；2 + 1 + 2 = 5 | 标准完成 | 仅报告：特定端侧联邦 PEFT 原型 |
| [MagicEdit v1](https://arxiv.org/html/2308.14749v1) | 2023-08-29 | 固定图像 UNet、分训结构和运动、组合做视频编辑；2 + 1 + 2 = 5 | 标准完成 | 仅报告：定性消融与冻结约束，不写普遍结论 |
| [Phind-CodeLlama-34B-v2 固定卡](https://huggingface.co/Phind/Phind-CodeLlama-34B-v2/blob/30b5cd7136d2530fd822823cc488c556eb0f9bb3/README.md) | 2023-08-29 | v1 的继续训练和独立权重制品，复现参数影响可比性；1 + 2 + 2 = 5 | 标准完成 | 仅报告：训练者自述与公开切片，未认证数据来历或成绩 |
| [llama.cpp 训练样例内存变更](https://github.com/ggml-org/llama.cpp/commit/44c117f41ee01c5ac8fb86bba041f08d8b87b46d) | 2023-08-29 | 样例用梯度重计算换内存，并减少 Adam 状态中间量；2 + 1 + 2 = 5 | 标准完成 | 仅报告：默认分支合入和样例参数，不是新的 checkpointing 算法 |
| [Qwen-VL 绘图资源加载变更](https://huggingface.co/Qwen/Qwen-VL-Chat/commit/2d34a2921f3b621fe18d7395a7e448da9c57f708) | 2023-08-29 | 绘图字体由缓存查找改为含联网和写盘回退的导入依赖；2 + 2 + 1 = 5 | 深入完成 | 仅报告：旧实现的离线和只读环境兼容性，不判断利用或当前版本 |
| [Confucius v1](https://arxiv.org/pdf/2308.14034v1) | 2023-08-29 | 候选工具集合由易到难，并用学生困惑度引导下一轮训练数据；2 + 2 + 2 = 6 | 标准完成 | 仅报告：有限工具和标注对照，不换运行时工具授权 |
| [Residual Denoising Diffusion Models v1](https://arxiv.org/html/2308.13712v1) | 2023-08-29 | 用残差和噪声分开定义条件恢复路径，并提供换调度失败的反证；2 + 2 + 2 = 6 | 标准完成 | 仅报告：定性试验下的部分路径不敏感，不采用通用证明或公式 |
| [UniPT v1](https://arxiv.org/pdf/2308.14316v1) | 2023-08-29 | 用骨干输出指导独立侧路并动态聚合层特征，避免骨干反传；2 + 1 + 2 = 5 | 标准完成 | 仅报告：视觉语言设置的侧路成本，不是对通用 LoRA 的替代 |

## 4. 证据与知识整合

### [SynthID 图像水印试用](https://deepmind.google/blog/identifying-ai-generated-images-with-synthid/)

DeepMind 首发称限定 Vertex AI 的 Imagen 客户；Vertex 公告正文同样标实验性功能，`published_time=2023-08-28T23:36:53-07:00` 落在北京本窗。嵌入器与检测器联合训练，同时兼顾检测和水印的不可感知性。检测分三档，阴性或不确定不是通用“人类生成”裁决。公告的鲁棒性是内测声称，未给足阈值基准或全分布错误率；也不将后来的文本、音频、视频支持回填到此日。

### [LongBench v1](https://arxiv.org/html/2308.14508v1)

[确版差分](https://github.com/THUDM/LongBench/commit/f77be4c3e82dc6fadaab548066b85edfc9227fd1)把 `Paper coming soon` 换为论文，20→21 任务并加检索和摘要基线。§3.3 的 E 分支在 13 个英文数据集用 0–4k、4–8k、8k+ **词数** 分箱，非全套中英任务或 token 数；§4 的模型上限用 token，超窗会删中段。分项和长度曲线有各自人口、量纲和截断条件；既不将标称窗口等同有效理解，也不以分数担保无污染。

### [EdgeMoE v1](https://arxiv.org/html/2308.14352v1)

§§3.2–3.3 用离线任务敏感性选择各专家的位宽，在线用本地内存与磁盘缓存/预取专家权重；预测只用来提前 I/O，不改实际路由，加载后还要反量化。§4.4 Fig.16 的 ST-base-8/TX2 消融依次 0.789→0.392→0.305→0.245 s；表 2 的 ST-base-8 0.81 GB 附带 4.89% ROUGE-2 下降。容忍损失是软目标、不同存储及命中率会改变净收益，不推导数据中心 MoE 吞吐。

### [FwdLLM v1](https://arxiv.org/html/2308.13894v1)

§3.2 Eq.(2) 用随机方向的方向导数估计梯度，PEFT 冻结基座以压低可训练维度；§3.3 扰动数更高能降低估计噪声，也增加前向成本，按参与客户端与局部数据聚合成 global-PS。§4 的 Pixel/Jetson 对照依赖具体任务和可匹配算子；不从“不做反传”推出任意大模型更省、所有客户端可用或隐私保证。

### [MagicEdit v1](https://arxiv.org/html/2308.14749v1)

§2 分开训练内容、结构、运动：保持图像 UNet 冻结，分别学习结构跟随与跨帧一致性，再于推理组合。作者承认组件本身并不新；原文 Fig.2–5、§3 是给定样例和定性对照，不能证明任意自定义 UNet 即插即用或所有联合训练损害画质。本站早公开未定；这里只记证实的 arXiv v1 事件，并未为 08-28 改候选。

### [Phind-CodeLlama-34B-v2 固定卡](https://huggingface.co/Phind/Phind-CodeLlama-34B-v2/blob/30b5cd7136d2530fd822823cc488c556eb0f9bb3/README.md)

[权重提交](https://huggingface.co/Phind/Phind-CodeLlama-34B-v2/tree/29c3be6006297754f344ba05678c038b0b77f6c0) 08-28 21:42:54Z，7 分片及索引，公开讨论 #1 21:50:04Z 给同北京日公开上界；08-26 的两份 v1 卡不合并成此次首发。固定卡的标题和仓名是 v2，但 `model-index.name` 残留 v1 且 `verified: false`；不以该头部重定向制作品身份。[讨论 #4](https://huggingface.co/Phind/Phind-CodeLlama-34B-v2/discussions/4)记录同日社区不能直接复现、作者回应需比对模型卡脚本。只采用 v1 延续训练与制品身份，自报 HumanEval 不作独立复现或同条件排名，也不从讨论猜训练数据归属。

### [llama.cpp 训练样例内存变更](https://github.com/ggml-org/llama.cpp/commit/44c117f41ee01c5ac8fb86bba041f08d8b87b46d)

[#2439](https://github.com/ggml-org/llama.cpp/pull/2439) 的提案创建 07-28，采用本窗 08-28 19:51:47Z 的主线合入事件，不称思想首次公开。受影响范围是 `ggml` 优化器及 `train-text-from-scratch` 示例：选择保存中间状态、反传时重算，并减少优化器临时张量；同时调整损失及梯度裁剪接口。PR 的复杂度说法不当作实测峰值或任意模型的下界，同家族 [#2870](https://github.com/ggml-org/llama.cpp/pull/2870) 为 Baichuan 7B packed Q/K/V 的转换正确性修正，不授新推理后端或吞吐主张。

### [Qwen-VL 绘图资源加载变更](https://huggingface.co/Qwen/Qwen-VL-Chat/commit/2d34a2921f3b621fe18d7395a7e448da9c57f708)

固定 `tokenization_qwen.py` 差分：Chat `2d34a29` 增加模块级字体初始化，缺缓存且无本地字体时请求外部资源并写工作目录；`1fb8c15` 修缓存查找目标；base `c552448` 同步该路径。离线、冷缓存和只读工作目录须分别验收；只记录静态可见副作用，未运行，不推断可利用性或现行行为。Chat `a3d284e` 单独给无 `input_ids` 时的图片标记检查加 guard，不能解释为新视觉路径或 embedding 语义变化。

### [Confucius v1](https://arxiv.org/pdf/2308.14034v1)

§4 从最小真值工具集过渡到带类内及跨类干扰的工具集，分别让执行和选择有训练机会；§5.2 用模型对目标响应的困惑度选难例，驱动合成新增样本，不是环境真值反馈。§7.4 Fig.3 比较随机扩样；§7.6 Fig.4 的 20% 更优，30% 反降，不当作独立任务最佳比例。Eq.(5) 的记号不直接移植；没有以训练结果证明线上执行可靠或授权正确。

### [Residual Denoising Diffusion Models v1](https://arxiv.org/html/2308.13712v1)

§§3.1–3.3 用向退化输入方向的残差与随机扰动分别组织前向过程；§4.2 Fig.4 中重映射预训练 DDIM 日程后直接改残差或噪声曲线可变质/失败。Fig.6 分预测器的实验分别以实际累计日程作条件，作者仅展示局部范围、并列去除顺序不能互换的反例。保留“拆开之后也必须给模型正确噪声水平”这条证据，不把 Green 定理条件当作网络实际满足，亦不与另一 DDM 论文混为同一公式或修订。

### [UniPT v1](https://arxiv.org/pdf/2308.14316v1)

§3.1 Fig.2 从冻结骨干取分层中间特征，用最终输出指导各层独立交互，再用置信聚合；相对已知 LST，增量不是断梯度本身，而是免绑定同构逐层侧梯。在表 3 的 cross-modal Transformer 对照，内存列由 LST `6.4×4` 到 `2.9×4` GB，GQA Test-Std 60.75→60.72，并非均胜。保留骨干前向和旁路特征成本，不推导开放域生成或服务吞吐。

## 5. 缺口与下一步

- **新增定点已核：** 从 [cs.CL 邻期](https://www.sciencecast.org/digest_issues/3075)找回 [目标号段的主题切片](https://www.sciencecast.org/digest_issues/3044)，已核 LongBench 具名重复与代表排除；一份指令评测的作者撤回，ZhuJiu 缺三种量尺的交叉校准，两项只留[来源记录](../_sources/daily-20230830/DISCOVERY.md#机构与工程确版)。不改既有日期。
- **本窗终态保留项：** 本窗有界主题检查已完成，同期官方分类 New/Cross/Replacement 仍缺；有可读原榜或公告再逐段重开。后续取得 Anthropic、FAIR、DeepSeek、Kimi、百度文心、MiniMax 的 08-29 可定日期原档或具名原件，只重开对应来源。MagicEdit 的前窗制品日期只有可核公开部署证据才能重开对应判断，现有 v1 日期和候选不动。以上均不用于正面证据、Books 或无遗漏断言；混元另需授权。

## 6. 复核

复核者：主线程（非作者，2026-12-16 北京时间）。

核全部 11 项必要原件、Books 和公开日期。重取七份精确 arXiv v1 DOI 字段并回对署名与提交界，核 Vertex 精确日期、Phind 固定卡/讨论、llama.cpp 训练确版和 #2870 转换纠错、Qwen 绘图副作用；核 LongBench 早期工件到论文的差额和 MagicEdit 早期源码不能证明网站公开。检查 Ch21、Ch72 实际 owner，无书稿写入。按性质抽查 17 项语言类切片中的重复、任务应用和防御评测，按通道抽查 Google、Meta、Seed、Qwen、Phind、llama.cpp 的时间和检索止点；未逐篇读 1,232 条登记或重跑历史实现。Archimedes 独立核撤回论文和 ZhuJiu 排除，受阻原件按 §5 隔离。

结论：通过
