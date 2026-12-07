# Daily Research — 2024-02-06

**规范：** V3
**窗口：** 2024-02-05 ～ 2024-02-05
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-03T21:57:17+08:00

## 1. 结论

已核 02-05 arXiv CS 三段官榜，共 674 个唯一榜条，在项目主题内筛得 31 个材料家族，全部完成证据及 Books 判断：15 项深入、16 项标准，6 项已有覆盖、25 项仅报告，无书稿写入。精确历史复制需要保留足够可寻址信息，但不是所有长程问题都需要取回原串；词表压短序列也不能替代代码质量与部署成本验证。另有日期或原件缺口已在 §5 隔离，独立通过不表示其余历史入口无遗漏。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [官方 RSS](https://openai.com/news/rss.xml) 1,441 条有效日期，北京 02-05 为 0；定点读 [C2PA 计划原件](https://openai.com/global-affairs/response-to-nist-executive-order-on-ai/)和[上线后回顾](https://openai.com/index/understanding-the-source-of-what-we-see-and-hear-online/) | 已检查 | 限所见 RSS 和具名补查；计划、后续帮助页与回顾都不证明本窗部署 |
| SRC-ANTHROPIC | [本窗 Research](https://web.archive.org/web/20240205105042id_/https://www.anthropic.com/research) 32 日期卡，News 前后档各 63；首卡 01-14，无本窗卡或下一页 | 已检查 | 仅同期所见列表，不外推未列项目 |
| SRC-GOOGLE-AI | [Research Blog 二月档](https://research.google/blog/2024/02/) 02-02／02-06 邻接；[Pubs 前](https://web.archive.org/web/20240202191750id_/https://research.google/pubs/)／[后](https://web.archive.org/web/20240206171745id_/https://research.google/pubs/)各 15 个且集合相同；[DeepMind 选集](https://deepmind.google/research/publications/page/6/) 02-02／02-06 邻接 | 受阻 | Pubs 无同期完整页序或日级索引；Self-Discover 为 02-06 日期，不能写入本窗 |
| SRC-META-AI | [本窗 FAIR 快照](https://web.archive.org/web/20240205082526id_/https://ai.meta.com/research/)实见 6 个策展 publications 链；N82 确版为当窗联署论文，[V-JEPA](https://ai.meta.com/blog/v-jepa-yann-lecun-ai-model-video-joint-embedding-predictive-architecture/)为 02-15 | 受阻 | 6 链非完整可定日目录；N82 只计原榜家族一次，需同期索引或具名原件补缺 |
| SRC-QWEN | [博客](https://qwenlm.github.io/zh/blog/qwen1.5/)显示 02-04，官方 RSS 44 条本窗 0；[固定项目 README](https://github.com/QwenLM/Qwen3/blob/221b62ae9fbd36559a0f8408144f419ba27fa0bf/README.md)明记 02-05 制品发布，14B-Chat 固定卡及分片另核 | 已检查 | 制品/加载已独立准入并写入 §3–4，不移公告、不倒推各权重首次开放，不作运行或上下文质量验证 |
| SRC-DEEPSEEK | DeepSeek-LLM／MoE／Coder 的官方 main 日期查询为空；Math 固定资产修订已见权重，论文 v1 提交超出本窗，GitHub 首提交也在窗外 | 受阻 | Math 需本窗公众可用性凭证；资产修订／仓库创建不等公告或公开下载 |
| SRC-MOONSHOT | [官方回溯](https://platform.kimi.com/blog/posts/kimi-latest)记 01-31 公测；[现存 changelog](https://platform.kimi.com/blog/posts/changelog)最早 04-30，平台最近索引在 02-15 | 受阻 | 只见窗外近档；需本窗技术目录、历史原件或具名公开变更 |
| SRC-TENCENT-HUNYUAN | 用户暂停，不访问本来源及不可拆分的等价线索 | 受阻 | 仅用户明确恢复时重开；不作零命中 |
| SRC-ZAI | [ChatGLM3 #823 的固定合入对象](https://github.com/zai-org/ChatGLM3/commit/c2c6ddf978aa19f1bea95d7d90aa59f2bce7e8e7)在官方主分支的本窗记录内；Research 最近索引未到本窗 | 受阻 | 独立访问 PR 及 PR/files 得 403；留存主分支提交列表不含逐文件固定差分。#823 按 §5 隔离；整源仍需可定日目录或具名原件 |
| SRC-BYTEDANCE-SEED | [论文和博客双 locale 末页](../_sources/daily-20240206/DISCOVERY.md#机构切片接续)实返 02-05 为 0；榜 N343 和[作者页](https://boximator.github.io/)联到同一 Boximator 论文 | 受阻 | 声明总数与实返实体数不符；N343 具名正例不能把目录写作零发布 |
| SRC-BAIDU-ERNIE | [末界后文心旧页](https://web.archive.org/web/20240206131547id_/https://yiyan.baidu.com/)为产品壳；ERNIE develop 官方日期查询无合入；当前 [Blog 入口](https://ernie.baidu.com/blog/zh/)未提供本窗目录 | 受阻 | 需同期可定日研究清单或具名原件；产品页和单分支不能替代 |
| SRC-XIAOMI-MIMO | [小米官方 2025 年一季度公告 § AI](https://ir.mi.com/static-files/ad8fe815-6b9f-4ee5-bd3c-5a83c1c76f9a#page=3)指出首个开源推理模型 Xiaomi MiMo 于 2025 年 4 月发布 | 不适用 | 仅指定技术发布线，不外推为当时小米无 AI 研究 |
| SRC-MINIMAX | [英文](https://www.minimax.io/blog)、[中文](https://www.minimax.cn/blog)与 [Agent 技术入口](https://code.minimax.io/docs/techblog)未给 2024-02 当窗档；旧中文路径最近索引落到 2026-06 | 受阻 | 需同期可定日技术目录或具名原件；不从当前首屏或最近索引推断当窗零发布 |
| SRC-ARXIV | [原榜 New/Cross/Replace](https://web.archive.org/web/20240205020241id_/https://arxiv.org/list/cs/new) 371／50／253；[分主题、确版差分与具名排除](../_sources/daily-20240206/AUTHOR_SUPPLEMENT_ADMISSION.md)；两项 Cross 另有独立公告下界和 DOI 注册上界 | 已检查 | 只覆盖约定主题和定点范围，不把宽榜当全量队列。范围及正式候选经非作者复核；N369 单件保留 |
| SRC-OPENREVIEW | 定点 TravelPlanner：[kirH8xw6YA](https://openreview.net/forum?id=kirH8xw6YA)为独立指出的同作者早稿线索；另一[会议对象](https://openreview.net/forum?id=l5XQzNkAOe)的公开历史未闭合 | 受阻 | 论坛验证不绕过；需要同期可公开的版本记录／作者原档，见 §5 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Repeat After Me v1](https://arxiv.org/abs/2402.01032v1) | 2024-02-05 | 固定有限状态的精确整串复制下界、两层注意力构造及前后置查询反侧；3 + 3 + 3 = 9 | 深入完成 | 已有覆盖：`MODEL-LONG-CONTEXT` [Ch22 容量与读取合同](../../../../books/part-02-model/22-long-context.md#长上下文容量必须同时声明计算状态与读取合同)已承载有限精度、可读历史与最坏正确性的取舍 |
| [Getting the Most out of Your Tokenizer v1](https://arxiv.org/abs/2402.01035v1) | 2024-02-05 | 控制预切、语料、词表及适应量，较短切分不保证代码质量或系统省；3 + 2 + 3 = 8 | 深入完成 | 已有覆盖：`MODEL-TOKENIZER` [Ch11 V/T 成本](../../../../books/part-02-model/11-tokenizer.md#vocabulary-与序列长度的系统权衡)及[联合迁移](../../../../books/part-02-model/11-tokenizer.md#vocabulary-adaptation-是-tokenizer-与-checkpoint-的联合迁移)已分压缩、head、训练与兼容验证 |
| [Efficient Prompt Caching v1](https://arxiv.org/abs/2402.01173v1) | 2024-02-05 | 相对于 2023 Workshop 新增有选择的难样本与缓存工作点模拟；2 + 2 + 2 = 6，仅评新增证据，不重报旧机制 | 深入完成 | 已有覆盖：`AGENT-RAG` [Ch76 复用资格和工作点](../../../../books/part-07-agent/76-rag.md#语义-cache-的发布标准必须绑定工作点而不是只看排序分数)已分离排序、阈值与真假命中 |
| [MoDE v1](https://arxiv.org/abs/2402.00893v1) | 2024-02-05 | 路由专家互蒸馏改变专家学习信号，不是调度或负载控制；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch21 已分任务贡献和路由/负载，有限专家探针不足以改默认训练或路由 |
| [Recurrent Transformers with Dynamic Halt v1](https://arxiv.org/abs/2402.00976v1) | 2024-02-05 | 按序列决定深度停机，另保跨块状态与长程任务反侧；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch22 已拆共享计算深度与历史状态；这组诊断不支持默认停机策略 |
| [Specialized Language Models v1](https://arxiv.org/abs/2402.01093v1) | 2024-02-05 | 将域未知预训、域已知适应、域数据与推理预算分账；3 + 2 + 2 = 7 | 深入完成 | 仅报告：Ch7 已采用训练/上线生命周期预算；此受限 PPL 前沿不改部署选型 |
| [Simulation of Graph Algorithms with Looped Transformers v1](https://arxiv.org/abs/2402.01107v1) | 2024-02-05 | 把常宽图算法构造与可读图、循环步骤和精度的增长分开；3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：`WORLDVIEW-LLM-INTELLIGENCE` [Ch8 工作空间与读取轮次](../../../../books/part-01-worldview/08-why-llms-show-intelligence.md#context-与-working-memory-决定可计算的层级深度)已分外写状态、有限读取和计算步骤 |
| [Truncated Non-Uniform Quantization for Distributed SGD v1](https://arxiv.org/abs/2402.01160v1) | 2024-02-05 | 同梯度通信位数下区分尾部截断偏差和非均匀量化方差；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch36 已区分有效传输字节与优化误差；小网络结果不改通信协议默认 |
| [Integer Swin without GELU v1](https://arxiv.org/abs/2402.01169v1) | 2024-02-05 | 逐块替代激活并再蒸馏，以消除相应浮点回退；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch49 已分算子支持、Q/DQ 与实测质量和时延；固定视觉后端不改通用默认 |
| [CorpusLM v1](https://arxiv.org/abs/2402.01176v1) | 2024-02-05 | 把排序 DocID、文献参考和答复接成一次解码，同时分验命中与答对；3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：`AGENT-RAG` [Ch76 排序与合法前缀](../../../../books/part-07-agent/76-rag.md#排序监督与合法-prefix-不保证正确对象排在首位)已拆合法 ID、排名与对象证据 |
| [Structured World Modeling via Semantic Vector Quantization v1](https://arxiv.org/abs/2402.01203v1) | 2024-02-05 | 在对象槽内分因子码本并学习组合先验，与整槽或 patch 量化区分；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch25 的持续状态需时间更新/校正；静态离散化只支持所测表征，不改动态机制 |
| [Beyond the Answers v1](https://arxiv.org/abs/2402.01349v1) | 2024-02-05 | 分离同题选项重排稳定性与候选数量改变的准确率；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch66 对原题构念和协议配对已分责；受限 MMLU 反例不改通用能力指标 |
| [Boximator v1](https://arxiv.org/abs/2402.01566v1) | 2024-02-05 | 冻结视频底座，用不同强度的空间条件换运动对齐；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch24 已分生成控制与内容质量；普通视频边框测试不授身份或真实控制 |
| [KB-Plugin v1](https://arxiv.org/abs/2402.01619v1) | 2024-02-05 | 把目标知识库 schema 的自监督学习和跨库程序诱导分开；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch76 分检索、可访问 schema 和证据；有限迁移不证明任意库可插拔 |
| [MAGDi v1](https://arxiv.org/abs/2402.01620v1) | 2024-02-05 | 多教师互动的正确链、负链及结构分阶段蒸馏到单学生；3 + 2 + 2 = 7 | 深入完成 | 仅报告：Ch29 已分教师/训练数据质量与上线运行；此多干预对照不批准默认图蒸馏 |
| [Transformers Learn Nonlinear Features In Context v1](https://arxiv.org/abs/2402.01258v1) | 2024-02-05 | 拆开共享非线性特征与线性注意力的两时标训练地形；3 + 2 + 2 = 7 | 深入完成 | 仅报告：Ch8 已分表示、原生计算与有条件的可学性；不以极限定理改有限 Transformer 判断 |
| [BAT v1](https://arxiv.org/abs/2402.01591v1) | 2024-02-05 | 分双耳空间特征、感知训练与语言推理读出，比较普通聚合；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch23 已分音频空间证据和语言读出；合成场景不改变部署边界 |
| [DTS-SQL v1](https://arxiv.org/abs/2402.01117v1) | 2024-02-05 | 先缩小可见 schema 再生成，分开 schema 漏选和答案生成；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch76 已分候选召回与 reader；受控只读基准不授权真实数据库 |
| [ReEvo v1](https://arxiv.org/abs/2402.01145v1) | 2024-02-05 | 按固定数学目标区分反思信息与已有启发式搜索的贡献；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch80 已分反馈、搜索预算与验证；有限离线最优差距不批准自治 |
| [CoBSAT v1](https://arxiv.org/abs/2402.01293v1) | 2024-02-05 | 图像示例与文字说明是不同输入/输出协议，保模型与属性反侧；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch66 已分模态权限和评价构念；合成属性不构成图文无损转换 |
| [LVLM Hallucination Mitigation v1（仅防御聚合）](https://arxiv.org/abs/2402.01345v1) | 2024-02-05 | 按等输出长度比较有限格式干预的对象幻觉与反例；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch66 的评估干预需配对输出分布，有限反侧不确立通用防御 |
| [Style Vectors v1（仅普通输出诊断）](https://arxiv.org/abs/2402.01618v1) | 2024-02-05 | 区分普通风格打分与完整句、语义和事实保真；2 + 1 + 2 = 5 | 标准完成 | 仅报告：Ch66 已将形式控制与内容保持分验，风格指标不批准行为修改 |
| [CodeAct v1（仅良性单调用聚合）](https://arxiv.org/abs/2402.01030v1) | 2024-02-05 | 同一原子调用的三种表示在普通评价中有具名差距与反侧；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Ch78 已分接口表达、结果正确性和权限；不采用任何执行工作流 |
| [FIKIT v4 → v5](https://arxiv.org/html/2311.10359v5#S4.T3) | 2024-02-05 | 新增低优先在线任务波动实测；重要修订，不重复评分 | 深入完成 | 仅报告：Ch56 已分共享调度、优先任务与资源竞争；100 秒 JCT 不能批准服务 SLO |
| [CBQ v1 → v2](https://arxiv.org/html/2312.07950v2#S4.T7) | 2024-02-05 | 新增离线量化 GPU 小时与 OPT 精度反侧；重要修订，不重复评分 | 深入完成 | 仅报告：Ch49 已分重建成本、精度和真实 kernel，离线 GPUh 不授权部署 |
| [DSPy Assertions v1 → v2](https://arxiv.org/html/2312.13382v2#S5.F2) | 2024-02-05 | 新增编译期示例与运行期断言的对照矩阵及目标反侧；重要修订，不重复评分 | 深入完成 | 仅报告：Ch80 已分反馈来源、修订与独立验证；代理检查不能授正确性 |
| [Activation Beacon v1 → v2](https://arxiv.org/html/2401.03462v2#A4.F6) | 2024-02-05 | 新增回取细压缩表示与强压缩反侧；重要修订，不重复评分 | 深入完成 | 仅报告：Ch22 已分有损保存与可寻址回读；合成单钥匙不改无损保证或保留策略 |
| [CPO v2 → v3](https://arxiv.org/html/2401.08417v3#A9.T16) | 2024-02-05 | 新增 DPO+NLL 控制和非 COMET 评价；重要修订，不重复评分 | 深入完成 | 仅报告：Ch34 已分偏好目标、参考路径与额外正则；不由局部翻译评审改默认 |
| [Sparse Fine-Tuning v1 → v2](https://arxiv.org/html/2401.16405v2#A4.T5) | 2024-02-05 | 新增稀疏坐标更新频率与调度消融；重要修订，不重复评分 | 深入完成 | 仅报告：Ch30 已分可写支集、选择开销和适配质量；频率反侧不提供通用配方 |
| [EXO v1 → v2](https://arxiv.org/html/2402.00856v2#S4.T2) | 2024-02-05 | 核正 HH 的 PPO 对照四列，不重报 EXO 机制；重要修订，不重复评分 | 深入完成 | 仅报告：Ch34 已分优化目标、参考分布与评审；修表不证明换方法或等预算 |
| [Qwen1.5 公开制品与加载接口](https://github.com/QwenLM/Qwen3/blob/221b62ae9fbd36559a0f8408144f419ba27fa0bf/README.md) | 2024-02-05 | 同窗系列制品和原生加载边界，非旧公告；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`PLATFORM-MODEL-REGISTRY` [Ch59 加载与行为验收分离](../../../../books/part-06-ai-infrastructure/59-model-registry.md#evidence-而不是分阶段按钮) |

## 4. 证据与知识整合

### [Repeat After Me v1](https://arxiv.org/abs/2402.01032v1)

N80，[Cor. 2.5](https://arxiv.org/html/2402.01032v1#S2.Thmtheorem5)与 [Thm. 2.7](https://arxiv.org/html/2402.01032v1#S2.Thmtheorem7)。均匀字母表大小 D、长度 L 的整串精确复制，在 COPY 后仅有有限状态 S 时，同一状态无法区分两条不同原串，成功至多为 |S|/D^L（上界封顶 1）。这是关于复制前缀的整串概率，不是词元平均准确率或自然文本分布下的必要缓存规模。构造以第一层编码局部 n-gram、第二层用地址从仍可访问的历史取后继；对给定误差 ε、满足原长界的均匀输入，存在宽度 O(log(L/ε)·log D) 的两层 Transformer，误差可低于 ε。n-gram 冲突是错误来源，[图 4](https://arxiv.org/html/2402.01032v1#S3.F4)的重复片段反侧不允许把该地址当绝对唯一；小宽度不等常量历史或推理费用。

[图 1(a)/(b)](https://arxiv.org/html/2402.01032v1#S1.F1)分开看训练效率和长度外推。后者训练长度 ≤50，按整串测到 1,000；Hard-ALiBi 在此设置接近完美，ALiBi/NoPE 外推优于 RoPE，不等所有位置方案同效。Mamba/Transformer 约 160M、LSTM 因可训练限制仅约 40M。[图 5–6](https://arxiv.org/html/2402.01032v1#S3.F5)把查询由后置移到前置，后者可边扫边选，GSSM 长度泛化反而良好。[§4/图 7](https://arxiv.org/html/2402.01032v1#S4.F7)是不同预训练模型而非重训配平：原文明确同用 Pile 与同 tokenizer，不能把差距归给不同 tokenizer；规模、训练过程、输入及指标仍分开，整串复制和问答 F1 不互换。Ch22 已明确有限状态、随长度增长的可读历史、近似/外检与最坏回读；这项为该边界提供精确示例，不产生新的 owner 设计缺口或 Books 写入。

### [Getting the Most out of Your Tokenizer v1](https://arxiv.org/abs/2402.01035v1)

N82，[§2／表 1](https://arxiv.org/html/2402.01035v1#S1.T1)的 NSL 是同批原文相对 Llama tokenizer 的长度，不是字节压缩比或模型概率。图 2 用不同训练语料配比分别看代码、英语和多语；图 3 定义预切分能让 BPE 跨过哪些边界，图 4 才固定其它设置估词表规模。以同 32k 表行，Identity 的代码/多语 NSL 为 0.69/1.16，Punct 为 0.86/1.11；代码更短不代表域外更短。[表 2](https://arxiv.org/html/2402.01035v1#S3.T2)在同类 NL 1.5B/32k、500B 已见 token 下 Identity HumanEval/MBPP Pass@1 约 18.0/24.5%，低于 Llama 20.5/28.0%，同 token 也不等同原文曝光。

[图 4](https://arxiv.org/html/2402.01035v1#S2.F4)先固定长度量词表引起的时延，再与 NSL 组合估同原文成本；显存换算假定权重/KV 同精度，输入和输出不共享时都要增加词表参数，GQA 的 KV 头数、实际位宽/布局、batch 与上下文会改变交点，不能将估算当压缩部署实测。[图 6](https://arxiv.org/html/2402.01035v1#S3.F6)同 32k/1.5B 对照中，5B 的迁移差距约 50B 基本消失，个别 Pass@1 反转；[表 4](https://arxiv.org/html/2402.01035v1#S3.T4) FVT 初始化约 20.54/27.25% 对 No-FVT 18.41/25.00%，扩旧词表约 20.84/27.59%，不是不需要训练。Ch11 相邻段已分别解释 V/T/head 与 workload、输出粒度不是长度、词表和 checkpoint 联合迁移；此处的代码任务反侧和 5B/50B 是有限实例，不替书中通用阈值或另开 PRE。

### [Efficient Prompt Caching v1](https://arxiv.org/abs/2402.01173v1)

N153，[独立准入](../_sources/daily-20240206/INDEPENDENT_FIRST.md)标准证据口径 2 + 2 + 2 = 6；实际对读重要评价变化，不为旧方法重评分。[早稿](https://mlforsystems.org/assets/papers/neurips2023/paper40.pdf)已用可复用答案（而非语义改写相似）做蒸馏监督，有限样本分析和该人口的 0.85→0.92 也已有，结束时把缓存模拟列为后续。新版[§4.1／图 3](https://arxiv.org/html/2402.01173v1#S4.F3)构造 Natural Questions 近邻对、用 GPT-4 打可复用标签，再按原 embedding 分数排出交错标签的 37,382 对；旧 embedding 约 0.51 是该取样设计的结果，不是自然流量基线。0.81 为该新版验证切片的 ROC AUC，不跨稿拼成提升或退化。

[§4.3／表 1](https://arxiv.org/html/2402.01173v1#S4.T1)用测试集 250 正/250 负对随机展开 1,000 查询、空起始且容量无限；每种 embedding 各从试过的阈值取最好。BCE、SLD、初始嵌入的 54.0/52.4/46.0% 是 (正确命中−误命中)/250，并非命中率、线上延迟或 TTL。GPT-4 标注、索引与误命中后果仍需付费；答案复用不是对完全相同 token 前缀的 KV 中间状态复用。Ch76 现文已要求 evidence identity、版本/时效/权限与工作点精度和覆盖，不以新模拟替换生产 gate。

### [MoDE v1](https://arxiv.org/abs/2402.00893v1)

N15。[§4/表 6](https://arxiv.org/html/2402.00893v1#S5.T6)使专家在原任务目标之外学习彼此的输出或中间表示；多专家用平均输出作单一 teacher。Mfeat-karhunen 的 MoE／温和蒸馏／强蒸馏总体准确率 0.9450／0.9625／0.9450，专家一致性 0.0150／0.6125／1.000；各专家在自己分域的探针是强制把 gate 权重置 1，不等实际路由，也不能用不同分母的 gate 命中代任务收益。训练多路表示与监督、相似度和强度选择另计；原文不证明大模型稀疏训练的通信或线上净节省。

### [Recurrent Transformers with Dynamic Halt v1](https://arxiv.org/abs/2402.00976v1)

N54。[§3](https://arxiv.org/html/2402.00976v1#S3.SS1)将逐位置的停机改为整序列每轮一个概率；跨块 TLB 则改变历史如何交接，不能把两者等同。因果实验的 GUTLB 用累计方式限制全局统计不读未来。[表 2](https://arxiv.org/html/2402.00976v1#S3.T2)训练≤6 个运算符，7→12 个算子时 GUT 96→52%、去全局停机 80→46%、普通 Transformer 91→54%，并非长度越长越占优；[表 4](https://arxiv.org/html/2402.00976v1#S3.T4)的 ListOps/Text/Retrieval 中 TLB 50.35/83.55/86.54，GUTLB 40.88/82.25/84.58。预测停机、重复 block 与跨块保存均计费；ACT 辅助项是按停机概率对深度加权，两张对照表没有实测平均执行步数或尾延迟，不能用辅助项、最大深度或任务分数代替。

### [Specialized Language Models v1](https://arxiv.org/abs/2402.01093v1)

N109。[§3–4](https://arxiv.org/html/2402.01093v1#S3)以 A100 GPUh 度量通用训练（10–650）与域适应（0.3–120），另限在线模型大小及可用域内文本量；C4 通用预训、Pile 九域留出平均负对数似然后指数化。共享超网络或 MoE 可把域未知投入摊给多个域，域揭晓后 importance sampling 单独训练小模型，把费用推迟到域确定时；图 9 的重采样总费用随域数增加，不存在同时对单域和多域普遍最优的赢家。

[表 4](https://arxiv.org/html/2402.01093v1#S4.T4)的 650 GPUh 通用预训练、1M 域适应数据切片，普通小/大模型域内 PPL 18.2/14.4（未通用预训的小模型为 227.1）；这个大模型不满足小模型推理容量，不能作为同线上预算胜负。[表 5](https://arxiv.org/html/2402.01093v1#S4.T5)是独立的约 600 GPUh、64 专家选择对照：最常见簇 17.32、最低初始 loss 17.05、全部微调后择优 16.98；最后一项需 64 倍域适应账。资源和 PPL 都不能替代真实线上时延、已有域外质量或下游准确率；不借 v2 的定义或曲线。

### [Simulation of Graph Algorithms with Looped Transformers v1](https://arxiv.org/abs/2402.01107v1)

N118。[§§3–4](https://arxiv.org/html/2402.01107v1#S4)输入以至少 n+1 行的状态矩阵和另存邻接矩阵 A 表示；额外图注意力显式读 A，SCC 还用转置路径，不能作为普通 Transformer 从原文字串隐式学到图。使用 hardmax 的精确构造不等有限温度 softmax；在后者有误差时要单独界定容忍度。[Thm. 6.1](https://arxiv.org/html/2402.01107v1#S6.Thmtheorem1)在有理加权图上给一个 17 层、3 头、O(1) 层宽的 Dijkstra 循环构造；上限是节点 O(1/最小可表示转角) 且图直径 O(数值范围参数 Ω)。子过程的最小值选择本身需随节点数增加步骤，邻接表述并非 O(1) 状态。常宽固定的是构造的特征宽度，不是总步数、运行内存、统计可学性或有限精度通用性。只采普通理论机制，不给系统执行许可。

### [Truncated Non-Uniform Quantization for Distributed SGD v1](https://arxiv.org/abs/2402.01160v1)

N147。[§3–4](https://arxiv.org/html/2402.01160v1#S3)先截断梯度坐标再作有随机量化的非均匀编码，误差界分截断的偏差及量化方差；元素独立同分布、零对称是此分析条件，具体设计使用重尾的 Laplace 模型，不据此声明真实 Transformer 梯度满足。双端仍需分布/码本、截断范围及传输字节核验。[§5 图 2–3](https://arxiv.org/html/2402.01160v1#S5.F2)用 8 个客户端、AlexNet/MNIST，3-bit 时截断均匀 94.87%、截断非均匀 95.95%，32-bit 完整更新 96.91%；无截断的两组在该设置近乎不收敛。卷积和全连接分别估分布，图示通信预算不是带元数据/打包的网络计量，也未给真实 collective、墙钟或大模型收敛保证。

### [Integer Swin without GELU v1](https://arxiv.org/abs/2402.01169v1)

N151。[替代方法/表 2](https://arxiv.org/html/2402.01169v1#Sx4.T2)不是在不改权重时逼近 GELU，而是逐块换 ReLU 并向原模型再蒸馏，以移除相应浮点融合与 Q/DQ；不声称所有算子都成为整数。RTX 4090、推理 batch 128、1,000 次平均，同为 INT8 的 FasterTransformer→新路径 Tiny 17.04→15.01 ms、ImageNet Top-1 80.1→80.0%；Small 25.05→22.57 ms、83.0→82.5%。Tiny 的额外蒸馏 12 epochs、74 分钟，无蒸馏准确率低于 0.9%；旧 kernel、离线训练和实测部署各自计费，不由单卡吞吐条件推 B=1、其它后端或全链 SLO。

### [CorpusLM v1](https://arxiv.org/abs/2402.01176v1)

N154。[§2.3–2.5](https://arxiv.org/html/2402.01176v1#S2.SS3)以完整排名 DocID 列表训练生成排序，候选初始来自 BM25 和重排；外部 corpus 仍存在。连续解码先产 ID、再产引用文字、最后答题，不用多次重新组织输入；命中标识不认证生成引用真实存在、充分或权限有效。

[表 4](https://arxiv.org/html/2402.01176v1#S4.T4)的 Llama2/NQ 检索 passage R-Precision 为 44.10，去排名解码 41.20；[表 5](https://arxiv.org/html/2402.01176v1#S4.T5)同型号 NQ 另报下游 55.38，去解码 reference 51.88，两表不共享指标口径。表 6 的 T5 同 220M、所列 426.1M 内存下，连续/重组 pipeline 为 78.4/102.9 ms；对外基线的不同模型体量、存储结构与 corpus 不拿来配平。制备排名/引用监督、trie 与文档版本更新、生成参考的核验均付费；书中现有合法 ID、排序与对象映射边界仍成立。

### [Structured World Modeling via Semantic Vector Quantization v1](https://arxiv.org/abs/2402.01203v1)

N166。[§3/图 2](https://arxiv.org/html/2402.01203v1#S3.F2)先取对象槽，再按槽内分块以跨槽共享的对应码本量化，另训练先验来组合表示；让颜色和形状可分别组合，而不是让一个整槽码承载所有乘积组合。原文不保证每个槽或因子都对应可识别真值。[表 2](https://arxiv.org/html/2402.01203v1#S5.T2)三对象 2D Sprites 的 dVAE／SVQ FID 7.26／6.61，生成约束准确率 75.78／75.00%（人工查 128 样本）；也有 FID 和约束正确不同时改善的情况。[odd-one-out 对照](https://arxiv.org/html/2402.01203v1#S5.T5.2)冻结表示时 SVQ 用码本向量 OOD 99.1%、用索引仅 46.8%，读口不能擦掉。码本维护、训练先验和解码付费；静态合成图与有限数据不证明真实持续状态、控制或跨时预测。

### [Beyond the Answers v1](https://arxiv.org/abs/2402.01349v1)

N236。只取 [§3.3／表 9](https://arxiv.org/html/2402.01349v1#A1.T9)的普通 MMLU。当题保留四个选项，研究从不同排列抽四个而非穷举 24 个；会连续选同一个错误答案，所以 S_c 一致不等正确。Baichuan2-13B 0-shot 单一原序 70.21%，一致且全部判对 39.38%；增到六选项时原序 74.71% 而 Acc-H 29.42%，两种指标可反向。增项用非语义填项、减项随机删干扰项，同时改变难度/猜测分母和试次数，不当等义改写。需要按同题聚合与复跑付费，报告不取专业应用场景或普遍能力结论。

### [Boximator v1](https://arxiv.org/abs/2402.01566v1)

N343，仅本窗论文，不重报早期演示。[§4/表 4](https://arxiv.org/html/2402.01566v1#S5.T4)在冻结底座之外训练控制分支，严格空间框与允许更宽松活动的框不同；在 MSR-VTT 的 PixelDance + Boximator，Box/F0+Box mAP 0.349/0.365，去宽松框 0.235/0.274；取消冻结在 Box 0.354 略高、F0+Box 则 0.343，冻结不是各条件都赢。[表 1](https://arxiv.org/html/2402.01566v1#S5.T1)的 F0→F0+Box 将 FVD 从 113 改到 102，但 CLIPSIM 0.2890→0.2874，目标对齐、整体画质统计和文图一律分别读。控制分支训练、轨迹条件供应与视频采样付费；仅普通聚合，不采用身份或真实物体执行。

### [KB-Plugin v1](https://arxiv.org/abs/2402.01619v1)

N366。只取普通离线问答。[§4](https://arxiv.org/html/2402.01619v1#S4.SS2)用本库 triples 自监督做 schema 插件；程序诱导插件另用有标注源库及其变体学跨 schema 结构，目标库不用同量问答标注不等没有数据、没训练。[表 2](https://arxiv.org/html/2402.01619v1#S5.T2) WebQSP 的 57.2 F1 与有 oracle 主题实体的 61.1 不合并；[表 5](https://arxiv.org/html/2402.01619v1#S5.T5)未见 schema 项 WebQSP 完整 53.3、去 schema 37.6，GraphQ 已见且两臂带星号则完整 40.0、去 schema 70.9。源标签、库更新、本地训练、实体识别及真实查询都计费；不从离线 F1 或模型大小推实际服务开销和执行权限。

### [MAGDi v1](https://arxiv.org/abs/2402.01620v1)

N367。[§3](https://arxiv.org/html/2402.01620v1#S3.SS4)把普通数学和常识的多教师答法连成训练图；正链用于 next token，正负表示另有比较，图编码再加消息结构监督。图是离线训练资产，不表示学生推理也运行教师，也不以教师一致当真值。

[表 1](https://arxiv.org/html/2402.01620v1#S3.T1) Mistral-7B 五任务平均，单 GPT-4 教师 52.27；多教师只首轮 53.77，加入后续正确链 54.81，再纳负链 55.47，另加图监督 56.88。正确数据量与监督一起变化，不能把相对单教师全部差额归给图；最窄后两行才是图增量的证据。[图 4](https://arxiv.org/html/2402.01620v1#S5.F4)效率是生成 token 均值的倒数，不是吞吐、调用账或离线净省。教师多轮、训练图与判分、学生续训及真实负载仍要付费。

### [Transformers Learn Nonlinear Features In Context v1](https://arxiv.org/abs/2402.01258v1)

C396。主类 stat.ML。[独立原榜与日期联合界](../_sources/daily-20240206/INDEPENDENT_ADMISSION_A.md)以周五 v1 提交、`02-05 01:00Z` 名义公告下界和 [DataCite 正式登记](https://api.datacite.org/dois/10.48550/arxiv.2402.01258) `02:16:34Z`（`arxiv.content/findable`）限定当窗，不把登记当真实公告秒。

[§3／Thm. 3.3](https://arxiv.org/html/2402.01258v1#S3.Thmtheorem3)的 MLP 特征由慢时标演化，线性 Attention 在该特征固定时先按快时标求解；已知特征维数且协方差满足条件，才在分布化的约化损失上得到非全局点的下降/负曲率方向。[Thm. 4.3 与 Remark 4.4](https://arxiv.org/html/2402.01258v1#S4.Thmtheorem3)以光滑性及 Hilbert–Schmidt 条件刻画会收敛到严格鞍点的初始集；作者说明 Wasserstein 空间并无可直接使用的标准测度，不能把形式几何结论写成任意初始化或有限 SGD 的概率保证。图 1 的静态/联训及快慢时标观察不是普遍优化实测；真实特征维数改为 7 的失配组不能做到零 loss。快层求解、有限训练及非线性目标泛化都需另验。

### [BAT v1](https://arxiv.org/abs/2402.01591v1)

C416。主类 eess.AS。[独立日期联合界](../_sources/daily-20240206/INDEPENDENT_ADMISSION_A.md)的公告下界 `02-05 01:00Z` 与 [DOI 正式登记](https://api.datacite.org/dois/10.48550/arxiv.2402.01591) `02:24:38Z` 落北京同日；不是登记就是公开时刻。只取普通合成音频 QA 聚合。[表 3–4](https://arxiv.org/html/2402.01591v1#S5.T4)先用双耳声学表示、再以语言读出区分检测、方向/距离与问答。表 4 单耳+文本／双耳+文本的 reasoning BA 54.53／76.89，双耳单阶段 73.55；oracle 真值输入 99.10 不等真实感知负载。表 3 的部分方向与距离指标互有反侧，不能将精度差全部归给某一表征或训练步骤。合成有空间标签、双通道采集及额外感知训练都有成本，不从问答拟合推自然房间或人身定位能力。

### [DTS-SQL v1](https://arxiv.org/abs/2402.01117v1)

N125。只取 Spider 的良性离线评估。[表 3](https://arxiv.org/html/2402.01117v1#S3.T3)同 Mistral-7B 的完整表微调／两阶段／完美 schema oracle，执行准确 71.9／78.6／86.6%，EM 70.9／73.3／80.7%。[表 5](https://arxiv.org/html/2402.01117v1#S3.T5)的同 Mistral schema 完全匹配率从 Spider 91.1 降到 Spider-SYN 85.3，说明前置选择会漏，不等 oracle。改动同时改变 schema 可见内容、两段微调与在线工作，不从执行准确率归因纯 schema 裁剪或等预算提速。仅用无副作用离线评价。

### [ReEvo v1](https://arxiv.org/abs/2402.01145v1)

N137。仅普通组合优化聚合。[表 7](https://arxiv.org/html/2402.01145v1#S6.T7)每条件三次，在白盒 TSP100 的同目标下，无反思最优差距 9.21±0.41，完整 8.40±0.02；只去长期/短期反思 8.61±0.21／8.46±0.01。样本及搜索预算有限，误差项不认证更快或非参数推广；离线生成、反思、评分与搜索成本分开。只保试验对照，不采用流程、配置或真实自治结论。

### [CoBSAT v1](https://arxiv.org/abs/2402.01293v1)

N209。[表 2](https://arxiv.org/html/2402.01293v1#S6.T2)把图像换成详细文字说明，对照的是图像生成与纯文字任务两套协议；Qwen-VL 2-shot 在 Color-I 图像／文字 0.475／0.854，Color-II 0.457／0.272 反向，不得据此判文字恒优或图像只需转述。真实任务不一定预有正确描述，说明制备、额外 tokens、图像生成和各自评价均需预算。不同 shot、生成属性、模型和评分器不得混为单个能力刻度。

### [LVLM Hallucination Mitigation v1（仅防御聚合）](https://arxiv.org/abs/2402.01345v1)

N234。仅取 [表 4](https://arxiv.org/html/2402.01345v1#S3.T4)的防御结果。作者截短输出末尾形成等长度比较；同 BakLLaVA greedy 的句子级幻觉指标 C_s 44.00→38.96，而 InstructBLIP-7B sampling 52.52→53.08。方法改了生成格式，长度控制仍不等内容相同，也不能由训练分布相关性推出唯一因果；解码约束、不同生成模式回归和人工质量评价须另计。不采用诱导试验、操作或复现。

### [Style Vectors v1（仅普通输出诊断）](https://arxiv.org/abs/2402.01618v1)

N365。只取文本风格的受限输出质量诊断。[图 5](https://arxiv.org/html/2402.01618v1#S4.F5)和[附录图 12–13](https://arxiv.org/html/2402.01618v1#A4.F12)分开比较从样本文本估计的统计方向与拟合出的方向；图 12 对普通主观问题的一组拟合条件，作者明示多数输出不是完整句。风格分类打分能够移动，不足以证明完整、语义等价或事实不变；不同图的方向集合不一，不拼成严格等量训练的唯一因果。构造/拟合、生成和独立质量复核付费，不收实现、操纵参数或规避用途。

### [CodeAct v1（仅良性单调用聚合）](https://arxiv.org/abs/2402.01030v1)

N79，只审本窗 v1 论文，旧项目工件不按首发收入。[§2.2 表 2](https://arxiv.org/html/2402.01030v1#S2.T3.3)的 API-Bank level 1 每题只核一次普通调用，成功按返回值与标答匹配；三种表示依代码式／JSON／文本，CodeLlama-34B 为 17.3/12.0/16.8%，7B 为 12.5/12.0/17.0%，偏好随模型改变。没有多步恢复、开销配平或安全与授权评价，不能推可执行程序比受限接口净优；实现、工具配置、多轮自调试和执行程序均不采用。

### [FIKIT v4 → v5](https://arxiv.org/html/2311.10359v5#S4.T3)

R576。[v4 §4](https://arxiv.org/html/2311.10359v4#S4)已有识别 kernel、插入优先任务及平均 JCT；[v5 图 21／表 3](https://arxiv.org/html/2311.10359v5#S4.T3)新增连续高优任务背景下低优任务每秒注入一次的 100 秒窗口，10 组同 GPU 模型配对，低优 JCT 变异系数约 0.095–0.164（样本标准差相对均值），不是 P95/P99，也不是空闲 GPU 基线。反向条件下[图 19](https://arxiv.org/html/2311.10359v5#S4.F19) DeepLabV3-ResNet50 与 ResNet101 同 GPU 时高优 JCT 有反退。队列等待、插入机会与不同强度工作负载须配对，不能把均值/变异换成 LLM 请求、token 尾延迟或所有共置净收益。

### [CBQ v1 → v2](https://arxiv.org/html/2312.07950v2#S4.T7)

R596。[v1 §4](https://arxiv.org/html/2312.07950v1#S4)已包含跨块依赖和 LoRA-Rounding 等分项；[v2 表 7](https://arxiv.org/html/2312.07950v2#S4.T7)才列离线 GPU 小时，例如 LLaMA-30B OmniQuant 7.3h／CBQ 2.1h、65B 14.4h／4.3h。QLLM 星号在 LLaMA2，不与这两者当同代严格配对。新增 [OPT 表 9](https://arxiv.org/html/2312.07950v2#A1.T9)里 W4A16/WikiText2 的 OPT-2.7B GPTQ 12.82／CBQ 13.58 PPL 反退，不能用更快离线阶段或其它位宽代当前质量；校准样本、模型代际、后端包装/解包和实际推理要另验。

### [DSPy Assertions v1 → v2](https://arxiv.org/html/2312.13382v2#S5.F2)

R603。限定良性离线 QA/测验。[v1 Hotpot 对照](https://arxiv.org/html/2312.13382v1#S5.T1)已有断言/回退；[v2 表 1／图 2](https://arxiv.org/html/2312.13382v2#S5.F2)以 Vanilla、只在运行期开断言、原编译、只在示例编译期用断言及两者同时用的条件分账。在 QuizGen，作者报有效题比例 30.5%（无断言）→70.5%（仅运行期）→87.2%（编译与运行期）；长文问答则有建议通过增加而答案包含没有同步变好的反侧。有效格式不是正确答案或独立证据；示例制备、回退/重复调用和结果核验不是同预算，未授自主执行。

### [Activation Beacon v1 → v2](https://arxiv.org/html/2401.03462v2#A4.F6)

R610。[v1 §3](https://arxiv.org/html/2401.03462v1#S3)已有 beacon 凝聚与长度/资源评价；[v2 附录 D 图 6](https://arxiv.org/html/2401.03462v2#A4.F6)在同一历史区间各保存粗、细压缩版，默认读粗，BM25 选中少数区间时用其细版替换而非将粗细重复拼接。合成 passkey 每长度重复 5 次，只有 beacon 在 8K 准确、16K 及以后不能准确回忆；模糊分表示部分数位、不是整串命中。合 BM25 的 100% 限原图各长度和检索成功，不能授无损压缩或真实召回保证。[附录 C 图 5](https://arxiv.org/html/2401.03462v2#A3.F5)是与位置扩展策略组合的长书 PPL，不是百万 token 用户问答。两套编码/驻留、索引、回取及位置兼容皆为新增成本；证据仅保留这一有限反例。

### [CPO v2 → v3](https://arxiv.org/html/2401.08417v3#A9.T16)

R620。[v2 §3](https://arxiv.org/html/2401.08417v2#S3)已有 CPO 偏好与 NLL 组合；[v3 表 16](https://arxiv.org/html/2401.08417v3#A9.T16)新增保留 DPO 参考项但加 NLL 的控制。xx→en 的 XCOMET：DPO 86.58／DPO+NLL 89.05／CPO 89.11，en→xx 为 92.25／93.53／94.05；既支持 NLL 有差额，也显示两方向差额不相同。表列 DPO 两臂与 CPO 的 2×/1× 内存与 FLOPs/token 是比较口径，不是实测墙钟。[表 15](https://arxiv.org/html/2401.08417v3#A8.T15)另以非 COMET 的 BLEURT-20 对比 ALMA-13B-LoRA 与 ALMA-13B-R，方向均值 73.96→74.79、75.02→76.04；这不是同三个目标重新做的随机对照，不推通用偏好/人评。

### [Sparse Fine-Tuning v1 → v2](https://arxiv.org/html/2401.16405v2#A4.T5)

R638。[v1 表 3](https://arxiv.org/html/2401.16405v1#S4.T3)已有稀疏适配/LoRA 的同任务成本，不能重报。只采用 [v2 附录 D 表 5](https://arxiv.org/html/2401.16405v2#A4.T5) LLaMA2-7B/Flan v2 子集的 SpIEL-AG 支集调度：Linear 间隔 10/20 时 MMLU 52.0/50.7、TyDiQA 56.4/56.2，Linear 40 的 TyDiQA 56.5 却无较高 MMLU；同间隔也有 cosine 反侧。没有选出统一调度，作者建议更密频率仅适用于所测配置；支集更新、优化器状态维护及调参仍需计费，不能据此改已有 SFT/LoRA 全链判断。

### [EXO v1 → v2](https://arxiv.org/html/2402.00856v2#S4.T2)

R673。[v1 表 2](https://arxiv.org/html/2402.00856v1#S4.T2)对[v2 表 2](https://arxiv.org/html/2402.00856v2#S4.T2)的 Anthropic-HH，带 Reward Model 组中 PPO 的胜率从 74.3/73.5/64.5/49.0 更正到 75.0/74.0/66.5/52.0；前两列 Reward Model、后两列 GPT-4，各对 SFT/Chosen。这会收窄同表对部分基线的差距，不是 EXO 行变动（两行均相同），TL;DR 表 1 也未见数值变动。§3.2 新写 SFT 参考可来自同域 SFT 或 chosen completions 缓和分布差；没有证明该说明导致本次重跑、同预算或改变 forward/reverse KL 原结论。

### [Qwen1.5 公开制品与加载接口](https://github.com/QwenLM/Qwen3/blob/221b62ae9fbd36559a0f8408144f419ba27fa0bf/README.md)

Qwen1.5。[固定官方 README](https://raw.githubusercontent.com/QwenLM/Qwen3/221b62ae9fbd36559a0f8408144f419ba27fa0bf/README.md)标 02-05 released；关联[14B-Chat 确版模型卡](https://huggingface.co/Qwen/Qwen1.5-14B-Chat/raw/758e952bcae8b90a521ca193c291e3fadb2b3ef1/README.md)称 32K 标称支持、Transformers ≥4.37.0、无需额外 remote-code 加载。该[固定树](https://huggingface.co/api/models/Qwen/Qwen1.5-14B-Chat/tree/758e952bcae8b90a521ca193c291e3fadb2b3ef1)实见八片 safetensors、索引和 tokenizer，是一个可定位制品证据。作者发布声明和同日对象共同支撑本窗系列制品事件，不将 Git/HF 提交秒说成可见时刻，不重报标 02-04 的博客、后加 MoE 或每个尺寸的首发。分架构注册、分片/词表、chat 版本、运行时硬件容量和长上下文正确率分别验收；这里未下载权重或起服务，32K 标称值不是可用质量、延迟或运行验证。

## 5. 缺口与下一步

- **本窗终态保留：机构历史切片。** [机构原始记录及停止位置](../_sources/daily-20240206/DISCOVERY.md#机构切片接续)列明：Google Pubs 和 Meta FAIR 缺当窗可定日的目录或具名全文；DeepSeek Math 缺对应公开制品的当窗公告或存档，不以资产修订推公众可用；Moonshot、智谱 Research、百度 ERNIE、MiniMax 缺当窗技术目录或可定日具名原件；Seed 需要未返回的官方实体、同期日级清单或具体论文原件。不据不可达、只见近邻或结果缺数写零发布，不用于正面证据、Books 或无遗漏断言。材料到达后按来源定点复核，不重扫整日。
- **已判定排除 R575：** [v1 §5](https://arxiv.org/html/2311.10189v1#S5)已有 KNN、CNN 和多 FPGA 主机制；[v2 图 17 及同节](https://arxiv.org/html/2311.10189v2#S5.F17)确实补单卡 TAPA 以区分旧 Vitis 与新 CNN 网格映射，另有 KNN 单/多卡对照。固定 FPGA 台架不能为本项目大模型算子、训练并行或 runtime 建立新的可迁移选择，按[独立校准](../_sources/daily-20240206/INDEPENDENT_ADMISSION_B.md)不纳入；不称两版无变化。
- **本窗外部保留：ChatGLM3 #823。** 已留存的官方主分支提交列表只支持 [合入对象](https://github.com/zai-org/ChatGLM3/commit/c2c6ddf978aa19f1bea95d7d90aa59f2bce7e8e7)及 UTC 02-05 14:46:16；作者此前的 PR 和 PR/files 原始响应未落本地，不能代替可独立核对的逐文件差分。[独立请求](../_sources/daily-20240206/INDEPENDENT_ADMISSION_B.md)两端均 403，停止访问，不重试、不绕行。仅收到已合法留存的官方 PR/files 原件或可独立核的官方固定合入差分，才定点重开 #823 并核依赖和配置变更；当前不作候选、正面证据或 Books 判断。
- **单件日期保留 N369：** [原榜 v1](https://arxiv.org/abs/2402.01622v1)与 [02-02 固定项目 README](https://github.com/OSU-NLP-Group/TravelPlanner/blob/4d668f33431aaae688b9a6162561f464b8356f70/README.md)的事件不同，后者已有基准资产而 Paper 链为空；[当窗官方项目回放 UTC 01:56:53](https://web.archive.org/web/20240205015653id_/https://osu-nlp-group.github.io/TravelPlanner/)的 Paper/arXiv 两个链接均空；[02-05 02:16:08 UTC README](https://github.com/OSU-NLP-Group/TravelPlanner/blob/73b72313fc8fcc7e06bde653c190730666b6ceeb/README.md)已链同一 arXiv，提交不是公众可见时刻。独立指出 [kirH8xw6YA](https://openreview.net/forum?id=kirH8xw6YA) 具名旧稿信号，验证页不绕过。待有带日期且可合法获取的作者公告、公开版本日志或同期归档，再对同核心正文／实质差额作定点判断；当前不计入正式候选或 Books，不阻塞其余事项。
- **范围限制：** 混元保持暂停，仅用户授权后重开；不把未查作为零命中。Nomic Embed 作者 [02-01 发布](https://www.nomic.ai/news/nomic-embed-text-v1)同页挂出技术报告，2 月 5 日榜为后续归档；不改已有候选日期，也不纳入本窗。

## 6. 复核

复核者：主会话（非本日报作者）
结论：通过

按 [首批确定证据](../_sources/daily-20240206/INDEPENDENT_EVIDENCE_FIRST.md)与[其余 28 项和来源复核](../_sources/daily-20240206/INDEPENDENT_EVIDENCE_FINAL.md)验收全部 31 个家族及 Books 处置。核实官榜 674 项仅作主题筛选、两项 Cross 的日期联合边界、重要版本差额与分层排除，修正 N109 不同 GPUh 的对照分账。无实际书稿修改，无需写后验收。保留项只按 §5 条件重开，不参与通过判断。

机器校验：V3 格式、日期、来源、评分、引用与状态校验通过，仅作结构检查。
