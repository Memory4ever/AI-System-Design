# Daily Research — 2023-12-16

**规范：** V3
**窗口：** 2023-12-15 ～ 2023-12-15
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-09T22:17:54+08:00

## 1. 结论

整轨迹联合去噪省掉的是逐环境步调用完整 diffusion，不是去噪费用；FP6 的生成质量与 kernel 延迟也来自不同负载。过程标签给的是指定续写器的可达成功，不是局部真值；弱监督学生超过教师不等于达到同强基座真标签对照。后到实验中，区域负例判别与空间匹配可反向，集成优劣也随评价器和任务改变；同一提示装多条输入后的摊销费用，不能充单请求等待。Ch25、Ch49、Ch31 的改动均由主对话协调并通过独立实际写后。可执行的作者来源检查与证据处置已收口；历史档案缺口在 §5 隔离，日级验收由非作者完成。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [当窗早侧 Research](https://web.archive.org/web/20231214212625id_/https://openai.com/research) 与[右界快照](https://web.archive.org/web/20231215155427id_/https://openai.com/research)均实得；Weak-to-Strong 已独核并纳 §4；Governance 原页/PDF 同窗可见，首公开不定 | 已检查 | 只限上述 Research 与已枚举具名材料；未恢复 News 同期目录，不用迁移 RSS 定旧稿 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)现行首页；[旧 index/Research/News 四入口](../_sources/daily-20231216/INSTITUTIONS_FOLLOWUP.md#三个历史目录的复取止点)同期 CDX 200 空，12-07 论文及 11-21 模型卡窗外 | 受阻 | 仅随可重放同期 Research 或具名正文重开，不以旧模型卡代研究目录 |
| SRC-GOOGLE-AI | [定点复查](../_sources/daily-20231216/INSTITUTIONS_FOLLOWUP.md#googleopenai-与历史档边界)：12 月 Blog、DeepMind P7；StyleDrop 和 ML for ML 的主技术早发；Challenges 现目录元数据只链接后窗 arXiv | 受阻 | 缺当窗可枚举历史 Pubs 和 Challenges 同期正文；不得由现行目录字段推前窗首发 |
| SRC-META-AI | [定点止点](../_sources/daily-20231216/INSTITUTIONS_FOLLOWUP.md#三个历史目录的复取止点)：窗口右界后的 Research 实页、两个历史 Publications exact CDX 200 空、Audiobox/Seamless 早稿 | 受阻 | 缺可枚举的当窗 FAIR Publications 或具名同期研究原件 |
| SRC-QWEN | [团队 Blog](https://qwenlm.github.io/blog/)现行旧站；主支精确窗 Qwen/Qwen-Audio 无变更、Qwen-VL 四条为同一 Plus 表及图，[独立](../_sources/daily-20231216/CALIBRATION_INSTITUTIONS_FOLLOWUP.md)确证仅文档披露 | 受阻 | 既有模型/Web/API 不重计；需同期可枚举的旧官博或带版本的更早可验证技术原件，不据仓清单判零 |
| SRC-DEEPSEEK | [官方页](https://www.deepseek.com/)同期 exact CDX 无命中；DeepSeek-LLM、DeepSeek-Coder 官方主支日切 200、各到页末，无该窗提交 | 受阻 | 需同期研究目录或可定日具名史料，仓库不能代官网历史 |
| SRC-MOONSHOT | [Kimi Blog](https://platform.kimi.com/blog)现行页面、旧入口无同期 200 capture、[三具名仓精确日切](../_sources/daily-20231216/INSTITUTIONS_FOLLOWUP.md)均 200 空到末 | 受阻 | 缺消费端同期研究目录或具名技术原件，不以三个仓替历史全站 |
| SRC-TENCENT-HUNYUAN | 用户暂停，未访问 | 受阻 | 仅用户允许才恢复 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)同期 exact CDX 未命中；ChatGLM3/CogVLM 主支日切 0/21 条；#192 与论文同家族，#187/#188 另有[独立兼容复核](../_sources/daily-20231216/CALIBRATION_INSTITUTIONS_FOLLOWUP.md) | 受阻 | 具名补丁实际处置已完成，旧 Research 只随同期可枚举目录或有时钟的技术正文恢复 |
| SRC-BYTEDANCE-SEED | [2023 论文/博客 API](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&count=20&page_token=0&order_desc=true)，US/CN、类型 1/2、offset 0/20；US 论文返回 11、声称 12，最晚可见 12-12 BJT；CN 论文空、博客两语种空 | 受阻 | 差一论文实体及同期博客可枚举原档；不按空响应报零 |
| SRC-BAIDU-ERNIE | [千帆 2023-12 官方 changelog](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj#2023%E5%B9%B412%E6%9C%88)本日条只有产品/场景视频；Paddle ERNIE 精确主支日切 200、页末无提交 | 受阻 | 需 [ERNIE 技术博客](https://ernie.baidu.com/blog/zh/)同期原件，产品日志不替研究目录 |
| SRC-XIAOMI-MIMO | [小米官方披露](https://ir.mi.com/static-files/29a59068-f19f-4199-9114-4450211c9461#page=11)首发 MiMo 开源在 2025-04 | 不适用 | 只限 MiMo 品牌项目 |
| SRC-MINIMAX | [定点止点](../_sources/daily-20231216/INSTITUTIONS_FOLLOWUP.md#三个历史目录的复取止点)：双语 Blog exact CDX 200 空、Agent Tech Blog 旧入口 503，现目录迁站；官方备案不是技术正文 | 受阻 | 出现可定日同期具名技术正文、可枚举目录才重开 |
| SRC-ARXIV | [06:03Z 原榜](https://web.archive.org/web/20231215060316id_/https://arxiv.org/list/cs/new)和[右缘](https://web.archive.org/web/20231215154721id_/https://arxiv.org/list/cs/new)，同一 Fri 15 Dec 三段 403/52/253，本页 1–708 到末；[首批](../_sources/daily-20231216/ADMISSION_HANDOFF.md)按主题取精确 v1、以有阳性对照的 DOI 登记交叉定位；[具名替换](../_sources/daily-20231216/REVISION_TAIL_EXACT.md)和[末批七件](../_sources/daily-20231216/CALIBRATION_FINAL_SEVEN.md)已逐项处置 | 已检查 | 仅 `cs/new` 当期挂牌的主题筛选、具名确版及差分；DOI 不代实榜，不声称 708 条逐篇全文复核或全站无遗漏 |
| SRC-OPENREVIEW | [会议定点](../_sources/daily-20231216/CONFERENCE_FOLLOWUP.md)：周四下午 16 个 Orals 与指定 Poster 6 的 574 个卡片，经限定主题去重；周五 FMDM 08:15 海报和 09:30 Generative Agents，10:00 起越界 | 受阻 | FMDM 接受名单不标海报三场，OpenReview 具名 PDF/API 返回 403；不以场次替首发，不作报告全集 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [PolyGRAD](https://arxiv.org/pdf/2312.08533v1) | 2023-12-15 | 整轨迹联合去噪与 policy guidance，换掉逐环境步的预测外循环；2 + 2 + 3 = 7 | 深入完成 | 整合：`MULTIMODAL-WORLD-MODELS` [Ch25 Imagined rollout](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md#imagined-rollout)，返修后写后通过 |
| [ZeroQuant(4+2)](https://arxiv.org/pdf/2312.08583v1) | 2023-12-15 | 低比特格式的任务质量和执行路径分账；2 + 2 + 3 = 7 | 深入完成 | 整合：`INFER-TENSORRT-LLM` [Ch49 从表示压缩到可执行路径](../../../../books/part-05-inference-system/49-tensorrt-llm.md#从表示压缩到可执行路径)，写后通过 |
| [Zebra](https://arxiv.org/pdf/2312.08618v1) | 2023-12-15 | 成组局部/全局层的保留成本，同训练长度切片核影响；2 + 2 + 3 = 7 | 深入完成 | 已有覆盖：`MODEL-LONG-CONTEXT` [Ch22 显式历史与稀疏选择](../../../../books/part-02-model/22-long-context.md#保留可寻址历史从访问图约束到稀疏选择) |
| [CogAgent](https://arxiv.org/pdf/2312.08914v1) | 2023-12-15 | 低分辨率主路径从高分辨率局部证据 cross-attend；2 + 2 + 2 = 6 | 标准完成 | 仅报告：标准工作点，非完整 GUI 系统验证 |
| [Math-Shepherd](https://arxiv.org/pdf/2312.08935v1) | 2023-12-15 | 用终答检查反推续写成功的过程监督，分开排序与训练策略；2 + 2 + 3 = 7 | 深入完成 | 已有覆盖：`TRAIN-RLHF` [Ch31 过程分数的有限证据](../../../../books/part-04-training-system/31-rlhf.md#process-reward-必须携带有限证据强度) |
| [Holodeck](https://arxiv.org/pdf/2312.09067v1) | 2023-12-15 | 从语言关系到约束布局，用布局对照分离对象选择；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch26 仿真场景资产的受限比较，非动力学 |
| [Mitigating Outlier Activations](https://arxiv.org/pdf/2312.09211v1) | 2023-12-15 | 以双 INT8 tile 单独处理离群激活；2 + 2 + 2 = 6 | 标准完成 | 仅报告：有限精度微调工作点，无真实执行收益证据 |
| [Successor Heads](https://arxiv.org/pdf/2312.09230v1) | 2023-12-15 | 跨已测模型定位后继头，并干预序数表示；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`WORLDVIEW-REPRESENTATION` [Ch5 可读出与机制](../../../../books/part-01-worldview/05-what-neural-networks-learn.md#从可读出到机制证据应逐级变强) |
| [TinyGSM](https://arxiv.org/pdf/2312.09241v1) | 2023-12-15 | 合成数据训练的小生成器与独立验证器的明示预算；2 + 2 + 2 = 6 | 标准完成 | 仅报告：不能从选优结果识别训练数据、模型或单次生成的独立收益 |
| [Local Conditional Controlling](https://arxiv.org/pdf/2312.08768v1) | 2023-12-15 | 局部控制主导导致非控制区丢失，去噪期干预与 feature mask 分责；2 + 1 + 2 = 5 | 标准完成 | 仅报告：Ch24 局部更新的具有限制对照，不能用作通用语义守恒 |
| [Weak-to-Strong Generalization v1](https://arxiv.org/html/2312.09390v1#S3) | 2023-12-15 | 将超过弱教师与接近同基座真实标签参考分开，检验偏好训练的失配和停点；3 + 2 + 3 = 8 | 深入完成 | 整合：`TRAIN-RLHF` [Ch31 弱监督的参考线](../../../../books/part-04-training-system/31-rlhf.md#weak-to-strong-不能只用-capacity-mismatch-解释)，独立实际写后通过 |
| [Data Portraits v2](https://arxiv.org/html/2303.03919v2#S5) | 2023-12-15 | 重要修订：新增区分旧语料与晚出文档的定点检索对照；不重复评分 | 深入完成 | 仅报告：Ch27，不能以检索工作点证明全库无重叠 |
| [InternLM-XComposer v5](https://arxiv.org/html/2309.15112v5#S4.SS3) | 2023-12-15 | 重要修订：新增插图长文的人工与模型分项评价；不重复评分 | 深入完成 | 仅报告：Ch66，代理评价和人工结果分账，不重计生成架构 |
| [Functional GD v2](https://arxiv.org/html/2312.06528v2#S3.SS2) | 2023-12-15 | 重要修订：明确实验协方差改法与命题适用条件；不重复评分 | 深入完成 | 仅报告：Ch8，厘清驻点、kernel 极限与实验例，非新 ICL 能力证据 |
| [DCI v1](https://arxiv.org/html/2312.08578v1#S4) | 2023-12-15 | 分开区域内容匹配与负例判别；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch23，有限区域和摘要对照 |
| [StemGen v1](https://arxiv.org/html/2312.08723v1#S3) | 2023-12-15 | 以其余声部作生成条件，核多层重采与听评；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch24，不外推到通用音频生成 |
| [Vista-LLaMA v1 的新增评价](https://arxiv.org/html/2312.08870v1#S4.SS3) | 2023-12-15 | 不重计早稿机制；分项消融显示描述与总分反向；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch23，只采本窗评价 |
| [Agent Attention v1 的新增评价](https://arxiv.org/html/2312.08874v1#A2.SS3) | 2023-12-15 | 不重计早仓两次聚合；核去噪步覆盖率的速度/质量取舍；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch22，单个视觉去噪工作点 |
| [Context-PEFT v1](https://arxiv.org/html/2312.08900v1#S4) | 2023-12-15 | 比较按 token 模态分路与共享适配器；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch30，容量与预算未配平 |
| [ReCoRe v1](https://arxiv.org/html/2312.09056v1#S4) | 2023-12-15 | 对比与不同辅助监督在外观变化中的控制后果；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch25，模拟器内反侧 |
| [SpiNNaker2 Language Modeling v1](https://arxiv.org/html/2312.09084v1#S5) | 2023-12-15 | 分开事件传递、片上裁剪和芯片测时/能量；2 + 1 + 2 = 5 | 标准完成 | 仅报告：Ch6，单芯片稀疏循环模型 |
| [Tokenize Anything via Prompting v1](https://arxiv.org/pdf/2312.09128v1#page=5) | 2023-12-15 | 一个区域提示产生分工不同的几何与语义读头；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch23，外部框和区域监督限定 |
| [GLEE v1](https://arxiv.org/html/2312.09158v1#S4) | 2023-12-15 | 对象 query 跨任务复用，单帧读出与时间关联分责；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch23，非任意任务与规模单调 |
| [Vision-language Rewards v1](https://arxiv.org/html/2312.09187v1#S4) | 2023-12-15 | 分开代理对固定轨迹的读数与其训练策略的任务成功；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch26，有限模拟任务 |
| [Reward Model Ensembles v1](https://arxiv.org/html/2312.09244v1#S4) | 2023-12-15 | 比较多样性来源、固定候选排序和训练后分布移动；3 + 2 + 2 = 7 | 深入完成 | 仅报告：Ch31，共偏和独立评价已覆盖，不提出纯初始化因果 |
| [VL-GPT v1](https://arxiv.org/html/2312.09251v1#S4) | 2023-12-15 | 区分统一交错顺序和分模态监督/解码；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch23，不作跨任务统一最优结论 |
| [LDM² v1](https://arxiv.org/pdf/2312.08402v1) | 2023-12-15 | 分开演示检索与依据成功路径回写；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch77，有限环境及未配平的搜索预算 |
| [CoT-Max v1](https://arxiv.org/pdf/2312.08901v1) | 2023-12-15 | 演示选择和示例内部 token 剪枝的两级对照；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch22，不把无底座微调当免训练 |
| [BiPFT v1](https://arxiv.org/pdf/2312.08937v1) | 2023-12-15 | 对二值 attention 缺项作低秩估计，精度与蒸馏分账；2 + 2 + 2 = 6 | 标准完成 | 仅报告：表示与任务精度，非实现加速 |
| [VTG v1](https://arxiv.org/pdf/2312.09075v1) | 2023-12-15 | 区分当前证据与可采信记忆，以及生成与复核职责；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch76 的局部引证评价，不证明记忆为真 |
| [USM-Lite v1](https://arxiv.org/pdf/2312.08553v1) | 2023-12-15 | 量化与稀疏的组合有局部质量反侧，非容量单变量试验；2 + 1 + 2 = 5 | 标准完成 | 仅报告：通用压缩取舍的语音限定证据 |
| [OverPrompt v2](https://arxiv.org/pdf/2305.14973v2) | 2023-12-15 | 重要修订：明确时钟/令牌的每输入摊销分母及新增任务对照；不重复评分 | 深入完成 | 仅报告：Ch46，联合提示不等独立请求的连续批处理 |
| [CogVLM demo #187/#188](https://github.com/zai-org/CogVLM/pull/187) | 2023-12-15 | 局部输入兼容及历史动作差额，以确版 API/状态为限；2 + 1 + 1 = 4 | 深入完成 | 仅报告：示例兼容和反侧，不改 Books 或重计 CogAgent |
| [Cooperative Learning for Cost-Adaptive Inference v1](https://arxiv.org/pdf/2312.08532v1) | 2023-12-15 | 联合训练若干深度下的子网以获得计算预算选点；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch26，视觉固定工作点，不是按 token 提前退出 |
| [SpeedUpNet v1](https://arxiv.org/html/2312.08887v1) | 2023-12-15 | 将学习到的 CFG 偏移放到可迁移的模块；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch24，源端蒸馏有成本，非通用底座保证 |
| [TAP4LLM v1](https://arxiv.org/html/2312.09039v1) | 2023-12-15 | 表采样、增强和打包分别控制输入证据与预算；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch76，派生内容不代原始行身份 |
| [Multi-Stage Multi-Decoder v1](https://arxiv.org/html/2312.09181v1) | 2023-12-15 | 去噪时段共用编码器、独立解码头；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch24，训练估算与推理 NFE 不合并 |
| [DNDM v1](https://arxiv.org/pdf/2312.09193v1) | 2023-12-15 | 区分离散状态跳转、时间网格与实际求值；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch24，不从翻译采样时间推出通用延迟 |
| [FaViT v1](https://arxiv.org/pdf/2312.08614v1) | 2023-12-15 | 将部分远程空间读口分给不同注意力头；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch23，分类和检测反侧分开，不推因果长文本 |
| [Auto-Prox v1](https://arxiv.org/pdf/2312.09059v1) | 2023-12-15 | 用已有实训排名训练/选择代理，搜索和复训各计费用；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch28，局部排序不能替真实网络验收 |
| [Beyond U v2](https://arxiv.org/html/2310.20092v2#S2.SS2) | 2023-12-15 | 重要修订：明确外部逆采样与内部 ODE 的接口；不重复评分 | 深入完成 | 仅报告：Ch24，旧速度数据不作新增 |
| [Grounding Everything v3](https://arxiv.org/html/2312.00878v3#S4.SS2) | 2023-12-15 | 重要修订：两项加入 SAM 的定位质量与速度对照；不重复评分 | 深入完成 | 仅报告：Ch23，组合的定位标注和吞吐反侧 |
| [Audio-Visual LLM v2](https://arxiv.org/html/2312.06720v2#A1) | 2023-12-15 | 重要修订：披露训练指令的任务和输入模态交叉分母；不重复评分 | 深入完成 | 仅报告：Ch27，数据披露不等重做训练或评测 |
| [Semantic-Driven Initial Image Construction v1](https://arxiv.org/html/2312.08872v1#S4) | 2023-12-15 | 使布局控制进入初始噪声构造而非后续去噪；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch24，布局收益与质量、准备费分账 |
| [Diffusion Cocktail v1](https://arxiv.org/html/2312.08873v1#S4.SS1) | 2023-12-15 | 由另一已训模型提供风格条件，区别于参考图与权重合并；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch24，双模型与反演成本仍在 |
| [Style Injection v1](https://arxiv.org/html/2312.09008v1#S5) | 2023-12-15 | 分开风格注意力读出、内容查询与初始色调；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch24，内容与风格分开验收 |
| [Triplane-Gaussian v1](https://arxiv.org/html/2312.09147v1#S4.SS5) | 2023-12-15 | 分解点几何与三平面外观特征，分别验收重建与新视角；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch23，单图训练域与渲染条件有限 |
| [Field Latents v1](https://arxiv.org/html/2312.09250v1#S6) | 2023-12-15 | 在已有网格上扩散切向纹理表示，分开重建与变体；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch24，结构等变不保证纹理方向 |
| [LIME v1](https://arxiv.org/html/2312.09256v1#S5) | 2023-12-15 | 估计编辑区，再约束不相关注意边；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch24，不能保证非目标像素不变 |
| [Efficient-NeRF2NeRF v1](https://arxiv.org/html/2312.08563v1#S5) | 2023-12-15 | 多视图对应约束进入批内去噪，编辑图生成与辐射场更新分账；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch24，有限场景编辑，不采端到端倍率 |
| [NViST v1](https://arxiv.org/html/2312.08568v1#S4) | 2023-12-15 | 单图带相机条件预测辐射场，区分一次场预测和逐视角渲染；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch23/25，不能从允许误差的新视角合成推出恢复绝对尺度 |
| [GOEnFusion v1](https://arxiv.org/html/2312.08744v1#S4) | 2023-12-15 | 把可微渲染梯度作为观测编码输入，拆开部分编码与完整生成的测试；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch23/24，生成 FID 不证真几何或净速度 |
| [MathAgent v1](https://arxiv.org/pdf/2312.08926v1#page=6) | 2023-12-15 | 对动作提出、观察和校验分工做角色去除对照；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch81，同模型复核不代独立证明，预算未配平 |
| [Auto MC-Reward v1](https://arxiv.org/html/2312.09238v1#S4) | 2023-12-15 | 在既有代理生成之外，分别检查代理评审、轨迹诊断与真实任务结果；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch31/81，游戏内消融不证独立安全或正确性 |
| [DriveMLM v1](https://arxiv.org/html/2312.09245v1#S4.SS3) | 2023-12-15 | 离散行为接口与下游运动规划分责，核闭环仿真指标的反侧；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch26，已有规划输出与物理接入分责，不推实际安全 |

## 4. 证据与知识整合

### [PolyGRAD](https://arxiv.org/pdf/2312.08533v1)

v1 §§4.1–4.3 的对象是联合状态和动作轨迹，去噪时用估计的干净状态查询策略，策略直接引导动作，状态仍由去噪模型更新；不是每个环境步分别完整去噪，也不是一次网络求值。§5.2/Figs.4–5 在三个 Gym MuJoCo 环境各用 1M 同源 transitions、按相同动作回放并对照 Transformer、AR diffusion 等，均值带四 seed 离散；h=10 在 Hopper/Walker2d 与 AR diffusion 并列，HalfCheetah 后者更低误差；更长 50/200 反而更难。Fig.4 的墙钟只是在 Walker2d、V100、每批 1000 条；不作部署吞吐。§5.1/Fig.3 的 Walker2d 高斯策略 h=10 中，跨生成状态–动作对汇总 `a − μ(s)` 的残差；在所测标准差低于 0.1 时匹配变差。这不是未条件化动作边际，也不验证逐状态条件分布。§5.4/Fig.7 单步重新采样动作也无法保持最终状态/动作的联合一致。精确 on-policy、真机、端到端策略收益均不能据此签。Ch25 补入联合生成的候选分支，写后差额复核见 §5。

### [ZeroQuant(4+2)](https://arxiv.org/pdf/2312.08583v1)

v1 §§3–4/T4–5 的 BART406M 摘要（CNN/XSUM 各自微调的权重）与 StarCoder/CodeGeeX2/CodeLLaMA 的 Python/JavaScript 生成，是独立于零样本判别/PPL 的质量检查；不能从任一 PPL 或高平均分定 INT4/FP6 等价。§5.1–5.3 将 FP6 权重拆成 4/2 位段以配合加载/解包，bias 差折进 scale，次正规数有独立处理；执行恢复 FP16，不是原生 FP6 算术。A100-40GB/CUDA11.8 的 LLaMA FFN shape kernel 与 cuBLAS W16A16 和 group=128 的 TensorRT-LLM W4A16 对照，作者报告 bias shift 相较本方不移位版本平均 1.36×；这不是上面生成任务的请求 latency，更不是任何服务吞吐、SLO 或全部 shape 的收益。附录 B 的形状对照限 FFN，不借后来的全栈实现。Ch49 [量化为何不自动加速](../../../../books/part-05-inference-system/49-tensorrt-llm.md#量化为什么不自动带来加速)已有存储低位及运行解包的总原则，新增仅历史采用分支及位段/指数转换的证据接口。

### [Zebra](https://arxiv.org/pdf/2312.08618v1)

§2.1–2.3/T1–2、Figs.2–4：117M/345M GPT、10% Pile、20k updates、每批 2M tokens，局部窗 1,024，比较训练长度 1K/4K/16K；当局部窗等于训练长度时几乎无算量差，而较长设置放大差额。§§3–4 的 7B LCAT/LIT 换了阶段、数据和长度，不能替代前述等配方的层型对照。§5.2/T9 保留全局层时总注意力仍有二次项，不能写成线性或等质量生产 SLO。Ch22 正文已有显式历史、局部/全局读边及固定保留全局层的训练/校准、长短任务分验原则，新增为历史实证而非新章节论点。

### [CogAgent](https://arxiv.org/pdf/2312.08914v1)

§2 与 §4.1/Fig.3/T5：主语言路径用低分辨表征，加高分辨率 cross module 访问细节；与直接提高 CogVLM 输入分辨率比较，训练时间在 A800 batch 8，比较包括 224/490/756/1120，别把 patch 数或 FLOPs 当线上成本。§§3.2–3.3/T3–4 分开网页候选 Top-10/Top-50 和 Android 轨迹下一步匹配，后者非闭环任务成功；消融预算也低于主实验。团队 12-15 同家族发布不重计，不把后续 UI 工件并入。

### [Math-Shepherd](https://arxiv.org/pdf/2312.08935v1)

v1 §§3.2–3.4、Fig.2/Eqs.3–4：LLemma-7B completer 的默认训练标签配置 N=8，HE 是是否至少一次续写成功，SE 是成功频率，两者都依赖终答 checker、预算和续写器；不是同一估计量。§5.2/Fig.4 的 GSM8K 人工抽验仅 160 步，HE 可随 N 增大因偶中而下降；§5.1 的人标对照还变动来源分布和数据量。§4/T1 同一 DeepSeek-67B MetaMATH 行的 PRM 排序 93.3/47.0，与再加 self-consistency 的 92.5/48.1 为不同策略，不能把两个最大值并成同配置。v1 §6 明说未用该 reward 进一步微调生成器；训练 PRM、测试时排序和训练 policy 三者分账。[Ch31](../../../../books/part-04-training-system/31-rlhf.md#process-reward-必须携带有限证据强度)已实载 rollout 命中只能估给定续写器的可达成功，而不能签局部真值；已有证据足以解释该选择，本批不新增 Books。

### [Holodeck](https://arxiv.org/pdf/2312.09067v1)

§3 输出对象关系、按 Objaverse 资产和几何求解落位；§4.3/T1 固定对象，只换布局，人评 MRR 约束 .706、靠墙 .645、直接 LLM 坐标 .364；kitchen 的靠墙基线 .655 与约束 .654 无优势。§5/T2 是同预训练 ObjectNav 模型用各条件 100 个场景再训练 50M steps，随后在十个设计师构造的模拟环境比较导航；gym/arcade 与用同类 Objaverse 物件的对照接近。这个消融测试的是布局/训练环境选择，不是新的转移预测或真实世界导航证据。

### [Mitigating Outlier Activations](https://arxiv.org/pdf/2312.09211v1)

§3.2/Eqs.1–2 比较高位离群分支和双 INT8 缩放片；§5/T1–2 BERT-base、GLUE/SQuAD、八张 V100 32GB，五个 seed、同超参：SQuAD v1.1 EM 的未处理 INT8 69.8、tiling 74.9、FP32 79.6；SST-2 则未处理 91.8 高于两种处理 91.5。只采误差/表示主张，不把理论整数化当 LLM 全链路吞吐。

### [Successor Heads](https://arxiv.org/pdf/2312.09230v1)

§§2–3/Figs.2/7 分离在序数 token 集合读出的 OV 后继行为，和对 Pythia-1.4B 层 12 头 0 的 mod-10 方向干预；增加方向时月份约 53% 成功、所测 20–29 数字约 89%，减小方向明显更差。§4.1 还有首字母缩略、复制等实际 head 行为，不给“单头就是一般加法器”的结论。Ch5 现有机制梯级把可读、干预和行为可重复分开，不加一份解释体系。

### [TinyGSM](https://arxiv.org/pdf/2312.09241v1)

§3–4 的 GPT-3.5 合成题-程序对用于 Phi 系列训练，1.3B 单生成报告 68.2%；81.5% 来自分开承担生成和验证的 1.3B 模型，Fig.4 为每题 48 个候选中选一，不是独立硬件，也不是同预算单模型胜 teacher。§4 的验证器训练数据从单 checkpoint 扩到多 checkpoint 时，所报对照为 78.9% 到 81.5%，不能把单次生成到选优的全部差额归于一个零件。§5 以 13-gram 等测试近重，不能排除语义释义；SVAMP 里 1.3B verifier 配 350M 生成器 79.0，配 1.3B 反为 75.6，不能泛称容量单调。未复现或运行候选程序。

### [Local Conditional Controlling](https://arxiv.org/pdf/2312.08768v1)

§3–4/T1–2 对照提高局部输入与文本非控制区的共存，分别处理 latent 再生成、token attention 与 feature mask。COCO canny FID 21.38 vs ControlNet 23.65，但 text-text CLIP .795 < .800；Attend-Condition 不报 FID，§5 仍有跨边界对象比例和位置不协调。限定普通图像条件控制、proxy 与原有 ControlNet 依赖，不把免训练当采样免费或泛化保证。

### [Weak-to-Strong Generalization v1](https://arxiv.org/html/2312.09390v1#S3)

同期作者 Research 页与 PDF 回放分别给出 BJT 12-15 02:07:54、03:12:22 的最迟可见证据；不把捕获当精确发布时刻，后面的 arXiv 榜不重计。[写前独立回执](../_sources/daily-20231216/BOOKS_PRE_WEAK_STRONG.md)保 HTML gzip 与历史 PDF 哈希。§3 以弱教师、弱标签训练后的强学生和同一强基座以真实标签训练的参考分立；PGR 是学生相对教师的增益占该任务参考差的比例，分母很小或无有效基差时不作强解释，第三项也不代表理论能力上限。

§4.2/Figs.2–3 中，部分 NLP 分类的最大学生采用直接弱标签时可追回约一半或更多差距，私有成对偏好的 RM 默认通常仅约 10%；不把不同任务的 PGR 平均为一种能力，RM 也只测偏好预测，没有策略 RL。棋题只预测首着，预训练含棋谱；附 A.2/Fig.15 中部分弱教师配置甚至低于同基座零样本，不能把超过教师算成弱标签有效。§4.3 的置信辅助损失与棋题的中间模型监督是不同干预，也另付搜索或训练成本。§5.1.1/Fig.7 的 RM 在较大差距时对真标签的持出准确率可在一轮内先升后降；事后用真实测试标签回选的最好点不能批准上线停点。Ch31 实际新增三条参照和停点分责，保留独立偏好/任务标签、当前策略验收及重训费用；[独立实际写后](../_sources/daily-20231216/BOOKS_POST_WEAK_STRONG.md)已通过，不新增 Ch66 或对齐安全结论。

### [Data Portraits v2](https://arxiv.org/html/2303.03919v2#S5)

Replace R514。[v1](https://arxiv.org/html/2303.03919v1)已有 Bloom filter、固定步长取样与连续片段复核；v2 §5/T4 加的是小型 Pile 与晚出 NYT 文档分类对照，约 5.5k 是词数，不是样本数。读 200 字符时 Bloom filter 与 Lucene 全文搜索的 F1 同为 1.0，含网络的五次计时均值为 0.015 对 11.28 s/doc；读 50 字符的 Lucene 则为 F1 0.57、1.81 s/doc。入口不支持直接精确词组查询，§5.1 另用搜索前 25 条近似假阳性真值，不能当全库穷举。建索引、维护和必要原文确认另计，不能据局部速度推任意全文搜索倍率或无泄漏。Ch27 只保留 arXiv 修订事件，不声称这项量测全球首公开。[独立确版复核](../_sources/daily-20231216/REVISION_REVIEW_EVIDENCE.md)。

### [InternLM-XComposer v5](https://arxiv.org/html/2309.15112v5#S4.SS3)

Replace R600。[v4 §4.3/Fig.3](https://arxiv.org/pdf/2309.15112v4#page=10)已有长文生成、插图位置、检索及选图。v5 §4.3/T9 对同批作者所称 20 篇输出，加 10 位专家及重复三次的 GPT-4V 分项评价，两类分数分别聚合。T9 的 Ours/GPT4-V 在人工图片项是 0.67/0.64，人工总体却是 0.74/0.77；模型的分项偏好也不等人工总体。纯语言基线直接使用检索 Top-1，不能只归因为成文模型差异；T10 是在给定文本和候选时的人类选图参照，不是另一次端到端对照。检索、评分和人工验收仍付费，不推评审一致性、生产偏好或图片事实真值；Ch66 仅报告评价补充。[独立确版复核](../_sources/daily-20231216/REVISION_REVIEW_EVIDENCE.md)。

### [Functional GD v2](https://arxiv.org/html/2312.06528v2#S3.SS2)

Replace R680。[v1 Props.1–2](https://arxiv.org/pdf/2312.06528v1#page=8)的真 kernel 条件与无限层构造已在，v2 §§3.2–3.3/Remark 6 才明确实验协方差用有限对称 Gram 的特征值绝对值构造，原矩阵已为半正定时不变。修订澄清文中所定义的 ReLU、masked softmax 模块不满足 Prop.1，ReLU 数据相似函数也不满足 Prop.2；Theorem 1 仍允许在其指定条件下讨论非 kernel 模块的驻点。驻点、真实 kernel 约束下的 Bayes 极限、用修正协方差生成的小规模合成实验是三个结论，不能合并，也不能推出预训练 LLM 的实际前向机制。Ch8 只报告适用域澄清。[独立确版复核](../_sources/daily-20231216/REVISION_REVIEW_EVIDENCE.md)。

### [DCI v1](https://arxiv.org/html/2312.08578v1#S4)

N80；作者仓与 arXiv 为当窗同家族。§§3–5/T2 的 sDCI 从 8,012 张基础图像构造，77 token 限制作用于每条摘要，不是全文长度。batch 8 的 `All-SCM/All-Neg` 中，CLIP 为 40.12/60.63%，DAC-SAM 为 37.90/84.22%：负例识别更强并未改善全区域匹配。裁剪、LLM 摘要和候选构造需另付成本，摘要删去细节，此设置不检验模型能否充分读取原约 1,000 词长描述。

### [StemGen v1](https://arxiv.org/html/2312.08723v1#S3)

N153；同窗仓与论文不重计。§§2–3/T1–4 把其它声部与目标乐器作为条件，codec 各层内并行补缺并迭代重采，不是一次推理。Slakh 上朴素/最佳采样的 FAD 为 4.30/3.12、MIRDD 为 .43/.14；内部源最佳为 1.96/.36，不能用跨源比较分离数据量的影响。内部模型在 10 位受训听众、60 个混音的评价中，真实/最佳/朴素为 3.64/3.46/2.89；各层 128/64/32/32 步仍付费，不推实时吞吐或无伴奏文本生音乐。

### [Vista-LLaMA v1 的新增评价](https://arxiv.org/html/2312.08870v1#S4.SS3)

N219；独立恢复的 12-08 公共仓已含同核心，12-12 是另一可见点。这里只采 §4.3/T3–4：替换 EDVT 的 Video-ChatGPT 总分 54.6→59.3，但描述 54.9→54.8；同 BLIP-2 初始化下换 SeqQ-Former 总分 54.1→55.4，描述却 55.9→51.1。增加视觉 token 的时间准确性也可下降；注意力可视化不是因果验证或抗幻觉证明。projector 训练与视觉输入仍付费，保各子项而不是用总分选配置。

### [Agent Attention v1 的新增评价](https://arxiv.org/html/2312.08874v1#A2.SS3)

N223；12-12 公共仓已有聚合再广播和 T10；此处只取 App.B.2–3/T13 的配置增量。单 RTX4090 上使用该近似的去噪步占比从 40% 到 80%，1.42→1.34 s/img、FID 28.42→29.77，不能只报更快。T10 的 GB/img 是批大小增加一张的差，不是模型绝对显存。这个对照不能推为精确注意力等价、文本因果检索保持或服务时延。

### [Context-PEFT v1](https://arxiv.org/html/2312.08900v1#S4)

N248；§§3–4/T2–3 按 token 的语言/视觉模态分两个 adapter，而非为整个请求选专家。在 Swin-Large、8 epochs、LoRA64 下，共享/分离的 PPL 为 7.00/6.93，AF 参数为 12.98/25.95M；24 epochs 的全量微调为 6.83。分开收益、额外容量与训练预算，不从 COCO 局部结果推出任意任务切换优势。

### [ReCoRe v1](https://arxiv.org/html/2312.09056v1#S4)

N323；§§3–4/T1 将对比表征与较不受颜色干预的深度监督结合，在 iGibson PointGoal 五训练场景、三持出场景测试。100k 时总成功率 36.0，低于 DreamerV2+DINO 的 37.1；500k 时为 59.7 对 50.0。同一 500k 预算去掉深度为 .8，改用 RGB 为 19.2。结论是辅助监督的选择在该模拟设置重要，深度标签和采样预算仍需满足；不外推真实环境或任意观测不变性。

### [SpiNNaker2 Language Modeling v1](https://arxiv.org/html/2312.09084v1#S5)

N337；§§III–V/T II 的 95% 权重裁剪以 CSR 放入 150 个片上 PE，词嵌入预计算。WikiText-2 长度 70、batch 1 下，A100/SpiNNaker2 的 PPL 同为 81.4，时间 19.9/170.25 ms，能耗 1.1935/.0653 J。事件稀疏是输出传递条件，不代表每步跳过全部内部更新；片上内存限制、预计算与延迟反侧不消失，不能推为通用 Transformer 或多芯片优势。

### [Tokenize Anything via Prompting v1](https://arxiv.org/pdf/2312.09128v1#page=5)

N355；确版 v1 §§3–4/T1–3 为每个预测 mask 提供语义 token，提示区域的几何/概念读头与可另训的自回归 caption decoder 有不同监督。零样本 mask 评价借 ViTDet-H 检测框及框类别；LVIS 分类给真实框，T2 TAP-L AP 58.7 低于逐 crop EVA-CLIP-E 的 65.3。Visual Genome 的 v1 是 150.7 CIDEr，条件为冻结图像编解码端并用区域数据训练文本读出；不是后来 ECCV 的 164.7。SemanticSA-1B 弱标签、256 卡/90k 预训练和下游文本优化另计，不能据此签端到端开放对象发现。

### [GLEE v1](https://arxiv.org/html/2312.09158v1#S4)

N364；§§3–4/T1–2 的共享对象 query 分别供分类、box、mask、追踪使用，TAO 跨帧关联不是从单帧 box 直接得出。T2 零样本 LV-VIS AP 中 Plus 30.3、Pro 23.9，作者归于分辨率条件，非规模单调。标 `†` 无视频序列训练不等于没有拆出的视频图像。预训练、联合训练各用 64 A100，不能把不同阶段和规模切片作同预算比较。

### [Vision-language Rewards v1](https://arxiv.org/html/2312.09187v1#S4)

N372；§§3–4/Figs.3–5 用 CLIP 代理指导策略、以环境成功作独立评价。200M 至 1.4B 的固定轨迹 precision–recall 和训练后策略在已见/持出任务的成功分开；前者不替代后者。只在 Playhouse、AndroidEnv 所测模拟任务和训练预算内观察到关联。每步评分及更大模型有实际费用，不能认证普遍无过优化、无须任务真值或真实机器人效果。

### [Reward Model Ensembles v1](https://arxiv.org/html/2312.09244v1#S4)

N395；§§3–5/Figs.2–9/App.A–B 对照五成员集成。仅换 reward 微调 seed 和改变预训练 seed 不等价：后者因训练不足一轮也改变已见数据，不是只改初始化。在 TL;DR 固定候选 BoN 中，两类集成及单个模型按 T5-XXL 评价相对 SFT 分别为 90/87.3/85.3%，换 PaLM-2 则 82.3/79.7/77.5%，都不是人评；helpfulness 两集成的差别不显著。训练策略的 RLHF 与筛已有候选分开，Fig.9 仍显示共偏；独立预训练与五路评分均有成本。Ch31 已有共偏与独立人评/任务验证的反侧，此项留作评价器和多样性来源的受限对照，不另写 Books。

### [VL-GPT v1](https://arxiv.org/html/2312.09251v1#S4)

N400；§3.2/§4/T1–2 统一交错序列顺序，但 `[IMG]` 接视觉回归及图像扩散解码器，文本仍用词表交叉熵。T1 的重建 CLIP 相似度不混为 T2 的文生图 FID；T2 中 base 12.25、指令版 11.53，DreamLLM 8.46，不能称统一模型在各指标最优。分支解码及训练成本另计。

### [LDM² v1](https://arxiv.org/pdf/2312.08402v1)

New N23。§§4–5 以当前状态检索演示中整理的状态/动作记录，进一步用成功的搜索路径作为后续记忆细化的输入；不把所有尝试直接写入长期状态。T2 的 ALFWorld 初始/细化为 84/89，Reflexion 为 85，但 Pick2 的 Reflexion 88 高于细化的 76，且 Reflexion 给五次尝试，不是相同滚动预算。只见两个环境；检索、搜索、结果验收和回写都计费用，不推普适自写正确性。Ch77 不改。

### [CoT-Max v1](https://arxiv.org/pdf/2312.08901v1)

New N249。先选择演示，再剪演示内 token，不是给所有候选同一固定配额。§5.2/T6 的 7B、同训练设置下，GSM8K EM 两级 15.92、只选演示 15.69、只剪 token 12.05；两级对只选的增量很小。合成训练集、另训 pruner 和运行时调用均有费用；底座未微调不等没有训练，也不把 token 数换成实际延迟。Ch22 不改。

### [BiPFT v1](https://arxiv.org/pdf/2312.08937v1)

New N262。对二值注意力遗漏的乘积项增加低秩残差估计；位宽、预训练和下游任务蒸馏是不同条件。T2 不用任务蒸馏的 1-1-1 Baseline/A/B 平均 55.4/69.2/70.8，大小 14.7/14.7/14.9 MB；QQP 的 B 为 83.7，低于同位宽但有任务蒸馏的 Baseline* 85.5，该反侧不作单因素因果。低秩分支与蒸馏仍付费，0.4G 是作者估算算量，不是被测二值 kernel 或自回归延迟。仅报告。

### [VTG v1](https://arxiv.org/pdf/2312.09075v1)

New N331。分别持有跨步被采信文档和本步证据，验证器及补检分责。T3 Wikihop 的系统原版/取消验证器时，引证 F1 52.32/24.98，答案 EM 25.60/21.00；是整套验证模块消融，不是单个 verifier 的正确率。检索 query、简化器与额外 token 都有成本，误引或来源不足仍需独立事实核验或不答。Ch76 不改。

### [USM-Lite v1](https://arxiv.org/pdf/2312.08553v1)

Cross X412，正文身份与实榜同日。v1 §5/T3 的 2B 参照 WER 4.1，INT4 QAT 加 2:4 单次稀疏为 4.4、估计模型大小 9.4%；INT2 QAT 为 12.3/10.4%，1:4 稀疏为 10.6/28.1%。量化、稀疏方式、训练预算未做严格等容量，反侧只说明不能从大小推出误差。估计大小不代真实显存，训练、算子和端到端实测分账；限语音识别，不授其它模型族收益。

### [OverPrompt v2](https://arxiv.org/pdf/2305.14973v2)

Replace R536。[v1](https://arxiv.org/pdf/2305.14973v1) T1 的三组数字与 v2 相同，变化是从旧 `per request` 标示到 v2 §3.1 明确整组耗时和 token 总数各除以输入条数，不是历史实验突然提速。v2 T3–4 另报三任务 n=20：SST-2 n=1/10/20 的每输入均摊时间 .9777/.2740/.1278 秒，token 52.52/30.43/29.07，质量按任务另验，旧 HoVer 仍不单调。多个输入拼成同一提示与 Ch46 的独立请求状态/连续批不同，不能替用户请求时钟、队列或尾延迟。修订仅报告，不改现有批处理定义。

### [CogVLM demo #187/#188](https://github.com/zai-org/CogVLM/pull/187)

两 PR 分别于 07:27:31Z、10:13:48Z 合入。#187 使 CLI 和复合 demo 只有在构建器提供非空 `cross_images` 时传给语言模型，#192 后的确版仍保此判断；不是所有 checkpoint、量化模式或硬件环境都已兼容。[#188](https://github.com/zai-org/CogVLM/pull/188) 的确版 VQA 先读取末用户提示再截断记录，VAgent 则相反，原位置在截断后不可用；不据界面出现 Retry 就称回滚可靠。输入分支验证及端到端多轮回归仍付费，未运行模型。#185 早公开 demo 的后到增量仅清两个路径默认，#192 主要工程与已审论文同家族。[独立确版](../_sources/daily-20231216/CALIBRATION_INSTITUTIONS_FOLLOWUP.md)仅支持这些窄结论，不写 Books。

### [Cooperative Learning for Cost-Adaptive Inference v1](https://arxiv.org/pdf/2312.08532v1)

New N59。§§4–5 同训两个 teammate 与一个 leader，使若干深度的子网有各自训练支持，不是推理时把一个未经适配的模型截断或按 token 置信停止。T1 同 CIFAR-100、0.2×、1.00G 下，未适配 Baseline/COOP 分别 7.65/73.80%、9.55/9.88 ms，改善的是该预算可用精度，不是同形更快；不同分支结构的 BranchyNet 第三出口是 79.71%/8.51 ms/1.04G。TinyImageNet 上 COOP .6×/1.0× 为 56.56/52.19%，完整 Baseline 60.98%，深度和精度不能按一个顺序放行。§5.1.4 是 Windows、RTX 2060、单输入、100 次预热后的 1,000 次平均；FLOPs 另以 THOP 计，多模型训练总费用未测。仅报告视觉配置，[独立确版](../_sources/daily-20231216/EVIDENCE_REVIEW_SCOPE_FOLLOWUP.md#n59-cooperative-learning)，不写 SARA 或 LLM serving。

### [SpeedUpNet v1](https://arxiv.org/html/2312.08887v1)

New N236。§3/Fig.1/Eq.4 冻结底座另训学生模块：正提示进原路径，负提示可作为适配器条件，学习两个引导项的合成偏移。目标微调模型不再训不等源端蒸馏免费。T1 同四步，SUN/LCM 的 FID 为 13.23/11.10、CLIP .288/.286；一项反退不能用另一项擦去。T2 的参照是每个受测模型自己的 25 步 DPM-Solver++ 生成集，非真实图像或部署兼容真值。仍需计去噪、解码和引导偏差，只取受测 Stable Diffusion 谱系。Ch24 不改。

### [TAP4LLM v1](https://arxiv.org/html/2312.09039v1)

New N316。将原行筛选、派生统计/外部材料增强、序列化打包和 token 分配分开；从多原行拼出的合成行不能冒充实际实体。T4 的同表 Query/加列定位 TabFact 为 59.80/60.23；4K/32K 无采样条件更换模型入口，不是同条件去采样。T5 的 Spider 外部 Docs References 为 77.65，低于 Query 的 80.27；T9 去掉采样亦有下降，说明不是一律补上下文或一律省略。原表身份、额外检索、统计生成和序列预算各计费用，Ch76 不改。

### [Multi-Stage Multi-Decoder v1](https://arxiv.org/html/2312.09181v1)

New N371。共用 encoder，按去噪时段进入各自 decoder，不是只调求解器。T1 CIFAR-10 同 20 NFE 的 DPM-Solver 对照 FID 2.73→2.35。另一个 T2 训练预算对照是 2.71 对 2.73，训练迭代 2.5e5 对 4.5e5，单次 18.65/17.65 GFLOPs，不能将步数减小与每次费用混算。作者训练 PFLOPs 估算忽略反向；常驻各 decoder、切换和真实训练墙钟未获同表认证。只作分配受限计算的局部证据，不授大模型加速；Ch24 不改。

### [DNDM v1](https://arxiv.org/pdf/2312.09193v1)

New N374。先确定发生离散状态跳转的事件，只在需要更新的位置求值；跳过时间刻度不等生成不含抽样，连续极限与有限步是不同协议。T2 IWSLT14 absorbing、top-k、50 步的 RDM/DNDM 为 34.58/34.34 BLEU，213.9/96.2 s；时间下降同时该点质量略退。§4 的秒为所测翻译采样过程，不是请求延迟，1000 步基线未按其余设置复跑五次。跳转状态、实际模型调用、搜索和质量分别计费，不授开放生成或普适时延。Ch24 不改。

### [FaViT v1](https://arxiv.org/pdf/2312.08614v1)

New N98。§III-B/Fig.4 对分组头的 K 使用不同膨胀采样，在给定局部窗口读数下让不同组覆盖较远位置，而不是复原全局密集读图。TIII ImageNet-1K 的 PVTv2-B0/FaViT-B0 同报 0.6G，准确率 70.5/71.5，参数 4M/3M；TIV 同 Mask R-CNN 检测协议 box AP 由 38.2 到 37.9。算量依赖组数与每组可读位置，真实访存、耗时、密集细节能力未从分类点得出。只限视觉空间，不推语言因果或 Ch23 新机制。

### [Auto-Prox v1](https://arxiv.org/pdf/2312.09059v1)

New N326。先在有训练结果的 ViT-Bench-101 学会挑代理，再用代理搜索候选且对最后网络重训，不是从零免去测量。T4 AutoFormer 同空间 Auto-Prox/TF-TAS-Ti 的 Top-1 75.6/75.3、参数 6.4M/5.9M，0.1/0.5 GPU-day 仅搜索支出；不能推等参数或全周期省费。T5 ImageNet Kendall 的百分标度 25.44±0.90 对 14.52±1.74，仍不是完美排序。基准制作、搜索和完整训练各计预算，跨架构或数据重验，Ch28 不改。

### [Beyond U v2](https://arxiv.org/html/2310.20092v2#S2.SS2)

Replace R626。[v1](https://arxiv.org/html/2310.20092v1#S2.SS2) 已使用局部连续动态块，但从旧状态写到下一状态，且把网络写成 ODE 终态，容易混淆输出对象。v2 Eqs.1–3 区分外层离散逆采样的当前带噪状态到上一状态、以及内层 ODE 网络做噪声估计；不宣称整个生成变成连续，也未证明所有 DDPM 记号下公式等价。T1–2 数字不变；CelebA 的 cU-Net/原方案 FID 21.44/19.75，步数 80/100 并非固定预算。只采接口澄清，不把后窗 v3 新噪声对照或旧性能计入，Ch24 不改。

### [Grounding Everything v3](https://arxiv.org/html/2312.00878v3#S4.SS2)

Replace R661。[v2 T3](https://arxiv.org/html/2312.00878v2#S4.SS2) 已有 GEM/MetaCLIP 及 GroundingSAM；v3 两个新增工作点用 SAM 给掩码候选，GEM 赋语义。OpenImagesV7 点预测，单用 GEM 的 CLIP/MetaCLIP 为 50.9/51.9 p-mIoU、均 37.24 fps；组合后为 53.4/55.2、均 .45 fps，GroundingSAM 为 53.3/.59。新增两行使用定位标注训练的 SAM，但 GEM 不做该定位任务微调，不叫全链从未见定位标签。单 A6000 的该协议同时保速度反侧，不能授所有视觉 grounding 或线上时延。Ch23 不改。

### [Audio-Visual LLM v2](https://arxiv.org/html/2312.06720v2#A1)

Replace R681。[v1](https://arxiv.org/html/2312.06720v1) 已说明 260k 指令对和按模态训练的分工，v2 App.A/T10 才披露交叉人口：音频、视觉、音视联合分别 45/130/85k，复杂推理的 40k 又分为 5/20/15k。需要联合输入的研究不能替用 260k 作分母；模态可用性、任务模板和独立评价另计，人口表不是因果证据。T11/T12 与旧 T9/T8 逐单元一致，不当新评测。仅采数据构成披露，不重计训练机制或改 Ch27。

### [Semantic-Driven Initial Image Construction v1](https://arxiv.org/html/2312.08872v1#S4)

New N221。§§3–4 用预建的候选噪声块库把布局约束放到初始噪声，不改变后续去噪器或采样步数。T1 的 6,000 份 COCO 输入限一或二个标注目标，SD/作者法的布局 IoU 是 .19/.26、FID 20.8/24.6；组合 Soft/Swap 是额外干预。App.6.1 的共享库在 V100 上约三小时，建库、选择与采样另计；小目标或背景仍可失败，不以准备完成后的局部费用作在线总延迟。Ch24 不改。

### [Diffusion Cocktail v1](https://arxiv.org/html/2312.08873v1#S4.SS1)

New N222。目标风格来自另一个已微调去噪器，控制在推理中传递，不是混合模型权重或输入一张风格参考图。§4.1/T1 五个手选模型、90 个提示、20 个有向组合，固定第一组系数打开注入，DINO 距离由 .0849 降至 .0425，而目标 FID 由 173.98 升至 196.41。反演、两模型读出与合成样本筛选仍付费，不能把结构代理更好推为风格更近、同预算胜出或适用于真实参考图。Ch24 不改。

### [Style Injection v1](https://arxiv.org/html/2312.09008v1#S5)

New N300。用参考图反演得到的 K/V 与经保留或加权混合的内容查询组合，不是全层全步冻结查询；初始 latent 的色调调整另计。§5/T3 在 SD1.4、800 对图条件下，去掉初始 AdaIN 后 FID 18.13→20.05、LPIPS .505→.390，内容和风格代理方向相反。T2 单 TITAN RTX 的 12.4 秒是一对图，含 8.2 秒 DDIM 反演和 4.2 秒采样，不是并发吞吐或全基线等硬件测量。Ch24 不改。

### [Triplane-Gaussian v1](https://arxiv.org/html/2312.09147v1#S4.SS5)

New N359。显式点位负责几何位置，三平面上的特征按点查询以构造 Gaussian 外观。§§4.3–4.5/T4 的 GSO 全局和投影条件 CD（×10^-3）为 22.22/21.04，体素 IoU 都是 .401；T3 的 PSNR/LPIPS 则是新视角外观，并非几何真值。T1 以重建计时，T2 部分基线用不同的替代渲染路径，不能合成同分母倍率。图像与点域、训练覆盖、投影和后处理分别验收；Ch23 不改。

### [Field Latents v1](https://arxiv.org/html/2312.09250v1#S6)

New N399。§§5–7 在已有网格学习切向量场纹理，扩散生成纹理而非对象几何。T1 GSO 的 30k 顶点 FL-VAE/重心版本 PSNR 22.38/21.33 是重建精度，不是生成多样性；Sin3DM 对照同时改几何，不能按相同纹理条件归因。理论等距等变并不保存纹理语义，§7/Fig.6 的壳纹方向仍丢失。先在 OpenImagesV4 上预训练整套 FL-VAE；单网格 FLDM 训练用它的编码器把纹理映射到潜空间。两阶段训练和重复三角化各自计费。Ch24 不改。

### [LIME v1](https://arxiv.org/html/2312.09256v1#S5)

New N403。§§4–5 先估编辑区域，再约束竞争注意边；不是以用户提供掩码为前提，也不保证区域外逐像素不变。T1 MagicBrush 中 MB=✗ 是未做该数据集微调，不是没有掩码或标注；HIVE/HIVE+LIME 单轮 L1 .109/.051，多轮 .152/.080，不能跨协议合并。Fig.6 的底座耦合仍可改到非目标颜色或对象；估计区域与多阶段去噪都付费。Ch24 不改。

### [Efficient-NeRF2NeRF v1](https://arxiv.org/html/2312.08563v1#S5)

New N75。§§4–5 在同批 2D 去噪中用跨视角对应约束编辑结果，使编辑图可经一轮生成后用作训练输入，不省去已有辐射场的更新。单 A100、每批四视图约 30 s，场更新约 0.15 s/步，是两笔费用。Fig.9 是十次平滑平均的 CLIP 文图相似度，不验证 3D 对应；§5.2 中最终图有时不及迭代基线。Fig.10 的 800 步是混合方法完成前置初始化后再加的步数，不能直接与 3000 步相除当端到端加速。Ch24 只留这组局部编辑取舍。

### [NViST v1](https://arxiv.org/html/2312.08568v1#S4)

New N77。§§3–5 由单图与相机条件经跨注意力一次预测 VM 辐射场，每个新视角仍需采样和渲染。MVImgNet T1 去相机条件后 PSNR 20.53→19.24；ShapeNet Cars T3 对 SSDNeRF 的 PSNR 为 23.91 对 23.52，LPIPS 却为 .122 对 .078。手机照片仍经 COLMAP 预处理，Fig.9 有变形、错尺度和不可见区域错误；不能从单次场预测推出绝对尺度恢复或手机端全链路时延。限定的表示对照不改 Ch23/25。

### [GOEnFusion v1](https://arxiv.org/html/2312.08744v1#S4)

New N167。§§3–4 把观测与相机对应的可微渲染损失在原点的梯度写入先验输入，不把它当已完成的场。T1 三视角 triplane 部分编码的目标视图 PSNR 为 15.672，逐场拟合参照 28.165；增添视角也未使各项指标单调。完整生成只测 triplane：OmniObject3D T2 FID 61.37 对原 Forward-Diffusion 的 73.51，另有不同训练协议的 DiffTF 25.36；T3 才单列重建。FID 和较少的逐视图回合都不证明真几何或端到端净速度，Ch23/24 仅报告。

### [MathAgent v1](https://arxiv.org/pdf/2312.08926v1#page=6)

New N257。§3/T2–4 把中间动作的提出、观察和校验分给使用同一类 LLM 的不同角色。100 题 MiniF2F 消融的 H 组为 71，去 observation 为 47、去 verification 为 56；全 benchmark 的 66.2 是另一分母。gpt-4-0613/greedy 一致也不能配平调用次数与 token。只采此任务内角色分工的反证，不把同模型校验当外部数学证明，Ch81 不改。

### [Auto MC-Reward v1](https://arxiv.org/html/2312.09238v1#S4)

New N391。§4/T3 的 Minecraft 探索任务成功率：稀疏、仅生成、再加评审、另加诊断、全开依次为 .5/35.1/40.5/43.1/45.2%；稀疏设置的低死亡率与低探索覆盖并存。T2 实际取得资源是另一协议，不与 T3 合并。前置模仿、导入数据、代理评审与 rollout 均有成本；模型评审角色非独立正确性或安全证明。Ch31/81 仅保留受限对照，不取执行细节。

### [DriveMLM v1](https://arxiv.org/html/2312.09245v1#S4.SS3)

New N396。§§3、4.3/T4 的模型只提供离散行为状态，后续由传统运动规划处理。CARLA Town05 Long 中 Apollo/DriveMLM 的综合分为 71.4/76.1、路线完成 92.2/98.1，但违规子指标为 .80/.78。开环解释评估、闭环仿真与真实执行不是同一协议；高综合分不证明更安全或可部署。只登记接口分责和仿真反侧，Ch26 已有职责分界，不重复写书。

## 5. 缺口与下一步

- **后到候选已处置**：[十二项独立回执](../_sources/daily-20231216/CALIBRATION_NEW_MODEL_BOUNDARIES.md)已消费至 §§3–4，TAP 使用 exact v1。[公开时钟补核](../_sources/daily-20231216/NEW_PUBLIC_CLOCK.md)证明 DCI 和 StemGen 仓与论文同窗不重计，Vista-LLaMA 和 Agent Attention 只取已公开同核心以外的本窗评价；N395 不另写 Books。[后到范围](../_sources/daily-20231216/REVIEW_SCOPE_FOLLOWUP.md)五项仅报，R536 另作重要修订；六项实际落稿及 N59 已完成[独立定点](../_sources/daily-20231216/EVIDENCE_REVIEW_SCOPE_FOLLOWUP.md)。不重做首批或 Weak-to-Strong。安全/暂缓学科只保边界核查。
- **修订差额已处置**：[前三项回执](../_sources/daily-20231216/REVISION_REVIEW_EVIDENCE.md)和[末批七对回执](../_sources/daily-20231216/CALIBRATION_REVISION_TAIL_EXACT.md)已消费。R514/R600/R626/R661/R680/R681 按确版增量仅报；R522/R667/R677/R686/R693/R701/R703 按父子差额或公开载体排除，不重计首发、不改 Books。R536 的分母纠正及新增对照另见上一条。
- **末批具名处置已完成**：[七件独立确版回执](../_sources/daily-20231216/CALIBRATION_FINAL_SEVEN.md)已消费；N75/N77/N167/N257/N391/N396 标准完成、仅报告。N135 TigerBot 排除：窗前固定 README 已披露底座、长窗与训练配方；v1 补细清洗和分组口径但缺配平吞吐与质量对照，亦不能分离数据、分词、底座、适配的影响。不是新模型、主要机制首发或外部缺件；仅随新独立对照重新判断贡献，不纳 §3 或 Books。作者侧无普通待办，提交至非作者日级验收，不扩大宽榜范围。
- **代表排除已独核**：[N39 与 N206](../_sources/daily-20231216/REVIEW_DEFENSIVE_EXCLUSIONS.md)双榜位和确切 v1 均吻合。N39 的人工标签、给定规格与指标分母不支持通用独立正确性；N206 的局部 FID 不支持普适鲁棒或配平的结构因果。两项不纳候选或 Books，不记为外部缺口或全窗零发现。
- **不重复独核**：N236/N316/N371/N374 的[准入](../_sources/daily-20231216/CALIBRATION_THEME_FOUR.md)和[实际回核与 SpeedUpNet 返修](../_sources/daily-20231216/CALIBRATION_FAVIT_AUTOPROX.md)已落实；N98/N326 的落稿也已回核。[生成与重建六项](../_sources/daily-20231216/CALIBRATION_GENERATION_RECONSTRUCTION.md)已入 §§3–4，作者按实际回核意见仅收紧 N399 的 FL-VAE 预训练与单网格 FLDM 成本分账。Qwen 双语表和 CogVLM #187/#188 已按[独立差分](../_sources/daily-20231216/CALIBRATION_INSTITUTIONS_FOLLOWUP.md)终判；前者排除，后者仅报告。
- **本窗终态保留项：Governance 日期。** 同期作者 HTML 与 23 页 PDF 已实际恢复；[独立定日回执](../_sources/daily-20231216/EVIDENCE_REVIEW_SCOPE_FOLLOWUP.md#openai-agentic-governance-日期冲突)只证北京时间 12-15 当窗可见，迁移 RSS 与历史重放不提供已证左界。非本日首次公开的正面证据、不纳候选或 Books、不支撑无遗漏和治理效果；只随可定时作者公告或绑定旧正文的发布原件重开，避免和 12-15 日报重复。
- **本窗终态保留项**：§2 中受阻的机构历史档案及 [NeurIPS 场次](../_sources/daily-20231216/CONFERENCE_FOLLOWUP.md)按各自具体条件局部重开。Google、Anthropic、Meta、Qwen、DeepSeek、Moonshot、Z.ai、Seed、文心、MiniMax 只随当期可枚举目录或带时间的确版技术正文重开；不拿面向现时的目录、迁站、局部产品变更或仓主支空切片证明当日无发布。Poster 6 的真实目录已处理，只随会场实质新载荷重开；FMDM 仍需仅归实际当窗 Poster I 的清单或具名原件。混元只随用户解除暂停重开。所有这些缺口不作为正面证据、不进入 Books，不支撑无遗漏或性能/安全保证。
- **Books 写入及独立复核**：[PRE](../_sources/daily-20231216/BOOKS_PRE.md) 和 [POST](../_sources/daily-20231216/BOOKS_POST.md) 已落盘。Ch25 返修为跨生成样本的动作残差，Ch49 限 FP6 存储、FP16 执行和 A100 kernel；两处写后通过。后到 Ch31 的[独立实际写后](../_sources/daily-20231216/BOOKS_POST_WEAK_STRONG.md)另案通过。三章均非本日报作者改动；Books 已过不等于日级验收。

## 6. 复核

复核者：相邻日期作者（12-11～12-15，非本日报作者），与主对话分工独立复核。

结论：通过

- **来源与归属。** 核对北京时间 2023-12-15 自然日、14 个每日来源和 OpenReview 会议触发。arXiv 两次实榜回放同为 403 New／52 Cross／253 Replace，逐字节一致；用原榜归公告日，DOI 仅辅证。检查了主题筛选停止范围、版本差分和具名早稿去重；不把宽榜 708 条当全文队列。主会按实际场次、FMDM 按 10:00 CST 右界截断，不以展示时刻判首发。
- **准入、证据与排除。** 55 个材料的 §3/§4 标题与确版链接一一对应；合并[首批独立准入](../_sources/daily-20231216/CALIBRATION.md)、[首批证据回核](../_sources/daily-20231216/EVIDENCE_RECHECK.md)、§5 各分批独立回执及主对话[末批回执](../_sources/daily-20231216/CALIBRATION_FINAL_SEVEN.md)。末批六项实际落稿均为 6 分、标准完成、仅报告；核对各项实验分母、反侧和适用限制，N135 早披露只列排除。另按早稿重复（CogVLM #185）、机构披露（Qwen-VL-Plus）、防御性度量（N39/N206）、版本或公开载体差分（R522/R677/R686/R703）分层核对代表项；不声称重审全部排除项或无遗漏。
- **Books 与停点。** 三处整合分别对应 Ch25、Ch49、Ch31，实际段落及唯一 source-family 标记同[两项写后](../_sources/daily-20231216/BOOKS_POST.md)和 [Weak-to-Strong 写后](../_sources/daily-20231216/BOOKS_POST_WEAK_STRONG.md)一致；修正写前回执两处相对链接，不改书稿。§5 所列历史档案、Governance 首公开左界、FMDM 场次原件和暂停来源均有局部恢复条件，不作正面证据或 Books 依据；当前无待处理的可执行项。
