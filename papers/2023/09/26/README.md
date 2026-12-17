# Daily Research — 2023-09-26

**规范：** V3
**窗口：** 2023-09-25 ～ 2023-09-25
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-16T16:04:20+08:00

## 1. 结论

独立验收 27 个具名家族的证据与处置：22 篇 arXiv v1、三条有当窗原榜的实质修订，以及 GPT-4V 与 Qwen 的公开事件。后五项分别核合成 QA 过滤、题目可答性、翻译词频与词表、逐轮解释及生成多样性。GPT-4V 只采发布与防御评估边界。cs.CV 三栏、cs.CL 的 25/46 同期局部原榜与 46 条 cs.CL 根登记是不同口径，不视为全 CS 榜。SPION、SAM 的实际书稿均已独立核过。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [作者 Research](https://openai.com/research/)的具名 [GPT-4V 系统卡](https://openai.com/index/gpt-4v-system-card/)和[同期产品公告](https://openai.com/index/chatgpt-can-now-see-hear-and-speak/)，News RSS 同日条目 | 已检查 | 仅采用安全的评估范围、评价角色与公开产品边界 |
| SRC-ANTHROPIC | [同期 Research 回放](https://web.archive.org/web/20230925092857id_/https://www.anthropic.com/research) 24 个唯一带日期条目，最新 08-08、无 09-25；另核 [09-25 Amazon 公告](https://www.anthropic.com/news/anthropic-amazon) | 已检查 | 只覆盖该 Research 快照和具名公告，不外推未入目录制品。公告只有合作计划，无当期技术验证 |
| SRC-GOOGLE-AI | [Research 09 月博客](https://research.google/blog/2023/09/)无 09-25；[DeepMind 第 9 页](https://deepmind.google/research/publications/page/9/)可见日期从 10-02 跨至 09-23；并入 V-PTR 作者稿，不重复计数 | 受阻 | 这两条可见目录已查；[Google Publications 同期回放](https://web.archive.org/web/20230925124839id_/https://research.google/pubs/)实为检索页外壳，未恢复带日期结果 |
| SRC-META-AI | [FAIR 出版入口](https://ai.meta.com/research/publications/)补核 CoVe 精确 v2；09-25 15:25:49Z 投稿发生在本窗内，但按规则最早公告在后窗。动态 ASR 为 Meta 共同作者稿，按 arXiv 家族只计一次 | 受阻 | 仅核具名稿及已有发布分支；缺机构同期日期目录 |
| SRC-QWEN | [作者 News 告示](https://github.com/QwenLM/Qwen#news-and-updates)、初版 Hub 工件与首批公开讨论 | 已检查 | 限本次公开分发家族；具体 benchmark 不随当前 README 倒填 |
| SRC-DEEPSEEK | [公开组织仓查询](https://api.github.com/search/repositories?q=org%3Adeepseek-ai+is%3Apublic+created%3A%3C2023-09-25T16%3A00%3A00Z&per_page=100)截至北京 09-25 为 0、无截断；09-24～27 的 [www](https://web.archive.org/cdx/search/cdx?url=www.deepseek.com%2F&matchType=exact&from=20230924&to=20230927&filter=statuscode%3A200&output=json)／[裸域](https://web.archive.org/cdx/search/cdx?url=deepseek.com%2F&matchType=exact&from=20230924&to=20230927&filter=statuscode%3A200&output=json)主页 exact CDX 均 HTTP 200 空数组 | 受阻 | 只排除这些当前可见仓索引和精确快照路径；缺同期研究目录或带日的原始制品，不推机构无发布、不挪日期 |
| SRC-MOONSHOT | [Platform Blog](https://platform.kimi.com/blog) exact CDX 无本窗指针；官方站点项目 master 有效、当窗提交分组为空 | 受阻 | 仅证当前可见项目分支；恢复同期技术原件才重新判断机构内容 |
| SRC-TENCENT-HUNYUAN | 按既有授权暂停，不访问 | 受阻 | 用户授权后才重开，不计零命中 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research) exact CDX 无本窗指针；ChatGLM2 main 有效、当窗提交分组为空 | 受阻 | 项目切片不代机构；须当窗 Research 或具名制品 |
| SRC-BYTEDANCE-SEED | [Public Papers](https://seed.bytedance.com/en/public_papers) 本窗重取 2023 年 EN 论文 API：11/11，无下一页，目录无 09-25；EN 博客 API 无条目 | 受阻 | 需要同期技术博客条目或带日期的作者原件，不能由 API 空值判断无发布 |
| SRC-BAIDU-ERNIE | [千帆历史更新](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj) 2023-09-25：搜索增强插件 API 新增原始请求信息选择 | 受阻 | 日志字段差额已核，未取得确版接口正文以判断是否改变审计义务；见 §5 |
| SRC-XIAOMI-MIMO | [MiMo 官方仓](https://github.com/XiaomiMiMo/MiMo#updates)的系列早期发布在 2025 | 不适用 | 限注册的 MiMo 系列 |
| SRC-MINIMAX | [Research/Blog](https://www.minimax.io/blog)当前入口与 09-24～26 exact CDX 空结果 | 受阻 | 需旧址可读快照、当窗中文作者稿或公开制品，非零命中 |
| SRC-ARXIV | [同期 cs.CV 原榜](https://web.archive.org/web/20230925162643id_/https://arxiv.org/list/cs.CV/new) 105 条单页，42 New／22 Cross／41 Replacement；[cs.CL recent 同日首 25/46](https://web.archive.org/web/20230925181239id_/https://arxiv.org/list/cs.CL/recent/) 定点核 #1/#9/#25；另核[同窗 cs.CL 标签的 46 条根登记及指定九项](../_sources/daily-20230926/DISCOVERY.md#cscl-根登记九条校准)，复用[主题检索、stat.ML 交集和具名定日](../_sources/daily-20230926/DISCOVERY.md#arxiv) | 受阻 | 已完成可恢复的主题切片；登记池不能补出 cs.CL 次页或修订，也不支撑全 CS 或其余学科覆盖 |
| 补检：[Hugging Face Papers](https://huggingface.co/api/daily_papers?date=2023-09-25) | 首屏 4、实际 [次页](https://huggingface.co/api/daily_papers?date=2023-09-25&p=1) 0 条且无下一页；2 条与既有家族归并、2 条回确版 v1 后新增 | 已检查 | 仅作发现，不用 HF 上榜日或摘要定版、定日或代全榜 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [GPT-4V 系统卡](https://openai.com/index/gpt-4v-system-card/) | 2023-09-25 | 增加图像输入后重新划分内部评估和外部专家定性检查的适用范围；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM`，[Ch66 评估身份](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#evaluation-identity-必须包含-harness-与-environment) |
| [Qwen-14B / Chat 首次公开分发](https://github.com/QwenLM/Qwen#news-and-updates) | 2023-09-25 | 同族新增 14B 及更新 7B，显式区分默认序列字段、位置配置和上下文评估；2 + 1 + 2 = 5 | 深入完成 | 仅报告：首次分发和确定配置，不新增通用扩窗设计 |
| [SPION v1](https://arxiv.org/html/2309.12578v1) | 2023-09-25 | 用前期稠密注意力产生层特异的稀疏布局，后段按所选布局计算；2 + 2 + 3 = 7 | 深入完成 | 整合：`MODEL-SELF-ATTENTION` [Ch14 固定稀疏连接](../../../../books/part-02-model/14-self-attention.md#稀疏连接可以跨层补全可达性但不能免费替代内容路由)已写并获实际 POST；不采用原阈值或单步倍率 |
| [FuRePA v1](https://arxiv.org/html/2309.12767v1) | 2023-09-25 | 将原观察保留但屏蔽先前思路与 query，再决定本轮证据计划；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`AGENT-CONTEXT`，[Ch75 旧 thought 的证据限制](../../../../books/part-07-agent/75-context.md#读取顺序决定派生状态能影响哪里) |
| [Associative Transformer v1](https://arxiv.org/html/2309.12862v1) | 2023-09-25 | 以具有 EMA 先验的槽分配替换密集表征，在小视觉任务比较表示和容量；2 + 1 + 2 = 5 | 标准完成 | 仅报告：特定视觉实验，未给大模型路由或稀疏执行的证据 |
| [MosaicFusion v1](https://arxiv.org/html/2309.13042v1) | 2023-09-25 | 区域合成与生成侧弱掩码同产，实测区别于将单对象图后拼；2 + 2 + 2 = 6 | 标准完成 | 仅报告：下游分割增广的局部试验，不改变通用生成或标注资格 |
| [A Theory of Multimodal Learning v1](https://arxiv.org/pdf/2309.12458v1) | 2023-09-25 | 区分训练时额外模态可预测性与其统计价值；2 + 1 + 2 = 5 | 标准完成 | 仅报告：受限学习模型的理论边界，不能作训练 recipe |
| [DualToken-ViT v1](https://arxiv.org/html/2309.12424v1) | 2023-09-25 | 局部卷积与带位置结构的全局 token 双支路，验证粒度／预算非单调；2 + 1 + 2 = 5 | 标准完成 | 仅报告：图像分类下的有限结构对照，不批准其他模态或运行时速度 |
| [HRoT v1](https://arxiv.org/pdf/2309.12669v1) | 2023-09-25 | 在相同检索接口下对比把召回单元还原为子表与只给表格描述；2 + 1 + 2 = 5 | 标准完成 | 仅报告：单项表格数值 QA 对照；不授权通用表格重建或数据补全 |
| [AMPLIFY v1](https://arxiv.org/html/2309.12689v1) | 2023-09-25 | 将样本混合放进模型特征和注意力路径，含相对不混合的反例；2 + 1 + 2 = 5 | 标准完成 | 仅报告：BERT 受测分类与混合策略，无生成模型训练或正式资源证据 |
| [In-context Interference v1](https://arxiv.org/html/2309.12727v1) | 2023-09-25 | 对同一固定模型先验单段、后加历史段，出现读回退步，截短与保留集合有选择偏差；2 + 1 + 2 = 5 | 标准完成 | 仅报告：合成会话的局部读取诊断，不把删历史的分数当完整记忆方案 |
| [Sharpness-Aware Minimization and the Edge of Stability v1](https://arxiv.org/html/2309.12488v1) | 2023-09-25 | 归一扰动改变局部下降的曲率边界，需把当前梯度范数、扰动幅度和学习率放在同一诊断；2 + 2 + 3 = 7 | 深入完成 | 整合：`TRAIN-PRETRAINING` [Ch28 训练稳定性](../../../../books/part-04-training-system/28-pretraining.md#训练稳定性是多层系统问题)已写并获实际 POST；仅采用受限单步诊断 |
| [On Sparse Modern Hopfield Model v1](https://arxiv.org/html/2309.12673v1) | 2023-09-25 | 用不同正则导出有零权重的单步联想读出，明确分离成立条件；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受限联想存取与合成读回证据，不外推 Transformer 稀疏 kernel 或结构化 RAG |
| [On Separate Normalization v1](https://arxiv.org/pdf/2309.12931v1) | 2023-09-25 | 将汇聚用 CLS 与普通 token 的归一化统计/仿射分责，按下游读头检验；2 + 1 + 2 = 5 | 标准完成 | 仅报告：特定模型上游训练与线性探测的增量，不用跨任务平均替代训练或分布验收 |
| [Dynamic ASR Pathways v1](https://arxiv.org/html/2309.13018v1) | 2023-09-25 | 将语言特异剪枝支集从训练中固定改为可交换，再分别核逐语种 WER 与所有 mask 的并集占用；2 + 1 + 2 = 5 | 标准完成 | 仅报告：可变权重支集是 Ch28 的已知分支；本实验提供受限多语种应用对照，不交付 kernel 或迁移阈值 |
| [V-PTR v1](https://arxiv.org/html/2309.13041v1) | 2023-09-25 | 将无动作视频训练的价值表征交给另有动作/奖励的机器人离线 RL；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-EMBODIED-VLA`，[Ch26 表征到动作的交接](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#action-facing-representation-也是-gradient-authority-boundary)；历史方法与小样本反例仅留本报 |
| [SlotDiffusion v2](https://arxiv.org/html/2305.11281v2) | 2023-09-25 | 重要修订：补 slot 更新、测试时适配与扩散步数对分割和重建不同影响的对照；不重复评分 | 深入完成 | 仅报告：Ch24 已分采样时钟与下游质量指标；本实验不确定通用步数或等成本最优解 |
| [Crossway Diffusion v2](https://arxiv.org/html/2307.01849v2) | 2023-09-25 | 重要修订：为已公布的训练期状态重建加入等条件重训说明、新仿真采样口径及新的实机分组；不重复评分 | 深入完成 | 仅报告：Ch26 已分训练期辅助监督与动作消费者；小规模增量不改执行或安全门槛 |
| [LoGoPrompt v2](https://arxiv.org/html/2309.01155v2) | 2023-09-25 | 重要修订：替换 DPT 比较行并注明成绩来源，改变可采优势幅度；不重复评分 | 深入完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM`，[Ch66 对齐比较条件与结果身份](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#第一个不变量评估声明必须绑定完整对象)；仅保版本纠错，不重报视觉 prompt |
| [ReConcile v1](https://arxiv.org/html/2309.13007v1) | 2023-09-25 | 不同模型先独立作答，再交换分组解释、按自报置信加权输出；分开检验异源候选、讨论和选择收益；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`AGENT-MULTI-AGENT` [Ch82 Verification 与 Aggregation](../../../../books/part-07-agent/82-multi-agent.md#verification-与-aggregation)已分候选来源、聚合、停止与独立验证；不增写局部投票配方 |
| [AnglE v1](https://arxiv.org/html/2309.12871v1) | 2023-09-25 | 将复空间角度代理加入余弦排序和批内负例目标；用同一 STS-B 消融分辨联合目标与角度单项；2 + 1 + 2 = 5 | 标准完成 | 仅报告：`MODEL-EMBEDDING` Ch12 已要求对齐几何与真实消费者，受限 STS 增益不支持采用未闭合的数值公式或替换部署度量 |
| [LongDocFACTScore v1](https://arxiv.org/html/2309.12455v1) | 2023-09-25 | 用全文句级候选检索为局部事实性评分分配证据预算，对照截断输入和穷举候选；2 + 1 + 2 = 5 | 标准完成 | 仅报告：`PLATFORM-EVALUATION-SYSTEM` Ch66 已分逐项证据与支持判定；此为局部人工相关性试验，不是逐句证实或证据覆盖保证 |
| [Can LLMs Augment Low-Resource Reading Comprehension Datasets? v1](https://arxiv.org/pdf/2309.12426v1) | 2023-09-25 | 以同一抽取式读者检验合成 QA 的同源一致性过滤，观察到逐域收益反向；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`TRAIN-DATA`，[Ch27 合成数据的标签资格与下游效用](../../../../books/part-04-training-system/27-data.md#synthetic-data从先生成再打分到-specification-compilation) |
| [Automatic Answerability Evaluation for Question Generation v1](https://arxiv.org/pdf/2309.12546v1) | 2023-09-25 | 用匹配与错配检验生成题是否由指定段落支持预期答案，yes/no 分层暴露误报；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM`，[Ch66 Judge 分层误率与总体比例](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#judge-的误差会传入总体比例和下游统计) |
| [Gender Bias in Machine Translation: Data Distribution and Subword Tokenization v1](https://arxiv.org/pdf/2309.12491v1) | 2023-09-25 | 区分职业词形的语料频率与切分相关性，并对比只做平衡数据微调和同时加整词词表；2 + 2 + 2 = 6 | 标准完成 | 仅报告：三语 OpusMT/WinoMT 的局部偏差与翻译质量取舍，不改 Ch11 的词表选择原则 |
| [Self-Explanation Prompting v1](https://arxiv.org/pdf/2309.12940v1) | 2023-09-25 | 把逐轮解释与全局摘要、普通 CoT 分开比较，并保留响应选择的反例；2 + 1 + 2 = 5 | 标准完成 | 仅报告：固定接口上的对话提示对照，未证明派生视图保真、普遍优于示例或同预算获益 |
| [Learning to Diversify Neural Text Generation via Degenerative Model v1](https://arxiv.org/pdf/2309.12619v1) | 2023-09-25 | 将刻意放大退化特征的辅助模型用于训练损失，测试仍单模型；用普通 MLE 辅助对照多样性与质量；2 + 2 + 2 = 6 | 标准完成 | 仅报告：训练目标与采样分账，局部收益不足以采用为一般训练配方或 Ch20 解码控制 |

## 4. 证据与知识整合

### [GPT-4V 系统卡](https://openai.com/index/gpt-4v-system-card/)

采用 09-25 作者页及同页的系统卡 §2，只读评估设计与范围：内部定量任务与外部专家定性反馈有不同职责，后者用于暴露可能遗漏的失效类别，并非生产总体抽样率；两者不能合并分母或互相代签。产品公告的不同输入模式分开：图像路径与语音转写/合成的产品入口同日披露，不说明单一端到端架构或两者共享同一评估。Ch66 现有正文已要求绑定模型、实际输入变换、任务人口与 harness；不采实例、方法或运行步骤。

### [Qwen-14B / Chat 首次公开分发](https://github.com/QwenLM/Qwen#news-and-updates)

以 09-25 日期公告及同日最早用户可见讨论钉公开分发；前一日的上传不能回推为公开首发。[14B baseline](https://huggingface.co/Qwen/Qwen-14B/raw/5cde1bbdacefd975895cfa0f1b3b4a8819f2b049/config.json)和 [Chat](https://huggingface.co/Qwen/Qwen-14B-Chat/raw/8291d90e1e09b208e6f2eba3ec0e7d584d042a40/config.json)的 40 层、40 头、5120 宽相同，`seq_length=2048` 与 `max_position_embeddings=8192` 是不同配置字段；[同期 7B 更新](https://huggingface.co/Qwen/Qwen-7B/raw/abcb6d6d8ec63ce606f816e2d08072da6309f965/config.json)的前一字段为 8192。作者报告 14B 超过 3T 训练 tokens；其长度对照使用特定 arXiv 文本的 PPL，不证明任务可用长度、同配额成本或部署加速。Ch22 的既有长度约束不由这些制品变化改写。09-28 的技术报告不是本窗精确版本。

### [SPION v1](https://arxiv.org/html/2309.12578v1)

[§4.1 Algorithm 2 / Eq. (2)](https://arxiv.org/html/2309.12578v1#S4.SS1)：伪代码先走稠密 MHA，比较连续两个 distance 再触发转换；式 (2) 印的是两矩阵 Frobenius 范数之差的绝对值，不是矩阵差的范数，同范数的不同矩阵可给零。按伪代码后段消费已生成的逐层布局，文字却用 “adapting” 描述后段，未核实现是否重建，不复刻触发规则。布局由 SDDMM、稀疏 softmax、SpMM 消费，不是逐请求 learned indexer。§5 Table 2/图 5 的 4×RTX A5000、三次运行、小 encoder 文档检索（最大 4096，batch 32），3.08× 是对稠密 Transformer 的训练单步，精度 79.238 对 77.796；不采用摘要的稀疏基线口径，不等含稠密前段和布局准备的达标总时间。Ch14 实际仅整合训练期间从分层注意力观测派生后段可执行支集，区别于固定图、每查询 DSA 和 Ch28 FFN 稀疏日程；局部写后回执见 §5。

### [FuRePA v1](https://arxiv.org/html/2309.12767v1)

§3–4：迭代保留原题与已取证据，但不必在每轮再把自己产生的全部 query 和旧推理交给生成器；是否加 plan assessor 是另一条成本路径。§4.3 Table 2 的小 HotpotQA 消融、不启用 assessor 时，双屏蔽与无屏蔽分别为 43.24/27.03 EM、3098/3772 tokens；不是完整 Table 1 的同一评价人口。Table 1 的 2Wiki 行里，启用 assessor 后 EM 34.61→35.96，但作者的 accuracy judge 74.07→73.19、tokens 3726→5336；不把一个指标改善写成全项收益。[Ch75](../../../../books/part-07-agent/75-context.md#读取顺序决定派生状态能影响哪里)实际区分当前推理与保留旧 thought，且讨论有些任务保留仍有收益，本稿只是问答侧的另一对照。

### [Associative Transformer v1](https://arxiv.org/html/2309.12862v1)

§4 式 (3)–(6)将内容与槽先验结合，先验随历史分配以 EMA 更新，再选少量槽，并对槽分配加平衡压力；“稀疏”首先指表示/参与的槽，不证明 kernel 执行同等稀疏。Table 1、同文各三次、100 epochs：AiT-Small 15.8M 参数在 CIFAR10/100 为 83.34/56.30，ViT-Small 14.9M 为 79.53/53.19；Triangle Small 两者 99.47，Base 99.59 低于 ViT 99.63。参数非等量，小视觉任务不外推出 LLM 依赖或吞吐。

### [MosaicFusion v1](https://arxiv.org/html/2309.13042v1)

§3 在潜空间按有重叠的区域布置各对象，聚合生成过程中对象词的 cross-attention 作下游弱掩码；没有另外用 detector/segmentor 给该批输出标注，但弱掩码不是独立金标。§4.2 Table 2–4 固定 Mask R-CNN R50-FPN 训练日程；LVIS 验证集的单对象增强相对原数据在稀有类 mask AP 已提高 4.4 点、总 mask AP 0.7 点，四对象联合生成优于把既成单对象图做普通 Mosaic。类别覆盖、重叠、扩散模板及下游训练共同定义结果；源项不是“免费数据”或合成掩码正确率，不能以 AP 反推每张合成图标注合格。

### [A Theory of Multimodal Learning v1](https://arxiv.org/pdf/2309.12458v1)

§3 Theorem 4：先从配对但无目标标签的数据学映射，再在另一份有标签样本中拟合依赖其预测表示的任务函数。风险界含任务类 Gaussian complexity、连接类复杂度、连接的近似实现残差及 Lipschitz 限制，不是只要配对数据足够就能恢复缺失模态；§3.1 给残差不能普遍消失的例子。§4 Theorem 7 是存在性分离：有构造让单模态 ERM 留常数量级风险、特定多模态 ERM 的 excess risk 为零，并不对所有分布或 decoder 成立。支持分开检验“缺失模态是否能从可用模态估计”与“它是否改变学习难度”，不新增 Ch23 的通用部署承诺。

### [DualToken-ViT v1](https://arxiv.org/html/2309.12424v1)

§3 的局部 convolution encoder 与保留位置结构的全局 token 在对应阶段交换信息。ImageNet-1K Table 2 的受测 224×224 模型，DualToken-ViT 79.4%、约 1.0G FLOPs、11.4M，对 LightViT-T 78.7%、0.7G、9.4M；不是等算力对照。Table 6 的 position-aware 79.5%/1.05G 对 Normal 79.2%/0.99G；Table 7 继续把 7×7 扩到 8×8 后 79.5→79.3，不能把更多全局 token 当单调收益或低延迟保证。

### [HRoT v1](https://arxiv.org/pdf/2309.12669v1)

§3/§4.4 将文本与表描述分别检索，再把已检索表格元素构成子表交给固定 reader；改变的是证据呈现而不是再找一份原始证据。MultiHiertt Table 3 同设置下，子表替回描述后 EM 46.17→44.35、F1 46.91→44.96；换 RoBERTa 检索分支的差额更小（45.89/46.57）。Table 2 是开发集 Text/Table recall，不能与这组测试集最终答题率直接拼成因果收益。不要把 Table 3 与 Table 4 的 CoT 行当同一次设置；新增重构和生成预算未量化。这是该表格题集的表示敏感性，不改共同 RAG 的取证/读出职责。

### [AMPLIFY v1](https://arxiv.org/html/2309.12689v1)

§3 把多层隐状态中混合样本与原表示关联，再用模型本身的注意力聚合，并同步混合标签；注意力加权不是已知的干净特征 oracle。§4、Table 2 是 BERT-base 分类、RTX A6000、3 seeds、batch 32、最长 256。MRPC 为 83.03 对 no mixup 81.20、TMix 81.57；SST-2 为 91.01，低于 no mixup 91.05 和 SentenceMix 91.71，IMDB 的表内均值与 no mixup 齐平。对照方法的混合系数配置不同，不能隔离注意力本身或由不加参数推出低资源。保为有限幅度的增广分支，不推荐固定系数或推广到生成模型。

### [In-context Interference v1](https://arxiv.org/html/2309.12727v1)

§3–4/图 2：在预筛 50 个、简化自 bAbI 的故事上，Vicuna-13B 的单故事 100% 到单会话 8 个约 75%，固定模型权重、上下文上限 2,048；基准先选择可正确处理的故事，问答轨迹、位置、总 token 与故事数均可共同变化，不能从下降定位单一因果。图 3 只保最近 6 个故事后，旧事实退出有机会答错的集合，不与保存并询问同一批历史事实混排；摘要也没有保住原表现。采用的判断仅是已交付内容仍需在固定 query/证据人口上验读回，不将此推作遗忘机制或真实多轮服务延迟。

### [Sharpness-Aware Minimization and the Edge of Stability v1](https://arxiv.org/html/2309.12488v1)

§2 Proposition 2–3 针对非零梯度和局部二次目标；PSD 情况下，归一扰动后的每个本征方向等效倍率含 `1 + ρ λ / ||g||`，因此局部单步下降界不是普通 GD 的 `2/η`。式 (2) 的推导使用当前及扰动点的共同局部二次结构；可饱和的边界要求梯度与相应非负主方向对齐。作者 §3–4 的小模型和批梯度设置只能辅助诊断，不能让近似曲率或全批实验规定 AdamW、随机 SAM 或生产模型的通用学习率，额外梯度求值也要计费。Ch28 实际只整合依更新规则改变的单步诊断，绑定批次、学习率和额外求值，不把局部非降解释成训练发散；局部写后回执见 §5。

### [On Sparse Modern Hopfield Model v1](https://arxiv.org/html/2309.12673v1)

§2 由负 Gini 正则的共轭得到 sparsemax，单步可成为有零权重的关联读出；§3 的取回界针对初始查询在目标邻域、具有足够记忆间隔及特定支集，不是任意输入的全局收敛到所需模式。Table 1 合成 bit-pattern、每 bag 200 条且只有 1% 正模式时，稠密/稀疏 pooling 的平均准确率为 49.20/73.40；较小或更易人口可同为 100。模型已经计算的相似度变零，不等 pre-score 跳过远端 K/V，也不证明真实开销或开放知识记忆容量。

### [On Separate Normalization v1](https://arxiv.org/pdf/2309.12931v1)

Fig.1 和 §4–5 的 SepNorm 让聚合用 CLS 走独立归一化分支，不是将原 LN 的逐 token 统计人为拆开，因为 LN 本来不跨 token 共享该样本的统计。ViTbase MAE 的 Table 1/STL-10 线性探测 top-1 92.01→93.84 比的是 ShareNorm (LN) 与 SepNorm (BN+BN)；普通 token 仍用 LN 是另一个 BN+LN 对照。所换的是归一化形式和仿射路径，不是参数量或表征各向同性的隔离消融。统计、共享仿射和迁移分开验，不给任意生成模型改 norm 的处方。

### [Dynamic ASR Pathways v1](https://arxiv.org/html/2309.13018v1)

[§3.3、§5.3/Tables 2–3](https://arxiv.org/html/2309.13018v1#S5.SS3)：在训练中给当前语种重选权重块，适配时维持稀疏率，再以剪枝阶段提高稀疏率，不是测试时按 token 路由。§3.3.2 的印式 (1) 并集下标重复，不补可运行配方。双语 LTH-50% 起步分支在受剪层达每语种 70% 稀疏，作者报 mask 并集参数比例 0.34 对 0.36，不等实际存储比。四语 Table 3 的静态基线从 LTH-70% 开始，动态分支从 LTH-50% 开始，最终均为 70% 稀疏；平均 WER 14.39→14.11，但英语 13.56→14.84，作者并注明早期 checkpoint。初态、重训、mask 存储和稀疏 kernel 费用不配平；保为 [Ch28 拓扑状态](../../../../books/part-04-training-system/28-pretraining.md#dynamic-sparsity-的-topology-update-也是-training-state-transition) 的有限应用反例，不改书。

### [V-PTR v1](https://arxiv.org/html/2309.13041v1)

[§4、§5.1/Table 1](https://arxiv.org/html/2309.13041v1#S4)：视频用时间差分训练意图条件价值表征，实际交给第二阶段的是观测 encoder 初值，不把视频里的价值头、动作或奖励照搬成机器人 Q。后两阶段仍需有动作/奖励的多任务离线机器人数据与目标数据。WidowX Table 1 的两组 48 次试验，全方案是 24/48、20/48，无视频 PTR 是 5/48、1/48；去多任务机器人第二阶段是 7/48、6/48。新目标子集全方案与去第二阶段均 3/9，正文的 “50%” 与表中全子集计数未闭，不采用正文比例。训练数据与阶段均有成本；小样本不授免机器人数据、通用泛化或物理执行安全。Ch26 已把用于动作的表征与真实动作学习、执行分开。

### [SlotDiffusion v2](https://arxiv.org/html/2305.11281v2)

[cs.CV Replacement #75](https://web.archive.org/web/20230925162643id_/https://arxiv.org/list/cs.CV/new)定日。旧 [v1](https://arxiv.org/html/2305.11281v1) 已有 slot-conditioned LDM，不重报。新 [§4.6–4.7/Table 4/Fig.11](https://arxiv.org/html/2305.11281v2#S4.SS6)：在 CLEVRTex 加 Slot-TTA 时 mIoU 57.56→58.67（需测试时优化）；BO-SlotDiffusion 与 BO-QSA 的 FG-ARI 78.50 对 80.47，而 mBO 68.68 对 66.27，不可用一个数定统一优胜。MOVi-D/E 的步数试验中更大扩散时程改善作者的重建结果，但更小 T 更利于分割；不是固定 checkpoint 改推理 NFE 的等时间对照。采用这个分层证据，不将实验最优步数及范围外泛化写进 Books。

### [Crossway Diffusion v2](https://arxiv.org/html/2307.01849v2)

[cs.CV Replacement #100](https://web.archive.org/web/20230925162643id_/https://arxiv.org/list/cs.CV/new)定日。[v1 §4](https://arxiv.org/html/2307.01849v1#S4)已有训练期中间状态重建和 Duck Lift 20 次结果，不重报。v2 §IV-B Tables II–III 补等作者设置重训、模拟每项 1,000 随机初态 × 3 训练种子及跨种子标准差口径，新增实机 Duck Collect 8/10 对 7/10（整轮四个物体均完成才计为成功；两方法同初态）；Lift, ph 两个模型均为 1.000，不能授权“所有切片均提高”。比较额外重建训练和真机评估成本，不由 10 次、定性遮挡例或无额外推理 decoder 推广到部署净延迟、普遍鲁棒或安全。

### [LoGoPrompt v2](https://arxiv.org/html/2309.01155v2)

[cs.CV Replacement #88](https://web.archive.org/web/20230925162643id_/https://arxiv.org/list/cs.CV/new)定日。[v1](https://arxiv.org/pdf/2309.01155v1)已公开合成类名图像和文本 prompt。v2 §4.1 注明 DPT 结果取自原作者；Table 1（CLIP ViT-B/16、base-to-new、11 数据集）DPT New 从 36.35 改至 66.47，该版本 LoGoPrompt 为 74.24；DPT 并非唯一改动的基线，ResNet-50 属另一组 few-shot。Table 3 的 DPT 四目标均值从 28.14 改为 61.05；作者模型 63.82，差 2.77 个百分点，正文所写 6.13 对应 VPT 的 57.69。原作者提供结果不等复现或等训练预算。Ch66 已要求绑定评价对象、设置和参照出处，不新增写入。

### [ReConcile v1](https://arxiv.org/html/2309.13007v1)

[v1 §§3–5](https://arxiv.org/html/2309.13007v1#S3)：ChatGPT、Bard、Claude2 各自先给答案、解释和自报置信；后续按上一轮答案归组，给各模型看他方解释和从训练集筛出的纠偏示例。一致即停，否则到轮数上限；离散重标自报置信用于加权选答，不是独立事实核验。StrategyQA 的 Table 4 完整组 79.0%，同流程的三 ChatGPT 组 72.2%，去置信相关输入并改多数票为 77.7%，最后一个对照同时动了讨论输入与选择器，不能归因于投票权重一项。Table 1 的 GSM8K 仍低于单 GPT-4（85.3% 对 90.7%）；每任务抽 100 题、同题同 prompt 至少三次，轮数和 agent 数对齐不等 token、延迟或费用配平。Ch82 已把异源候选、停止、聚合和独立 verifier 分开；不以共同答案签正确性，也不换现有治理。

### [AnglE v1](https://arxiv.org/html/2309.12871v1)

[v1 §§3.2–3.4、4.2–4.4](https://arxiv.org/html/2309.12871v1#S3)：把表示拆作复空间实虚分量，作者将由归一化复数商构造的角度项作为成对排序信号，再与余弦排序、批内负例合训。Eq. (6) 若按普通标量复数模字面读，非零归一化商的模恒为 1；确版未单凭这个式子闭合实际张量读出，不据此补出实现，也不声称消除全部梯度饱和。BERT-base 的 STS-B Table 6 Spearman×100 为完整 86.26、去角度项 85.30、仅角度 85.15、仅余弦 85.28；该比较支持联合目标，而非角度单项优越。Table 5 的长 GitHub Issues 结果随 backbone 变（RAN 71.25、BERT 70.55），不是对相同长文本模型加一项的收益或生产检索实测。只留局部训练对照，不进 Books。

### [LongDocFACTScore v1](https://arxiv.org/html/2309.12455v1)

[v1 §2、§4.2/4.5 与 Table 7](https://arxiv.org/html/2309.12455v1#S4.SS5)：每条摘要句在全文句向量中检索候选，给命中句拼相邻上下文，再用 BARTScore 取候选最高分，最后按摘要句平均。全文是检索范围，不是给评分器看完整全文；高相似和取最大都不证明充分支持，也可能漏掉跨段才能推出的证据。Table 7 的 LongSciVerify 人工相关性 Kendall τ：截断输入 BARTScore .440、逐句但仍截断 .405、全文检索 `K=3` .610、穷举 `K=I` .575；`K=1` 已 .605，不能从该差距定通用 `K`。§4.2 的两个主题子集各 45 份摘要、每源文档三份，三位标注者分数先平均，相关性不是逐句事实准确率；短文 Table 6 的 QAGS CNN 与 BARTScore 反侧为 .65 对 .66。采用同期 arXiv v1 的实验，不把六月学位授予或较早代码提交写成论文公开；Ch66 不采用自动分数替逐项查证。

### [Can LLMs Augment Low-Resource Reading Comprehension Datasets? v1](https://arxiv.org/pdf/2309.12426v1)

§4.2–4.3、Table 1：GPT-4 合成 passage 和 QA，过滤组把题与 passage 交回同一 GPT-4，不给合成答案；答回的值与原答案一致才保留。两组用 RoBERTa-base，batch 16、五个 epoch；One Shot→One Shot(CC) 下游 F1 在 CovidQA 57.87→58.66，在 PolicyQA 59.61→58.71。TechQA 只有九个测试样本：T5/SQuAD 问题生成基线 59.92，高于最好的 GPT-4 组 44.73；原训练集单独训练是 39.45，不与基线混称。过滤增了一次模型调用，且五个 epoch 不使保留样本数或训练步数相等。同一个模型可以答出同一错误，故只采过滤后下游收益不稳定，不采替人、等成本净收益或扩量必涨。[Ch27 合成数据](../../../../books/part-04-training-system/27-data.md#synthetic-data从先生成再打分到-specification-compilation)已区分同源自洽、标签资格和独立下游效用；不增写。

### [Automatic Answerability Evaluation for Question Generation v1](https://arxiv.org/pdf/2309.12546v1)

§3–4 Tables 1–5：PMAN 给 judge 段落、所生成的题、预期答案，请它先独立作答再比预期答案；不需金标问题，不等于没有参照答案。用金标题和答案配对/错配构造两组各 100，分别为非 yes/no、yes/no，各 50 正和 50 负。GPT-3.5 两组准确率 .89/.65，误报分别 1/50 和 23/50；去掉分步指令后准确率 .76/.51，后一组变成 0/50 误报但漏掉 49/50 正例。GPT-4 的 .93/.89 也仅为手构组。另 50 个模型生成问题的人评一致率 .88 排除了 yes/no；Table 5 不能用同类 judge 的分数认证生成器排名或证明任务必须多跳。分步判分增加生成开销，独立人工参照仍需保留。[Ch66 Judge 误差](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#judge-的误差会传入总体比例和下游统计)已覆盖分人口保存混淆计数、误率漂移与不由聚合准确率签下游比较。

### [Gender Bias in Machine Translation: Data Distribution and Subword Tokenization v1](https://arxiv.org/pdf/2309.12491v1)

§3.3 Fig. 6 用 OPUS-100 词频作实际训练曝光的代理；给定词频后，切分数与职业词性别预测 F1 的条件独立未被拒绝（德/西/希伯来语 p=.78/.62/.39），不是已证明切分无效。§3.4 Table 1 在平衡男女词形的数据上微调 OpusMT 嵌入，再比较额外将职业词形加入词表。德语 `ΔG`（男女性别 F1 差）从 −2.9 到 1.1，但 OPUS-100 测试 BLEU 31.3→29.1；西语和希伯来语的 `ΔG` 绝对值反而升高。没有只更新词表的组，不能从这个设计分解所有交互，也没有报告生产净费。它支持把词频分布、词表版本和逐语种质量分开验；[Ch11 的构词准则与下游回归](../../../../books/part-02-model/11-tokenizer.md#从频率准则到质量支持与长度准则)已有该比较约束，WinoMT 上的局部干预不作一般词表策略。

### [Self-Explanation Prompting v1](https://arxiv.org/pdf/2309.12940v1)

§2.2、§3 Tables 2–3：GPT-3.5-turbo 先生成逐轮解释再回答，比较的是给下游读者的中间表示，不是新训练方法。MultiWOZ 2.1 的 JGA：直接回答 35.93、普通 CoT 27.64、先做全局摘要 40.98、逐轮解释 44.44；逐轮解释在响应选择 MuTual 得 71.58，低于四示例的 72.51。数字以表为准；解释更细同时会改变生成量，无匹配 token/延迟预算，也未逐轮验解释忠实性。只保留槽位任务可比较表示粒度的证据；[Ch75 先保来源再做消费者视图](../../../../books/part-07-agent/75-context.md#先保来源身份再构造消费者视图)不由此给模型自产解释授予对原对话的替代权限。

### [Learning to Diversify Neural Text Generation via Degenerative Model v1](https://arxiv.org/pdf/2309.12619v1)

§4.2–4.3 式 (1)–(3) 先普通训练辅助模型，再让低 loss token 继续强化其易学模式；主模型优化普通 MLE 加两模型 log 概率相加、重新归一化后的 PoE 损失，辅助模型冻结，推理只用主模型。§5.3–5.4、附录 B：WikiText-103 六层 decoder、同 top-k=20，普通 MLE 辅助→特意放大退化的辅助模型，Table 1 的 Unique 6.4k→8.4k、PPL 26.7→26.9；相对 UL，重复指标 .8 对 .7，并非更低。Table 3 摘要的 Novel-3 28.58→48.16%，ROUGE-1 40.64→38.54，不能把新颖度当忠实性。辅助训练及主模型训练时的辅助前向需计费，不能从推理仍单模型推出全程省算。[Ch20 的序列多样性与采样边界](../../../../books/part-02-model/20-sampling.md#局部校准误差会复合成序列级多样性坍缩)要求质量和多样性分验；本项新增的是窄训练配方的对照，不写作推理调参或一般有效性结论。

## 5. 缺口与下一步

**本窗终态保留项**：下列缺件不用于正面证据、不进入 Books、不支持无遗漏断言。

- DeepSeek 的组织仓索引和双域精确主页快照已按 §2 查完，未取得机构同期技术原件，只凭当日研究目录、可定日的作者发布或公开制品重开，不用后来仓库回填。
- 09-25 全 CS 三栏及未恢复类别的历史修订范围只可用同期列表、实际邮件或同版作者原件定点重开；不支撑全覆盖或零修订。[混合精度 Optimizers v1](https://arxiv.org/abs/2309.12381v1) 的名义最早界 09-22 00:00Z、[有效登记](https://api.datacite.org/dois/10.48550/arXiv.2309.12381)上界 09-25 01:12:11Z 跨日，仅用原榜或同贡献带日原件重开，不挪日期。
- [千帆 09-25 日志](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj)不能还原字段可见范围、调用者与部署默认值；只在取得当期 API 原件或绑定版本的工件时重开，不入 Books。§2 所列缺失机构档和 Seed 同期博客只用同期技术原件重开；Qwen 如出现 09-24 匿名可下载的实证，只重开该家族首公开。混元维持暂停，不计零命中。
- [LongDocFACTScore 学位记录](https://research.manchester.ac.uk/en/studentTheses/long-document-text-summarisation/)的授予日不定公开日；现仅采用 09-25 可证 arXiv 论文事件可核的比较，不主张是机制全球首次。取得可定日的同贡献学位原文、档案或机构开放记录时，只重开本条的去重及更早公开判断。

## 6. 复核

复核者：Hegel（原 19 项及两段 Books 前后）；本会话协调者（追加 8 项实际正文、来源边界和代表排除）

结论：通过

原批更正 SepNorm、ASR 初始掩码、LoGoPrompt 基线和重要排除，复点 CV 42/22/41 与 CL 25/46 的证据覆盖。三条 CL 局部回放新增，核 ReConcile 同模型和置信对照、AnglE 角度与余弦消融及公式采用边界、LongDocFACTScore 人评人口和截断/检索/穷举分母。追加的五条根登记候选以确版对照复核，分别确认合成过滤的反向、yes/no 混淆与无 yes/no 的人评人口、词表更新后的分项反退、两类对话任务不同方向、辅助模型只属训练。排除抽核撤回 `12481`、7 月已公开的 `12485` 与八月已发表的 `12415`。Ch14 SPION 没有采用式 (2) 的歧义阈值或把局部倍率推广全程；Ch28 SAM 保持非零梯度、同一局部二次模型、PSD 和方向假设。实际落位皆独立复核，V3 格式另验。
