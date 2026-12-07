# Daily Research — 2024-07-19

**规范：** V3
**窗口：** 2024-07-18 ～ 2024-07-18
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-03T02:20:53+08:00

## 1. 结论

长序列的三类成本不能混报：GoldFinch 缩小的是每个历史位置的持久表示，固定层数下线性 Prefill 仍伴随每步 Decode 全历史扫描；MEMO 改的是反向计算前的训练激活驻留与临时内存碎片，不缩减推理 KV；Patch-Level Training 先用较短的 patch 序列节省训练计算，再付出恢复逐 token 目标的训练预算。GoldFinch 的共享表示重建分支已整合到 [MODEL-LONG-CONTEXT](../../../../books/part-02-model/22-long-context.md#共享全局历史与增加计算深度可以分别设计)，未把局部压缩、可运行长度或理论计算量写成生产吞吐。

本窗审阅 35 个唯一家族（33 首次论文或正式发布、2 重要修订），其中 6 项深入、29 项标准；书稿 1 处整合、2 项已有覆盖。原始 CS 公告有 434 New、34 Cross、323 Replacement（入口条目数，不是研究候选池或逐篇审阅分母）。本日来源范围、排除与精确重开条件见[发现记录](../_sources/daily-20240719/DISCOVERY.md)和 §5。未复现实验、未验证生产运行。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [官方 RSS](https://openai.com/news/rss.xml)查北京 07-18 两条并读原始公告；07-17 Prover-Verifier Games 窗外 | 已检查 | RSS 不是全部出版物；未公开内部架构与完整测试 |
| SRC-ANTHROPIC | [News 日期切片](https://www.anthropic.com/news?subjects=alignment)核 07-09、11、16、17 与下一 08-01，另作官网域定点补检 | 已检查 | 可检入口未见当日技术发布，不宣称全部研究无遗漏 |
| SRC-GOOGLE-AI | [Google Research 七月档](https://research.google/blog/2024/07/) 7 行，其中 07-18 两行；[DeepMind 刊物精选](https://deepmind.google/research/publications/page/4/)与 [07-19 ICML 预告](https://deepmind.google/blog/google-deepmind-at-icml-2024/)只用于定日期。本日代码迁移为原始技术说明，另一行范围外 | 已检查 | 现存 Blog/精选页不是完整论文出版索引 |
| SRC-META-AI | [FAIR 6 月发布](https://ai.meta.com/blog/meta-fair-research-new-releases/)至 [Llama 3 技术报告 07-23](https://ai.meta.com/research/publications/the-llama-3-herd-of-models/)，官网目标日专题补检 | 受阻 | 未恢复 FAIR 本窗完整出版切片；边界见 §5 |
| SRC-QWEN | [官方 RSS](https://qwenlm.github.io/blog/index.xml)核 06-07 Qwen2 与 08-08 Qwen2-Math 之间 | 已检查 | 现存 Feed 窗内无匹配技术项 |
| SRC-DEEPSEEK | [官方更新](https://api-docs.deepseek.com/updates/)可见 06-28 → 07-24/25；[组织项目](https://github.com/deepseek-ai)及官网域目标日定点 | 受阻 | 更新与现有项目首页不足以覆盖当日完整研究档 |
| SRC-MOONSHOT | [Kimi changelog](https://platform.kimi.com/blog/posts/changelog)可见 07-10 → 07-31；[组织项目](https://github.com/MoonshotAI)及官网域目标日定点 | 受阻 | 无可核的当日完整技术历史切片 |
| SRC-TENCENT-HUNYUAN | 整源及不可拆分的交叉路径按用户要求暂停 | 受阻 | 未访问，不记零命中；仅用户恢复才重开 |
| SRC-ZAI | [官方 Research](https://www.zhipuai.cn/zh/research)、[官网新闻页 3](https://www.zhipuai.cn/zh/news?page=3)、[发布说明](https://docs.z.ai/release-notes/new-released)与目标日定点 | 受阻 | 现存 Research/Release 未还原 2024-07-18 技术目录 |
| SRC-BYTEDANCE-SEED | [2024 技术论文](https://seed.bytedance.com/en/public_papers) US/CN cursor 0/20/40 均至停止；US 近邻 07-10、07-29；[技术 Blog](https://seed.bytedance.com/en/research) 2024 按地区分别读取至停止 | 受阻 | 原始响应返回条数与 total 不一致，Blog 只恢复到 10 月下界 |
| SRC-BAIDU-ERNIE | [千帆 2024 年 7 月更新](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj)读 07-18 三行，查[文心技术 Blog](https://ernie.baidu.com/blog/zh/)目标日；DPO 增 LoRA 选项及计费/API 变更不构成机制增量 | 受阻 | 平台更新不是当日完整研究档 |
| SRC-XIAOMI-MIMO | [MiMo 首代项目](https://github.com/XiaomiMiMo/MiMo)与[小米 2025 一季度披露](https://ir.mi.com/static-files/ad8fe815-6b9f-4ee5-bd3c-5a83c1c76f9a#page=3)晚于窗口 | 不适用 | 无 |
| SRC-MINIMAX | [中文](https://www.minimaxi.com/blog)、[英文](https://www.minimax.io/blog)技术入口，[Agent Tech Blog](https://agent.minimax.io/docs/techblog)及官网域 2024-07-18 定点 | 受阻 | 当前入口未覆盖 2024-07-18 技术切片 |
| SRC-ARXIV | [7 月 18 日原始 CS new 公告](https://web.archive.org/web/20240718014944id_/https://arxiv.org/list/cs/new)显示三段完整；按主线主题和同义词、相关标题补检、跨类去重，修订定点对照 | 已检查 | 主线覆盖不等全学科召回；检索切片见[原始记录](../_sources/daily-20240719/DISCOVERY.md) |
| 表外：[Mistral 与 NVIDIA 共发 NeMo](https://mistral.ai/news/mistral-nemo/) | 仅定点查 07-18 Mistral NeMo 原发布事件及作者权重卡，[NVIDIA 同日 Newsroom](https://nvidianews.nvidia.com/news?page=115)同家族；未扫描 Mistral 周频新闻 | 已检查 | 首发的 FP8 无损描述未给可比测量，明确不采用 |

按需未触发当日新会议批次；工作坊/会议标注只用于具名论文身份检查。指定 OpenReview 对象及替代路径不访问，亦未扫描周频组或历史 Catchup。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [GPT-4o mini](https://openai.com/index/gpt-4o-mini-advancing-cost-efficient-intelligence/) | 2024-07-18 | 在较低标价模型的实际 API 发布中引入训练式指令优先级，仍须独立验收行动权限；2 + 2 + 2 = 6 | 深入完成 | 仅报告：历史模型发布及厂商行为声明 |
| [ChatGPT Enterprise 合规与管理工具](https://openai.com/index/new-tools-for-chatgpt-enterprise/) | 2024-07-18 | 在二元开关之上加入域级 Actions 控制，并提供工作区可导出审计面；2 + 2 + 2 = 6 | 深入完成 | 仅报告：历史平台发布边界，非安全保证 |
| [Accelerating code migrations with AI](https://research.google/blog/accelerating-code-migrations-with-ai/) | 2024-07-18 | 多文件迁移用静态关联扩边、编译/测试反馈和维护者审批分开提议、验证与提交；2 + 2 + 2 = 6 | 标准完成 | 仅报告：单一内部工作流与案例 |
| [Mistral NeMo](https://mistral.ai/news/mistral-nemo/) | 2024-07-18 | 权重可用不等 tokenizer 可替换；新 Tekken 的分语言分词密度对相同原文预算有实际影响；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MODEL-TOKENIZER` [Ch11 Fertility](../../../../books/part-02-model/11-tokenizer.md#fertility-是-language--domain-的成本与可达性合同) |
| [Adaptive Draft-Verification (ADED)](https://arxiv.org/html/2407.12021v1) | 2024-07-18 | 从固定检索切换到由实际提交 token 更新的轻量 proposal 统计；2 + 2 + 2 = 6 | 标准完成 | 仅报告：局部草稿方案，非普遍无损/服务收益 |
| [Understanding Transformers via N-gram Statistics](https://arxiv.org/html/2407.12034v1) | 2024-07-18 | 将模型输出与多个统计规则作逐例拟合、短上下文损失作过拟合诊断；2 + 1 + 2 = 5 | 标准完成 | 仅报告：代理诊断，不能代因果或 held-out |
| [Situated Instruction Following](https://arxiv.org/html/2407.12061v1) | 2024-07-18 | 把导览后对象或人位置变化放进评价，分解感知执行与对指令的动态解释；2 + 2 + 2 = 6 | 标准完成 | 仅报告：模拟家居与代理感知 |
| [Co-Designing Binarized Transformer and Hardware Accelerator](https://arxiv.org/html/2407.12070v1) | 2024-07-18 | 用带权三值拆分训练衔接二值权重、低位激活与专用流式布局；2 + 2 + 2 = 6 | 标准完成 | 仅报告：BERT/FPGA 组合 |
| [RM-LoRA](https://arxiv.org/html/2407.12074v1) | 2024-07-18 | 名义 rank 不等实际更新子空间；用正则和梯度掩码比较等/低参数预算；2 + 1 + 2 = 5 | 标准完成 | 仅报告：LoRA 适配的局部经验 |
| [Tiled Bit Networks](https://arxiv.org/html/2407.12075v1) | 2024-07-18 | 从逐权重存二值转为按层物理重用可学习 tile，训练和消费接口一起改变；2 + 2 + 2 = 6 | 标准完成 | 仅报告：局部视觉部署，无 LLM 外推 |
| [GoldFinch](https://arxiv.org/html/2407.12077v1) | 2024-07-18 | 持久保存共享压缩表示，读时重建逐层 K/V；分开 Prefill 构造与 Decode 读取；3 + 2 + 2 = 7 | 深入完成 | 整合：`MODEL-LONG-CONTEXT` [Ch22 共享全局历史](../../../../books/part-02-model/22-long-context.md#共享全局历史与增加计算深度可以分别设计) |
| [Better RAG using Relevant Information Gain](https://arxiv.org/html/2407.12101v1) | 2024-07-18 | 选文档集合覆盖可能的相关证据，而不把相似和多样当两个独立阈值；2 + 2 + 2 = 6 | 标准完成 | 仅报告：特定检索表达、设置和评估 |
| [MEMO](https://arxiv.org/html/2407.12117v1) | 2024-07-18 | 将张量/Token 级交换与重算、层内/层间地址规划联合验收；2 + 3 + 2 = 7 | 深入完成 | 已有覆盖：`TRAIN-DISTRIBUTED-TRAINING` [Ch36 组合峰值](../../../../books/part-04-training-system/36-distributed-training.md#training-memory-contract-必须覆盖组合峰值) |
| [Bellman Diffusion Models](https://arxiv.org/html/2407.12163v1) | 2024-07-18 | 将策略占用分布的 Bellman 流约束移到扩散噪声层，而非把未来完整轨迹都逐步滚出；2 + 1 + 2 = 5 | 标准完成 | 仅报告：推导证据，不承担 World Model 验收 |
| [Beta Sampling](https://arxiv.org/html/2407.12173v1) | 2024-07-18 | 固定采样步预算下可按频段变化测试两端加密而非均匀网格；2 + 1 + 2 = 5 | 标准完成 | 仅报告：两种图像模型采样器 |
| [A Closer Look at Benchmarking Self-Supervised Pre-training](https://arxiv.org/html/2407.12210v1) | 2024-07-18 | 同域探针可排序但不保证域外绝对分数；对 Backbone 和特征规一进行拆分；2 + 2 + 2 = 6 | 标准完成 | 仅报告：图像分类与有限的迁移协议 |
| [Mindful-RAG](https://arxiv.org/html/2407.12216v1) | 2024-07-18 | 图中已有正确事实也会因查询意图或图拓扑失配而漏用；2 + 1 + 2 = 5 | 标准完成 | 仅报告：两套知识图谱问答 |
| [When can transformers compositionally generalize in-context?](https://arxiv.org/html/2407.12275v1) | 2024-07-18 | 未见组合的任务状态可读出却未被执行器正确消费；显式瓶颈改变取舍；2 + 2 + 2 = 6 | 标准完成 | 仅报告：合成模块生成任务和 OOD 调参限制 |
| [Spectra](https://arxiv.org/html/2407.12327v1) | 2024-07-18 | 同参数、同模型存储与同指标是不同对照；原生三值与 GPTQ 的相对排序随评价目的变化；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受限规模的训练/量化质量，不给执行承诺 |
| [ProcTag](https://arxiv.org/html/2407.12358v1) | 2024-07-18 | 用模型生成的处理过程而非题面文字做指令子集覆盖代理；2 + 1 + 2 = 5 | 标准完成 | 仅报告：文档切片、伪过程并非执行轨迹 |
| [NavGPT-2](https://arxiv.org/html/2407.12366v1) | 2024-07-18 | 将局部视觉语言表示与有历史的拓扑动作策略分开，保留可解释输出但不把它当控制信号；2 + 2 + 2 = 6 | 标准完成 | 仅报告：模拟导航与未闭合的理由一致性 |
| [Flow Matching Imitation Learning for Multi-Support Manipulation](https://arxiv.org/html/2407.12381v1) | 2024-07-18 | 用接触切换时钟连接生成轨迹和全身控制，不把生成的端点当已执行动作；2 + 2 + 2 = 6 | 标准完成 | 仅报告：模拟对照及受限真实机器人示例 |
| [Mamba-PTQ](https://arxiv.org/html/2407.12397v1) | 2024-07-18 | 固定大小递推状态不免除线性激活离群值；用去通道和 W/A 对照定位 PTQ 失效；2 + 1 + 2 = 5 | 标准完成 | 仅报告：Mamba-1 部分张量所见，未验证状态全低比特 |
| [Test-Time Adaptation with State-Space Models](https://arxiv.org/html/2407.12492v1) | 2024-07-18 | 冻结底座上维护跨批变化的类别原型；同最后一层适配有表征失效边界；2 + 1 + 2 = 5 | 标准完成 | 仅报告：视觉分类，不给自动上线许可 |
| [On Initializing Transformers with Pre-trained Embeddings](https://arxiv.org/html/2407.12514v1) | 2024-07-18 | 迁移词向量时把已有语义结构、初始化分布和加性位置尺度分开比较；2 + 1 + 2 = 5 | 标准完成 | 仅报告：小模型翻译、分类与加性位置 |
| [E5-V](https://arxiv.org/html/2407.12580v1) | 2024-07-18 | 共享语义读口可让纯文本对比训练影响既有视觉表示检索，而非每次都需补新图文对；2 + 2 + 2 = 6 | 标准完成 | 仅报告：已有视觉对齐，不能从零跨模态 |
| [ARTEMIS](https://arxiv.org/pdf/2407.12638v1) | 2024-07-18 | DRAM 内随机乘法、模拟累加与按 token 分配 bank 的组合；2 + 2 + 2 = 6 | 标准完成 | 仅报告：电路/系统仿真与任务精度近似 |
| [Patch-Level Training for Large Language Models](https://arxiv.org/html/2407.12665v1) | 2024-07-18 | 先在低时间分辨率上学习，再专项校准逐 token 目标，训练阶段预算不能只看执行步数；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受测阶段分配与评测，未给通用 schedule |
| [MoME](https://arxiv.org/html/2407.12709v1) | 2024-07-18 | 对任务干扰，分开在视觉特征对齐/混合和语言侧低秩 adapter 专化；2 + 2 + 2 = 6 | 标准完成 | 仅报告：特定多任务与训练混合 |
| [SlimFlow](https://arxiv.org/html/2407.12718v1) | 2024-07-18 | 单步与小网络共同蒸馏；形状不匹配时显式处理初始化和低成本监督；2 + 2 + 2 = 6 | 标准完成 | 仅报告：小图像 U-Net 及作者 FID |
| [CHOSEN](https://arxiv.org/html/2407.12736v1) | 2024-07-18 | 联合 DDR 布局、近似非线性和受资源约束的 tiling 搜索；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受测 FPGA 编译/执行配置 |
| [LookupViT](https://arxiv.org/html/2407.12753v1) | 2024-07-18 | 高分辨率 token 仍留轻量路径，重计算只放到可双向交换的固定小集合；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受测视觉编码器，不等于 LLM 的精确 KV 复用 |
| [VD3D](https://arxiv.org/html/2407.12781v1) | 2024-07-18 | 联合时空 transformer 不能照搬独立时间层的相机控制，改用 patch 对齐的射线表示与受控分支；2 + 2 + 2 = 6 | 标准完成 | 仅报告：低分辨率 base 控制，不承担完整世界状态一致性 |
| [Auto-Regressive Next-Token Predictors are Universal Learners v2](https://arxiv.org/html/2309.06979v2) | 2024-07-18 | 重要修订：小型线性 AR 文本生成由例子扩为显式 GPT-4 与语法工具评价；不重复评分 | 深入完成 | 仅报告：小样本评价补足，不扩大理论外推 |
| [TaylorShift v2](https://arxiv.org/html/2403.02920v2) | 2024-07-18 | 重要修订：新增可比 head-width 切片和实现/归一化适用条件；不重复评分 | 深入完成 | 仅报告：非因果 encoder 结果，不移植长度阈值 |

## 4. 证据与知识整合

### [GPT-4o mini](https://openai.com/index/gpt-4o-mini-advancing-cost-efficient-intelligence/)

07-18 公告的 “Built-in safety measures” 把它称为首个在 API 应用该作者指令优先级方法的模型；[同方法论文](https://arxiv.org/abs/2404.13208v1)不是当天新论文。可采用的是部署行为目标与历史发布边界，不是未知失败率或对外部工具的授权。产品当日是文本、图像输入一侧支持，公告给 128K context、16K 最大输出及与 GPT-4o 共享 tokenizer；公布的每百万输入/输出 token 分别为 $0.15/$0.60，是当时报价，不是推理机每请求实际成本。基准页脚明确本人模型用 simple-evals 及 API assistant system message，竞品取作者披露、HELM 和自复现中的最大值，不能视为全统一协议。架构、参数、量化、硬件、时延工作负载与本 release 单独的安全对照为 Not Disclosed。本项触发深审的是防守约束上产品，而非低价或发布名；[Ch74 输入的来源与优先级](../../../../books/part-07-agent/74-prompt.md)不应从历史产品声明增加通用保障。

### [ChatGPT Enterprise 合规与管理工具](https://openai.com/index/new-tools-for-chatgpt-enterprise/)

原发布正文 “Programmatic control” 与 “Expanded GPT controls” 分别提供工作区有时间戳的交互记录/集成点，及从全开/全关改为管理员批准域的 Actions 出口控制。前者是证据面，后者是策略面；有日志不证明阻断，已准域也不认证所有请求或数据。SCIM 是文中下一周计划；网页顶部 2025-12-11 的不可变时间窗日志更新不倒灌 2024。厂商未披露全部执行条件、事件完整性或独立对照；只报告具体控制已发布，不新增 Ch72 的防御承诺。

### [Accelerating code migrations with AI](https://research.google/blog/accelerating-code-migrations-with-ai/)

“Change creation workflow” 和 32→64 位 ID 案例：由工程师、代码索引与静态工具限定目标并用符号引用扩边；分组形成模型候选，跑编译/单测并可根据反馈修订，验证后由维护者审核实际变更。旧 [DIDACT](https://research.google/blog/large-sequence-models-for-software-development-activities/)和[构建修复](https://research.google/blog/safely-repairing-broken-builds-with-ml/)已公开训练与局部反馈，新增是跨文件对象、验证和提交职责的实际组合，不将 [2025 技术文稿](https://arxiv.org/abs/2501.06972v1)倒作当日正文。作者的 80% 指已合入 CL 中模型所写修改，约 50% 工期是工程师估计，不是随机或同预算对照，也不表征候选失败覆盖。测试可由同流程修改，须保留独立验收与人审；固定 Google 内部栈证据不改变通用工作流。

### [Mistral NeMo](https://mistral.ai/news/mistral-nemo/)

作者公告的 Tekken 段与图对照原有 SentencePiece 和 Llama 3 tokenizer；在受测语言及代码上由同一原文占 token 数决定上下文预算，不把压缩图当任务质量或通用成本比例。12B、128K 名义窗口、公开 base/instruct 权重、Apache 2.0 均是该家族发布事实；API 与 NIM 是不同交付表面而非新研究家族。作者未给 FP8/BF16 同 workload、batch、长度、SLO、硬件和任务切片的完整对照，故不采“无损”、普遍同延迟或任意 Mistral 7B 部署即插即用。Ch11 的语言×域 fertility 与旧 tokenizer ID 不兼容原则已覆盖。

### [Adaptive Draft-Verification (ADED)](https://arxiv.org/html/2407.12021v1)

§§2.2–2.4 用语料建三元统计，MCTS 提议树，已验证的目标输出再更新统计；proposal 不是提交权。§4 与 §5 固定受测 Vicuna、Llama2-chat、A6000 和文本/代码任务，与 REST、Lookahead 对照，并检查刷新与草稿深度。平均接受长度不含造树费用；受测延迟不能说明共享并发下的尾部或异步状态隔离，文中验证描述也不替代任意 sampling 下精确分布与工程实现验证。

### [Understanding Transformers via N-gram Statistics](https://arxiv.org/html/2407.12034v1)

§§3–5、§6.2、§7 Table 2：从训练语料的保留、忽略和边缘化统计构造规则族。TinyStories 验证从 100 个故事逐预测选最接近模型的规则，78% 是该 oracle 式选择的 top-1 匹配，而非一个固定统计基线达到 78% 真值正确，更不是模型内部使用该规则的因果证据。短上下文训练内损失在该过拟合示例中回升，可作诊断，不能替代持出、干预或更长语义任务；Wikipedia 也只提供有限外侧切片。

### [Situated Instruction Following](https://arxiv.org/html/2407.12061v1)

§3.1 将已探索地图与任务时移动后的对象/人分开，§5.2 在较理想分割和启发式操作下仍发现规则解析、策略和定位问题，不能只归因传感器。Reasoner/Prompter 与理想执行基线有不同信息和工具输入；观察不足、地图过期与含糊语言不可合并成单一成功率。证据限模拟家居、预定义技能，不证明真机长期行为。

### [Co-Designing Binarized Transformer and Hardware Accelerator](https://arxiv.org/html/2407.12070v1)

§§3–5 以三值中间权重初始化二值分支，并为二值矩阵、激活量化和数据搬运共同分配硬件，而非仅改模型存储 dtype。§6 在 GLUE dev 作算法质量比较；MRPC 上 Xilinx ZCU102/200 MHz 是局部端到端时延对照，功耗由 XPE 工具估算且非全生产栈。全精度残余运算、布局与固定 FPGA 资源不能从低位算子账上删去。

### [RM-LoRA](https://arxiv.org/html/2407.12074v1)

§§3–4 在低秩矩阵上约束方向结构并屏蔽一部分梯度，使优化可偏向较健康的有效谱；图像、NLP 和 QA 看相近或较少参数预算的结果。该证据并未提高名义 rank 上界，也没把正则、掩码、超参选择和实际训练时长拆为同成本因果结论。保持已有 rank/移动端内存边界，不能从该切片选统一正则。

### [Tiled Bit Networks](https://arxiv.org/html/2407.12075v1)

§3 的二值 tile 展开/聚合属于训练模型表示，不是已训练稠密权重无损编码。§§4.3/5.2 对视觉 Transformer 分开测单图峰值和参数驻留，并对照全精度/二值 kernel；临时展开、激活、重用形状与 GPU 调度仍付费。微控制器案例也不是在线 LLM 查表或吞吐实测，§7 把更大语言模型列为后续。

### [GoldFinch](https://arxiv.org/html/2407.12077v1)

§§3.2–3.4 Eq.14–21：前段 Finch-C2 产生每位置一个持久 key code（宽度原来的 1/16）并保原 token ID；code 与旧 embedding 重组 proto-key，各 GOLD 层再以自有时间位移/变换得到 K，V 则从原词嵌入派生。代码和 ID 数仍随上下文增长，不是固定大小递推状态。层数固定、只对末尾 `2G−1` 个位置接完整注意力的方案使总 Prefill 随上下文线性；新 token 仍需还原并读全历史。§4.1 1.5B 级 miniPile 对照和 §4.2 小规模消融均不是线上 GQA 平台；§4.4 小模型 PG19 中无位置编码外推转坏、带 RoPE 加插值才有受限改善。数字压缩比例并非整机显存、TTFT 或 TPOT。新增真正改变状态对象的读时重建分支，已在 Ch22 同既有共享成形 KV 对照并经非作者写后复核；Ch19/Ch45 保留各自模型合同与物理驻留。

### [Better RAG using Relevant Information Gain](https://arxiv.org/html/2407.12101v1)

§2 Eq.1 最小化查询条件下潜在目标到选中集合的期望最近距离，冗余覆盖便宜于漏掉潜在证据，而非用成对距离直接认定内容。§3/Table 2 固定生成器 ChatGLM，分单段与多段回答，检索指标和端到端 exact string match 分报；调参后比较 MMR/KNN 等。§6 明示混合距离与 cross-encoder logits 未有统一尺度、只一个 LLM/基准、最坏近二次，未系统测运行时。适合做有界的候选选择对照，不应视为通用 RAG 重排。

### [MEMO](https://arxiv.org/html/2407.12117v1)

§§3–4 把长寿命反传激活和临时激活分开。对前者，将重算昂贵的 FlashAttention 输出和作为重算起点的层输入换到 host；其余张量按受传输延迟和 host 容量共同约束的 token 比例换出，未保留的份额在反传前重算，不按 token 重要性打分。双 buffer 等搬出完成才重用、等搬入完成才反传消费。后者用匹配 trace 的层内地址规划和层级 pseudo-block MIP 解决碎片；不在异构动态层或访问时序不同的 trace 上保证全局最优。§5/Table 3 的 7B GPT、单节点 8×A800 80GB、2TB host 设置达到 1024K 训练步可执行，两个作者基线在该长度 OOM；较短切片满交换反退、更长可能耗尽 host，Table 4 分开交换机制和地址规划。训练质量对照为 128K、1000 step，不是 1M 全程收敛或整个部署结果。Ch36 已定义可隐藏的搬运预算、真实完成事件、live tensor 与池碎片；此处是具体求解组合而非另一个 checkpoint/推理状态 owner。

### [Bellman Diffusion Models](https://arxiv.org/html/2407.12163v1)

§§2–3 由一步 transition 对未来折扣占用的递推，经加噪分布的线性混合对应到逐噪声层的 score/去噪目标；有限时域改成随剩余步数的权重，并指出用 replay 未来样本在 off-policy 时可能有偏。这一分支受策略和 occupancy 定义约束，不是可干预多步 dynamics、路径一致的 imagined rollout 或已测的策略改进；无可比控制训练/上线成本实验。

### [Beta Sampling](https://arxiv.org/html/2407.12173v1)

§§3–5 按频谱变化形成静态先验，以 Beta 分位点把固定 NFE 预算多放在开头和结尾；ADM-G/DDIM（50k ImageNet 样本）和 Stable Diffusion/PLMS（10k COCO prompts）分别与均匀、搜索式 AutoDiffusion 对照。四步等极低档及不同模型的 FID/IS 排序不同；同文选 schedule/参数不使其成为按输入在线适应，也未比较完整端到端延迟或更广采样家族。

### [A Closer Look at Benchmarking Self-Supervised Pre-training](https://arxiv.org/html/2407.12210v1)

§§3–5/Figs.2、4–6：26 模型、11 OOD 数据集下，同域 linear/kNN 的平均排序相关较高，但预测 OOD 微调能力时要看 few-shot FT；风格 shift、类别 shift 和绝对准确率是不同对象。受测 MaskFeat/SimSiam 的特征归一化影响大，DINO 不同；生成式和判别式间的探针差异部分随 ViT/CNN backbone 解释，非目标函数唯一因果。结论只限图像分类，没替换下游指标、绝对 SLO、其他视觉任务或投产验收。

### [Mindful-RAG](https://arxiv.org/html/2407.12216v1)

§2 将已有事实却失败的具名示例拆为推理与拓扑两组，§3 在选择关系/证据前显式拆解意图；§4 比较 WebQSP 与 MetaQA 三跳。作者定性类型和受限 benchmark 不给真实失败占比或单变量最优，不能从图上可达性批准生成器理解和利用证据，也不能泛化到非 KG 的检索源。

### [When can transformers compositionally generalize in-context?](https://arxiv.org/html/2407.12275v1)

§§2–4/Fig.2、Appendix C：6 个模块的受控 episode 中，普通 Transformer 的 held-out 组合预测失败，即使用 ID 训练的线性头还能从 residual 读出 OOD latent；用 hypernetwork 将任务推断输出转换为查询执行参数能在同结构族改善。随机生成的非组合任务中后者失败；同数但不连通训练支持下结果退化。Appendix C.4 用 3 seeds 的 OOD R² 选择超参，外推强度必须受限。不可由 probe 的可读性或表示容量推出生产 LM 已能做任意组合任务。

### [Spectra](https://arxiv.org/html/2407.12327v1)

§§3–5/Figs.1、7–10、Appendix A.5：54 模型的比较框架分 FloatLM、GPTQ QuantLM 与直接训练 TriLM，99M–3.9B、300B tokens；微调之外有 ternary scale 和另一优化日程，4/3-bit GPTQ scale metadata 跨组另计，不可用一个名义 bit 概括。3.9B TriLM 在若干常识/知识 zero-shot 受测切片接近同参数 FloatLM，但 held-out 文本 PPL 不同，LogiQA 难区分；按同 bit 数和同模型宽度会得到不同选择。并行分片上的局部 scale 是实现身份限制。原文未提供严格匹配的真实 serving 延迟、工作集/批量、吞吐或成本，不能推通用三值最优。

### [ProcTag](https://arxiv.org/html/2407.12358v1)

§3 先将文档结构与问题转成 GPT 生成的步骤/伪代码，再聚类过程标签以选子集；同题面可能对应不同结构操作，不应只按文本相似去重。§5 比较不同数据划分及标签/选样消融；§6 明示 GPT-3.5 文本描述遗漏真实图像线索，复杂页面更受限。标签是模型代理，不是已执行工具或正确过程；连标签生成在内的资源效益并未验明。

### [NavGPT-2](https://arxiv.org/html/2407.12366v1)

§3 用对齐模块将多视角观测送给冻结 VLM，再由带历史的在线拓扑图策略选动作；生成理由由另一路消费。§4.2/Table 1 的 R2R 单次运行有同训练数据的 DUET global-only 局部对照，§4.6/Table 5 去专用策略后下降，但该消融同时删除多个跨注意力模块；较大的 Vicuna 路线也未胜 FlanT5 路线。附录 0.D 明示语言理由只见局部、未建模整段历史且不严格同步动作。仅支持在模拟器中保持表示/动作执行分工，不当作物理闭环或理由忠实性证明。

### [Flow Matching Imitation Learning for Multi-Support Manipulation](https://arxiv.org/html/2407.12381v1)

§III 把离散接触切换、切换进度和连续轨迹分开，学习策略提出下一段控制目标，SEIKO 重定向/控制器再处理约束。§IV-C 对比的模拟推箱中 flow/diffusion 都有碰撞或进入难以调整姿态的失败；§IV-D Talos 推箱/开合抽屉是物理示例而非匹配硬件统计。示范、定位标记、接触力约束和回退是成立条件，不能把轨迹生成的效果当任意环境的物理安全。

### [Mamba-PTQ](https://arxiv.org/html/2407.12397v1)

§3.2 仅以 absmax 作 per-tensor 对照，量化投影权重或线性输出，不同时量化 SSM block 输出和全部输入依赖的有效递推量；§4/Table 1 与附录 Tables 2–3 的通道移除和 W/A 结果显示部分离群维度有用，W/A 变化不同于单纯 weight-only。六项 zero-shot 不含 PPL、长连续序列、设备 energy/latency，§3.3 的 SmoothQuant 式融合为待验建议。由该材料不能审批 recurrent state/int kernel，不把后续 Mamba2 方法的表现倒灌。

### [Test-Time Adaptation with State-Space Models](https://arxiv.org/html/2407.12492v1)

§3 以时间状态空间维护分类 head 原型，已冻结表示只接受最后一层改写。§5/Tab.2 时序原型与静态混合对照在受测 Yearbook/FMoW 和小批次有正面例；CIFAR-10-C 较强腐蚀下胜 frozen source 而未总胜更新 backbone 的 TENT/CoTTA。角度离散度是无标签诊断线索，不是恢复证书，未覆盖生成模型或失败后资产回退。

### [On Initializing Transformers with Pre-trained Embeddings](https://arxiv.org/html/2407.12514v1)

§§3–7/Tables 1–4：GloVe、T5/mT5 宽分布初始化在 vanilla Transformer 受测切片差于合理随机初始化，拉到较窄的 Xavier 均值/方差后部分恢复；BERT/mBERT 又有相反的未标准化结果。打乱对照帮助区分词义结构与整体分布；开/关加性位置的翻译/类比仅是局部证据，不能从中唯一归因尺度，也不能默认推广到 RoPE 或 decoder-only 大规模预训练。词表、任务、随机种子与评估各按论文切片，收益并不包括词向量收集成本。

### [E5-V](https://arxiv.org/html/2407.12580v1)

§3 将视觉/文字输入汇合到具有共同语义提示的末位置，后续对比训练只用文本 NLI pairs；既有 LLaVA-NeXT 的视觉编码器与投影仍是推理依赖。§§4–5 的图文、组合图像与文本检索报告效果和提示消融，PCA 只是低维观测、不是分布完全重合的数学证明；相对训练资料/成本不计既有视觉预训练，不据此取消图文对齐。

### [ARTEMIS](https://arxiv.org/pdf/2407.12638v1)

PDF §§III–IV、Tables II–V：随机位流做乘法，MOM 电容做模拟累加；按 token 尽量保持层间中间对象在同 bank，仍有跨 bank 和模数转换。所测 Transformer/BERT/ViT 及 OPT-350M 比较 8-bit 与加入近似误差，准确率或 BLEU 并非全部无损。电路 LTSPICE 和系统模型估算不是做片/服务实测；误差、bit-stream 长度、接口和面积预算不足时不移植其速度比。

### [Patch-Level Training for Large Language Models](https://arxiv.org/html/2407.12665v1)

§2 Eq.1–2、§3/Tables 1–4/Fig.7：每 K 个 token 的 embedding 求平均，一份 next-patch 输出给下一组所有 token 计 loss，不建多输出头；第二阶段仅迁移参数并重置 optimizer/schedule。作者 `K=4`、patch 占数据 2/3 的设置使同输入 token 预算的模型位置计算代理约 `λ/K + 1−λ = 0.5`，不是 GPU-hours、能耗或在线解码倍率。受测对象为 Pile 上 370M–2.7B，零样本均值、WikiText PPL 和 SFT 后 MT-Bench 有不同侧面；当 token 阶段太少、patch 太大时出现反退，固定数据与固定位置算量最佳比例不同。模型规模换挡的倾向不是通用 scaling law，也不能把训练 patch 当部署时可一次承诺 K 个 token。

### [MoME](https://arxiv.org/html/2407.12709v1)

§3/§§4.1–4.2 同训练配方的单视觉 encoder 偏好在任务组间不同；视觉侧先形变对齐，再由指令相关 router 混合多个已有 encoder，语言侧以稀疏 adapter 旁路 FFN。24 数据集按四类组织、已有混合对照为限；PCA 分组和均分不证明相互干扰原因唯一，额外视觉昂贵路径也不随语言稀疏性被省掉。无跨任务族和目标 runtime 成本证明。

### [SlimFlow](https://arxiv.org/html/2407.12718v1)

§§3.1–3.2 在大小模型不能直拷权重时渐变从随机配对到教师配对；蒸馏保留较昂贵目标，再借较便宜的两步流作正则增加监督。§4 在 CIFAR10、FFHQ64、ImageNet64 U-Net 下报告按 50k 生成样本 FID、单次网络 MACs 与参数量；Table 4/5 拆 reflow 和 distillation，部分增强依赖教师生成样本/翻转假设，不能把学生减少 NFE 当包含教师总成本。§6 不承诺高分辨率或 transformer 架构，也无在线 SLO 核验。

### [CHOSEN](https://arxiv.org/html/2407.12736v1)

§§4–5 的多 DDR bank 权重/激活布局、近似非线性和带资源约束 tiling 搜索须作为一条 FPGA 计划验收。§6/Fig.3 对照搜索代价，Table 2 的板上 DeiT-S/B 帧率比较为作者所选同类板和异构实现（频率、近似和资源映射绑定），不是只替换编译器或迁移到 GPU 的单因素结论；tile 搜索缓存重复评估也不证找到全局最优。精度与 burst/layout 成本分验，保留已验证逐算子计划作为配置不合的替代。

### [LookupViT](https://arxiv.org/html/2407.12753v1)

§3 §§3.1–3.5 的高分辨率 lookup tokens 不被彻底移除，小集合靠双向 cross-attention 交换信息，高成本 self-attention 只跑小集合。§4 的 ImageNet/视频分类与冻结 encoder captioning 使用不同任务协议；§5/Table 5 只保强下采样、不双向交换的对照下降（首步同时改了下采样构造）；支持保留轻量高分辨率通路而非通用精确还原。计算量和真实延迟/峰值不等价，按 token 数推约两倍 FLOPs 节约不批准所有设备吞吐。

### [VD3D](https://arxiv.org/html/2407.12781v1)

§3 将相机射线按视频 patch 的时空方式编码为 Plücker tokens，用训练的 cross-attention 残差控制分支，保留预训练主干；输入相机矩阵平铺/只加嵌入的消融不能同样控制（§4.2）。RealEstate10K 及 MSR-VTT 的 pose 估计、人评与视觉质量是分开的，训练只接低分辨率 base。§5 明示动态场景跨视角运动仍可能不一致；本项不是生成器内有一个可反复干预和重放的持久 3D 世界。

### [Auto-Regressive Next-Token Predictors are Universal Learners v2](https://arxiv.org/html/2309.06979v2)

当日 Replacement；[v1](https://arxiv.org/html/2309.06979v1)已给线性 AR、可计算性构造与算术中间序列，不归到今天。v2 §4.1/Table 1/Appendix C 将 TinyStories 展示补成 50 个 GPT-4 生成 prompt、最多 64 token、固定 sampling 温度的 GPT-4 打分，并另报 LanguageTool 语法指标。该配对的“可生成连贯小故事”仅是可审查的局部观察；样本、短 prompt、自动评分及无强 LLM matched training 对照不能证明真实语言质量或实际学习一般可计算函数。§3 的表达与可学性结论还分别依赖假设、长度及外部表示，无新增可推广的生产机制。

### [TaylorShift v2](https://arxiv.org/html/2403.02920v2)

当日 Replacement；[v1](https://arxiv.org/html/2403.02920v1)已含二阶多项式展开、线性顺序与两路径临界点，不能重计。v2 §§3–5/附录 0.B.3、0.C.3、0.D.4 明确按每 head 的维度和形状比较：同一数学核改乘法结合次序，短序列可保直接路径，窄 head 可让线性序列成本较早回本；归一化和可学习 temperature 为数值/训练条件。§5.2 的 900/1800 token 是 16-head 作者 encoder 配置的容量/速度不同阈值，0.D.4 的默认 8×64 对其他高效 Attention 并不占优。评价不等现代优化 kernel 或因果自回归吞吐，也不等于精确 softmax。

## 5. 缺口与下一步

- 本窗终态保留项：Meta、DeepSeek、Moonshot、Z.ai、Seed、百度文心、MiniMax 的可见官方返回不足以还原本窗完整研究目录；逐源缺失入口、接受的替代原件和检查范围见[发现记录](../_sources/daily-20240719/DISCOVERY.md#外部保留与定点重开)。只在相应原件到达后定点重开，不用于正面证据、Books 或无遗漏判断。
- 用户暂停的混元整源、不可拆分交叉发现、指定 OpenReview 对象和 AI for Science 不继续核查、不计入候选；只按用户授权重开。涉及高风险攻击、滥用或生物相关的操作性细节不进入报告或 Books。

## 6. 复核

复核者：主协调智能体（非作者，准入校准与写后复核）

结论：通过

核对 35 个家族逐项来源、证据和处置：29 项见当日原榜 New，2 项见 Replacement，其余 4 项有作者发布面。独立检查有限检索、公司发布、重发、重要与形式修订、撤回和防守边界，代表例包括 Query Generation、OpenRLHF v3、OPT-Tree v2、Skywork-Math v2 和 CCoE；未读无关宽榜全文或推定未恢复目录为空。特别核实 MEMO 的层输入/注意力输出 host 归属和 token 比例选择，已修正原描述；核对 Ch22 GoldFinch 实际写入和 Ch11/Ch36 已有内容，不扩张 benchmark 或安全结论。V3、引用和工作树范围另行检查。
