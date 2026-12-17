# Daily Research — 2023-08-15

**规范：** V3
**窗口：** 2023-08-14 ～ 2023-08-14
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-16T15:39:57+08:00

## 1. 结论

已恢复 08-14 的 CS 原榜；13 个候选家族完成确版审阅和 Books 判断，关键排除由非作者核对。预训练侧验扩容当刻的函数保持、随机分组专家向稠密 FFN 的转换；部署侧分开预估费用、控制质量和运行代价。ICL 修订只收协方差 shift 的新对照。llama.cpp 保留语法接入及 Metal 错误传播的确版差额，不把局部 CUDA 补丁说成提速。Ch28、Ch21 两处窄差额已写入并通过独立写后复核。Qwen 次日主线修复不因窗内草案提前归档。历史来源恢复限制见 §5。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [RSS](https://openai.com/news/rss.xml) 1,470 个 pubDate 转北京；本窗无条目，相邻日期为 08-01、08-15、08-16、08-22 内的最近条目 | 已检查 | 限带日期的 RSS |
| SRC-ANTHROPIC | [研究目录近邻回放](https://web.archive.org/web/20230815154338id_/https://www.anthropic.com/research)有 22 张带日期的研究条目卡，首条 08-08、末条 2021-12-01；[08-15 SKT](https://www.anthropic.com/news/skt-partnership-announcement)在窗外 | 已检查 | 回放在北京 08-15，限可见的有日期条目，非 08-14 页面像素或全站覆盖证明 |
| SRC-GOOGLE-AI | [Google 月档](https://research.google/blog/2023/08/)与[末页](https://research.google/blog/2023/08/?page=2)、[DeepMind 出版第 9 页](https://deepmind.google/research/publications/page/9/)；月档从 08-15 到 08-09、DeepMind 刊目从 08-19 到 08-04；旧 Publications 精确 CDX 有效空 | 受阻 | 博客/已见出版切片不能替代当前未恢复的同期 Publications 或具名工件 |
| SRC-META-AI | [出版目录第 25 页](https://ai.meta.com/results/?content_types%5B0%5D=publication&page=25)；两条 08-14 为 [MH-SSM](https://arxiv.org/abs/2305.12498) 和 [MCAT](https://arxiv.org/abs/2307.12134)既有稿的会议目录事件，不重计首发 | 已检查 | 限实际返回的日期切片；再版若出现实质变化须定点重开 |
| SRC-QWEN | [主分支日切片](https://github.com/QwenLM/Qwen/commits/main/?since=2023-08-13T16%3A00%3A00Z&until=2023-08-14T16%3A00%3A00Z)窗内 2 个普通提交；[#184](https://github.com/QwenLM/Qwen/pull/184) 与 [#185](https://github.com/QwenLM/Qwen/pull/185) 确认窗内开 PR、窗外合入，已核两个 patch | 已检查 | #184 只增 CMMLU 测项；#185 标签末位改动未合入，零样本修复沿用 08-15 主线归属，不认结果重算 |
| SRC-DEEPSEEK | [DeepSeek-Coder 默认 main](https://github.com/deepseek-ai/DeepSeek-Coder/commits/main/?since=2023-08-13T16%3A00%3A00Z&until=2023-08-14T16%3A00%3A00Z)有效空、无续页；官网根精确 CDX 有效空，组织 REST 403 | 受阻 | 只限实际入口，需同期站点档或可定日具名工件 |
| SRC-MOONSHOT | [早期网站仓默认 master](https://github.com/MoonshotAI/moonshotai.github.io/commits/master/?since=2023-08-13T16%3A00%3A00Z&until=2023-08-14T16%3A00%3A00Z)有效空、无续页，官网旧根精确 CDX 有效空 | 受阻 | 分支不代当期部署或博客，需可定日的原站回放或具名作者原文 |
| SRC-TENCENT-HUNYUAN | 按用户要求暂停 | 受阻 | 不访问，不计零命中 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)现页可访问、精确历史 CDX 有效空；[ChatGLM2 默认 main](https://github.com/zai-org/ChatGLM2-6B/commits/main/?since=2023-08-13T16%3A00%3A00Z&until=2023-08-14T16%3A00%3A00Z)有效空、无续页 | 受阻 | 需同窗机构研究目录或具名发布原件 |
| SRC-BYTEDANCE-SEED | [2023 论文目录](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&count=20&page_token=0&order_desc=true)实取 11/11、无续页，窗跨 06-13 PolyVoice 与 08-28 MagicEdit 之间 | 受阻 | 同期技术博客未恢复；不能从目前论文档推断无发布 |
| SRC-BAIDU-ERNIE | [千帆变更记录](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj)仅作定位；[仓库默认 release/v1.5](https://github.com/PaddlePaddle/ERNIE/commits/release/v1.5/?since=2023-08-13T16%3A00%3A00Z&until=2023-08-14T16%3A00%3A00Z)有效空、无续页；官方技术博客精确 CDX 有效空 | 受阻 | 需技术博客／作者同期研究记录，产品日志和分支不代替研究覆盖 |
| SRC-XIAOMI-MIMO | [系列仓库](https://github.com/XiaomiMiMo/MiMo)首代发布史在 2025 | 不适用 | 不外推小米其他团队 |
| SRC-MINIMAX | [现行英文博客](https://www.minimax.io/blog)可读取，精确 CDX 有效空 | 受阻 | 缺同期博客切片或带日的 2023 具名研究原件 |
| SRC-ARXIV | [08-14 原榜](https://web.archive.org/web/20230814095054id_/https://arxiv.org/list/cs/new)三段均标 08-14，New 205／Cross 31／Replace 182 单页；按训练、推理、Agent、生成和评价查题摘和具名确版，Cross 相关题摘另有排除样本。 | 已检查 | 限 [本日筛选和次级排除](../_sources/daily-20230815/DISCOVERY.md#窄题摘与-cross-收口)，不等 418 篇全文或全站召回 |
| SRC-LLAMA-CPP | [主线日切片](https://github.com/ggml-org/llama.cpp/commits/master/?since=2023-08-13T16%3A00%3A00Z&until=2023-08-14T16%3A00%3A00Z)北京窗内 7 个；已核 5 个对应 release 时钟及受影响的当版补丁，见 [确版停止点](../_sources/daily-20230815/DISCOVERY.md#确版补查) | 已检查 | 只计一个家族；余项是兼容、签名、已有 NUMA 接线或 CUDA 局部重排，不报运行验证 |

[发现和本日恢复记录](../_sources/daily-20230815/DISCOVERY.md)

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Self-Alignment with Instruction Backtranslation](https://arxiv.org/html/2308.06259v1) | 2023-08-14 | 从人写回答反推指令已有前作；本窗新增迭代自筛对照，改变先扩量还是先设质量门的选择；2 + 2 + 2 = 6 | 标准完成 | 仅报告：`TRAIN-SFT` Ch29；只留该配对分布的迭代筛选结果，不用同源打分代独立质量审计 |
| [Composable Function-preserving Expansions for Transformer Architectures](https://arxiv.org/html/2308.06103v1) | 2023-08-14 | 扩大架构通常改变初始行为；六类变换在初始化约束下保持原函数，改变从头训练或按阶段扩张的选择；2 + 2 + 2 = 6 | 深入完成 | 整合：`TRAIN-PRETRAINING` [Ch28](../../../../books/part-04-training-system/28-pretraining.md#warmstart-是否节省训练取决于迁移后的-optimization-gap)已补注意力与 RMSNorm 两类分母，写后通过 |
| [BOLAA: Benchmarking and Orchestrating LLM-augmented Autonomous Agents](https://arxiv.org/html/2308.05960v1) | 2023-08-14 | 同基座比较单 Agent 与按动作专职，揭示动作分工收益依赖基座和任务；2 + 2 + 1 = 5 | 标准完成 | 仅报告：`AGENT-MULTI-AGENT` Ch82；同模型顺反例不改变单 Agent 对照和净协调费用判据 |
| [Fly-Swat or Cannon? Cost-Effective Language Model Choice via Meta-Modeling](https://arxiv.org/html/2308.06077v1) | 2023-08-14 | 在候选生成之前估计逐请求逐模型正确性与费用，离线批量分配和逐条贪心得到不同成本曲线；2 + 2 + 2 = 6 | 标准完成 | 仅报告：`INFER-SCHEDULING` Ch56；固定任务和 API 费率下的分配对照不改变线上计费、准入或校准 |
| [DatasetDM: Synthesizing Data with Perception Annotations Using Diffusion Models](https://arxiv.org/html/2308.06160v1) | 2023-08-14 | 以少量真标注训练独立读出器，从扩散中间量同时生成监督；跨域反侧改变是否用合成标注替换原数据的判断；2 + 2 + 2 = 6 | 标准完成 | 仅报告：`TRAIN-DATA` Ch27；在该类分割读出保留真实目标域反例，不把合成标签当成真值 |
| [Masked-Attention Diffusion Guidance](https://arxiv.org/html/2308.06027v1) | 2023-08-14 | 把布局掩码改成对 latent 的软注意力引导而非直接写 attention；在位置贴合、图像质量和步内成本之间取舍；2 + 2 + 2 = 6 | 标准完成 | 仅报告：`MULTIMODAL-GENERATIVE-PARADIGMS` Ch24；有限掩码对照，不改硬空间约束或实时预算 |
| [Experts Weights Averaging](https://arxiv.org/html/2308.06093v1) | 2023-08-14 | 随机均分 token 给训练分支，每步向其余专家的参数均值混合，部署导出一个稠密 FFN；2 + 2 + 2 = 6 | 深入完成 | 整合：`MODEL-MOE` [Ch21](../../../../books/part-02-model/21-moe.md#扩大容量时先决定稀疏单位与共享边界)已补仅训练期专家及导出边界，写后通过 |
| [DIG In: Evaluating Disparities in Image Generations](https://arxiv.org/html/2308.06198v1) | 2023-08-14 | 将对象/地区分层、参照总体和一致性尾部拆开，发现提示细化并不单调提高所有读数；2 + 1 + 2 = 5 | 标准完成 | 仅报告：`PLATFORM-EVALUATION-SYSTEM` Ch66；保留两参照集的方向变化，不把某地区图像语料当作地理真实性 |
| [Trained Transformers Learn Linear Models In-Context v2](https://arxiv.org/pdf/2306.09927v2) | 2023-08-14 | 重要修订：在旧线性 self-attention 结果外新增 GPT-2 结构的协方差 shift 对照及超训练上下文反侧；不重复评分 | 深入完成 | 仅报告：`MODEL-SELF-ATTENTION` Ch14，所变不只 attention，不能以实验替换线性证明或推任意 ICL |
| [DiffTPT: Diverse Data Augmentation with Diffusions](https://arxiv.org/html/2308.06038v1) | 2023-08-14 | 单请求条件产生候选视图，在 prompt 适配前分开筛生成视图与普通增广；2 + 2 + 2 = 6 | 标准完成 | 仅报告：`MULTIMODAL-REPRESENTATION` Ch23；逐样本生成和梯度费用不改变普通低延迟路径 |
| [Thinking Like an Expert: Multimodal Hypergraph-of-Thought](https://arxiv.org/html/2308.06207v1) | 2023-08-14 | 在有图监督问答中显式表示文本路径与视觉邻域，并验证不同交互分支；2 + 1 + 2 = 5 | 标准完成 | 仅报告：`MULTIMODAL-REPRESENTATION` Ch23；单基准组件证据不是已验证的推理轨迹 |
| [EMMS: Foundation Model is Efficient Multimodal Multitask Model Selector](https://arxiv.org/html/2308.06262v1) | 2023-08-14 | 将不同编码器的标签嵌入视作同一潜在标签向量的带噪观测，再以轻量回归预筛模型，独立微调排序作对照；2 + 2 + 2 = 6 | 标准完成 | 仅报告：`PLATFORM-EVALUATION-SYSTEM` Ch66；只缩预筛，不替目标池的微调、时钟和独立留出 |
| [llama.cpp 窗内发布修订](https://github.com/ggml-org/llama.cpp/releases/tag/master-5517d6e) | 2023-08-14 | 重要修订：受限 JSON Schema 接入现有服务 grammar，Metal 部分初始化失败由进程退出改成向调用边界返回错误；不重复评分 | 深入完成 | 仅报告：`MODEL-SAMPLING` Ch20 仍分语法与语义；运行时错误传播仅限此版本，未证 CPU 回退或清理全路径 |

## 4. 证据与知识整合

### [Self-Alignment with Instruction Backtranslation](https://arxiv.org/html/2308.06259v1)

原榜 #203。对照 [LongForm v1](https://arxiv.org/abs/2304.08460v1)，人写文本作回应、再用模型反推指令在四月已有；不采为本日的新机制。[v1 §§2.2–2.3、3.3、3.6](https://arxiv.org/html/2308.06259v1#S2.SS3) 中，网页回应给定，种子模型为候选对打分，续训模型下一轮再选。Figures 3/7 的未筛数据不因扩量自动提高作者的指令遵循读数，纯筛后数据也没有压过只扩真实种子数据。Table 7 的精确率/召回来自一名作者标记的 250 条开发例（20% 正例）；另用各选择器筛出的 100 条监督 LLaMA-7B，报告相对 text-davinci-003 的胜率。两种分母不是独立事实质量或全效益证明。Ch29「SFT 数据质量比格式整齐更难」已将筛选条件、训练人口、独立对照分开；本条保留这组反向配对的局部反例，生成、筛选和训练另计。

### [Composable Function-preserving Expansions for Transformer Architectures](https://arxiv.org/html/2308.06103v1)

原榜 #146。[v1 §3、Table 1、附录 A.1–A.6](https://arxiv.org/html/2308.06103v1#S3) 的六项分别是 FFN 内宽、head 数、每头 V 宽、每头 Q/K 宽、层间残差宽和层数。新增 FFN 单元、head 或 V 坐标在其输出读出侧置零；新增残差层把 Attention/MLP 输出置零以保持 identity。Q/K 扩宽不是只补零：新 K 坐标为零且旧 K 乘 `sqrt(k_new/k_old)`，抵消 scaled dot product 的新分母。残差扩宽要保持新坐标初值为零，且按该稿 RMSNorm（式中无 epsilon）将旧 gain 乘 `sqrt(h_old/h_new)`，不能直接套到含 epsilon、LayerNorm 或旋转位置编码的运行时。§4 明列已有 Transformer 扩宽及深度插入，不能重报 warmstart 思路；§5 把分阶段续训和总训费交未来实验。故只采用数学初始化条件，不承诺 bitwise 一致、optimizer state 连续或训练节省。

### [BOLAA: Benchmarking and Orchestrating LLM-augmented Autonomous Agents](https://arxiv.org/html/2308.05960v1)

原榜 #71。[v1 §§3.2、4.1–4.5 / Tables 1–3](https://arxiv.org/html/2308.05960v1#S3.SS2) 的 controller 先选动作角色，再让专职 Agent 生成该类动作；WebShop 分 search/click。同模型 GPT-3.5-turbo 行 BOLAA 平均属性重叠奖励 0.6567，胜过该行 PlanReAct 0.5483；Llama-2-13B 行却低于 PlanAct（0.3716 对 0.4892），哪怕检索召回较高（0.4078 对 0.3278）。召回命中不等购买匹配，HotPotQA 因动作难拆而未运行 BOLAA，不构成负结果或迁移证据。各架构的计划、思考和控制路径不同，未给同 token/调用数/墙钟的资源对照。Ch82「先建立单 Agent Baseline」「扩展 Agent 数量之前，先测量 Coordination Tax」保留，局部实验不改上线建议。

### [Fly-Swat or Cannon? Cost-Effective Language Model Choice via Meta-Modeling](https://arxiv.org/html/2308.06077v1)

原榜 New #132。[v1 §§3.2、4.1–4.2 / Tables 2–4、Figures 3–5](https://arxiv.org/html/2308.06077v1#S4.SS2) 用历史模型答案和任务评分训练 66M DistilBERT，输入为请求与候选模型身份；先算质量矩阵和估价，再在整批预算下用 ILP 或贪心分配，决策时尚不生成候选答案。四个 OpenAI 模型、14 个数据集上，按旧费率和历史平均输出长度估算，ILP 档达到约相同汇总准确率时仅用 text-davinci-002 费用的 37.21%，贪心为 88.57%。无模型分配的题目按错、估价为零；作者报告最强模型失败而弱模型能答的情形为 10.72%，另报 router 识别读数 0.68%；未交代后一数值的分母，不能读成 10.72% 内的条件识别率。§4.2 的分配求解不到一秒不含数分钟 router 评分，也不计离线取标签、重新校准、生成和排队。与 [Ch56 在线 Routing State](../../../../books/part-05-inference-system/56-inference-scheduling.md#calibration-是在线-routing-state) 分开，保留离线批量账本，不采生产节省率。

### [DatasetDM: Synthesizing Data with Perception Annotations Using Diffusion Models](https://arxiv.org/html/2308.06160v1)

原榜 New #169。[v1 §§3.2–3.5、4、Table 5、附录 Table 15](https://arxiv.org/html/2308.06160v1#S3.SS2) 用少量有真标注的实图做扩散反演，训练感知读出器，之后对合成图读取对应的分割／深度等标签；不能把输出当独立真值。与先前 DiffuMask 的注意图伪标注不同，这里用真实监督训练读出，而对照的真标签预算不相同。VOC 零样本 Table 5 的 seen mIoU 从 71.4 到 78.8、unseen 从 65.0 降到 60.5；Table 15 三类跨域切片在 VOC 测试从 69.5 到 73.6、在 Cityscapes 测试从 59.4 降到 52.4。少量实图指这个读出器的训练输入，不是免基座预训、免实图标注或全管线缩到 1%；反演、生成和下游训练均计费。Ch27 继续要求真留出、合成标签一致性与下游分别验收；不增加替换规则。

### [Masked-Attention Diffusion Guidance](https://arxiv.org/html/2308.06027v1)

原榜 New #108。[v1 §3、§4 / Tables 1–2](https://arxiv.org/html/2308.06027v1#S3.SS2) 从给定的区域/词映射构造软 loss，早期步骤反传到当前噪声 latent，再将更新后的 latent 交同一 U-Net 去噪；不同于把目标词 attention 直接换成常量。348 对选定 COCO caption-mask 上，用分割器读回的 mIoU 从直接替换的 0.330 提到 0.457，CLIP 特征 FID 从 21.8 变差到 24.9；引导强度 0.16 时两轴又退到 0.442 和 27.6，小区域仍失配。同 SD v2.0、50 步 DDIM、RTX A5000 的报告约 9 对 5 秒仅是作者设定，不会仅因不再训练而消除步内前反向。Ch24 对软条件、数值引导与验收分责不变。

### [Experts Weights Averaging](https://arxiv.org/html/2308.06093v1)

原榜 New #139。[v1 §3.2/Eqs. (4)–(7)、§§5–6 / Tables 1、2、5](https://arxiv.org/html/2308.06093v1#S3.SS2) 的均分假设是该层 token 数可整除专家数，每个 token 只经随机分到的 FFN；优化器更新后，各分支按所设的混合率向其余同层专家的均参靠拢，导出才对全部专家作参数平均，形成普通 FFN。训练期不学习语义 router，也不保证非线性 FFN 的参数均值等于专家函数的平均或原路由输出。Table 2 的 ViT-S CIFAR-100 为 72.61→74.33；Table 5 的保留 top-1 路由分支只前半程混合，作者指出全程会让权重趋同，不可并作同一导出方案。训练的额外权重、混合、调参及稠密导出后的真实回归均计费，Table 1 的局部同形延迟不承诺零训练开销。

### [DIG In: Evaluating Disparities in Image Generations](https://arxiv.org/html/2308.06198v1)

原榜 New #179。[v1 §§4–6 / Figures 2、6–8、11、附录 Fig. 15](https://arxiv.org/html/2308.06198v1#S4) 把生成样本落在真实图像特征支持内的 precision、覆盖真实图像的 coverage 及按对象的 CLIPScore 第 10 百分位分开。给生成器加地区词，CLIP 对照仍只读对象词，能看对象是否被地区提示挤掉；不是地区描述正确率。GeoDE 上非洲有关的结果不宜概括为加地区必改善，换 DollarStreet 参照可改善；国名提示替代地区词也因对象、模型而异。两真实参照的人口、特征提取器和提示模板须分别绑定，不能从指标归因审美训练、推真实地域分布或把单均分当作发布证据。Ch66 对参照分层和构念隔离的判据不改。

### [Trained Transformers Learn Linear Models In-Context v2](https://arxiv.org/pdf/2306.09927v2)

原榜 Replace #358。[v1](https://arxiv.org/pdf/2306.09927v1) 已有固定／随机协方差下的单层线性 self-attention 及 shift 限制；只收 [v2 §4.3 Figure 1、Appendix E](https://arxiv.org/pdf/2306.09927v2#page=16) 新增的 12 层 GPT-2 结构对照。在 20 维无噪线性回归中，训练与测试按固定单位协方差或对角随机矩阵分开；随机协方差训练能改善较大缩放，测试缩放 9 时仍未追上普通最小二乘，样例数越过所训长度会出现误差尖峰。GPT-2 还改变了 token 化和监督范围（整个上下文 vs 只末查询），不可归因为非线性本身；绝对位置编码是作者对尖峰的猜测，非本篇消融结论。不推自然语言 ICL、开放长上下文或新的训练配方。

### [DiffTPT: Diverse Data Augmentation with Diffusions](https://arxiv.org/html/2308.06038v1)

原榜 New #115。[v1 §§3.2–3.4、4.1/4.3 / Figures 4–6](https://arxiv.org/html/2308.06038v1#S4.SS3) 用单张测试图的 CLIP 编码条件化 Stable Diffusion-v2，并行使用普通 crop；生成分支对原图相似度筛选、普通增强用熵筛，再优化请求内 4 个 prompt token（Adam 4 步，报告用一张 V100）。设置为取 63 张合成图加原图和 64 个普通视图；两分支混比、筛选比例与视图数均有消融，约 64 视图后收益趋平，过宽的普通熵筛比例也退。低熵及相似度是筛选代理，不证明保真标签；未给与常规 TPT 等墙钟或服务吞吐的对照。Ch23「测试时适配必须声明可写对象与重置」规则不变，生成、筛选及每条梯度更新另计。

### [Thinking Like an Expert: Multimodal Hypergraph-of-Thought](https://arxiv.org/html/2308.06207v1)

原榜 New #185。[v1 §§3–4 / Table 2](https://arxiv.org/html/2308.06207v1#S4.SS5) 用图上三元组随机路径形成文本超边，再对视觉局部关系和文本表示作跨图读出；接受已有 ScienceQA 理由/答复监督的两阶段 T5 微调，不等部署时调用 GPT 做通用搜索。同一 T5-Base 组件去除对照，移除文本图后总体从 81.42 降至 79.32，移除跨图交互则总体小降到 80.92，却在无图切片从 85.09 升至 85.37。跨 GPT 各行并非同视觉输入或适配预算，去除组件也不隔离图 hop 数、信息量和参数。仅验证有限问题下额外关系读出，不证明学得真实图推理或开放视觉泛化。

### [EMMS: Foundation Model is Efficient Multimodal Multitask Model Selector](https://arxiv.org/html/2308.06262v1)

原榜 New #205。[v1 方法、App Tables 20–25](https://arxiv.org/html/2308.06262v1#S3) 将类别、文字或框等监督字段变成语义向量，并把不同编码器的读出建模为潜在标签的带噪观测，不是人为加噪；再以带权回归拟合每个冻结候选模型的读出能力。目标参照是明确模型池和微调网格的任务指标，并非泛化或线上任务成功；App Table 25 的 Cars 单 F-Label 切片中 EMMS(One) 的加权 Kendall 0.565 低于正常迭代 LogME 的 0.633，不能推广成每任务同时更快更准。Table 23 的标注嵌入另用 8 张 A100；预筛墙钟必须再计特征和标签制备，不能换算模型上线费。Ch66「相关性代理必须说明参照、候选集合与有效人口」保持，不用排序指标直接批准某 checkpoint。

### [llama.cpp 窗内发布修订](https://github.com/ggml-org/llama.cpp/releases/tag/master-5517d6e)

[#2588 的发布确版 converter](https://github.com/ggml-org/llama.cpp/blob/5517d6e69214cdead000a76983b9fe175c3f8329/examples/server/public/json-schema-to-grammar.mjs)把 enum、常量、部分 object/array 递归转成现有 grammar；object 逐一发出已声明属性，`required` 尚是 TODO，不等通用 JSON Schema 校验。[#2604](https://github.com/ggml-org/llama.cpp/pull/2604.patch)把同一 UI 默认从 null 改成空串，不新增约束能力。[#2573](https://github.com/ggml-org/llama.cpp/pull/2573.patch)只有三处 Metal 库读取/编译失败由 `exit(1)` 改 `NULL`，上层记录并释放外层 `ctx` 后向调用者返回失败；不称已跑完整故障、资源清理或 CPU fallback。两条确版路径同家族计一次；[#2596](https://github.com/ggml-org/llama.cpp/pull/2596.patch)为 CUDA 内核/launch 局部重排，无新的可比较速度对照。本条不扩成新的 grammar 算法、性能或运维保证。

## 5. 缺口与下一步

- **已写 Ch28：** [原段落](../../../../books/part-04-training-system/28-pretraining.md#warmstart-是否节省训练取决于迁移后的-optimization-gap)后来到两类缩放分母的条件性修正；读出等价仅限初始化、实数构造和原 mask/旧坐标。目录只保原 owner，不修改其他章。
- **已写 Ch21：** [容量段](../../../../books/part-02-model/21-moe.md#扩大容量时先决定稀疏单位与共享边界)补训练期混合与稠密导出；保留 top-1 的 Early EWA 只是不同分支，不代稠密产物。
- **本窗终态保留项：** §2 中受阻的历史源缺同窗目录、提交发布记录或具名作者稿；仅获得对应原件时定点重开 §2 和受影响判断，不把 403、邻批或空分支当作已经覆盖。混元持续暂停，只有用户解除后才重开。不用于正面证据、不进入 Books、不支持无遗漏断言。

## 6. 复核

复核者：Avicenna（非作者）

结论：通过

核对 13 个主表家族的确版、关键反侧及 Books 去向；更正 #132 的未披露分母和 #205 带噪观测的解释。抽核 4 条 New、6 条 Cross、Qwen 两个窗内草案和八条重要修订信号，仅 #358 有可采用差额。原榜 205/31/182；辅助查漏 518 唯一 DOI 中 170 个带目标分类，唯一未命中原榜的脑刺激术中信号检测按领域排除；不宣称逐篇复读或全网召回。两处 Books 均通过写前及实际写后复核：Ch21 区分训练时混入其余专家和导出时合并全部专家；Ch28 核准两类缩放方向，保留初始函数等价边界。V3 机械校验另行运行。
