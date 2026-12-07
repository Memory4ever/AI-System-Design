# Daily Research — 2024-09-06

**规范：** V3
**窗口：** 2024-09-05 ～ 2024-09-05
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-02T18:12:00+08:00

## 1. 结论

本窗恢复 319 New、50 Cross、245 Replacement 的 arXiv 原榜。DeepSeek 将两个原有 API 模型名指向 V2.5，现有公告支持接口迁移和发布身份。精确论文证据显示 masked diffusion 对概率采样器的数值尾部敏感，已在 Ch20 整合验收口径。OpenVLA 的阻塞式对照则揭示精度与控制时序的混杂。本窗核验 28 个材料家族，其中 18 篇 arXiv 首报、9 次重要修订和 1 次 DeepSeek 发布事件。证据、Books 与来源边界已过独立复核。机构日档和先发日期的外部保留见 §5。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [同期 News 回放](https://web.archive.org/web/20240904070807id_/https://openai.com/news/)、[RSS](https://openai.com/news/rss.xml) 和[官方 API 日志](https://developers.openai.com/api/docs/changelog) 08-29 File Search 至 09-12 o1，原 [09-05 Ada 案例](https://openai.com/business/customer-stories/ada/) 已核。 | 已检查 | 仅采用具名案例和可见索引范围。 |
| SRC-ANTHROPIC | [09-04 Enterprise 原站回放](https://web.archive.org/web/20240904153123id_/https://www.anthropic.com/news/claude-for-enterprise)和[09-05 News 快照](https://web.archive.org/web/20240905025012id_/https://www.anthropic.com/news)，到后继 09-10 Workspaces。 | 已检查 | Enterprise 页面迁移日期变化不增加本日事件。 |
| SRC-GOOGLE-AI | [DeepMind Publications 第 4 页](https://deepmind.google/research/publications/page/4/)、[Blog 第 9 页](https://deepmind.google/blog/page/9/)与 [Google Research 2024 年筛](https://research.google/pubs/?category=2024)，09-05 具名领域应用已排除。 | 受阻 | 年度索引和不按日排序的分页缺目标日完整历史可见字段。 |
| SRC-META-AI | [官方 Blog 第 10 页](https://ai.meta.com/blog/?page=10)的 08-29 至 09-18、[重放 Research](https://web.archive.org/web/20240901044154id_/https://ai.meta.com/research/)精选及[完整出版目录路径](https://ai.meta.com/research/publications/)实际响应。 | 受阻 | 精选不能替代完整日档，完整目录本次无正文。 |
| SRC-QWEN | [官方 Blog 第 6 页](https://qwenlm.github.io/page/6/)08-29 至 09-19、[Qwen2-VL 主干](https://github.com/QwenLM/Qwen3-VL/commits/main/?since=2024-09-04&until=2024-09-05)及 [qwen-vl-utils PyPI](https://pypi.org/pypi/qwen-vl-utils/json)，核两处依赖清单 `vq`→`av` 和无当天上传。 | 已检查 | 仓库切片到主干和具名文件，API 403 不当零命中。 |
| SRC-DEEPSEEK | [V2.5 新闻](https://api-docs.deepseek.com/news/news0905/)、[官方模型工件](https://huggingface.co/deepseek-ai/DeepSeek-V2.5)及[精确发布配置](https://huggingface.co/deepseek-ai/DeepSeek-V2.5/resolve/a05fd5f7de7b873944d01cb0270caedd53e07570/config.json)。 | 已检查 | 训练和合并实现未披露。 |
| SRC-MOONSHOT | [原平台日志](https://platform.kimi.com/blog/posts/changelog)08-28～09-30、[平台 Blog](https://platform.kimi.com/blog)09-02 后的可见项；核当月联网搜索变化。 | 受阻 | `$web_search` 只有月份，既有验证码停点不再请求。 |
| SRC-TENCENT-HUNYUAN | 按用户全源暂停，未向原入口或同身份发送请求。 | 受阻 | 用户明确恢复后、原入口可读时才定点重开。 |
| SRC-ZAI | [Research 第 2 页](https://www.zhipuai.cn/zh/research?page=2)止于 2025，[GLM-4 #542 原 PR](https://github.com/zai-org/GLM-4/pull/542)、[精确数据变更](https://github.com/zai-org/GLM-4/commit/06bf1bb754cb0c716c1d9e000c86d9dde3452435)和 [CogVideo 主干](https://github.com/zai-org/CogVideo/commits/main/?since=2024-09-04&until=2024-09-05)在家族窗口内核查。 | 受阻 | 具名变更已判断，缺 2024 完整技术日档。 |
| SRC-BYTEDANCE-SEED | [2024 论文原入口](https://seed.bytedance.com/en/public_papers)的 UI API 页标 0/20/40/60，论文返回 19/18/10/0，Blog 2/0/0。09-03 条目和 09-13 Seed-Music 夹窗，当前可读记录无新结论。 | 受阻 | 论文 47/52，博客 2/31，返回范围不足以恢复目标日。 |
| SRC-BAIDU-ERNIE | [技术博客](https://ernie.baidu.com/blog/zh/)可见现代截面及 [ERNIE 原仓发布](https://github.com/PaddlePaddle/ERNIE/releases)的 1.x 旧版。 | 受阻 | 当窗旧日档或具名研究正文不可得。 |
| SRC-XIAOMI-MIMO | [项目组织](https://api.github.com/orgs/XiaomiMiMo)在 2025 年建立。 | 不适用 | 项目起始晚于本窗。 |
| SRC-MINIMAX | [Video-01 原发布](https://www.minimax.io/news/video-01)标 08-31。[英语](https://www.minimax.io/api/news?page=9&locale=en)与[中文](https://www.minimax.cn/api/news?page=9&locale=zh) p9–10 止于 2025-02 和 2024-10，另定点查同期产品进入 09-05 的线索。 | 受阻 | 09-05 开放访问无同期正式接口/站点原件。 |
| SRC-ARXIV | [同期完整原榜和日期依据](../_sources/daily-20240906/SOURCE_EVIDENCE.md#原榜)，三栏 319／50／245。定向核了模型、训练、推理、生成与工具层的候选及关键修订；跨类别合并到原版身份。 | 已检查 | New #36 的早稿公开日由会议行隔离。 |
| SRC-OPENREVIEW | [COLM 官方录用目录](https://2024.colmweb.org/AcceptedPapers.html)触发核 New #36 的早期正文日期。记录 `Ukf4301hXm` 的公开页面进入环境验证，立即停。 | 受阻 | 当前原榜证实 arXiv 公告事件，会议早稿身份或独立发布日没有锁定。 |
| 表外：[Yi-Coder](https://github.com/01-ai/Yi-Coder) | 作者原仓 News 记 09-05，署名技术文 [DevRel 博客](https://huggingface.co/blog/lorinma/yi-coder)的原始发布字段为北京时间 09-04 20:46。 | 受阻 | 需锁定 09-05 单独开放工件与先前技术正文的差额。 |
| 表外：[Interspeech 2024](https://www.isca-archive.org/interspeech_2024/kaneko24_interspeech.html) | 按 arXiv New #41 定点查当期正式日程和 [NTT 09-02 公告](https://group.ntt/en/topics/2024/09/02/interspeech2024.html)。 | 已检查 | 09-02 同核已在会议公布。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [DeepSeek-V2.5 模型与 API 发布](https://api-docs.deepseek.com/news/news0905/) | 2024-09-05 | 原 Chat 和 Coder 入口统一到 V2.5，调用者需管理模型语义变化与各旧接口协议。1 + 2 + 1 = 4 | 已关闭 | 仅报告 |
| [TSO 的分批迭代偏好训练](https://arxiv.org/html/2409.02118v1) | 2024-09-05 | 跨模型版本和规模构造候选，再以人类与模型反馈分别纠正样本，更新参考模型和已用偏好数据的人口。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [CoRA 共享 LoRA 基底](https://arxiv.org/html/2409.02119v1) | 2024-09-05 | 堆叠多个任务适配的 Llama2-13B 版本的 Q/K/V 投影后，从共同空间取 B，再分别比较固定 B 训练 A 和把 B 当可训练初始化。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Tool2Vec 与两阶段工具检索](https://arxiv.org/html/2409.02141v1) | 2024-09-05 | 用每项工具的用途查询代替纯规格文本构造检索表示，并比较分阶段重排和多标签选取。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [MMLU-Pro+ 多正确选项评估](https://arxiv.org/html/2409.02257v1) | 2024-09-05 | 把多个真实正确项与捷径错项加入同一协议，分别测找出完整正确集合和被设计错项吸引的频率。 2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [NUDGE 的索引向量适配](https://arxiv.org/html/2409.02343v1) | 2024-09-05 | 把适配参数从共享编码器移到索引记录本身，以约束的逐记录扰动提高原查询的近邻排序。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [DIVA 的歧义检索分流](https://arxiv.org/html/2409.02361v1) | 2024-09-05 | 让多样化召回先覆盖解释，再按验证结果在已召回段落和仅用内部知识之间切换。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [扩散局部编辑的低维 Jacobian](https://arxiv.org/html/2409.02374v1) | 2024-09-05 | 以受限噪声区间中后验均值预测器的局部导数选择编辑方向，比较训练适配与直接读取几何方向。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [工具辅助数学的轨迹级偏好](https://arxiv.org/html/2409.02392v1) | 2024-09-05 | 用每条良性数学任务的多轮轨迹和执行反馈配对，比逐轮偏好更直接约束最终行为。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [按并行维度选择通信压缩](https://arxiv.org/html/2409.02423v1) | 2024-09-05 | 梯度、激活、参数和状态可分别承受不同压缩误差，避免以同一有损配置修改整个训练通信计划。 2 + 3 + 2 = 7 | 深入完成 | 已有覆盖 `TRAIN-DISTRIBUTED-TRAINING` [Ch36](../../../../books/part-04-training-system/36-distributed-training.md#分布式训练必须保持哪些不变量) |
| [扩散学习低维分布的子空间分析](https://arxiv.org/html/2409.02426v1) | 2024-09-05 | 把训练点复现与底层分布学习分开，并在低维结构假设下检验去噪表示如何产生子空间聚类。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [RouterRetriever 的域专用向量空间](https://arxiv.org/html/2409.02685v1) | 2024-09-05 | 按查询选一个域专用 embedding expert，以无同域专家切片、不同路由和通用专家作对照。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [LLM embedding 的 pooling 与注意力对照](https://arxiv.org/html/2409.02727v1) | 2024-09-05 | 在相同底座、数据和训练设置下横切 pooling 与因果／双向 attention，分别测各下游任务改变方向。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [MMMU-Pro 的视觉评估控制](https://arxiv.org/html/2409.02813v1) | 2024-09-05 | 过滤文本即可答的题、扩展候选并引入视觉输入载体，分别针对猜测、文本捷径及图文联合读取。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Obsidian 的安全推理映射评估](https://arxiv.org/html/2409.02817v1) | 2024-09-05 | 先用轻量解析建模筛搜索空间，再用周期仿真辨认保护数据面引入的性能瓶颈。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [LongLLaVA 的混合长图序列](https://arxiv.org/html/2409.02889v1) | 2024-09-05 | 用 Mamba 和 Attention 联合承载多图上下文，并用包含时空联系的训练数据比较更多图的质量与资源。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [LongCite 的句级引文训练](https://arxiv.org/html/2409.02897v1) | 2024-09-05 | 先把引用候选定位到段，再把依据定位到句，训练一次回答同时输出可核引用。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Masked Diffusion 的采样数值问题](https://arxiv.org/html/2409.02908v1) | 2024-09-05 | 在 absorbing-mask 条件下用 first hitting 分离揭示位置与 token 抽样，并检验 RNG 尾部截断怎样改变质量指标。 3 + 2 + 2 = 7 | 深入完成 | 整合 `MODEL-SAMPLING` [Ch20](../../../../books/part-02-model/20-sampling.md#保持分布不变也可以改变-logits-的物化边界) |
| [BEST-RQ 的线性混合器成本对照](https://arxiv.org/html/2409.02596v1) | 2024-09-05 | 把 masked speech 编码器中 mixer 的长度开销与固定语音量化目标比较，同一复杂度类别仍有实现和语音场景的实测反例。 2 + 2 + 2 = 6 | 标准完成 | 仅报告：只支持 BEST-RQ 的受测配置与语音任务。 |
| [Hyft：较长向量的 FPGA softmax 成本](https://arxiv.org/html/2311.13290v2) | 2024-09-05 | 加入原 8 元输入之外的长向量实现和各硬件子模块能量账。重要修订，前版 2311.13290v1，不重复评分。 | 深入完成 | 仅报告：只采用单算子配置，现有 softmax 算术机理无需改写。 |
| [Self-InCorrect：同题配对检验与评分协议](https://arxiv.org/html/2404.04298v2) | 2024-09-05 | 显式增加同题生成和选优的配对显著性检验，补逐候选与提示变化控制。重要修订，前版 2404.04298v1，不重复评分。 | 深入完成 | 仅报告：评分结果依任务、候选集和评价器，方法只支持该测量。 |
| [OpenVLA：阻塞控制消解精度和时序混杂](https://arxiv.org/html/2406.09246v2) | 2024-09-05 | 用完成一个动作后再预测的对照，分开量化行为与控制延迟；另增加仿真证据。重要修订，前版 2406.09246v1，不重复评分。 | 深入完成 | 仅报告：仅采用当前硬件、控制协议及动作集合的量化诊断。 |
| [EDIS：扩散能量修正的后验基准](https://arxiv.org/html/2407.12448v2) | 2024-09-05 | 纠正 Theorem 3.2 能量期望所用的条件分布。重要修订，前版 2407.12448v1，不重复评分。 | 深入完成 | 仅报告：只采用公式纠错，算法和实验未被本版重做。 |
| [APO：偏好方法的按题源分层数值修订](https://arxiv.org/html/2408.06266v4) | 2024-09-05 | 更正 MixEval-Hard 的 on-policy Judge 条件成绩。重要修订，前版 2408.06266v3，不重复评分。 | 深入完成 | 仅报告：只作该实验表的版本纠错。 |
| [LogicGame：跨语言汇总的表格纠正](https://arxiv.org/html/2408.15778v2) | 2024-09-05 | 更正 Table 2 汇总，对中英文 AP-Acc 报算术平均。重要修订，前版 2408.15778v1，不重复评分。 | 深入完成 | 仅报告：只采用新版评价口径，保留原任务和集合边界。 |
| [视频扩散时序 SSM 的扩域对照](https://arxiv.org/html/2403.07711v4) | 2024-09-05 | 原时序替换比较增加同 256 帧的 maze 与驾驶仿真切片及模型尺寸控制。重要修订，前版 2403.07711v3，不重复评分。 | 深入完成 | 仅报告：新实验限原扩散主干、分辨率和合成环境。 |
| [持续预训练的数据迁移与优化器状态](https://arxiv.org/html/2403.08763v4) | 2024-09-05 | 补同起点的保留与重置优化器状态对照，暴露早期轨迹和最终 loss 的区别。重要修订，前版 2403.08763v3，不重复评分。 | 深入完成 | 仅报告：单尺度与连续训练设定的消融，不改书中 checkpoint 语义。 |
| [LLMGuardrail 与既有对齐法的防御评估](https://arxiv.org/html/2405.04160v2) | 2024-09-05 | 在原集内、域外协议下增加与既有对齐模型的比较。重要修订，前版 2405.04160v1，不重复评分。 | 深入完成 | 仅报告：采用防御性对照和适用范围。 |

## 4. 证据与知识整合

### [DeepSeek-V2.5 模型与 API 发布](https://api-docs.deepseek.com/news/news0905/)

官方公告及权重工件相互定位发布版本。Web、`deepseek-chat`、`deepseek-coder` 指向 V2.5，公告保留 Function Calling、FIM、JSON output 的可访问性。接口可继续调用和输出语义恒等是不同的验收。公告提示部分情形可能退步，公布的 benchmark 和内部评审未提供足以将变化归到某种权重混合或后训练设计的控制。提交日期明确的原配置保留 V2 架构入口，不能从结果倒推出隐含训练配方。将此变更作为局部版本事实留在报告。

### [TSO 的分批迭代偏好训练](https://arxiv.org/html/2409.02118v1)

[原榜 New #5](https://web.archive.org/web/20240905150042id_/https://arxiv.org/list/cs/new#item5)。§3 的模型矩阵增加回答差异，§3.2 另引入已有人工偏好和学习型评审，§3.3 在不同 mini-batch 更新参考与偏好损失。§4.3 的消融把模型矩阵、反馈与裁剪部分分开，原所测对齐和评审偏差仍随底座与任务改变。无须训练独立 reward model 不意味着没有评审模型或反馈成本。有限配方结果不改变现有 DPO 的偏好来源与参考模型契约。

### [CoRA 共享 LoRA 基底](https://arxiv.org/html/2409.02119v1)

[原榜 New #6](https://web.archive.org/web/20240905150042id_/https://arxiv.org/list/cs/new#item6)。作者方法及消融区别减少可训练参数和改变初始化，固定分支只能在该基底内更新。参数减半不能替代同规模吞吐和显存对照，初始化收益也依赖底座、任务、秩和 tokenizer。受测任务不足以验证跨底座存在统一可迁移子空间，只保留该任务分支。

### [Tool2Vec 与两阶段工具检索](https://arxiv.org/html/2409.02141v1)

[原榜 New #21](https://web.archive.org/web/20240905150042id_/https://arxiv.org/list/cs/new#item21)。ToolBank 的合成使用查询用于训练轻量编码器。Tool2Vec、ToolRefiner 和多标签方法分别改变读入表示、检索阶段或排序目标。作者原 Recall@K 对照衡量候选覆盖，不给参数合法、调用成功或授权保证。继续绑定工具描述与用途数据生成分布和额外重排费用。

### [MMLU-Pro+ 多正确选项评估](https://arxiv.org/html/2409.02257v1)

[原榜 New #46](https://web.archive.org/web/20240905150042id_/https://arxiv.org/list/cs/new#item46)。正稿方法和实验把 pair identification、shortcut selection 与普通准确率分别定义。响应长度、输出格式、猜测概率及题库改写也会影响结果，频数不能直接归给潜在推理或施测前训练污染。作为测量人口变更记录，原 MMLU-Pro 排名不迁移。

### [NUDGE 的索引向量适配](https://arxiv.org/html/2409.02343v1)

[原榜 New #77](https://web.archive.org/web/20240905150042id_/https://arxiv.org/list/cs/new#item77)。§方法区分非参数向量优化与 encoder/adaptor 训练，近邻条件下总体问题与可高效求的受限目标不同。原文本与图像数据比较检索 NDCG，不给问答或新文档自动泛化。索引重建、写放大、漂移和跨版本删除必须计入，额外部署模型少不表示完整成本归零。

### [DIVA 的歧义检索分流](https://arxiv.org/html/2409.02361v1)

[原榜 New #84](https://web.archive.org/web/20240905150042id_/https://arxiv.org/list/cs/new#item84)。§3.3 Eq. 7 用 `Useful` 或 `PartialUseful` 的已召回段落生成，`Useless` 时只用模型内部知识。这里没有在判定后额外检索。GPT-4/ASQA 对照区分答全程度、延迟和调用费用。质量标签仍依赖评审和题库，不能作为真实用户意图或事实的独立证据。

### [扩散局部编辑的低维 Jacobian](https://arxiv.org/html/2409.02374v1)

[原榜 New #91](https://web.archive.org/web/20240905150042id_/https://arxiv.org/list/cs/new#item91)。原理论以低秩高斯混合近似为条件。局部线性与 Jacobian 奇异向量的解释随噪声和样本变化，作者代入图像及文本条件实例得到受限编辑，不将方向迁移当全局线性或身份保持证书。求方向和后段去噪仍有成本。

### [工具辅助数学的轨迹级偏好](https://arxiv.org/html/2409.02392v1)

[原榜 New #104](https://web.archive.org/web/20240905150042id_/https://arxiv.org/list/cs/new#item104)。v1 §方法将同题正负轨迹交给 multi-turn DPO/KTO，并区分代码解释器的状态反馈与最终答对。GSM8K/MATH 只测受限的算术/数学任务，两个 Gemma 尺度和加注数据的影响不能完全分到某一步。工具调用可执行、解答可靠与获准使用仍是独立门。

### [按并行维度选择通信压缩](https://arxiv.org/html/2409.02423v1)

[原榜 New #117](https://web.archive.org/web/20240905150042id_/https://arxiv.org/list/cs/new#item117)。§§II–IV 区分 DP 梯度规约、TP/PP 的模型部分与 ZeRO 状态广播。MZHybrid 对模型并行用无损分支、对指定的 DP 路径用有损 ZFP，ZHybrid 又分两种有损强度。作者 192 V100 上 GPT-NeoX-20B 的统一压缩改善速度但令 loss 偏离，分配后才支持该规模、链路和训练阶段的局部收益。原 GPU/MPI 组件和与 NCCL 不同的栈、精度和运行长度不能外推。Ch36 的同步不变量要求有损路径独立声明误差与恢复条件，原文在 context-parallel 的 activation 重建、梯度链路原聚合以及优化器状态 update error 分开落实。MZHybrid 与 ZHybrid 的具体配置和受测 loss 留在本文，Books 不采用任何普适精度阈值。

### [扩散学习低维分布的子空间分析](https://arxiv.org/html/2409.02426v1)

[原榜 New #120](https://web.archive.org/web/20240905150042id_/https://arxiv.org/list/cs/new#item120)。v1 理论及数值实验从低维结构和合成设定出发，比较学习去噪器恢复分布和训练样本覆盖的条件。离开混合模型、维度及噪声设定，有限图像验证不能给任意扩散模型的记忆隐私或生成分布保证。只取受限假设、保原实验人口。

### [RouterRetriever 的域专用向量空间](https://arxiv.org/html/2409.02685v1)

[原榜 New #229](https://web.archive.org/web/20240905150042id_/https://arxiv.org/list/cs/new#item229)。方法离线建立域专家与 pilot 向量，再按查询的平均 pilot 相似度选专家。BEIR 无同域专家切片和通用 MS MARCO 专家是不同对照，论文未设独立的 OOD 识别开关。要求 query 与所在文档空间同版，重新添加专家仍需建立对应索引和回归，不能把召回分数等同回答质量或零扩展成本。

### [LLM embedding 的 pooling 与注意力对照](https://arxiv.org/html/2409.02727v1)

[原榜 New #249](https://web.archive.org/web/20240905150042id_/https://arxiv.org/list/cs/new#item249)。v1 的多层可训练 pooling、末 token pooling、causal 与 bidirectional 的对照把训练配置固定。相似度和信息检索有受测增益，分类或聚类未稳定显著超对应简单配置。改变的是表示消费者与评测维度，不以组合结果代证任意场景或索引代价。

### [MMMU-Pro 的视觉评估控制](https://arxiv.org/html/2409.02813v1)

[原榜 New #272](https://web.archive.org/web/20240905150042id_/https://arxiv.org/list/cs/new#item272)。v1 构造和原榜与项目共同定位。目标论文报告多环节叠加后分数下降，不能将总量归到 OCR 或某一项干预。CoT 和显式 OCR 只是所测模型与 prompt 的干预，数据集现存版本可能更新，比较需锁初版题型、候选和输入模态。

### [Obsidian 的安全推理映射评估](https://arxiv.org/html/2409.02817v1)

[原榜 New #273](https://web.archive.org/web/20240905150042id_/https://arxiv.org/list/cs/new#item273)。v1 区分安全 accelerator baseline、解析筛选与周期级 profile 的角色，报告的是受测云和边缘配置的模型结果。仿真中的延迟与能耗不能替代硅验证，也不构成新的安全机制或安全保证。只采用防御性性能比较，未采用攻击路径。

### [LongLLaVA 的混合长图序列](https://arxiv.org/html/2409.02889v1)

[原榜 New #306](https://web.archive.org/web/20240905150042id_/https://arxiv.org/list/cs/new#item306)。v1 的模型结构、数据组合与渐进训练同时变化，各自作用以对应消融为界。Figure 1 的 80GB INT8 容量测量为 933 图，Figure 7 的 Video-NIAH 使用单 A800 80GB。两者的图数、任务精度及载荷不同。要分别报告分辨率、序列分布、吞吐与质量。

### [LongCite 的句级引文训练](https://arxiv.org/html/2409.02897v1)

[原榜 New #307](https://web.archive.org/web/20240905150042id_/https://arxiv.org/list/cs/new#item307)。CoF 利用作者模型生成问答和精确引用，LongBench-Cite 的自动评价区分回答与引文。句级命中可便于核验，回答事实性、引用支持充分性、模型自动判分和 128K 容量是不同变量。附加候选生成、数据制备和引用消费方的代价需分别计入；模型引用输出不具独立证据权限。

### [Masked Diffusion 的采样数值问题](https://arxiv.org/html/2409.02908v1)

[原榜 New #311](https://web.archive.org/web/20240905150042id_/https://arxiv.org/list/cs/new#item311)。§§3–4 的时间无关论证绑定原 mask 族，FHS 保特定连续过程的转移，有限步合并另需核。§5.2 Table 2 给出 FP32、FP64 与 FP64 手工截断上尾的同模型对照，截断同时降低生成熵和作者 Gen PPL，后者不证明语言质量。§5.3 的理想右截断分布给出高概率类别的偏向，不能把任意有限 RNG 恰等价为改同一个温度。Ch24 的 first-hitting 思路已有覆盖；Ch20 新写 RNG 尾部及对照口径，并实际独立写后复核。

### [BEST-RQ 的线性混合器成本对照](https://arxiv.org/html/2409.02596v1)

[原榜 New #190](https://web.archive.org/web/20240905150042id_/https://arxiv.org/list/cs/new#item190)。§3 保同一随机投影量化器与掩码目标，更换 mixer。Figure 1 的受测随机输入是 batch 6、10–80 秒，仅测前向的时间和峰值内存。§5 Table 1 的训练 GPU-hours 用 V100 32GB 前五个 epoch 外推，不能称完整实测。Tables 1–2 的 LibriSpeech/CommonVoice 和模型尺寸切片显示不同 mixer 的资源收益和 WER 排序可变，且大型 HyperMixing/Mamba 有成本反例。该证据与 LLM 在线自回归和其他长序列机制分开。

### [Hyft：较长向量的 FPGA softmax 成本](https://arxiv.org/html/2311.13290v2)

[原榜 Replacement #417](https://web.archive.org/web/20240905150042id_/https://arxiv.org/list/cs/new#item417)，[前版 2311.13290v1](https://arxiv.org/html/2311.13290v1)。§4.2 Table 3、Figure 5 在原 8 元输入以外加入 Hyft 128 元输入，Xilinx FP16 和 FP32 比较受 FPGA 容量限制而分别用 64/32。指数及除法/乘法单元和 max/加法树随长度的能量贡献不同；不能把跨输入长度的时延或估算的 BigBird 总收益当做同设置的端到端实测。旧版 GLUE/SQuAD 精度不重计。

### [Self-InCorrect：同题配对检验与评分协议](https://arxiv.org/html/2404.04298v2)

[原榜 Replacement #449](https://web.archive.org/web/20240905150042id_/https://arxiv.org/list/cs/new#item449)，[前版 2404.04298v1](https://arxiv.org/html/2404.04298v1)。v1 已有自我打分局限、简化错误候选、自我改写的长度混杂与约 54% 偏好。v2 §4 与 Appendix G 明确用单侧 McNemar 检验配对的二值题，公开原假设和计算口径；其他有序得分采用不同检验。Appendices D–E 给分别评分与提示变体对照，§5.3 Table 5 量化若干任务的偏好和失效场景。保留同模型辨别与反馈改写、二值标签与主观打分的角色差异，也不能由不显著推定两者等价。

### [OpenVLA：阻塞控制消解精度和时序混杂](https://arxiv.org/html/2406.09246v2)

[原榜 Replacement #482](https://web.archive.org/web/20240905150042id_/https://arxiv.org/list/cs/new#item482)，[前版 2406.09246v1](https://arxiv.org/html/2406.09246v1)。v1 §5.3 已有 bfloat16、8-bit 和 4-bit 的动作效果对照。v2 Appendix D.4 Table 11 将动作执行完成设为下一次预测的前置条件，8-bit 不再呈原设定中最低的成功率；两表绑定异步与阻塞协议及受测 WidowX 任务。精度可能改变推理延迟，再改变控制执行，这里只保留需要控时序的诊断。Appendix E Table 12 是另一个 LIBERO 仿真实验，四套任务、作者固定观测与训练口径。Ch26 分开讨论执行时序、实际量化内核和闭环质量，此处保存实验差额。

### [EDIS：扩散能量修正的后验基准](https://arxiv.org/html/2407.12448v2)

[原榜 Replacement #499](https://web.archive.org/web/20240905150042id_/https://arxiv.org/list/cs/new#item499)，[前版 2407.12448v1](https://arxiv.org/html/2407.12448v1)。§3.3 在原版的导数前提不变时把能量期望由目标扰动后验 q 改为底座扰动后验 p。由目标在起点为底座的指数重加权，对同一前向核作边缘化，能量因子应以底座条件后验取期望。若改从目标后验取同一因子，就会重复带入权重。未发现该更正在实现或运行中有独立新证据；不由此推断实验增益。

### [APO：偏好方法的按题源分层数值修订](https://arxiv.org/html/2408.06266v4)

[原榜 Replacement #517](https://web.archive.org/web/20240905150042id_/https://arxiv.org/list/cs/new#item517)，[前版 2408.06266v3](https://arxiv.org/html/2408.06266v3)。Appendix B Table 4 的 on-policy Judge 列整体由 45.45 变 46.10，子集有相反方向，如 TriviaQA 升而其他来源下降。题源子集少时个别例权重大；版本正文未给出足以归因的重跑说明。训练目标和旧数据控制不重计，现有 Books 对所述目标的判断不依赖此修订前的数值。

### [LogicGame：跨语言汇总的表格纠正](https://arxiv.org/html/2408.15778v2)

[原榜 Replacement #537](https://web.archive.org/web/20240905150042id_/https://arxiv.org/list/cs/new#item537)，[前版 2408.15778v1](https://arxiv.org/html/2408.15778v1)。Replace #537 对应 v2，当前 v4 或 09-06 的 v3 不替代。精确 v2 Table 2 新图题写中英文 AP-Acc 的算术平均，正文中执行/计划和模型对照随值改变；Appendix 仍分别给语言结果。汇总权重由两语言定义、不是跨语言合并的逐样本准确率，也无证据将这一差异归到模型新训练。

### [视频扩散时序 SSM 的扩域对照](https://arxiv.org/html/2403.07711v4)

[Replacement #437](https://web.archive.org/web/20240905150042id_/https://arxiv.org/list/cs/new#item437)。[v3](https://arxiv.org/html/2403.07711v3) 已有双向 SSM、MineRL/UCF101 及注意力对照。v4 §§5.1–5.3 Figures 3–4、Tables 2–4 增加 GQN-Mazes 和 CARLA Town01，以 256 帧及作者设置比较显存、FVD 与时延。v4 的视频固定为 32×32，作者按数据集及模型尺寸分别报告。MineRL 使用合并的 1,186 段训练/测试视频，FVD 也在该源分布上计算，不能把不同列差异归到单一模块，也不证闭环控制、一般动作物理或任意扩散主干。只留验证过的版本扩域。

### [持续预训练的数据迁移与优化器状态](https://arxiv.org/html/2403.08763v4)

[Replacement #438](https://web.archive.org/web/20240905150042id_/https://arxiv.org/list/cs/new#item438)。[v3](https://arxiv.org/html/2403.08763v3) 已有 replay、学习率重热/衰减以及 TIES 对照。v4 Appendix A.4/Figure 13 新比较保留或清空原优化器状态，同从 Pile 300B 训练的 405M checkpoint 开始，转到 SlimPajama 前 40B，使用原定 300B 的学习率曲线。前段曲线不同，观察到终点验证损失相近。它支持配置受限的训练重启选择，不授任意完整续训轨迹等价，也不替代原优化器状态作为精确恢复的一环。

### [LLMGuardrail 与既有对齐法的防御评估](https://arxiv.org/html/2405.04160v2)

[Replacement #464](https://web.archive.org/web/20240905150042id_/https://arxiv.org/list/cs/new#item464)。[v1](https://arxiv.org/html/2405.04160v1) 已有守方干预、域外 ToxiGen 和参数敏感性。v2 §5.9 Tables 6–7 加入 SFT、DPO、PPO 对齐模型的作者对照，本报告采用真实性和毒性防御测试的分项。评分取决于任务标签、分割、底座和阈值，不能由表格确认普遍因果或获得独立安全保证。

## 5. 缺口与下一步

**本窗终态保留项。** 下列材料不用于正面证据、Books 或无遗漏断言。

- Google Research、FAIR、智谱与百度文心缺历史原始日档；Seed 的论文及博客显示与实际响应条数不一致。接受机构同期可解析目录、原作者具名工件或有目标日的可核版本，只重开 §2 对应来源。
- Kimi `$web_search` 只有 09 月字段，既有同身份页面环境验证已停。只以同期原始日历、直接公告或可确认的 API 版本定位首公开日；现有月字段不采用。
- MiniMax 的 08-31 整体 Video-01 发布可确认，09-05 公开产品传述缺当期渠道、SDK 或版本材料。取得可读的同日官方访问页或发行工件再查独立接口边界。
- Yi-Coder [09-04 同期作者稿](https://web.archive.org/web/20240904152717id_/https://huggingface.co/blog/lorinma/yi-coder) 已包含技术结果及模型开放说明，现有 News 另记 09-05；09-05 有无独立开放渠道仍缺同期精确工件。若获得同期确刊的 09-05 权重放开、正式新渠道或精确版本公告，只重开交付事件。
- New #36 [作者 arXiv v1](https://arxiv.org/html/2409.02228v1) 的本日 arXiv 公告已证实，具名 COLM 同身份 `Ukf4301hXm` 环境验证已停止。需要未受挑战的授权同期公开正文及日字段，用来辨别已有关联版本是否早于 arXiv；未将其用于候选或 Books。
- 腾讯混元整源和既有停止的同身份按原约定保持停止，仅用户明确恢复且原入口正常可用后重开。

窗外归属只按具名线索移交。Yi-Coder 作者技术文的公开字段对应 09-04 BJT。DeepSeek-V2.5 tokenizer 的变更对象属下一窗口，在对应日报保留其公开版本待核。

## 6. 复核

复核者：`/root/weekly_org`（非作者）

结论：通过

直接解析原榜 614 条的 New / Cross / Replacement 三栏，核对 18 项 New 和 9 项 Replacement 的原榜锚点、精确版及日期依据，另核一项 DeepSeek 公开版本。逐项检查已采用命题的原方法、评价对照、费用、负例及 Books 处置，修正 CoRA 的基底来源、DIVA 的空证据分支、RouterRetriever 的域外对照、LongLLaVA 的设备及量化口径。九项修订均读受影响段与旧版差异，LLMGuardrail 的 v1 域外与敏感性结果和 v2 新对齐方法对照分别处理。Ch20 的 Gumbel 尾部段实盘对比前稿，核原论文 §5.2–5.3、原有上下两段及未改的暂存对象 `64ce3054cfe05929fd3d53887811e59459108693`。Ch36 的压缩前提与 Ch26 的闭环控制位置也实际回读。

核对 14 个每日来源及实际触发的 OpenReview、作者/会议定点入口。按机构首发、普通贡献排除、会议同核、纠错与安全信号检查 Ada、Yi-Coder、Qwen 依赖、GLM-4 样例、New #36/#41/#180、Zyda #478、HIRO #483、PEARL #528、否定盲点 #550 与已撤回 #553。#550 exact 两份 PDF 的 15 页内容和排版逐页对照，只有编辑标识及流程图 Query 线索发生改变。其余宽榜条目依登记主题筛选，未将全量课题或机构现代索引作当日正文。站点验证身份、用户全源暂停及各机构日档缺口依 §5 隔离。

V3、本地 Markdown 引用和 `git diff --check` 通过。
