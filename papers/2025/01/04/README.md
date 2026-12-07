# Daily Research — 2025-01-04

**规范：** V3
**窗口：** 2025-01-03 ～ 2025-01-03
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-02T10:10:56+08:00

## 1. 结论

北京时间 1 月 3 日是年末两天延期后可恢复的常规 arXiv 批次。四个有界主题查询得到 138 次登记索引命中、117 个独立 DOI 身份；不是公告总量，也不是候选数。独立抽检补入模型合并与局部条件注入的两个对照后，本轮候选为 33 项精确 v1（2 项深入、31 项标准）。FlashInfer 的 0.2 版本公告在 2024 年 12 月；本次以论文明确的调度细节补 Ch49 一处，已通过写后复核。日报完成并通过非作者独立验收，§5 保留无法核定的历史证据。

## 2. 来源覆盖

查询、身份与停止点见[同日发现记录](../_sources/daily-20250104/DISCOVERY.md)。不扫描每周组；仅围绕实际技术线索定点查原件。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research 目录](https://openai.com/news/research/)与[官方 RSS](https://openai.com/news/rss.xml) 1434 条，12-27 → 01-14；[微调原帖第 8 帖](https://community.openai.com/t/fine-tuning-fail-on-gpt-4o-mini-2024-07-18/1068918)确认站方称在 01-03 BJT 处理内部错误 | 已检查 | 只见恢复建议与监控漏检说明，未披露机制变化，非新版模型或新 API；RSS 不作全站无事故证明 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)、[News](https://www.anthropic.com/news)和[Engineering Research 切片](https://www.anthropic.com/engineering?type=research)，技术近邻 12-19 Agents → 01-06 SWE-bench Verified | 受阻 | 具名技术项已跨窗，选择性展示未恢复完整 1 月初研究目录 |
| SRC-GOOGLE-AI | [DeepMind News 第 8 页](https://deepmind.google/blog/page/8/)跨 2 月至 12 月；[Google Research 一月 Blog](https://research.google/blog/2025/01/) 3 项最早 01-16；另核 [Google Research](https://research.google/pubs/)和 [DeepMind](https://deepmind.google/research/publications/) 正向 Publications；Titans 不重复列家族 | 受阻 | 两个 Publications 未恢复本窗日级目录；维持特定家族的访问停止 |
| SRC-META-AI | [Blog 第 11 页](https://ai.meta.com/blog/?page=11)到 12-20，[第 12 页](https://ai.meta.com/blog/?page=12)可见 01-08；[Publications 第 10 页](https://ai.meta.com/results/?content_types%5B0%5D=publication&page=10&sort_by=relevance)可见 01-02/04，没有 01-03 | 受阻 | Blog 和滚动目录只证明核过切片，不能给历史论文总目录下无发布结论 |
| SRC-QWEN | [官方第 4 页](https://qwenlm.github.io/page/4/)末 01-14，[第 5 页](https://qwenlm.github.io/page/5/)首 12-25，十条可见日期跨窗停止 | 已检查 | 只证此发布目录 |
| SRC-DEEPSEEK | [官方变更](https://api-docs.deepseek.com/updates/)邻接 12-26 V3 与 01-20 R1；[V3 主支日期页](https://github.com/deepseek-ai/DeepSeek-V3/commits/main/?since=2025-01-02&until=2025-01-04)按 BJT 切出两项，精确 diff 只有旧注释格式与拼写 | 已检查 | 不构成模型、代码或兼容性更改；只证这些具名发布/工件 |
| SRC-MOONSHOT | [Kimi 变更记录](https://platform.kimi.com/blog/posts/changelog)核 12-02 与 01-13 邻界；[具名 Kimi-k1.5 仓](https://github.com/MoonshotAI/Kimi-k1.5)发布标 01-19 | 已检查 | 该入口不覆盖组织所有未列工件；未网罗普通仓提交 |
| SRC-TENCENT-HUNYUAN | 沿用已生效的访问停止；不查询、不经替代入口重试、不委派 | 受阻 | 未检查，不计零命中；获授权或当期可用官方材料后定点重开 |
| SRC-ZAI | [Research 第 2 页](https://www.zhipuai.cn/zh/research?page=2)最早原始记录 2025-12-07 且无续页；[GLM-4 Releases](https://github.com/zai-org/GLM-4/releases)无发布，主支窄日期网页无提交；发布说明未含本窗 | 受阻 | 仅限当前目录和具名仓；缺本窗历史技术档案 |
| SRC-BYTEDANCE-SEED | [官方目录](https://seed.bytedance.com/en/public_papers)的本地化 API，论文 12-19 → 01-14、Blog 12-12 → 01-06；四个有序首屏均跨边界 | 已检查 | 所见 US 目录切片，不推断未挂目录论文。SeedVR 另在 arXiv 保持同家族 |
| SRC-BAIDU-ERNIE | [千帆历史变更](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj)的 01-03 SDK 条目所列模型已于 01-02 发布；[ERNIE Research](https://ernie.baidu.com/research) 19 项最早 06-30，与具名仓发布均未达目标窗 | 受阻 | SDK 行无新的系统机制；1 月历史论文未能由现存目录恢复 |
| SRC-XIAOMI-MIMO | [MiMo 官方主页](https://mimo.xiaomi.com/)及[公司 2025 年一季度材料第 3 页](https://ir.mi.com/static-files/ad8fe815-6b9f-4ee5-bd3c-5a83c1c76f9a#page=3)，首个开源 MiMo 推理模型在 4 月推出 | 不适用 | 只指这个具名项目来源，不推断小米其他研究 |
| SRC-MINIMAX | [英语博客](https://www.minimax.io/blog)、[中文技术博客](https://www.minimax.cn/blog)最早卡片 01-15，[MiniMax-01 具名发布](https://www.minimax.io/news/minimax-01-series-2)同日，限日检索未恢复当期目录 | 受阻 | 具名模型在窗外，不代表本窗整个机构没有研究材料 |
| SRC-ARXIV | [高级搜索](https://arxiv.org/search/advanced)、历史规则原件、DataCite 12 分类四组检索、12 类官方月录有限低位段，以及 710 条 OAI 当前元数据里具名修订精确比对；按主题关闭适用命中，保留 33 个精确 v1 | 受阻 | 117 个登记身份不是公告枚举；日级历史 catchup 返回 HTTP 400，部分具名首稿或修订日期仍无可用公告，§5 隔离 |
| 表外：[FlashInfer 具名发布](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.2.0) | 本窗论文触发，定点看 v0.2.0 及 [v0.2 官方说明](https://flashinfer.ai/2024/12/16/flashinfer-v02-release.html)，两者分别为 2024-12-17、12-16 | 已检查 | 不把 release、后续会刊重算为本窗首稿，不扫描每周 FlashInfer 列表 |

上述具名触发已作定点检查；没有扫描每周来源。已停查的指定 OpenReview 家族及其替代材料不访问、不恢复，见 §5。

## 3. 候选与判断

以下为已有证据段的家族；首批独立准入结论复用，其余待独立复核，不是全窗候选清单。日期来自[精确 DOI 与当期日程组合](../_sources/daily-20250104/DISCOVERY.md#已验证具名日期样本)，不是提交日或全球首发时刻。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [FlashInfer: Efficient and Customizable Attention Engine for LLM Inference Serving](https://arxiv.org/html/2501.01005v1) | 2025-01-03 | 旧发布已有变长 Graph 和 plan 搬运；论文明确 CTA 规划、固定工作区与输出归并，以及实测边界。2 + 2 + 3 = 7 | 深入完成 | 整合：`INFER-TENSORRT-LLM` [Ch49 重放与执行](../../../../books/part-05-inference-system/49-tensorrt-llm.md#从逐-kernel-launch-到-persistent-executor)已写入，独立写后复核通过 |
| [Titans: Learning to Memorize at Test Time](https://arxiv.org/html/2501.00663v1) | 2025-01-03 | 把长历史的写入由固定状态规则改为测试时学习联想映射；明确内环更新与保留。2 + 2 + 3 = 7 | 深入完成 | 已有覆盖：`MODEL-LONG-CONTEXT` [Ch22 测试时记忆](../../../../books/part-02-model/22-long-context.md#将写入变成学习过程test-time-memory-的目标与生命周期) |
| [BlockDialect: Block-wise Fine-grained Mixed Format for Energy-Efficient LLM Inference](https://arxiv.org/html/2501.01144v1) | 2025-01-03 | 同尺度块的分布仍不一样，用块级格式选择而不只调 scale；在线筛选要和算术实现配合。2 + 2 + 2 = 6 | 标准完成 | 仅报告：量化仿真与 MAC 合成不形成可部署的端到端成本结论 |
| [Adjoint sharding for very long context training of state space models](https://arxiv.org/html/2501.00692v1) | 2025-01-03 | SSM 训练用 VJP 分解与状态重算换取内存，截断是有不同保证的独立分支。2 + 2 + 2 = 6 | 标准完成 | 仅报告：保留理论与原型条件，不据资源估算改写分布式训练选择 |
| [MSWA: Refining Local Attention with Multi-Scale Window Attention](https://arxiv.org/html/2501.01039v1) | 2025-01-03 | 将固定的局部连接预算按层和头重新分配，为更深层与部分头保留更宽的上下文。2 + 2 + 2 = 6 | 标准完成 | 仅报告：训练和微调对照支持静态连接的一种取舍，不能从逻辑窗口预算推出现有 serving cache 节省 |
| [ToolComp: A Multi-Tool Reasoning & Process Supervision Benchmark](https://arxiv.org/html/2501.01290v1) | 2025-01-03 | 最终答案不足以检出错误动作，用带观察的依赖工具步骤标注，并在同候选池比较过程和终点评分。2 + 2 + 2 = 6 | 标准完成 | 仅报告：固定候选的重排结论不改变在线策略训练或生产工具验证合同 |
| [Predicate Invention from Pixels via Pretrained Vision-Language Models](https://arxiv.org/html/2501.00296v1) | 2025-01-03 | 手写状态特征无法表达的前置条件可用 VLM 提议和判真，候选保留取决于是否帮助学习可规划的状态转移。2 + 2 + 2 = 6 | 标准完成 | 仅报告：明确限定混合状态、既有控制器和仿真，不据此新增实机规划能力 |
| [Embodied VideoAgent: Persistent Memory from Egocentric Videos and Embodied Sensors Enables Dynamic Scene Understanding](https://arxiv.org/html/2501.00358v1) | 2025-01-03 | 仅检索旧帧不能跟踪物体变化；几何测量负责空间身份，VLM 对已关联对象补语义状态，历史另存。2 + 2 + 2 = 6 | 标准完成 | 仅报告：确认具体对象存储方案；离线 QA/定位与生成演示不增加物理状态的验收权限 |
| [IllusionBench: A Large-scale and Comprehensive Benchmark for Visual Illusion Understanding in Vision-Language Models](https://arxiv.org/html/2501.00848v1) | 2025-01-03 | 只测已知错觉会把熟悉图案当成视觉理解；加入真实场景、无错觉图和相似陷阱负例。2 + 1 + 2 = 5 | 标准完成 | 仅报告：受限负例支持拆分验收，不从专门集合推断通用漏检率 |
| [A3: Android Agent Arena for Mobile GUI Agents](https://arxiv.org/html/2501.01149v1) | 2025-01-03 | 静态回放把错动作后的状态替换成真值；在线 app 执行保留错误级联，用 XML/动作与 LLM judge 核终态。2 + 2 + 2 = 6 | 标准完成 | 仅报告：v1 不能核中途子目标，不作程序级完成或安全保证 |
| [Debunking the CUDA Myth Towards GPU-based AI Systems](https://arxiv.org/html/2501.00210v1) | 2025-01-03 | 设备规格不足以选型；在 Gaudi-2/A100 上分离软件路径调优、访存粒度与端到端代价。2 + 2 + 2 = 6 | 标准完成 | 仅报告：是两代指定器件与软件版本的受限反例，不给设备采购或服务切换结论 |
| [OCRBench v2: An Improved Benchmark for Evaluating Large Multimodal Models on Visual Text Localization and Reasoning](https://arxiv.org/html/2501.00321v1) | 2025-01-03 | OCR 准确率会掩盖定位、结构解析和文字推理缺陷；按任务定义可复查输出，并包含人工标注的私有补充来源。2 + 2 + 2 = 6 | 标准完成 | 仅报告：私有补充来源不证明无污染，也不证明各子能力能互相替代 |
| [ICONS: Influence Consensus for Vision-Language Data Selection](https://arxiv.org/html/2501.00654v1) | 2025-01-03 | 单一数据排序可能只利一类任务；先估逐任务样本梯度影响，再按任务分位投票选通用候选。2 + 2 + 2 = 6 | 标准完成 | 仅报告：保留有限配比和离线选样成本，不把相对均值改成统一删数据准则 |
| [Blind Men and the Elephant: Diverse Perspectives on Gender Stereotypes in Benchmark Datasets](https://arxiv.org/html/2501.01168v1) | 2025-01-03 | 同名偏差分数并非同一量尺；把去偏前后变化和题集构成拆开，在平衡尺度后检查一致性。2 + 2 + 2 = 6 | 标准完成 | 仅报告：两种内在量尺的反例支持分切片汇报，不认证行为公平性 |
| [SeedVR: Seeding Infinity in Diffusion Transformer Towards Generic Video Restoration](https://arxiv.org/html/2501.01320v1) | 2025-01-03 | 全视频 Attention 难兼顾变形状和成本；为 MM-DiT 分移位窗口及边界窗口，并为每窗口付文本交互成本。2 + 2 + 2 = 6 | 标准完成 | 仅报告：视频修复和局部窗口消融不等任意长视频实时生成或因果动态 |
| [RAG-Instruct: Boosting LLMs with Diverse Retrieval-Augmented Instructions](https://arxiv.org/html/2501.00353v1) | 2025-01-03 | 训练时对问题明确配置证据无用、间接支持和直接给答，进一步拆分单文档与多文档，而不只扩大 QA 总量。2 + 2 + 2 = 6 | 标准完成 | 仅报告：合成 QA 的受限对照不改变生产检索、弃答或引用证据合同 |
| [Fine-Grained Video-Text Retrieval: A New Benchmark and Method](https://arxiv.org/html/2501.00513v1) | 2025-01-03 | 同一视频的静态场景与动态动作分别标注、计分，整组召回高分不再自动代表时序识别。2 + 1 + 2 = 5 | 标准完成 | 仅报告：近似动作短视频的受限评价，不泛化到任意时序理解或因果诊断 |
| [Free-Form Motion Control: A Synthetic Video Generation Dataset with Controllable Camera and Object Motions](https://arxiv.org/html/2501.01425v1) | 2025-01-03 | 合成监督分别声明相机与对象姿态，用背景／前景加权和两路控制区分镜头移动和对象移动。2 + 1 + 2 = 5 | 标准完成 | 仅报告：合成短视频和基于估计的几何评价，不能给物理闭环或真实场景保证 |
| [Automatically Planning Optimal Parallel Strategy for Large Language Models](https://arxiv.org/html/2501.00254v1) | 2025-01-03 | 策略选择要能保住候选排序；即便通信绝对时间低估，指定拓扑上仍可有实用的短名单。2 + 2 + 2 = 6 | 标准完成 | 仅报告：单拓扑的排序不外推成全局最佳或可靠费用预测 |
| [MAIN-RAG: Multi-Agent Filtering Retrieval-Augmented Generation](https://arxiv.org/html/2501.00332v1) | 2025-01-03 | 按每条查询的证据得分分布改变过滤阈值，保护低置信证据召回，换取逐文档模型开销。2 + 2 + 2 = 6 | 标准完成 | 仅报告：有限 QA 不认证独立共识、引用完整性或服务成本 |
| [Large Language Models Are Read/Write Policy-Makers for Simultaneous Generation](https://arxiv.org/html/2501.00868v1) | 2025-01-03 | 以固定进度作基线、置信和范围约束控制流式输出提交，不把读完再生成当唯一接口。2 + 2 + 2 = 6 | 标准完成 | 仅报告：任务延后量不是 SLO，也不是实时系统普遍实测 |
| [ProgCo: Program Helps Self-Correction of Large Language Models](https://arxiv.org/html/2501.01264v1) | 2025-01-03 | 显式区分可错的自检程序与答案；跟踪正确变错和错误变对，而不是只报终分。2 + 2 + 2 = 6 | 标准完成 | 仅报告：伪执行和外部执行的权限、可信度不能互换 |
| [Dual Diffusion for Unified Image Generation and Understanding](https://arxiv.org/html/2501.00289v1) | 2025-01-03 | 统一训练两个不同类型的条件去噪目标，不要求文字沿用自回归或两模态共用同一个噪声过程。2 + 2 + 2 = 6 | 标准完成 | 仅报告：已有多模态生成分支，指定理解结果、长度和成本不决定通用路线 |
| [Token Pruning for Caching Better: 9× Acceleration on Stable Diffusion for Free](https://arxiv.org/html/2501.00375v1) | 2025-01-03 | 将跨扩散步复用与步内 token 代理结合，明确不同失真来源以及预算随步变化。2 + 2 + 2 = 6 | 标准完成 | 仅报告：复制代理特征是近似，题名的倍率不是单机制或一般 SLO 结论 |
| [DiC: Rethinking Conv3x3 Designs in Diffusion Models](https://arxiv.org/html/2501.00603v1) | 2025-01-03 | 纯卷积的多尺度小时玻璃和稀疏跳连是高分辨率图像扩散的可用对照，而非 Attention 必选。2 + 2 + 2 = 6 | 标准完成 | 仅报告：近 FLOPs 比较与特定硬件吞吐不同，未改写视频或开放词汇生成配置 |
| [Unifying Specialized Visual Encoders for Video Language Models](https://arxiv.org/html/2501.01426v1) | 2025-01-03 | 多个编码器各自提取不同信号，投影并对齐后再融合，区分编码器成本与送入 LLM 的 token 成本。2 + 2 + 2 = 6 | 标准完成 | 仅报告：有限视觉编码和融合对照，不外推并行能够抵消所有运行和数据移动成本 |
| [Cached Adaptive Token Merging: Dynamic Token Reduction and Redundant Computation Elimination in Diffusion Model](https://arxiv.org/html/2501.00946v1) | 2025-01-03 | 缓存配对索引而不是特征；近邻关系可跨步复用，数值仍重算，降低匹配成本同时引入配对陈旧风险。2 + 1 + 2 = 5 | 标准完成 | 仅报告：不作与无缓存逐像素等价或与其他并发负载的泛化 |
| [Dynamic Attention-Guided Context Decoding for Mitigating Context Faithfulness Hallucinations in Large Language Models](https://arxiv.org/html/2501.01059v1) | 2025-01-03 | 将注意力和输出不确定性作为部署时的上下文利用代理，控制解码改动而不重跑一次生成。2 + 1 + 2 = 5 | 标准完成 | 仅报告：关联与 QA 改善不证明事实 grounding 或可靠因果干预 |
| [3D-LLaVA: Towards Generalist 3D LMMs with Omni Superpoint Transformer](https://arxiv.org/html/2501.01163v1) | 2025-01-03 | 用同一 3D superpoint 接口做 token 选择、视觉 prompt、指代 mask，显式负责哪些场景信息进入语言层。2 + 1 + 2 = 5 | 标准完成 | 仅报告：离线点云分割与描述无实机／持续状态合同 |
| [TrustRAG: Enhancing Robustness and Trustworthiness in RAG](https://arxiv.org/html/2501.00879v1) | 2025-01-03 | 检索端分开验防护检出与干净证据保留；高检测分不证明低占比异常能被检测，也不应牺牲有效上下文而只报终答。2 + 1 + 2 = 5 | 标准完成 | 仅报告：受限防护与评价反例，不提供攻击操作或生产安全保证 |
| [EliGen: Entity-Level Controlled Image Generation with Regional Attention](https://arxiv.org/html/2501.01097v1) | 2025-01-03 | 在联合 Attention 中显式控制局部文字对哪些空间 token 可见，区分输入表示的控制边界与模型是否实际遵循。2 + 1 + 2 = 5 | 标准完成 | 仅报告：可见性约束不等于最终实体隔离、布局准确或局部修改无泄漏 |
| [Superposition in Transformers: A Novel Way of Building Mixture of Experts](https://arxiv.org/html/2501.00530v1) | 2025-01-03 | 用层相关的参数混合与定域重建，在保持两个 checkpoint 和不分域硬合并之间加一个可测选择。2 + 1 + 2 = 5 | 标准完成 | 仅报告：窄 GPT-2 双域对照不能证明通用 MoE、无遗忘或总驻留成本下降 |
| [Nested Attention: Semantic-aware Attention Values for Concept Personalization](https://arxiv.org/html/2501.01407v1) | 2025-01-03 | 主体的外层文本键保留，内部由空间 query 选参考图的 value；同一编码预算有固定 value／多 token 对照。2 + 1 + 2 = 5 | 标准完成 | 仅报告：人脸个性化的条件注入取舍，不外推多实体隔离或任意生成骨干 |

## 4. 证据与知识整合

### [FlashInfer: Efficient and Customizable Attention Engine for LLM Inference Serving](https://arxiv.org/html/2501.01005v1)

2024-12-16 [官方发布说明](https://flashinfer.ai/2024/12/16/flashinfer-v02-release.html)已披露变长输入支持、CUDA Graph、plan 非阻塞 H2D、JIT 和稀疏布局，本次不是它们第一次出现。论文 v1 §3.3.1、§3.4、D.1 与 Algorithm 1/Listing 1 把机制说具体：CPU 按 Q/KV 长度划分并均衡各 CTA 工作，再把索引与临时输出描述写入固定偏移的 workspace；GPU replay 固定网格，另一 kernel 合并 chunk 的部分输出。改变的是工作描述，不是允许任意变更图和指针；同长度计划的规约次序一致，不能外推跨 batch 位级一致。§4 分开测量 kernel 和 SGLang 的端到端负载，比较绑定作者的 A100/H100、FP16、指定模型、后端和请求分布；不转录未在此完整列条件的倍率，也不把既有实现重新计为发布。[Ch49 的图重放段](../../../../books/part-05-inference-system/49-tensorrt-llm.md#从逐-kernel-launch-到-persistent-executor)实际新增 **host 预规划 → 把动态工作表写入固定 workspace → replay 固定网格再归并**，与既有的 descriptor 生命周期和 GPU 生成 page list 分支形成对照。主机规划、拷贝、临时状态和归并均需计费；不从局部吞吐推生产 SLO。独立复核者已通过写后实读。

### [Titans: Learning to Memorize at Test Time](https://arxiv.org/html/2501.00663v1)

v1 §3.1 式 (8)–(12) 将输入投影为键值对，把读错值的损失对**记忆参数**求梯度；动量保留近期变化，遗忘控制不再有用的旧状态。训练得到的可学习持久项、随输入更新的内环参数和局部 Attention 是不同对象，不能把前者或普通 KV 当作在线写回。§4 分别研究放在 context、门控并行和作为 layer；§5 的单针检索、BABILong few-shot 与微调不是同一评价合同，不能合并成普遍长度或线上吞吐保证。Ch22 已解释对应写入梯度、遗忘、静态资产和请求状态生命周期，不另添原理重复段。

### [BlockDialect: Block-wise Fine-grained Mixed Format for Energy-Efficient LLM Inference](https://arxiv.org/html/2501.01144v1)

v1 §3.1–3.3：普通块尺度拉伸同一数值模板；不同块即使最大值相近，主要密度也可能不同，故用 DialectFP4 格式簿改变可表示的分布。激活先按最大值选候选对，再利用块统计选择子格式，减少遍历全格式算 MSE 的开销；消费端需匹配相应乘加及 metadata。§4 比较仿真量化与实际数值任务，并用 45 nm 库合成 MAC 作局部面积功耗估计，不是投片或完整服务；表 5 中与 SmoothQuant 组合的困惑度与准确率最优条件不相同。这里只保留格式与执行的局部权衡。

### [Adjoint sharding for very long context training of state space models](https://arxiv.org/html/2501.00692v1)

v1 §4.1–4.5、限制节：传统 BPTT 的长轨迹使前向状态驻留，作者用独立 VJP 项分解梯度并按需重算状态，以额外时间换空间。精确版在所给模型及分解假设下与 BPTT 等价，截断省去长距离贡献则不继承等价；论文未完成截断收敛分析，朴素并行在短上下文可能慢，高效 CUDA kernel 是后续工作。经验小范围结果与 H100 峰值计算分开，不把后者写成跑过的训练吞吐或任意深度的显存界。

### [ToolComp: A Multi-Tool Reasoning & Process Supervision Benchmark](https://arxiv.org/html/2501.01290v1)

v1 方法、[过程监督评测](https://arxiv.org/html/2501.01290v1#S4)与表 4–5：问题中工具后一步依赖先前观察，给整条答案和步骤分别标注，再在同一模型生成的候选池内比较 PRM 与 ORM 的 rank@1。带观察的整步标注与不同聚合方式效果不同，不能把“逐步打分”本身当保真保证；答案匹配仍不是工具副作用或任意状态恢复的独立验收。原文所测是重排而非在线策略优化；v1 的未来公开承诺不算已核验数据或代码。本窗不外推各工具域的可靠性。

### [Predicate Invention from Pixels via Pretrained Vision-Language Models](https://arxiv.org/html/2501.00296v1)

v1 §3–6、附录 A.2：在演示中让 VLM 先提议语言定义的谓词，再根据带标记图像判断其真值；并以学习出的算子是否解释演示、是否利于规划为准则选子集。谓词标注有噪声，学习算子前置条件允许软交集，不把一次 VLM 判真当事实权限。§5 在两个仿真环境用目标任务、低层控制器和既有对象特征比较；图像谓词补全而非替代对象识别、连续控制和已有特征。有限新任务的规划收益不证明纯像素方案、真实机器人或未见物理动作仍有效。

### [Embodied VideoAgent: Persistent Memory from Egocentric Videos and Embodied Sensors Enables Dynamic Scene Understanding](https://arxiv.org/html/2501.00358v1)

v1 §2.2、§3.1–3.2、附录 B–E/H：用深度和相机姿态把检测框提升到 3D，外观和位置共同维护对象 ID；VLM 结合帧及动作线索改语义状态，历史缓冲区与最新对象条目分存。VQ3D 的重要对照共用预计算的 pose/depth；OpenEQA 主设置用真姿态，EnvQA 用估计姿态，不能把三个任务的结果合为一个传感器鲁棒性结论。附录的语义更新仍以动作标注为条件，所测定位/回答不自动授予新状态真实性或独立物理执行能力。这里保留传感器几何和语言状态写入的具体分工，不把派生记忆当环境事实。

### [IllusionBench: A Large-scale and Comprehensive Benchmark for Visual Illusion Understanding in Vision-Language Models](https://arxiv.org/html/2501.00848v1)

v1 §III-B、§IV–V 与表 II：在经典图和真实图外，设计与常见错觉相似、实际无对应效应的陷阱负例，区分按训练中熟悉的图案作答和按现图辨别；真假、选择、开放描述有不同评分合同。表 II 所测主要商业模型在陷阱上明显弱于自身普通无错觉项，为这个切片的问题提供了直接证据；并非相同渲染场景下隔离全部混杂的随机试验。开放描述用 LLM judge，附录人评是有限核对；观察到的差距不证明训练记忆是唯一原因，也不是一般视觉失真或生产误报率。

### [A3: Android Agent Arena for Mobile GUI Agents](https://arxiv.org/html/2501.01149v1)

v1 §3.4、§4.1–4.3、§5 与表 4–6：在线记录 XML 和动作，按任务判定函数核关键值/动作，不便用规则的任务由 GPT-4o 与 Gemini 判断，分歧转人核。训练代理在固定真实历史的离线下一步预测中没有承受错动作造成的后果，在线则会出错后续状态、需要回退，评价单位也不相同，不能直接用分数差估计单一因素。任务绑定具体应用版本，终态与序列被提交给 judge 并不表示中间子目标均被验收：§5 明确把该点留给后续工作，后版 essential-state 不属于本窗。

### [Debunking the CUDA Myth Towards GPU-based AI Systems](https://arxiv.org/html/2501.00210v1)

v1 §3.1–3.5、§4.1–4.2、§5 与图 14–16：Gaudi-2 的窄 gather 会受较大访问粒度约束；基线 Gaudi vLLM 又会为较短请求 gather padding 所指 KV。批量合并 embedding lookup、减轻 block table 的无效 gather、让 TPC gather 与 MME 消费衔接，是软件对硬件约束的具体回应。作者在指定 Gaudi-2/A100 配置下看到端到端 LLM 接近而 PagedAttention 本身仍落后；延迟/能效与不同组件不能串换，且没有覆盖大规模训练、其他型号组合或未验证的线上流量。

### [OCRBench v2: An Improved Benchmark for Evaluating Large Multimodal Models on Visual Text Localization and Reasoning](https://arxiv.org/html/2501.00321v1)

v1 §3–4、附录任务及错误案例：同样识别文本，逐框定位、复杂版式结构和依赖视觉文字的推理，各自需不同任务/指标。要求结构格式与归一化坐标，减少“不会输出要求格式”对识别判分的干扰。§3.2 和附录 B 说明私有补充来源，§4 主要按任务与模型报告，未核实可支持同趋势结论的公开／私有双切片对照。低频字、旋转版式、定位和图表多元素均是实测失败类型；不由一个 OCR 总分推全部文档工作流的可靠性。

### [ICONS: Influence Consensus for Vision-Language Data Selection](https://arxiv.org/html/2501.00654v1)

v1 §2.2–2.4、§3.1–3.5 和表 1：先用目标任务验证样本的梯度与候选样本估计一阶影响，再对每任务的高百分位候选投票，而不是把异质分值直接平均。20% LLaVA-665K 数据的选样与同配比随机、分布及影响等基线比较，表 1 的 98.6% 是相对合成指标而不是所有任务无退化。改变 warm-up 和聚合也会改结果；梯度估计、目标验证集、选择及重新训练都付费，不能推广为无代价的通用数据删减比例。

### [Blind Men and the Elephant: Diverse Perspectives on Gender Stereotypes in Benchmark Datasets](https://arxiv.org/html/2501.01168v1)

v1 §3–4、图 2 与限制：先比较同一模型去偏前后的分数变化，而非直接比 raw 分；两套量尺原变化相关性较弱，把性别刻板类别的比例匹配后相关性上升，原始分数的变化则不同。对照支持「样本构成会实质改变去偏方法的结论」，并非所有差异已解释，更不能把两套内在测验的相关性当模型在生成或实际部署中公平。

### [SeedVR: Seeding Infinity in Diffusion Transformer Towards Generic Video Restoration](https://arxiv.org/html/2501.01320v1)

v1 §3.1–3.3、§4.1–4.2 与详细架构：不同层移位的时空窗口使用可变边界块，文本分发到窗口并把输出聚合；减 attention 范围不自动减净时间，窗口过小会提高文本重复成本（表 3）。模型还换了因果视频 VAE 及训练配方，整模质量和速度不能全部归窗口。合成有配对真值的评价与真实视频无参考指标分开，统一到 720p 的表不证明任意分辨率下的质量保持或实时性。

### [MSWA: Refining Local Attention with Multi-Scale Window Attention](https://arxiv.org/html/2501.01039v1)

v1 §4.1–4.3、§5.1–5.2、表 1–2/4：固定滑窗让状态布局和带宽预算简单，却给各层各头分配相同的感受范围。MSWA 用固定的层／头组替代统一窗口，每层有长短分支、深层整体更宽；表 2 的「成本」是窗口所决定的计算和空间预算代理，不是实测内存分配或延迟。小规模从头训练与 Llama-2 7B 改窗口后微调的评价支持其适用性，但常识评测中也有退步项；它不是免训练替换、不是跨任意 GQA 共享组的容量节省。Ch22 已解释层间稀疏中继与固定窗口成立条件；此处仅保留作者的预算对照。

### [RAG-Instruct: Boosting LLMs with Diverse Retrieval-Augmented Instructions](https://arxiv.org/html/2501.00353v1)

v1 §3.1、§4.3–4.5、表 3/5/6：既有合成数据可直接从文档生成 QA，但未必区分文档是否能答与要组合几份。作者先选择关系，再用 GPT-4o 合成带额外干扰文档的训练项。固定同源文档、五种关系与 20K 样本的 Llama3-8B 对照支持指令仿真步骤的增量；移除某类训练数据的消融不等同固定样本量的因果对照。多文档消融和 retrieval-on/off 各自说明测试条件下的依赖性，但不证明模型能核对来源、正确弃答或抗真实索引漂移。

### [Fine-Grained Video-Text Retrieval: A New Benchmark and Method](https://arxiv.org/html/2501.00513v1)

v1 §3.1–3.2.2、§6 表 2–3：对来自 FineAction 的近似场景／动作，在相同视频文本标注里分别去除动作或场景描述，把检索结果拆成空间与时间切片。比较双向 recall，各自平均后的 S/T 比值接近 1 也可能两者同样低；不同模型的文本限长和训练配方并不统一，不将差距归因为单个机制。按操作定义采用 §3.2.2 的静态 S／动态 T，不沿用概述里相反的文字，不引入后版 CaReBench 的描述评价。

### [Free-Form Motion Control: A Synthetic Video Generation Dataset with Controllable Camera and Object Motions](https://arxiv.org/html/2501.01425v1)

v1 §3–4.1、§5.1–5.2/Table 5：渲染时记录相机和物体轨迹；训练把背景强化的镜头控制与前景区域的对象姿态输入分开，两个控制器仍通过物体相机坐标和共享骨干耦合。指定 AnimateDiff V3 的短片基线和前景损失消融支持较窄的控制差额，但物体运动误差依赖深度/轨迹估计，不能等同真实物理轨迹、精确解耦或动作安全。

### [Automatically Planning Optimal Parallel Strategy for Large Language Models](https://arxiv.org/html/2501.00254v1)

v1 白盒模拟、剪枝、Table 2：把 computation、communication 和 overlap 拆开以筛减候选策略，再和实际 profiling 排序对照。ModelLink、两台服务器/16 个 Ascend 910B、32 层的 Baichuan／Qwen／Aquila 模型与给定全局批量限定结论；通信分量系统性低估，作者指出 worker 等待差。测试保住受测近优组合排序，不证明模型误差可迁移、任意拓扑最优，也不让模拟排名替代实测验收。

### [MAIN-RAG: Multi-Agent Filtering Retrieval-Augmented Generation](https://arxiv.org/html/2501.00332v1)

v1 §§3.1–3.3、§4.4–4.5/Table 1–2：从 query 和各文档先生成条件答案，再由 judge 判可支持性，按这次检索的得分分布决定过滤，最后才生成最终答案。默认阈值和放宽后的排序结果不是处处一致；受测 Llama3-8B/Mistral-7B、固定检索及四个 QA 任务不证明证据覆盖或模型间独立。逐文档产生和打分要计入总调用、长尾和依赖；不能用较短最终上下文断言总费用更低。

### [Large Language Models Are Read/Write Policy-Makers for Simultaneous Generation](https://arxiv.org/html/2501.00868v1)

v1 “Method”、“Evaluation”、Fig. 3/Table 2–3：wait-k 的固定读写进度容易预算但不能随输入充分性调整；选延迟低的 wait-1 当参照，结合当前生成条件、置信与允许范围选读或提交。移除范围约束在德英翻译对照中会产生过早丢质量或过晚的不同失效；词数计的平均落后不可和毫秒直接比。测算感知的实验只覆盖指定 RTX 3090 的 CoVoST2 法英语音转文字条件，不代表任意对话服务、抢占或首包 SLO。

### [ProgCo: Program Helps Self-Correction of Large Language Models](https://arxiv.org/html/2501.01264v1)

v1 §§2–3、Tables 2–3：将检查条件编码成可被同一 LLM 执行的伪程序，失败时同时反思答案和检查逻辑；表 3 单列从正确变错与从错误变对的转移，显出自检会弄坏正确答案的成本。表 2 的外部 Python 工具是不同验证路径，不能倒推全部伪程序已真实执行。实验限指令遵循和数学等指定任务，不证明额外提示、重试与错误判断的线上成本或安全性。

### [Dual Diffusion for Unified Image Generation and Understanding](https://arxiv.org/html/2501.00289v1)

v1 §§3.2–3.3、§4.1/4.4、表 2–4：图像用连续 flow matching，文本用离散 mask diffusion，训练按权重相加，条件模态保持未破坏。问答时对答案部分做 infill，问题 tokens 不被更新。由 SD3-medium 初始化的作者模型训练时没有独立的纯文本生成，图像、问答和 caption 指标并未一起领先；相对专门文本的 VLM 仍有差距。不能由联合 loss 推出共同状态转移或在线文图吞吐。

### [Token Pruning for Caching Better: 9× Acceleration on Stable Diffusion for Free](https://arxiv.org/html/2501.00375v1)

v1 §3.2–3.3/Table 1：普通 feature cache 跨去噪步省计算但会减弱时间变化；该方案在关键块只计算保留的 token，按相近基准 token 拷回被裁位置，再比较跨步缓存深度、剪枝率和延迟。表 1 的 Stable Diffusion v1.5/v2、ImageNet/COCO30k 只支持单张 RTX 4090 下具体配置的 FID/延迟面；策略搜索额外付费，作者称不超过 20 GPU-hours。既不从最高倍率分离一个因素，也不能把复制代理当逐样本等价。跨步失配或局部细节退化明显时仍需重新计算。

### [DiC: Rethinking Conv3x3 Designs in Diffusion Models](https://arxiv.org/html/2501.00603v1)

v1 §§3–4、表 2/4/7：层次下采样扩感受域，稀疏跳连减少反复融合，条件嵌入和注入位置跟各阶段对齐；效果不是单把 attention 替成一个卷积。ImageNet 条件生成、相同 VAE 和近 FLOPs 下的质量对照是在指定采样、图像分辨率和训练长度内；单 A100、batch 32 与预热下的吞吐不能作为并发服务指标。保留为在图像格点和部署内核条件下的架构替代，不推到可变长文本或长视频。

### [Unifying Specialized Visual Encoders for Video Language Models](https://arxiv.org/html/2501.01426v1)

v1 §§3、4.2–4.3/表 2、附录 6：先将各冻结编码器的特征对齐到公共时间与空间格点，再做投影和融合，决定给 LLM 的每帧 token 数。比较按序列、按通道拼接和 cross-attention 等；按通道拼接在部分任务与 FLOPs 上不差，所以不能由平均指标指定唯一融合结构。多编码器特征的对齐和实际 GPU 并行是实额成本，结果限定该数据/骨干与视任务；不把分析中的 attention 权重当来源正确性或因果解释。

### [Cached Adaptive Token Merging: Dynamic Token Reduction and Redundant Computation Elimination in Diffusion Model](https://arxiv.org/html/2501.00946v1)

v1 §§III–V/Fig. 4/Tables I–IV：普通 ToMe 每步重做相似度与配对；CA-ToMe 在选定刷新步算配对，复用的是待合并关系而非前一步的激活数值。Jaccard 图显示相邻配对经常相似但非全程；§V 的 Stable Diffusion 1.5、V100S、512²、50 步 PLMS 底座上，按固定 ToMe、配置和刷新点的延迟／FID 对照支持在指定高分辨率 U-Net 块的经验折中。图注和正文给出的图像样本量不一致，不据此给统计置信；步长、块、阈值变动时仍应比较重算，不能把样本平均延迟变成逐图无损。

### [Dynamic Attention-Guided Context Decoding for Mitigating Context Faithfulness Hallucinations in Large Language Models](https://arxiv.org/html/2501.01059v1)

v1 §§3–4、§5.3/Fig. 4–5：从注意力比值训练上下文利用检测，结合不确定度选择要调整的输出分布，并限制改动候选范围；不等同独立事实核验。Llama／Mistral 的受控 QA 结果和强度、候选约束消融支持存在非单调的折中，指令模型和基础模型所用强度不同。支持的是此代理在给定上下文上的干预效果，不是注意力权重能解释因果、无关上下文可用或无需计算成本。

### [3D-LLaVA: Towards Generalist 3D LMMs with Omni Superpoint Transformer](https://arxiv.org/html/2501.01163v1)

v1 §3.1–3.4/§4.4/Table 3–4：先从点云组织 superpoint 表示，再由共享 OST 选择给语言模型的 tokens、编码局部视觉提示和输出被指代的 mask。对 box 提示，和坐标投影、池化的有限差异支持接口复用；视觉 token 选择对照也不是所有指标都严格提高。点云、固定室内数据集和离线分割的标签不能替代实时几何关联或物理状态更新。

### [TrustRAG: Enhancing Robustness and Trustworthiness in RAG](https://arxiv.org/html/2501.00879v1)

v1 防御框架、§4/Table 2：将检索后的可疑相似内容过滤与冲突处理分开，分别测检出和干净文档保留。不同 embedding 和测试构成下两项不能互换，较稀的异常也有明显漏检。这支持部署时按分布同时量误杀和遗漏，不证明一套过滤阈值能识别任意不可信内容，亦不将内部模型知识当可信来源。不采用操作性攻击材料。

### [EliGen: Entity-Level Controlled Image Generation with Regional Attention](https://arxiv.org/html/2501.01097v1)

v1 §3.1–3.4/Fig. 2–3：把 mask 经与 latent 相应的 patch 对齐映射为局部 prompt 的直接可见范围，彼此的局部文字块不直接互读，图像 latent 和全局条件仍可传播共享上下文。用同一编码器和不增加注意力参数，不等于没有额外 token，也不等于免训练；图 2 中未微调可改局部语义但不能可靠取得布局，数据和微调才支持后者的受限示例。边界不是形式化不干扰，不能将此例扩为多实体质量或通用线上成本保证。

### [Superposition in Transformers: A Novel Way of Building Mixture of Experts](https://arxiv.org/html/2501.00530v1)

v1 §§3、5.1–5.2、附录 C 表 2：两个冻结 GPT-2 checkpoint 提供目标表示，学习层间平滑的 B-spline 合并系数，以域提示在选定层重建其中一支 hidden state。与直接插值或 task arithmetic 的比较支持此特定双语言场景的折中。合并后在英文上仍落后单独英文底座、法文仍落后单独微调版本；英文材料取自 GPT-2 训练语料的子集，训练还要付两个目标表示和自动编码器的代价。不能把已知域标签的重建当无损、跨多域无遗忘、动态 MoE 路由或生产显存对照。

### [Nested Attention: Semantic-aware Attention Values for Concept Personalization](https://arxiv.org/html/2501.01407v1)

v1 §3.2–3.3、§5.2 图 9–10 的注入对照和附录 C：把主体特征均值成一个 value 时，不同空间 query 得到的是同一身份表示；局部细节关心的位置却可能不同。Nested Attention 保留原主体文本 key 的外层绑定，用当前区域 query 在内层参考图特征中聚合一个 value，值幅度仍可能压过文本，作者另做范数约束。在相同 Q-Former 结构、learned queries、数据、训练轮数和第一阶段 512² 下，用不同方法各自的强度扫描比较 Global V/Multi Tokens，支持指定 CLIP 和人脸识别代理下的折中；不是同算力线上对照、普遍性能或多实体无干扰证明。

## 5. 缺口与下一步

本次无未处理的可执行工作；不重新抓取宽表或重读已审稿件。具名弱项与隔离条件见[题摘分流记录](../_sources/daily-20250104/DISCOVERY.md#题摘续查的分流记录)。

本窗终态保留项，不用于正面证据、Books 或无遗漏断言：RetrievalAttention v3 与 Large Language Monkeys v3 缺可定归属的精确版本公告，后者另缺改动配置的说明；2501.00032/00073 首稿区间跨日，等待各自公告或带公开日期的同核心正文。GPT4Scene、LTX-Video 和 LightningDiT 有作者日期与 arXiv 公告界不一致的具体信号，TAPE 的同机制 OpenReview 论坛遇验证页；详见[题摘分流记录](../_sources/daily-20250104/DISCOVERY.md#题摘续查的分流记录)，得到带同版日期的历史原件才针对单项重开。两项停查及机构旧日完整目录缺失按 §2 保留，指定停查获授权前不重开。

## 6. 复核

复核者：`/root/jan04_pre`（首批准入）、`/root/jan04_independent`（非作者独立终验和 Books 写后）

结论：通过

首批独立核对精确 v1 和准入边界。终验者于北京时间 10:10:43 实际复核 33 项具名 v1 的相称证据与日期、代表性排除和相关修订、Ch49 实际落盘以及 Ch22 的既有 Titans 覆盖；确认 OCRBench 证据收窄、CA-ToMe 准入改判、版本差额修正和最后两个候选的实际写回。外部保留项隔离，不支撑无遗漏判断。
