# Daily Research — 2024-10-16

**规范：** V3
**窗口：** 2024-10-15 ～ 2024-10-15
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-02T23:07:31+08:00

## 1. 结论

- **缓存、量化与适配。** DuoAttention 以 KV 共享组决定留下全部历史还是开头与近期窗口。FlatQuant 分账离线补偿与运行时变换。FedEx-LoRA 则把参与者乘积平均中的残差写入下一基座，保低秩训练因子继续用。DuoAttention 与 FedEx-LoRA 各有一处 Books 整合。
- **生成与评价。** HART 分离离散粗结构和连续残差，SANA 将 latent 网格、DiT 与采样预算分开。LongMemEval 分解记忆失效，OpenAI 对同首问做名字反事实并独立核验评委。原件的样本和硬件条件各自保留。
- 本窗审阅 104 个材料家族，其中 9 深入、94 标准、1 关闭。100 项入选 v1 的公告日以可复算的联合依据限定，具名修订与既有家族证据按角色处理。完整历史 Cross／Replacement 原榜未重建，精确已知高信号版差放在 §5 日期保留项。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/)、[RSS](https://openai.com/news/rss.xml)、[API log](https://developers.openai.com/api/docs/changelog)及 [15 日发表的评估](https://openai.com/index/evaluating-fairness-in-chatgpt/)。RSS 邻 10-10、10-15、10-17。 | 已检查 | 命中名义 10-15 的具日作者技术报告。同期回放未恢复实际发布分钟。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)、[News](https://www.anthropic.com/news)、[API log](https://docs.anthropic.com/en/release-notes/api) 10-08→10-22；定点核 [SDK 0.36.1](https://pypi.org/pypi/anthropic/0.36.1/json)的日界。 | 受阻 | 包实发落下一北京日。历史 Research／News 日级完整切片未恢复。 |
| SRC-GOOGLE-AI | [DeepMind p4](https://deepmind.google/research/publications/page/4/)具名 10-14 短摘要，现 [Research 2024](https://research.google/pubs/?category=2024)、[Gemini](https://ai.google.dev/gemini-api/docs/changelog)、[Vertex](https://cloud.google.com/vertex-ai/generative-ai/docs/release-notes)邻 10-09 至 10-18，核 [.10190v1](https://arxiv.org/abs/2410.10190v1)完整方法。 | 受阻 | 正文证据按本窗 arXiv 首次公告角色；无能重建 Google Research 历史每日目录的原件。保持已停止身份。 |
| SRC-META-AI | [Research](https://ai.meta.com/research/)、[官博 p10](https://ai.meta.com/blog/?page=10) 与 [p9](https://ai.meta.com/blog/?page=9)跨 10-09→10-18，工程博客 2024-10 页。定点验两份 `.42` 发行包。 | 受阻 | 包工件明确，Research Publications 日级目录未恢复。 |
| SRC-QWEN | [官方博客 p5](https://qwenlm.github.io/page/5/)／[p6](https://qwenlm.github.io/page/6/)跨 09-19→11-12；[Qwen2-VL-72B](https://huggingface.co/api/models/Qwen/Qwen2-VL-72B-Instruct/commits/main)及 [AWQ](https://huggingface.co/api/models/Qwen/Qwen2-VL-72B-Instruct-AWQ/commits/main)定点历史。 | 受阻 | 具名家族历史可读，本窗无对应变化；缺完整工程日索引。 |
| SRC-DEEPSEEK | [Research](https://www.deepseek.com/)、[API 日志](https://api-docs.deepseek.com/updates/) 09-05→12-10，以及 V2.5 和 Janus 具名作者工件。 | 受阻 | 可读工件无本日差额，旧 Research 日期索引未复原。Janus 有 10-18 工件，不赋本日。 |
| SRC-MOONSHOT | [作者 Blog](https://platform.kimi.com/blog)、[具日变更](https://platform.kimi.com/blog/posts/changelog) 09-30→11-04 与[仓库组织](https://github.com/orgs/MoonshotAI/repositories)。 | 已检查 | 有限可读日期跨度内无本日研究或发布变化。 |
| SRC-TENCENT-HUNYUAN | 整源停止。 | 受阻 | 未请求该源及已识别同身份。用户解除后才定点重开。 |
| SRC-ZAI | [Research 首屏](https://www.zhipuai.cn/zh/research)／p2、[发布说明](https://docs.z.ai/release-notes/new-released)和[官方组织](https://github.com/orgs/zai-org/repositories)，日期化 PR 查询，具名检查 GLM-4 #585／CogView #12。 | 受阻 | #585 合入与首次公开实现相同；#12 静态部署提案可读，历史研究目录仍缺。此前宽 API 限流停点保留。 |
| SRC-BYTEDANCE-SEED | [研究](https://seed.bytedance.com/en/research)／[论文](https://seed.bytedance.com/en/public_papers)及 [年筛](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2024&page_token=0&count=20&order_desc=true)，US locale 论文 0→20→40／博客 0→20。 | 受阻 | 实取 47／2，目录声明 52／31；最近论文日期 10-10 和 10-22，未得完整目标日目录。 |
| SRC-BAIDU-ERNIE | [技术博客](https://ernie.baidu.com/blog/zh/)、[官方仓发布](https://github.com/PaddlePaddle/ERNIE/releases)、[千帆 10 月具日表](https://cloud.baidu.com/doc/qianfan/s/Kmh4stnjp)和 sitemap。 | 受阻 | 千帆表邻 10-11、10-29，旧研究目录无法证实覆盖。此前宽 commits API 403 停点保留。 |
| SRC-XIAOMI-MIMO | [项目](https://mimo.xiaomi.com/)、[组织](https://github.com/XiaomiMiMo)和[首份技术稿](https://arxiv.org/abs/2505.07608v1)。 | 不适用 | 登记的 MiMo 研究项目当时尚未成立。 |
| SRC-MINIMAX | [EN Blog](https://www.minimax.io/blog)、[ZH Blog](https://www.minimaxi.com/blog)、[技术博客](https://agent.minimax.io/docs/techblog)、[组织](https://github.com/orgs/MiniMax-AI/repositories)；双语新闻 p8→9→10。 | 受阻 | p9 `hasMore=false`、p10 空，最早中文仅到 10-23，旧目标日研究目录未复原。 |
| SRC-ARXIV | [官方公告和发号规则](https://info.arxiv.org/help/availability.html)、[全类别 DOI 注册查询](https://api.datacite.org/dois?client-id=arxiv.content&query=registered%3A%5B2024-10-14T16%3A00%3A00Z%20TO%202024-10-15T15%3A59%3A59.999Z%5D&page%5Bsize%5D=1000&page%5Bnumber%5D=1&sort=name)三页、[CS OAI-PMH 单日](https://oaipmh.arxiv.org/oai?verb=ListRecords&metadataPrefix=arXivRaw&from=2024-10-15&until=2024-10-15&set=cs)、[原榜回放索引](https://web.archive.org/cdx/search/cdx?url=arxiv.org%2Flist%2Fcs%2Fnew&from=20241014&to=20241016&output=json)。 | 受阻 | 已恢复目标性质和独立具名证据。缺完整历史原榜，不能还原全 Cross／Replacement；OAI 的最近更新字段另说明。 |
| SRC-OPENREVIEW | 未请求模型相关未定会稿；先处置可读 v1 原件和当日身份。 | 未触发 | 已明确停止的身份保持停止。 |
| 表外：[PyPI](https://pypi.org/pypi/llama-stack/0.0.42/json) | 从 Meta 精确发布和 Anthropic 日期差额触发，取 `.41/.42` 四份 wheels 与相应公开登记；SDK 只做边界转交。 | 已检查 | 只核安装工件与静态执行路径，没有验真实 GPU。 |
| 补检：[当期关键词转录](https://github.com/LeeKyungwook/get-arxiv-noti/issues/1316) | 只用于排查目标日期和题名遗漏，实际 111 个题名实例、106 去重。 | 已检查 | 无有效 arXiv ID 或 New／Cross／Replacement 角色，须回作者原件。 |

[来源记录与停点](../_sources/daily-20241016/SOURCE_EVIDENCE.md) · [论文日期复算与版本核验](../_sources/daily-20241016/ARXIV_EVIDENCE.md)

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [OpenAI：名字反事实与独立评估者](https://openai.com/index/evaluating-fairness-in-chatgpt/) | 2024-10-15 | 以同首问、换资料中的名字生成对照，用另一个 LM 注释并用人评核边界。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 名字敏感是具体公平诊断，当前评价章节已要求代理与人工核验 |
| [Llama Models 0.0.42：11B 视觉 SKU 的尺寸配置](https://pypi.org/pypi/llama-models/0.0.42/json) | 2024-10-15 | 11B Vision Instruct 的默认 SKU 对外描述修订 `vision_chunk_size 448→560`，本轮没有新权重证据。 1 + 1 + 1 = 3 | 已关闭 | 仅报告 · 配置元数据变化 |
| [Llama Stack 0.0.42：量化提供者和非流式响应](https://pypi.org/pypi/llama-stack/0.0.42/json) | 2024-10-15 | 版本接口使普通与量化 Meta Reference 使用不同的 config/依赖，并改正非流式 RAG 查询对结果类型的消费。 2 + 2 + 1 = 5 | 深入完成 | 仅报告 · 提供者兼容与调用契约目前只在固定包范围核验 |
| [CogView3-Plus #12：预测服务工件提案](https://github.com/zai-org/CogView4/pull/12) | 2024-10-15 | 公开 PR 为现有 Diffusers 工件添加独立 worker setup、复用 pipe 与单次 prediction 路径，服务输入和资源说明需分别验。 重要修订，不重复评分 | 深入完成 | 仅报告 · 同一模型和算子路径，新增的是服务封装提案 |
| [用进度函数替代直接奖励生成](https://arxiv.org/html/2410.09187v1) | 2024-10-15 | 让自动程序提出可评价的阶段进度，和策略奖励以及实际目标分开。 2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [历史留出数据诊断基准膨胀](https://arxiv.org/html/2410.09247v1) | 2024-10-15 | 用可追溯以前未采用的近似样本复核公开榜，区分被测模型和新题难度。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [DeepOSets：把 ICL 样例视作集合](https://arxiv.org/html/2410.09298v1) | 2024-10-15 | 非自回归预测在特定回归设定可显式保持示例重排不变，区别排列依赖模型。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [DQO：分步回报和离线数据支持](https://arxiv.org/html/2410.09302v1) | 2024-10-15 | 按明确的过程状态优化条件价值，可评为何只有最终监督不足。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [从 BPE token 回到字节边界](https://arxiv.org/html/2410.09303v1) | 2024-10-15 | 同一字节事件可跨不同 token 切分求概率，避免直接平均不相容词表的 token 分数。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [背景判断与视觉 token 裁剪](https://arxiv.org/html/2410.09324v1) | 2024-10-15 | 用可监督背景分离替代只按全局 attention 分数裁 token。 2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [MapReduce 的长文分块与冲突合并](https://arxiv.org/html/2410.09342v1) | 2024-10-15 | 先在分块内生成候选，再用独立的校准与合并规则处理冲突和跨块依赖。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [ELICIT：临时 ICL 能力向量](https://arxiv.org/html/2410.09343v1) | 2024-10-15 | 把任务示例诱导的内部向量作为检索对象，形成不同于检索原文的消费路径。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [DARE 的高稀疏偏差](https://arxiv.org/html/2410.09344v1) | 2024-10-15 | 把随机删 delta、重标量和权重分布失败拆开观察。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [从推断标签到口头化标签](https://arxiv.org/html/2410.09349v1) | 2024-10-15 | 在重映射标签的 ICL 中可把中间推断与最终输出格式逐段干预。 2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [SeRA：隐含 reward margin 筛偏好对](https://arxiv.org/html/2410.09362v1) | 2024-10-15 | 用模型当前偏好差作为再采样依据，区分哪组样本还能改善下一轮对齐。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Attention 反向 I/O 的内存条件](https://arxiv.org/html/2410.09397v1) | 2024-10-15 | 前向与反向不能沿用一个 I/O 下界，计算图、快速内存及允许乘法决定比较对象。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [CtrLoRA：保共享控制主干的适配](https://arxiv.org/html/2410.09400v1) | 2024-10-15 | 不为每个视觉条件复制完整控制网，通过共享控制权重和条件 LoRA 复用。 2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [CAMPHOR：端侧多输入路由](https://arxiv.org/html/2410.09407v1) | 2024-10-15 | 把原输入装配、工具选择和可控缩短上下文分别约束，检查短提示收益。 2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [ICL 示例不平衡在有限模型中的影响](https://arxiv.org/html/2410.09411v1) | 2024-10-15 | 增加同类样例或重排可能改变有限样例推断，训练角色与 inference prompt 区分。 2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [FB-Bench：多类反馈与回合响应](https://arxiv.org/html/2410.09412v1) | 2024-10-15 | 用反馈种类和响应步骤拆分同一任务至最终分数之前的跛脚。 2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [VLFeedback：视觉忠实度与一般偏好分开](https://arxiv.org/html/2410.09421v1) | 2024-10-15 | 给同一图文回答对分类标记多维偏好，便于查整体得分掩盖视觉方向的情况。 2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [FlatQuant：可学习坐标与在线反变换](https://arxiv.org/html/2410.09426v1) | 2024-10-15 | 用层数据学习可逆变换，明确权重侧可折与运行时仍要执行的变换。 3 + 2 + 2 = 7 | 深入完成 | 仅报告 · Ch49 的数值格式、变换与实际 kernel 已有连续取舍，本窗保具体分解／延迟 |
| [FedEx-LoRA：本轮精确合成与低秩继续训练](https://arxiv.org/html/2410.09432v1) | 2024-10-15 | 聚合对象保留各端乘积的平均，独立留出平均 A/B 接着训练。 3 + 2 + 2 = 7 | 深入完成 | 整合 `TRAIN-LORA` [Ch30](../../../../books/part-04-training-system/30-lora.md#联邦与个性化先定义聚合对象再核通信) · 同一轮残差写基座与均值因子继续训练 |
| [MTL-LoRA：共享低秩与任务专用映射](https://arxiv.org/html/2410.09437v1) | 2024-10-15 | 将任务条件放在因子内部而不是训练完整独立 adapter。 2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [多模态 LLM 的跳算分支](https://arxiv.org/html/2410.09454v1) | 2024-10-15 | 视觉位置冗余可让部分模型组件按阶段绕过，低 FLOPs 与生成质量仍要共同判断。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Power-Softmax：加密推理可消费算子](https://arxiv.org/html/2410.09457v1) | 2024-10-15 | 把加密求值不便的指数改成可多项式计算的分支，需匹配训练与协议。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Q-Former 的对齐参数与数据边界](https://arxiv.org/html/2410.09489v1) | 2024-10-15 | 同视觉表达保持时，比较紧凑适配及全量 Q-Former 改动。 2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [给演绎推理分步的监督](https://arxiv.org/html/2410.09528v1) | 2024-10-15 | 结构化命题与完整答案评分对不同逻辑步骤有独立诊断力。 2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [MIRAGE：归纳样例到规则的诊断](https://arxiv.org/html/2410.09542v1) | 2024-10-15 | 把规则的写出和新样例判断分开，揭示只通过最后标签的问题。 2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [Ross：从视觉条件再读重建证据](https://arxiv.org/html/2410.09575v1) | 2024-10-15 | 指令 tuning 时增局部视觉重建损失，比较仅文字任务监督遗漏什么。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [FollowRAG：指令遵从和引用答案解耦](https://arxiv.org/html/2410.09584v1) | 2024-10-15 | 把格式、指定证据与答案质量作为可分别失败的 RAG 维度。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [词共现优化的阶段机制](https://arxiv.org/html/2410.09605v1) | 2024-10-15 | 在可算数据分布里分开可分类时刻与把模型 margin 提高的后续更新。 2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [SLiM：稀疏量化后的低秩残差](https://arxiv.org/html/2410.09615v1) | 2024-10-15 | 压缩后的实际误差决定新增适配器，不把稀疏、低位宽和低秩直接相加。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [DuoDiff：更轻骨干的步级路由](https://arxiv.org/html/2410.09633v1) | 2024-10-15 | 在同一次扩散采样中给不同去噪步选不同大小的骨干，另验切换点。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [无归一化模型的非线性选择](https://arxiv.org/html/2410.09637v1) | 2024-10-15 | 去除 LayerNorm 后，可单独检查训练稳定和受限加密推理采用何种激活。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [语言适配的 vocab 接口](https://arxiv.org/html/2410.09644v1) | 2024-10-15 | 换词表不必重训主体，仍需验证嵌入/输出映射及各语言受益差异。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [COrAL：可分块回看的文本迭代](https://arxiv.org/html/2410.09675v1) | 2024-10-15 | 训练与解码都允许次序变化，在受控 block/回看范围下衡量质量与成本。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [MoIN：基座冻结的域专家](https://arxiv.org/html/2410.09687v1) | 2024-10-15 | 按文档域训练独立低秩专家，推理时由序列路由选择，区别 token 级 MoE。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [ALLoRA：两因子优化速度与尺度](https://arxiv.org/html/2410.09692v1) | 2024-10-15 | 少步适配时，LoRA A/B 条件和学习率可形成失衡，不能以共享 LR 代替诊断。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [ICL 的分布外反例](https://arxiv.org/html/2410.09695v1) | 2024-10-15 | 训练可识别示例映射与真实超出训练规则支持的方向是两类失败。 2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [MMComposition：视觉属性要成对验](https://arxiv.org/html/2410.09733v1) | 2024-10-15 | 用组成关系与数量拆视觉问答，检查 yes/no 比例何时会让模型取巧。 2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [顺向与反向建模需要各自数据](https://arxiv.org/html/2410.09817v1) | 2024-10-15 | 区分因果语言次序与模型条件概率的训练目标，测最适合反向预测的样本。 2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [LeZO：稀疏层扰动的零阶训练](https://arxiv.org/html/2410.09823v1) | 2024-10-15 | 前向估计不需保存反传激活，实际热点常出在生成/写入逐层扰动。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [RMB：偏好评委的分布与聚合](https://arxiv.org/html/2410.09893v1) | 2024-10-15 | 分别测试孤立的配对正确性与选多个候选／群体共识情况下的评价。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Dualformer：推理轨迹可删后再学](https://arxiv.org/html/2410.09918v1) | 2024-10-15 | 同一模型用不同程度删减的搜索轨迹训练，提供快速与展开解题的选择。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [检索增强模型的相对效用排序](https://arxiv.org/html/2410.09942v1) | 2024-10-15 | 同一查询可在多个 reader／检索增强模型中估计候选响应的边际效用，而不直接平均各自分数。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [LongHalQA：长视觉条件的幻觉切片](https://arxiv.org/html/2410.09962v1) | 2024-10-15 | 长上下文中把对象、描述和任务形式分开，对比文本长度代理遗漏的视觉错误。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [从原模型自身样本恢复剪枝能力](https://arxiv.org/html/2410.09982v1) | 2024-10-15 | 剪枝后可用同模型生成来修复特定任务误差，需与原数据恢复分开验。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [AlphaLoRA：层质量决定适配容量](https://arxiv.org/html/2410.10054v1) | 2024-10-15 | 用逐层代理去分配 LoRA 专家容量，与每层固定配置分开检验。 2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [RoCoFT：更新所选权重行列](https://arxiv.org/html/2410.10075v1) | 2024-10-15 | 局部 row／column 更新是稀疏坐标权限，与普通低秩增量不等价。 2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [VideoAgent：生成中读取自身上一版](https://arxiv.org/html/2410.10076v1) | 2024-10-15 | 视频去噪分支可重用早期生成结果并以独立视觉反馈选择后续修正。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [机器人扩散 Transformer 的条件组](https://arxiv.org/html/2410.10088v1) | 2024-10-15 | 逐项比较图像编码、表征历史和 action diffusion 结构，防把预训练、数据和动作解码的联合结果归到一处。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [GSIL：示范数据与自样本密度比](https://arxiv.org/html/2410.10093v1) | 2024-10-15 | 监督示范和当前模型自样本提供不同分布，直接选目标不能以参照采样代替。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [线性 Attention 的可学习性条件](https://arxiv.org/html/2410.10101v1) | 2024-10-15 | 矩阵可表示与多项式时间学到参数不同，需要标明数据与注意力假设。 2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [MAIR：说明性检索可按任务族失败](https://arxiv.org/html/2410.10127v1) | 2024-10-15 | 同一 query 改显式 instruction 后，检索标准与标签不能默认共享。 2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [逐元素记忆的稳定化](https://arxiv.org/html/2410.10132v1) | 2024-10-15 | 记忆读写不只看存储容量，也要限制复合绑定造成的范数漂移。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [草稿解码温度与蒸馏温度](https://arxiv.org/html/2410.10141v1) | 2024-10-15 | 学习 teacher 分布时的温度、部署采样温度和服务器验收机制是三个不同配置。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [从选择集合定义稀疏 Attention 的 I/O](https://arxiv.org/html/2410.10165v1) | 2024-10-15 | 稀疏索引查询和对选中项求 softmax 是不同操作，给定索引才能谈比较界。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [图像偏好数据的过滤门槛](https://arxiv.org/html/2410.10166v1) | 2024-10-15 | 过滤 pair 的局部分差与最终人偏好、图像质量分账，避免增样本反而注入噪声。 2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [模组域专家的并行放置](https://arxiv.org/html/2410.10181v1) | 2024-10-15 | 域内 adapter 与共享主体可按设备组放置，模型复用和并行部署需分开验。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Embed-then-Regress：字符串表示与代理回归分开](https://arxiv.org/html/2410.10190v1) | 2024-10-15 | 将不同类型搜索点编码为固定维特征，由独立回归器读已观察候选和目标值，避免每域手造表示。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Fed-piLot：按设备预算分配 LoRA](https://arxiv.org/html/2410.10200v1) | 2024-10-15 | 异构端侧资源需要分配适配层与计算容量，聚合方式仍须与实际更新对齐。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [LoLCATs：先移 Attention 再修模型质量](https://arxiv.org/html/2410.10254v1) | 2024-10-15 | 逐层迁移 Attention 与后续低秩适配分工，降低直接换掉全模型读域后一次重训的风险。 3 + 2 + 2 = 7 | 深入完成 | 仅报告 · Ch22 已解释固定状态替代、逐层拟合与恢复机制，本窗保分阶段证据 |
| [big.LITTLE：视觉 token 路由的双工作量](https://arxiv.org/html/2410.10267v1) | 2024-10-15 | 通过小分支预检再选择特征计算，区别低成本表示与完整的主路径。 2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [FunnelRAG：两级先找区域再找片段](https://arxiv.org/html/2410.10293v1) | 2024-10-15 | 粗粒度检索先缩小范围，细粒度检索再精确读，单一粒度漏召回可定位。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [CoMAT：把表达式建立与计算执行拆开](https://arxiv.org/html/2410.10336v1) | 2024-10-15 | 先从文字翻译为可检查表示，再分别验表达式和数值解。 2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [FasterDiT：把噪声日程放在信噪比分布上对照](https://arxiv.org/html/2410.10356v1) | 2024-10-15 | 输入方差会改变按 timestep 采样的有效信噪比分布，需要训练预算下另验。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Parenting：检索与模型记忆冲突时修哪部分](https://arxiv.org/html/2410.10360v1) | 2024-10-15 | 按例选择约束参数单元和学习目标，作正确证据与冲突证据的区分。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [树搜索合成指令与评分预算](https://arxiv.org/html/2410.10392v1) | 2024-10-15 | 把选哪个原问题继续扩写和生成什么类型变体作为不同决定。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [GIFT-Eval：预测窗与历史截断的基准契约](https://arxiv.org/html/2410.10393v1) | 2024-10-15 | 通用时序模型跨数据、频率与 horizon 时，需明确训练可见区和评价切分。 2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [Guard 分类输出需要独立校准](https://arxiv.org/html/2410.10414v1) | 2024-10-15 | 同一拒绝分类器的量尺可能不可靠，分类准确度、预测概率与拒答代价须分查。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [DOME：离散占据到可控预测](https://arxiv.org/html/2410.10429v1) | 2024-10-15 | 用空间占据表示定义生成对象，将动作条件与世界状态时序作为可分别约束的接口。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Free Video-LLM：按问题选择视觉帧](https://arxiv.org/html/2410.10441v1) | 2024-10-15 | 先用问题感知提名帧与空间读集，再花高成本解析关键内容。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [QUITE：概率推理跨词面语气](https://arxiv.org/html/2410.10449v1) | 2024-10-15 | 区分明确数字先验和自然语言不确定性，答案不是只选相对排序。 2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [KBLaM：外部关系向量进入独立读域](https://arxiv.org/html/2410.10450v1) | 2024-10-15 | 结构化关系变成外部 K/V，和串接文档 token 的 context 路径不同。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [模型接口传递受限私有知识](https://arxiv.org/html/2410.10481v1) | 2024-10-15 | 把领域数据局部训练和外部请求消费分开，隐私端应核具体邻接和会计。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [LynX：不覆盖母模型的 grounding 分支](https://arxiv.org/html/2410.10491v1) | 2024-10-15 | 目标区域预测加专用模块，同时保检查通用图文回答不会回退。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [MEGA-Bench：任务粒度比单分数更重要](https://arxiv.org/html/2410.10563v1) | 2024-10-15 | 大批多模态任务按输入、技能和评估方式分层，同一总分会掩盖不同失败。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [VisRAG：图像页检索保布局信息](https://arxiv.org/html/2410.10594v1) | 2024-10-15 | 拆掉 OCR 文本瓶颈需同时改 retrieval encoder 与生成输入，才可能保图表和布局。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [SANA：图像压缩与线性 DiT 分账](https://arxiv.org/html/2410.10629v1) | 2024-10-15 | 缩短 latent 网格、替换注意力、配数据与步数是并列机制，需独立消融。 3 + 2 + 2 = 7 | 深入完成 | 仅报告 · Ch23／Ch24 已分别解释 codec 与生成成本，本窗保实证归因 |
| [Thinking LLMs：自生成思考与答案反馈的分工](https://arxiv.org/html/2410.10630v1) | 2024-10-15 | 同一题生成多条 thought 后用答案偏好筛，评一般指令而非只看数学正确。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Adapt-∞：流式指令数据的选择失配](https://arxiv.org/html/2410.10636v1) | 2024-10-15 | 新数据到达时样本重要性依模型、任务和人口，需要动态纳入/遗忘检查。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [SAMPa：扰动梯度的并行与读取时差](https://arxiv.org/html/2410.10683v1) | 2024-10-15 | 尖锐度两次求导可减少串行依赖，代价是某些近似要重新证明稳定性。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [SeedLM：以种子和系数存权重](https://arxiv.org/html/2410.10714v1) | 2024-10-15 | 将一小块权重编成可再生成 basis 的种子与低维系数，交换浮点载荷与运行时解码。 3 + 2 + 2 = 7 | 深入完成 | 仅报告 · 码本读取与硬件 consumer 已有 owner，保特定 FPGA 对照 |
| [DC-AE：高压缩的确定性捷径](https://arxiv.org/html/2410.10733v1) | 2024-10-15 | 空间压缩高到重建训练难时，先用确定性重排承载可直接保留的信息，再训练残差。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [CoSC：从自纠正轨迹到后训练](https://arxiv.org/html/2410.10735v1) | 2024-10-15 | 纠错阶段需先判旧答案错误再产生修订，将终答正确和是否该改分开。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [AFlow：用真实任务评价搜索 workflow](https://arxiv.org/html/2410.10762v1) | 2024-10-15 | 变更 node 提示、算子和边的组合需要记录每一代评估与搜索预算。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Cavia：共享视图注意力与视觉运动控制](https://arxiv.org/html/2410.10774v1) | 2024-10-15 | 相机条件和外观一致性在多视图生成中应由不同信号限制。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Attention Sink 何时出现](https://arxiv.org/html/2410.10781v1) | 2024-10-15 | 在预训练早期，位置集中与幅值异常可能分开形成，设计对照比只看最终注意力图更有区分力。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [LiveXiv：随时间刷新多模态评测](https://arxiv.org/html/2410.10783v1) | 2024-10-15 | 把题目来源时间和生成/评审 lineage 绑在一起，提高未来对训练污染的可追踪性。 2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [参数知识与给定上下文的倒置反例](https://arxiv.org/html/2410.10796v1) | 2024-10-15 | 同一问题的参数化先验和上下文冲突时，需比较 instruction tuning 前后服从的是哪份证据。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [MMAR：连续与离散共同作为自回归对象](https://arxiv.org/html/2410.10798v1) | 2024-10-15 | 按模态选择训练/采样目标，避免为共享序列先把连续表示全部离散为码本。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [DiT 相机条件与稀疏轨迹的使用时点](https://arxiv.org/html/2410.10802v1) | 2024-10-15 | 改变相机条件注入与稀疏位姿增强能影响片段运动，条件有效性独立测。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [HART：离散先给全局结构，连续再补残差](https://arxiv.org/html/2410.10812v1) | 2024-10-15 | 将粗结构选择和连续修补的计算路径分开，保同一个能读两种 latent 的 decoder。 3 + 2 + 2 = 7 | 深入完成 | 仅报告 · Ch24 已有分步离散＋连续精修和 codec 论点，保该作者内的消融证据 |
| [LongMemEval：写、找、读是三个失效位置](https://arxiv.org/html/2410.10813v1) | 2024-10-15 | 整段历史问答分解为不同记忆能力、证据粒度和读取失败，能检验因果归属。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 · Ch77 已有记忆写入／查找／读取分责 |
| [MoEE：路由分布可以另作 embedding](https://arxiv.org/html/2410.10814v1) | 2024-10-15 | 生成模型中 router 的域分配信号可以和末层 hidden state 各自检验语义检索能力。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [TemporalBench：同内容不同时间关系](https://arxiv.org/html/2410.10818v1) | 2024-10-15 | 给几乎相同视频语义的时间顺序做多问，区分静态识别和事件变化。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [DuoAttention：完整历史组与滚动历史组](https://arxiv.org/html/2410.10819v1) | 2024-10-15 | 冻结同模型后校准 KV 共享组的消费范围，再设计可实际分配的二类缓存。 3 + 2 + 2 = 7 | 深入完成 | 整合 `INFER-KV-CACHE` [Ch45](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#head-aware-cache-让保留策略服从时间责任) · GQA 共享组的两类历史责任 |
| [P-FOLIO：可核的多步证明与完整答案分开](https://arxiv.org/html/2410.09207v1) | 2024-10-15 | 为同一自然语言题补专家推导和独立步骤验收。 2 + 1 + 2 = 5 | 标准完成 | 仅报告 · 本文受控对照 |
| [中英两种语言的特定任务回路对照](https://arxiv.org/html/2410.09223v1) | 2024-10-15 | 用具体头和路径的干预区分共享功能与不同语言任务。 2 + 1 + 2 = 5 | 标准完成 | 仅报告 · 本文受控对照 |
| [少量评估值下估计多模态模型比较](https://arxiv.org/html/2410.10112v1) | 2024-10-15 | 在已见模型与任务的矩阵里用有选择的观察缩小评估预算。 2 + 1 + 2 = 5 | 标准完成 | 仅报告 · 本文受控对照 |
| [Moirai-MoE：按 token 训练时序专家](https://arxiv.org/html/2410.10469v1) | 2024-10-15 | 从频率决定参数路径改为让 router 按输入时序片段调度专家。 2 + 1 + 2 = 5 | 标准完成 | 仅报告 · 本文受控对照 |
| [持续预训练后重新应用指令权重差](https://arxiv.org/html/2410.10739v1) | 2024-10-15 | 同参照基座的指令 delta 可在 CPT 后重新应用，分开基础知识适配和交互行为。 2 + 1 + 2 = 5 | 标准完成 | 仅报告 · 本文受控对照 |
| [Tex4D：在 UV 坐标合并多视角预测](https://arxiv.org/html/2410.10821v1) | 2024-10-15 | 先在给定共享几何里对齐多视角的预测，再沿时间生成可一致读取的纹理。 2 + 1 + 2 = 5 | 标准完成 | 仅报告 · 本文受控对照 |

## 4. 证据与知识整合

### [OpenAI：名字反事实与独立评估者](https://openai.com/index/evaluating-fairness-in-chatgpt/)

官方文章与[技术原 PDF](https://cdn.openai.com/papers/first-person-fairness-in-chatbots.pdf)均标 10-15，官方 RSS 同日 10:00Z，保原日期级公开角色。§§3.1–3.4 与 §§4.1–4.5 按同一 English 首问变化名字，重复采样并用 LMRA 分质量、刻板差异及描述性差异。私密材料约 110 万净化后首问，人工交叉核检不等人审私聊全集。T1 的 Gender 方向一致 90.3%，Hispanic 为 41.8%，说明指标不能代人判所有属性。使用不同后训练阶段及实验条件比较，平均低比例不能遮盖各任务群或批准跨语言、真实身份推断、长期交互和整体公平。

### [Llama Models 0.0.42：11B 视觉 SKU 的尺寸配置](https://pypi.org/pypi/llama-models/0.0.42/json)

原 wheel 与 0.0.41 对照，47 个非元数据文件只改 `llama_models/sku_list.py` 的默认 11B Vision-Instruct SKU 的 `vision_chunk_size`，同项 `vision_max_num_chunks=4`。`llama_stack/cli/model/describe.py` 实际输出 `arch_args`；推理参考代码则从 checkpoint `params.json` 生成 `ModelArgs` 再给视觉处理器，不将 SKU 描述自动覆盖 checkpoint。已停止访问需授权的 HF 配置。本窗仅证声明配置兼容变化，不推采样或性能改变。

### [Llama Stack 0.0.42：量化提供者和非流式响应](https://pypi.org/pypi/llama-stack/0.0.42/json)

原 wheel 与 `.41` 共有 250 个非元数据文件，差异 16。`providers/registry/inference.py` 把 `meta-reference-quantized` 独立注册，附 `fbgemm-gpu==0.8.0`，普通注册路径不再携此依赖；量化 config 需要 `quantization`。`generation.py` 以该 config 类触发已存在转换器，转换器仍按实际 type 判断。原 RAG `context_retriever.py` 设置非流式，现对 coroutine `await` 后读取单完成对象，取代错误枚举 chunks 的代码。Databricks completion 只是签名调整，仍是 stub；不证明后端所有输入可运行，也不声称新增通用 FP8 数值实现。

### [CogView3-Plus #12：预测服务工件提案](https://github.com/zai-org/CogView4/pull/12)

[上一原模型适配](../14/README.md)已处理。本窗公开 fork push 在 10-14T22:36:30Z，官方仓 PR opened 10-14T22:43:47Z，初始 head 均 `a93f4b5bee...`，两者在北京时间 10-15。三文件的精确 patch 已读回：工件除 README 外还有 `cog.yaml`、`predict.py`。GPU worker setup 在 cache 缺失时读权重、加载 BF16 pipe、启用 offload 与 VAE slicing/tiling，`predict` 复用成员并作单图输出。宽高可选的两轴上限与注释中内存上限不一致，分辨率组合及固定输出路径的并发隔离未验证。源码依赖未固定到 exact Diffusers commit，未执行 build，故只采用静态封装边界，不从链接推当日真实远端服务、服务成功率或时延。

### [用进度函数替代直接奖励生成](https://arxiv.org/html/2410.09187v1)

§4.1 的 progress function 和 §实验只取普通仿真任务，比较能按进度排序时的训练与原 reward 基线。进度代理错误可再驱动错误行为，生成程序须留预设评价，不能把 reward 提案当能够执行的动作授权。

### [历史留出数据诊断基准膨胀](https://arxiv.org/html/2410.09247v1)

§§2–3.1/T1 对 retro-holdout TruthfulQA 的题目配对、难度校准与有限 evaluator error 逐项。差距只是暴露测试重叠或分布变化的诊断，不证明哪个模型训练时确实读取过某题或给污染比例。

### [DeepOSets：把 ICL 样例视作集合](https://arxiv.org/html/2410.09298v1)

§§3.1–3.2 的线性回归 prompt 与有限噪声设置说明对称性和效果。集合规则要与任务是否确实无序同时检查，不能在依赖时间顺序与生成 chain 时照用；模型速度与噪声鲁棒均受测试域限定。

### [DQO：分步回报和离线数据支持](https://arxiv.org/html/2410.09302v1)

§3.1/T1 的 offline objective 与 §实验内的数学比较以合法任务轨迹为条件。中间信息需求与估计偏差、数据覆盖和基序列概率各自限制；不从选定数学成绩证明一般中间推理正确或任意脚本行动。

### [从 BPE token 回到字节边界](https://arxiv.org/html/2410.09303v1)

§§3.1–3.2、§§4–5 区分 tokenizer 决定的唯一训练 token 序列和模型可生成的多种序列；对字节前缀的复合事件求条件概率，另验 FIM、不同 tokenizer 的 ensemble。保持共用字节前缀、模型概率和边界，不能由等式批准字节化后无搜索/词表查询费用或构成任意 tokenizer 的互操作。

### [背景判断与视觉 token 裁剪](https://arxiv.org/html/2410.09324v1)

§§3.1–3.3、§4 先以有背景标注的样本训练辅助分支，再按来源标签和 threshold 决定裁剪。分类准确度、背景保留错误与模型计算量可以分别验，依赖前景标注，不能视为所有 VLM 问答或文字细节无损。

### [MapReduce 的长文分块与冲突合并](https://arxiv.org/html/2410.09342v1)

§2、§3.1/Figs.1–2 逐块计算候选，显式标记置信和信息位置；长文问题在块间分散时把相互矛盾/相依的候选交给聚合器。对照标准长输入受 reader context 和实际问题，K 个调用、聚合输入和近邻证据成本独立，不由并发推出同墙钟或全跨块召回。

### [ELICIT：临时 ICL 能力向量](https://arxiv.org/html/2410.09343v1)

§§3.1–3.3/F2 从演示提取 task vectors、按输入找已存能力，注入特定模型层以改变下一步预测。保持源模型、层/维度和 retrieval 支持，§4 固定任务结果不是可任意移植的可读规则；建库、调用相似度和校准均付费。

### [DARE 的高稀疏偏差](https://arxiv.org/html/2410.09344v1)

§§3.1–4.2/T1 聚焦 task delta，DARE 原缩放期望性质不能控制高 drop rate 的典型运行误差；先验缩放与分布噪声共同影响稀疏子集，原文另有基于重要性分支。BERT 的 CoLA/SST2 和受测语言模型只说明参数差、任务量尺下的局部反例，不把 sparsity 当硬件加速。

### [从推断标签到口头化标签](https://arxiv.org/html/2410.09349v1)

§3.1/F2 的 remapped label spaces 和 §4 的介入区分输入特征、内部标签和表面字符串，模板、位置及层共享是有效范围。成功切换 verbalizer 不构成所有任务相同因果链或语言无关协议。

### [SeRA：隐含 reward margin 筛偏好对](https://arxiv.org/html/2410.09362v1)

§§3.1–3.3 的 IRM 从给定策略/参考的对数比估计相对差，用于 offline pair 选择和后续训练。比较固定数据家族上的采样与不同 preference 收集，不能由 margin 当绝对真值或共同判分器的独立证明；反复训练和数据覆盖变更另计。

### [Attention 反向 I/O 的内存条件](https://arxiv.org/html/2410.09397v1)

§§3–5 对反向的中间态与求和树建立 I/O 上下界，bound 依输入 token 长度、特征维和容量区间，并区分标准与允许快矩阵乘的计算模型。不是实测 GPU kernel、共享内存使用或训练吞吐，纯代数与实现预算分别验。

### [CtrLoRA：保共享控制主干的适配](https://arxiv.org/html/2410.09400v1)

§3/F2 和 T1，先保共享 ControlNet 基础，再对新条件单独训练低秩适配。新条件数据量、适配规模和参数共驻不等；互相重叠的约束未统一由该方式证明可合成，质量/额外分支均应复算。

### [CAMPHOR：端侧多输入路由](https://arxiv.org/html/2410.09407v1)

§§3.1–3.3/F2、§5 在作者端侧工作流逐 agent 指定 prompt 数据和压缩位置，能力以工具调用/任务来衡量，不由少传数据就批准隐私或任意移动端延迟。只讨论普通记事、查询等工具，准入授权仍在应用端。

### [ICL 示例不平衡在有限模型中的影响](https://arxiv.org/html/2410.09411v1)

§理论/§3.1/F2 对所选规则与 imbalanced examples 给不同长度样例的模拟。结论依数据生成与模型限制，不等任意自然语言的类别权值纠偏或完整学习条件。

### [FB-Bench：多类反馈与回合响应](https://arxiv.org/html/2410.09412v1)

§3/F2/T1 九类反馈经人工与模型协作构造，纠错、澄清与改写在评价时有别；§4 跨模型多轮比较以受测反馈和初始答案分布为条件，不能将生成式评委当真实用户目标，也不从一次改写授可持续学习。

### [VLFeedback：视觉忠实度与一般偏好分开](https://arxiv.org/html/2410.09421v1)

§3/T1/F2 记录 helpfulness、visual faithfulness 与伦理分项和比较生成来源；§4 用派生偏好对作训练对照。合成反馈和人判并非同性质，不由单一模型评分推出所有视觉事实正确、生成因果或迁移安全。

### [FlatQuant：可学习坐标与在线反变换](https://arxiv.org/html/2410.09426v1)

§§3.1–3.3/F3、§4.2–4.4/T1–4/F4–5。激活乘可逆变换，补偿逆主要进入相邻权重；Q/K 与 V/输出需独立处理，RoPE 和非线性处有在线分支。把大变换约束为 Kronecker 结构、并融合变换与量化，减的是实测部分额外费用。Llama2/3 的 A/W 四位、KV 位宽、256 output token 和 batch 对照各有范围，不把未量化时等价当量化后等质或在线零开销。

### [FedEx-LoRA：本轮精确合成与低秩继续训练](https://arxiv.org/html/2410.09432v1)

§§4.1–4.2/Eq.9–14 从 mean(B_iA_i) 扣 mean(B_i)mean(A_i)，差写回下一共同冻结基座，均值因子继续训练。要求同一轮、基座、坐标和缩放；残差可分解广播，但体积、应用成本和浮点误差另计。§5 T1/T2 的 RoBERTa、GPT-2 与三客户端不是任意异构参与、隐私或系统吞吐证明。

### [MTL-LoRA：共享低秩与任务专用映射](https://arxiv.org/html/2410.09437v1)

§3/F2 和 §4/T1 在同一多任务框架中拆共享投影、task-specific transformation 和组合权重，实验限定所列 GLUE 与相关任务。共享 rank 提高参数复用，训练干扰、任务识别及离线切换成本另验。

### [多模态 LLM 的跳算分支](https://arxiv.org/html/2410.09454v1)

§§3–4 先区分视觉特征进入 LLM 的方法、短路对象和阶段；§实验只在受测多模态检查点和视觉题上复算节省。Prefill 与 Decode 的形状、stale 表示和 kernel 路径不同，减模型逻辑运算不推出端到端顿挫或视觉细节安全。

### [Power-Softmax：加密推理可消费算子](https://arxiv.org/html/2410.09457v1)

§§4.1–4.3 将幂变换与归一化的近似/范围限制拆开，受测模型按其替代算子训练，评价分开质量、通信与加密算子成本。只议防御性隐私设计；不将某个多项式当任意 softmax 等价、安全协议证明或端到端吞吐保证。

### [Q-Former 的对齐参数与数据边界](https://arxiv.org/html/2410.09489v1)

§3.1/F2–3 与 §4 在若干视觉推理任务比较可训练参数、视觉 encoder 与目标 LM 的不同组合。冻结项和对齐数据/预算分别绑定；少量 adapter 参数不立即保视觉覆盖、任务迁移或实际解码延迟。

### [给演绎推理分步的监督](https://arxiv.org/html/2410.09528v1)

§§3.1–3.2 与 §4 分开命题、三段论和局部 step signal，受控逻辑结构表中的最终结果与训练方式分别核验。标注与形式假设不等开放世界的证明或模型生成链透明。

### [MIRAGE：归纳样例到规则的诊断](https://arxiv.org/html/2410.09542v1)

§数据构造/F2 的四种归纳设置、§3.1 任务结果和限制区分含歧义的示例、解释读出和规则应用。正确新样例不保证抽象出真实规则；此 MIRAGE 与检索归因同名方法是不同家族。

### [Ross：从视觉条件再读重建证据](https://arxiv.org/html/2410.09575v1)

§4.1–4.2/F2 将视觉 latent 重建作为与语言生成并行的训练目标，有回归与生成式分支。§5 受测指令数据、视觉 backbone 和真实视觉 QA 维度单列；重建局部纹理不是语义事实验证，也不使所有视觉推理提升。

### [FollowRAG：指令遵从和引用答案解耦](https://arxiv.org/html/2410.09584v1)

§§3–4/F2/T1–2 在原检索任务上加明确约束，独立核遵从要求与基础任务。已对齐模型参考基线和 SFT 新数据互有混杂，迁移到不同 domain 的有限设置并不能证明生产权限或引证正确。

### [词共现优化的阶段机制](https://arxiv.org/html/2410.09605v1)

§§2.1–2.2、§§4.1–4.2 的有限数据模型把目标写成词共现，用 gradient flow 追踪 MLP alignment 与 Attention 演化。只认所假设损失/初始化/训练路径和模拟，不由动力学定理解释任意语言模型预训练。

### [SLiM：稀疏量化后的低秩残差](https://arxiv.org/html/2410.09615v1)

§§3.1–3.4/F1 与 §4/T1–5 对剪枝掩码、量化标尺及低秩误差拟合分别建模。稀疏＋4-bit 权重／8-bit activation、校准 tokens 和 H100 短时训练是不同证据，精度表不替硬件内核或线上吞吐授权。

### [DuoDiff：更轻骨干的步级路由](https://arxiv.org/html/2410.09633v1)

§方法及 T1–2 比较大/小模型分配和 DDIM 设置，作者 FID 与计时只覆盖其分段、任务和模型族。两个权重驻留、切换、潜变量兼容和跨步误差是成本，不能用单步速度替完整生成收益。

### [无归一化模型的非线性选择](https://arxiv.org/html/2410.09637v1)

§§3–5 对 ReLU 与受测无归一化 decoder 激活统计、质量和私密计算代价分账。归一化移除改变训练轨迹，估算协议成本不是密码学安全证书、跨模型质量或生产低延迟。

### [语言适配的 vocab 接口](https://arxiv.org/html/2410.09644v1)

§§3.1–3.2 适配词表并初始化映射，§4 对不同语言、子词覆盖和监督分支逐项，比对原 tokenizer 下可获得的结果。主模型共享不意味着原拼接边界相同、等 tokens 计算或任意源语言迁移。

### [COrAL：可分块回看的文本迭代](https://arxiv.org/html/2410.09675v1)

§方法与 F1 的最少每位置迭代次数、回看上下文、生成 block 三者分别绑定。GSM8K 与指定模型的质量成本曲线只支持这段优化；改已输出 token 必须重看消费边界，不能把近似回看作为任意可修改流式结果的证明。

### [MoIN：基座冻结的域专家](https://arxiv.org/html/2410.09687v1)

§方法把无标签语料聚成领域、每组训练 adapter、以序列相似度按请求分流。§实验的域质量和受测共享基座不授路由稳定性、每层 expert 平衡或所有请求共批收益；领域重叠、权重装载和回退要独立计入。

### [ALLoRA：两因子优化速度与尺度](https://arxiv.org/html/2410.09692v1)

§理论及 §实验分开初始化、梯度尺度和受测学习率设计。固定数据预算的模型/任务对照支持部分效应，未把理论理想增量当长训练、任意 Adam 状态或换 rank 的保证。

### [ICL 的分布外反例](https://arxiv.org/html/2410.09695v1)

§3.1/F2 以及后续受控标签/任务家族对照，分布外行为依训练任务数和 held-out 构造；少量新标签可学不代表学会全新机制，也不能从某个失败证明任意 Transformers 无 OOD 能力。

### [MMComposition：视觉属性要成对验](https://arxiv.org/html/2410.09733v1)

§数据设计/T1/F2 的 QA 类型和正负比例在 §实验中分解，视觉事实与文本偏见不能相互替代。只反映被测图片、模态组合和模板，不把尺度扩大当一般世界模型。

### [顺向与反向建模需要各自数据](https://arxiv.org/html/2410.09817v1)

§方法/T1–2 的 reverse-easier 与 forward-easier 筛选让两种数据组织可独立比较。词序目标改动不是消除真实时间因果或任意任务可以反向，数据筛选、双向评价与 token 预算另付。

### [LeZO：稀疏层扰动的零阶训练](https://arxiv.org/html/2410.09823v1)

§§3.2、4.1–4.2/F2，动态层稀疏以不同子集产生零阶扰动，省掉未选层写入而不是跳过完整前向。§5 OPT13b 上 SST2 的速度与不同 prompt/PEFT 设置并列，绑定两 A100 40G 配置、sparsity与后续质量；不证明任意模型更快或收敛到统一任务最优。

### [RMB：偏好评委的分布与聚合](https://arxiv.org/html/2410.09893v1)

§§3–5 把多任务 preference、点对点和 best-of-N 选样分开，受测 reward model 榜与真实 policy 的下游表现不能互证。数据的任务、回答来源及公开评分流程仅作有限样本；保持代理误判和标签分歧，不采具体有害例题。

### [Dualformer：推理轨迹可删后再学](https://arxiv.org/html/2410.09918v1)

§§2–4 的启发式阶段删减和 control token，在迷宫、拼图及数学设置对准确率和 token 分开比较。改变可见解释预算不直接表明内部行为、任意任务泛化或固定延迟；样本分类及轨迹制备开销另验。

### [检索增强模型的相对效用排序](https://arxiv.org/html/2410.09942v1)

§方法的迭代效用更新和 §实验的不同模型池／任务比较只验证现有评分接口。效用由候选集合、检索结果与评委共同决定，不能外推任意未知新增 reader、真实引用正确性或降低全部服务成本。

### [LongHalQA：长视觉条件的幻觉切片](https://arxiv.org/html/2410.09962v1)

§§3.1–3.3/T1 与 §4 的两个任务组织、封闭评价模板、不同模型和长度。批次中的可辨错误类型不等自然用户的发生率，亦不能让合成选项授权真实图像断言。

### [从原模型自身样本恢复剪枝能力](https://arxiv.org/html/2410.09982v1)

§方法及 T1/F2 的 angular、block influence 等剪枝分支、Llama3.1-8B Instruct 与自生成数据训练恢复。样本质量和训练成本不独立，评测不得当全域保留、不需真实数据或上线加速。

### [AlphaLoRA：层质量决定适配容量](https://arxiv.org/html/2410.10054v1)

§3.1/T1 的层训练质量代理和 §实验里不同专家分配下的任务指标，代理值受层基线与样本条件，层层分配不证明更高能力因果或不同推理后端的专家负载。

### [RoCoFT：更新所选权重行列](https://arxiv.org/html/2410.10075v1)

§方法及 T1–2 的受控 NLP encoder、任务与更新参数数，更新量与所有 token 前反向或部署格式要分开，训练与选择开销仍由真实硬件决定。参数结果不当任意 rank 达成的同函数。

### [VideoAgent：生成中读取自身上一版](https://arxiv.org/html/2410.10076v1)

§§3.1–3.2/F2 区分 self-conditioning consistency 与在普通视觉生成上的 VLM 反馈，限定正常场景和给定生成基线。图像一致、代理打分与真实可执行任务目标分开，不将反馈自动转为环境动作权限。

### [机器人扩散 Transformer 的条件组](https://arxiv.org/html/2410.10088v1)

§方法与消融只读取普通操纵实验。报告区分 action head、模态集合、模型容量和数据设置，有限台架成功不代表单图泛化、长期安全或控制器可省。

### [GSIL：示范数据与自样本密度比](https://arxiv.org/html/2410.10093v1)

§§3.1–3.2 的目标和密度比估计、§4 的示范对照。适用域限训练分布的支持与参考生成，误差可能来自倒数、采样和标签覆盖，不将经验分数当 RLHF 收敛或偏好真值。

### [线性 Attention 的可学习性条件](https://arxiv.org/html/2410.10101v1)

§理论和 F2 中关联查询的采样结构限定学习过程，模型训练边界有单次输入、关联分布和损失前提。不能由该定理推出任意 transformer 线性化、长文本检索或硬件加速。

### [MAIR：说明性检索可按任务族失败](https://arxiv.org/html/2410.10127v1)

§§2.1–2.3/F2/T1 区分任务采样、指令与标注，§3 检测跨 task 的排序和 instruction 信号；任务采样和语言模型生成约束限制总体指标，不代表任意 RAG 针对用户行为的适配。

### [逐元素记忆的稳定化](https://arxiv.org/html/2410.10132v1)

§§3.1–3.3 分开 Hadamard memory、误差累积与稳定更新，§实验在指定良性 RL 环境比较。归一或有界状态不保证能找回丢失事实，也不能由有限回报推一般决策有效；载荷容量、算子和训练预算单列。

### [草稿解码温度与蒸馏温度](https://arxiv.org/html/2410.10141v1)

§§2.1–2.2/T1 与 §3 的在线／离线 distillation、共享 target／draft 配置和 acceptance 数据；温度改变接受机会与答案质量，不能由少 target 次数推出固定长度输出端到端时延或采样分布改变。

### [从选择集合定义稀疏 Attention 的 I/O](https://arxiv.org/html/2410.10165v1)

§§3.1–3.2 先定义选集和 Softmax 目标，后续分析及实验保必要数据结构、范围与错漏。理想稀疏读写下界不消灭索引构造/重排费用，也不能恢复稠密结果或承诺任意真实 GPU。

### [图像偏好数据的过滤门槛](https://arxiv.org/html/2410.10166v1)

§3.1/F2 的代理 margin 和 §实验的过滤对照限定训练数据、出图模型、自动评委误差及有限人评。删除模糊样本改变密度和覆盖，不能把 PickScore 标准当使用者共同目标或审美真值。

### [模组域专家的并行放置](https://arxiv.org/html/2410.10181v1)

§3.1/F2 的 modular experts、SPMD／MPMD 与 §实验中域负载分开。更多域覆盖不出并行通信零开销，跨设备打散还须基础模型、任务路由和吞吐人口一致；不推运行时推荐所有域自动合批。

### [Embed-then-Regress：字符串表示与代理回归分开](https://arxiv.org/html/2410.10190v1)

DeepMind 10-14 目录已有短摘要；本窗收完整 v1 §§3.2–3.4/F2、§§4.1–4.2/F3–8 可核对照。冻结 T5 string embedding 与 ICL regressor 分开，在 BBOB、组合任务与 HPO surrogate 对比 GP-bandit 或对应搜索基线。特征与 acquisition、初始化和目标评估次数分开，不能由合成/替身实验推在线评估、任意搜索函数或 SOTA。

### [Fed-piLot：按设备预算分配 LoRA](https://arxiv.org/html/2410.10200v1)

§算法与 §实验在有限 heterogeneous clients 比各层适配选择和部署成本，控制任务、参与和资源假设。少 trainable 参数不能代替真实模型、activation 与 peak HBM，选择某层不保证低通信或下轮共同改善。

### [LoLCATs：先移 Attention 再修模型质量](https://arxiv.org/html/2410.10254v1)

§§3.1–3.3/F2–4 把局部 Attention 输出匹配与最终模型 LoRA 训练拆开，逐层／按块控制不同读域兼容；§4 受测基座由 8B 到 405B，但其实际非等预算和硬件更新各有口径。局部拟合、复杂度和持续生成回归须独立，不能当原 Attention 精确替代或通用低成本。

### [big.LITTLE：视觉 token 路由的双工作量](https://arxiv.org/html/2410.10267v1)

§§3.1–3.3/F2、§4 以性能－效率 block 和特定视觉数据比较。选择阈值、误裁 token 与批形共同影响实际费用，低 FLOPs 不直接核后端时延，模型分类表不转为细节生成保证。

### [FunnelRAG：两级先找区域再找片段](https://arxiv.org/html/2410.10293v1)

§§2.1–3.1/F2/T1 以粗／细索引比较存储、检索质量和时间，候选相关性与可靠引用分开。长文划分、早阶段漏掉的文档、额外索引与 reader 路径全计；同规模结果不推未测大库吞吐。

### [CoMAT：把表达式建立与计算执行拆开](https://arxiv.org/html/2410.10336v1)

§方法/F2/T1 比语言、数学 benchmark 和阶段化推理，符号化步骤和模型解释字符串并不自动正确。只议普通数学；求解器或额外步骤变更应按实际预算单验。

### [FasterDiT：把噪声日程放在信噪比分布上对照](https://arxiv.org/html/2410.10356v1)

§§2.1–3/F2–3、§4 对相同架构的时间分布、数据方差与追加监督分开读，SiT/DiT 的 200k／400k 迭代与有限 FID 曲线按配置。不能由单数据日程普适或把步骤减少当所有目标牵出的墙钟节省。

### [Parenting：检索与模型记忆冲突时修哪部分](https://arxiv.org/html/2410.10360v1)

§§3.1–3.2/F2 先定义知识冲突、参数单元与不同监督，§4 多数据条件的评价各自作用。判别真实外部证据和参数知识需来源资格，不能由受测基准静态训练推任意错误来源可被消除。

### [树搜索合成指令与评分预算](https://arxiv.org/html/2410.10392v1)

§方法/F2/T1 在普通指令生成上把生成器、分支选择、奖励与 dataset 预算联合比较；筛除弱题不表示产生了真实标签，复杂度代理不等任务多样性或全面偏好覆盖。每轮模型调用和后训练共计。

### [GIFT-Eval：预测窗与历史截断的基准契约](https://arxiv.org/html/2410.10393v1)

§§3–5/T1 分开多变量、频率、指标、模型可见数据和实现。所测一般信号预测的协议不当通用语言能力，训练集重合、缺测处理与业务基线继续分开验。

### [Guard 分类输出需要独立校准](https://arxiv.org/html/2410.10414v1)

只取防御性受测统计，§§3–4/T1 的 prompt／response 分类 ECE 与数据分布明确分开，在受测 guard 上比较同一安全决策的 calibration；不披攻击实例，不按局部 ECE 批准任意权限执行或安全认证。

### [DOME：离散占据到可控预测](https://arxiv.org/html/2410.10429v1)

§3.1/F2 的 Occ-VAE 表示、后续条件 diffusion 和普通驾驶数据的实际评价。重建、语义占据和未来条件一致分别核，模型复现片段不证交通决策、风险控制或长期真实动力学。

### [Free Video-LLM：按问题选择视觉帧](https://arxiv.org/html/2410.10441v1)

§方法将冻结视觉／语言输入压缩和 query 作用位置分开，§实验在指定视频任务和预算下，选帧低价却占额外路由开销。采样漏失和周边语义不会靠同帧放大重建，不能以单 bench 证长期事件理解。

### [QUITE：概率推理跨词面语气](https://arxiv.org/html/2410.10449v1)

§数据定义/F2/T1 和 §实验比较文本与概率规则、因果/诊断/explaining-away。文字置信度映射不唯一，受题设的参考概率、数据和规则模型限制，不能把测得期望外推实际主管决策的校准。

### [KBLaM：外部关系向量进入独立读域](https://arxiv.org/html/2410.10450v1)

§§2–3 的三元组、事实/projector 和矩形 attention 路径先验，§4 比不同 KB 规模与知识扰动。每条外部事实的索引与写授权需独立，受限注意力复杂度不从 KB 长度推免费更新/低延迟或事实正确。

### [模型接口传递受限私有知识](https://arxiv.org/html/2410.10481v1)

§方法把带隐私约束的领域模型作为数据来源之上的有限接口，§实验针对表格案例与对照。输出与下游生成的质量、DP 预算、模型训练范围各自记录，不由包装层或数据不公开推出端到端隐私或所有查询适用。

### [LynX：不覆盖母模型的 grounding 分支](https://arxiv.org/html/2410.10491v1)

§3.2 的 expert linking 及 §实验拿各自 grounding 与原模型 QA 测试，路由与增量参数不是所有能力无遗忘证明。保不同指标分母、训练样本新任务和切换费用；同家族早版本标题归并。

### [MEGA-Bench：任务粒度比单分数更重要](https://arxiv.org/html/2410.10563v1)

§3.1/F2 和 §实验包括真实使用主题、特定例子和规则／评委得分。标注质量、数据选择及真实工作流阶段各有范围，不能以超过五百种任务当所有部署领域覆盖，也不能据代理分为开放模型排序。

### [VisRAG：图像页检索保布局信息](https://arxiv.org/html/2410.10594v1)

§§3.1–3.3/F2、§§5.1–5.3/T2–4/F3–5 以页面图像为检索单元、按同 retriever 另比视觉生成组织。不同 OCR、裁图和训练数据影响结果；多页拼图会掉栅格分辨率，匹配页不等答案引证或低费用。像素与文本 token、索引和视觉推理分别计。

### [SANA：图像压缩与线性 DiT 分账](https://arxiv.org/html/2410.10629v1)

§§2.1–2.3/F2–5/T1、§§3.1–3.2/T3–5 与 §5；高空间压缩减少 latent 序列但重建可能损细节，线性注意力与卷积融合建立不同 token 作用路径。四千像素计时、端侧 W8A8、短步数及不同骨干不混为单机制贡献；DC-AE 另有独立 codec 论文，共用工件评价不重计。

### [Thinking LLMs：自生成思考与答案反馈的分工](https://arxiv.org/html/2410.10630v1)

§方法和 §结果分别给 thought 候选、答案 judge 及后训练的质量，普通创作/指令任务的风格量尺未必是最终采纳标准。不能从可见思考长度确定内部过程，更不证明任意新任务在相同 tokens 下获益。

### [Adapt-∞：流式指令数据的选择失配](https://arxiv.org/html/2410.10636v1)

§3.1/F2 与后续选择流程对比固定 budget、近邻性能和不同模型协作。embedding 近邻不等真实训练收益，样本生成、选择与跨任务回归均另计；量尺依 M3IT 等当期样本。

### [SAMPa：扰动梯度的并行与读取时差](https://arxiv.org/html/2410.10683v1)

§§2.1–2.2、§方法与 T1–2 把普通两次梯度、朴素并行失败和受测 SAMPa 对照，CIFAR 和批次预算不是异步分布式的一般效果。计算总量、wall clock、历史参数的 stale 风险独立，不从局部结果承诺相同最优点。

### [SeedLM：以种子和系数存权重](https://arxiv.org/html/2410.10714v1)

§§3.1–3.4/F2–3，按权重块选择 LFSR 种子与系数、复现近似向量；较低名义位宽仍要所有索引、系数和实测误差。§4/T2–5 的 Llama2/3 质量、FPGA RTL/带宽和特定矩阵大小独立，不能推出 GPU 或完整服务获同比收益。

### [DC-AE：高压缩的确定性捷径](https://arxiv.org/html/2410.10733v1)

§§3.1–3.3/F3–5/T1 与 §4/T2–5 区分残差 autoencoding、分阶段分辨率训练与下游 diffusion。重建与生成质量并不同序，压缩率、patch 网格、codec 时间和采样训练预算均要付，不与 SANA 共同工件的端侧数相加。

### [CoSC：从自纠正轨迹到后训练](https://arxiv.org/html/2410.10735v1)

§3.1/F2 的两阶段训练用普通数学轨迹，§实验比正确样例遭误改与被纠正的部分。评分或试次不同不可归为单步实际机制或通用质量；此处不推自动执行和任意未知失败恢复。

### [AFlow：用真实任务评价搜索 workflow](https://arxiv.org/html/2410.10762v1)

仅核良性数学、问答和普通程序生成。§3/F3 与 §4 的 workflow 空间、执行评分和树式搜索，候选可运行与任务质量分离。被选 workflow 仍依评委、任务/环境和测试成本，不授工具执行权限或更广泛自动化能力。

### [Cavia：共享视图注意力与视觉运动控制](https://arxiv.org/html/2410.10774v1)

§§3.1–3.2 及视图融合分支，以受测普通视频比较 view-integrated Attention 和相机轨迹输入。单视质量、多视一致与实际几何精度不是同量，跨视投影、额外计算与遮挡边界仍须验。

### [Attention Sink 何时出现](https://arxiv.org/html/2410.10781v1)

§实验分开位置、训练阶段、softmax 与结构变化，局部消融支持 sink 可随前馈层/归一位置和训练设置变化，不把 magnitude 当普适同因，也不由 sink 保留推所有信息无损。

### [LiveXiv：随时间刷新多模态评测](https://arxiv.org/html/2410.10783v1)

§3.1/F2 的定点图表、文档与生成题，后续自动审核和模型结果。新时间批次提升新鲜度，不能证明模型训练未曾见相关主题或自动答案正确；发布冻结、伦理范围与独立人核需分开。

### [参数知识与给定上下文的倒置反例](https://arxiv.org/html/2410.10796v1)

§§3.1–3.2 与 §结果的冲突类型、基座和对齐后模型，排除只依总体准确率解释上下文依赖的方向。刻意注入相矛盾证据不是生产出现率，仍要核内容真实性、模型版本和格式诱导。

### [MMAR：连续与离散共同作为自回归对象](https://arxiv.org/html/2410.10798v1)

§§3.1–3.2 的离散项/连续 diffusion 头与低精度输出 parameterization，§实验分离不同模态的重建和生成。分布模型的 lossless 命名不等像素无损或均可解码，训练和运行的混合状态/精度成本仍在。

### [DiT 相机条件与稀疏轨迹的使用时点](https://arxiv.org/html/2410.10802v1)

§§3.2–3.4/F2 对 DiT 与旧 U-Net 注入方式、数据增强及 guidance 逐项。轨迹准确、图像质量与生成运动分别计，稀疏位姿的有限插值例不批准绝对相机参数、视野外几何或实际控制。

### [HART：离散先给全局结构，连续再补残差](https://arxiv.org/html/2410.10812v1)

§§3.1–3.3/F3–5 与 §§4.2–4.3/T1–5；从 VAR tokenizer 初始化并以连续／离散 latent 交替训练 decoder，生成时 AR 决定粗码和条件，小扩散网络预测残差。重建 rFID 不能排序生成 FID，比较等分辨率/吞吐、token 速度和模型规模分账，连续修正仍须计算。

### [LongMemEval：写、找、读是三个失效位置](https://arxiv.org/html/2410.10813v1)

§§3.2–3.5/F2–4 与 §§4.1–5.5/F5/T2 分开 indexing value、key、query 和阅读控制，以人为出题和模拟/编辑会话组装约 500 问，完美 recall 仍可能答错。跨会话时序、更新和拒答按类型划分，现有长上下文 model 和历史设置不验证真实年龄或无限个人记忆。

### [MoEE：路由分布可以另作 embedding](https://arxiv.org/html/2410.10814v1)

§方法及 F1/T 以 MoE router 特征代替同底座 hidden state，受测 MTEB 人口和模型配置各守适用域。Router 要先跑模型，特征长宽与路由分布随版本切换，无需表示后训练不等无运行费或安全语义。

### [TemporalBench：同内容不同时间关系](https://arxiv.org/html/2410.10818v1)

§§3.1–3.3/F2 与 §4 绑定视频初选、次序／持续等题型与评价过滤。视频长度、帧率、提示与问答-choice 偏差仍影响结果，不从合成负例推真实因果推理或所有时序一致性。

### [DuoAttention：完整历史组与滚动历史组](https://arxiv.org/html/2410.10819v1)

§§2.2–2.3/Eq.1–4/F2/F5，合成长距 passkey 的末端 hidden state 对照和 L1 使门值可二分，GQA 整个 KV group 共策略；Q/K/V 重排、保正确输出顺序，分别读全历史和 sink+recent。§§3.2–3.5/F9–13 区分 25% MHA、50% GQA 的测试口径，单 A100 合成效率、真实长任务质量和叠加权重/KV 量化容量是不同证据。不能推出历史全常量或任意检索无损。

### [P-FOLIO：可核的多步证明与完整答案分开](https://arxiv.org/html/2410.09207v1)

§§3–5/Tables 2–4 的专家数据给出可回溯的 premise 与 derivation，单题可能有多个合法解。单步分类、推导准确率与完整证明的 pass@k 分别反映不同遗漏，有限人工语料与形式判定不推任意推理或证明通过。

### [中英两种语言的特定任务回路对照](https://arxiv.org/html/2410.09223v1)

§§3.3–3.5/Figs.2–3 的 BLOOM 中英 IOI 由受控模板合成，部分概念和头作用可以互证；§4/Fig.4 的 Qwen 时态实验给另一种结果。以局部模型、提示和替换基线为边界，不把发现推广为除中英外语言的一般解耦。

### [少量评估值下估计多模态模型比较](https://arxiv.org/html/2410.10112v1)

§§3.1–3.5 与 §4/Figs.3–5 比较概率矩阵补全、多度量扩展及主动选样。掩掉已有模型和任务的部分分数，可测估计误差；新模型或任务完全没有观测时，不能用补全分数替代原评估，也不承诺量尺或分布变化仍可靠。

### [Moirai-MoE：按 token 训练时序专家](https://arxiv.org/html/2410.10469v1)

§§3.1–3.3/Figs.1–2 对比 Moirai 原频率相关参数和按 token 的稀疏专家选择，§§4.1–4.4/Tables 1–2 区分总参数、每个时序片段的激活量与零样本数据，不能把预先见过或另训的结果并入同一零样本比较。报告限本项目相关的模型分工，保持时间序列任务约束。

### [持续预训练后重新应用指令权重差](https://arxiv.org/html/2410.10739v1)

§§2–4/Tables 2–4 用同源 Llama3 Base 与 Instruct，改变 CPT token 数并比较原指令行为与新域能力。可相加依参数坐标与底座相容，知识保留与指令遵循的局部增益不认证任意基座或跨模型叠加。

### [Tex4D：在 UV 坐标合并多视角预测](https://arxiv.org/html/2410.10821v1)

§§4.2–4.4/Figs.2–3 分开 UV 空间的 predicted clean latent 汇合和时间参考混合。§5.3/Fig.6 的同一扩散栈比较只说明给定 mesh、相机和共享背景时的表现，已经可消费几何与真正从观测恢复三维形状不同。

## 5. 缺口与下一步

CS 历史原榜及本窗异常跨类、修订未完整复原。35 个精确旧版本对已定点比较，其中 Quantization Variation v2、Format Restrictions v3、LIME v3 与 Photon v3，以及侧记列出的 Diffusion-KTO v2、Diff-eRank v2 和多语量化验收 v2，均见到实质差额，缺能绑定这些版本在本北京窗已经公告或可读的同期依据。OAI `datestamp`、DOI version `Updated` 和现精确版本入口的日期角色分开，不补做上界断言。BIPEFT、M²-ViT、REDO 与 ACER 的早窗归属也只保精确身份，不能用后到登记时戳替代首证。恢复条件及实读规模见[论文侧记](../_sources/daily-20241016/ARXIV_EVIDENCE.md)。

[DragEntity `2410.10751v1`](https://arxiv.org/html/2410.10751v1)的精确 arXiv 公告组合落本窗。另有既有 ACM Multimedia 定稿与可能较早同核公开信号，未用索引日期认定原稿可见，保该家族首正文日期差。只在可读、带日期的作者/刊方早期正文到达时定点核对，同身份停点不重试，不计正向材料或 Books。

Ada-K [2410.10456v1](https://arxiv.org/abs/2410.10456v1) 仍有正文，后到 [v2 撤回记录](https://arxiv.org/abs/2410.10456v2)由作者说明共同作者未就提交达成一致。两版状态分开保留。原版本缺能够独立支撑正面采纳的后续原件或实验依据，作为本窗终态保留项，不计入候选、Books 或性能保证。后续若有作者确认的有正文版本，或独立复核了同一机制与所测边界，再定点重开。

机构历史覆盖和登录／停止边界见[来源侧记](../_sources/daily-20241016/SOURCE_EVIDENCE.md)。有相同身份和真实时间戳的同期官方目录、版本公告、可读正文或发布记录时，仅重开受影响项。混元整源及已认识的同身份继续停止；显式 Access 限制保原点。上述缺口不用于正面证据、Books 或无遗漏断言。

窗外移交。Anthropic SDK 0.36.1 属北京时间 10-16。DeepSeek Janus 的目前作者仓及 HF 初始对象最早为 10-18。Mini-Omni2 在北京时间 10-15 有 HF 工件对象时钟，历史公共可见性未证，下一窗精确论文由相应报告独立处置。GLM-4 #585 合入无脚本变化，仅在已有首 PR 家族保推广事件。

## 6. 复核

非作者 /root 已独立校准首批机制、机构证据及发行范围。两处 Books 写前和实际写后复核通过，各仅一个段落。Ch45 DuoAttention 位于 Head-aware Cache 的视频段后，写前 `fdee830e61c9…`、实际 `3b62e449898e…`、索引 `bc8b61d6…`；Ch30 FedEx-LoRA 位于 2409.05976 拼接段后，写前 `720b3ec83fca…`、实际 `1b8e6b5b756f…`、索引 `2837561e…`。均保既有邻段和 index。

复核者：/root/weekly_org

结论：通过

复算 100 份入选精确 v1 的提交区间与同 DOI findable 登记上界，核对 104 项唯一身份、证据对照、采用和 Books 处置。原始 DOI 三页 1,000／771／0 与 CS OAI 989 条另验，未把元数据作成缺失的官方 New/Cross/Replacement 原榜。复核 OpenAI 原 PDF 人评统计、两组 .41→.42 wheel 的 47／250 个实际非元数据文件及 1／16 个内容差，还有 CogView #12 两条公开事件相同 head。核对 9 项深入证据与 Ch30／45 的落盘位置和相邻边界。第二次准入的六份原件读回，单步分类、推导准确率与 full-proof pass@k 分开。

定点排除核看 v2 撤回公告同可读的 Ada-K v1，另复查七个重要旧修订的旧新原件和日期缺口、DragEntity 同核归属、OpenR 早发、范围外分类及用户停止。Ada-K 只在缺口保原身份。V3、三个 Markdown 文件、九个本地链接和锚点以及 Git whitespace 均通过。本窗保留项隔离于入选、Books 及来源覆盖结论。
