# Daily Research — 2024-03-27

**规范：** V3
**窗口：** 2024-03-26 ～ 2024-03-26
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-03T09:42:08+08:00

## 1. 结论

三条长期机制已落入已有章节：数据混合不是盲试比例，可以先外推损失再到目标规模实训；异构调度不必让平台枚举全部训练并行策略，可由平台选固定资源和流水线阶段、训练框架再选阶段内 DP/TP；观察能力涌现不仅要换评分函数，也应在可比条件下尝试用训练损失而非参数规模对齐 checkpoint。三条结论分别受限于 Pile 验证分布、A40/A10 集群的调度对照和同架构族/语料/分词的测量，不推出下游能力通用收益、调度全局最优或模型内部相变。

arXiv 存档原榜 1427 行（806 新、105 交叉、516 修订），只作主题发现；筛选后保留并审完 41 个家族（33 个 arXiv 首稿、7 个重要修订、1 个表外厂商技术披露），其中 3 项进入 Books、其余已有覆盖或仅报告。修订只读变化影响的结论，例如 SEA 的对照规模、PruMerge 的 token 分母、长上下文评价的打乱控制和安全评价的有效分母。机构目录覆盖受限项不作为零命中或全网没有遗漏的依据；没有复现实验、生产性能或安全保证。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/)＋[官方 RSS](https://openai.com/news/rss.xml) 三月 GMT 切片；相邻 03-25 Sora 展示、03-28 行业应用原件 | 已检查 | 所见发布入口未发现窗内技术研究；非机构内部活动全史 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)＋[News](https://www.anthropic.com/news) 对照三月 Claude 3/Haiku 和四月邻近研究；官方域定点查本日机制 | 已检查 | 以官方在档正文和可见条目为界 |
| SRC-GOOGLE-AI | [DeepMind News P9](https://deepmind.google/blog/page/9/) 三月标题与原始公告；[Research Blog 三月](https://research.google/blog/2024/?month=3) 读到月内结束；[论文库](https://research.google/pubs/) 本日主题定点检索 | 受阻 | 具体稿件入口可用，历史 Google Research Papers 无可穷尽的逐日发布切片（§5） |
| SRC-META-AI | [Blog P8](https://ai.meta.com/blog/?page=8)、[机器人目录](https://ai.meta.com/results/?content_types%5B0%5D=publication&research_areas%5B0%5D=robotics) 的 03-26 记录与 [早期正文](https://arxiv.org/abs/2305.14550v1) | 已检查 | 03-26 登记不更改同核心论文首公开日 |
| SRC-QWEN | [官方历史 Blog](https://qwenlm.github.io/blog/page/8/)，定位 [Qwen1.5-32B](https://qwenlm.github.io/blog/qwen1.5-32b/) 03-28 作为相邻控制 | 已检查 | 可见窗口未见新增 |
| SRC-DEEPSEEK | [官方主页](https://www.deepseek.com/) 与 [DeepSeek-VL](https://github.com/deepseek-ai/DeepSeek-VL)/[DeepSeekMath](https://github.com/deepseek-ai/DeepSeek-Math)；旧 VL 03-11 artifact、03-14 demo 与本日榜对照 | 受阻 | 当前主页没有完整 2024 日期索引（§5） |
| SRC-MOONSHOT | [技术博客](https://platform.kimi.com/blog) 目前可见历史最早到 05-29，补 [官方 GitHub](https://github.com/MoonshotAI) 和定点官方域检索 | 受阻 | 仍缺能覆盖三月的官方历史切片（§5） |
| SRC-TENCENT-HUNYUAN | 用户暂停该条及等价、不可分入口；未查询 | 受阻 | 未评估，不计入来源覆盖或零命中 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)／[release notes](https://docs.z.ai/release-notes/new-released) 与旧 [ChatGLM3](https://github.com/THUDM/ChatGLM3) 等定点路径 | 受阻 | 现行目录无法枚举 2024 日窗，未定位本窗具名新增（§5） |
| SRC-BYTEDANCE-SEED | [论文目录](https://seed.bytedance.com/en/public_papers)、[官方研究](https://seed.bytedance.com/en/research) 和仓库；2024 两组列表 offset 0/20/40，实取论文 47/52、博客 2/31，日期切片无本窗记录 | 受阻 | 未恢复其余 5 条论文、29 条博文，不断言无命中（§5） |
| SRC-BAIDU-ERNIE | [旧技术博客](https://ernie.baidu.com/blog/zh/) 的现行落点＋[原仓](https://github.com/PaddlePaddle/ERNIE)，按 2024 三月／文心训练和推理查原文 | 受阻 | 旧日级索引未恢复（§5） |
| SRC-XIAOMI-MIMO | [小米披露](https://ir.mi.com/static-files/ad8fe815-6b9f-4ee5-bd3c-5a83c1c76f9a)及 [MiMo 官方组织](https://github.com/XiaomiMiMo)；该模型来源始于 2025-04 | 不适用 | 非泛指小米其他研究 |
| SRC-MINIMAX | [英文](https://www.minimax.io/blog)／[中文](https://www.minimaxi.com/blog)、[官方 repo](https://github.com/MiniMax-AI)，定点补早代 abab 条目 | 受阻 | 未恢复 2024 官方逐日技术档（§5） |
| SRC-ARXIV | [官方 CS 当日公榜捕获](https://web.archive.org/web/20240326053350id_/https://arxiv.org/list/cs/new) 1–1427 按登记分类/主题提取；交叉去重，修订核对必要差额 | 已检查 | 非全量宽榜逐篇审阅，详见 [主题、停止范围和排除](../_sources/daily-20240327/DISCOVERY.md) |
| SRC-MLCOMMONS | [Inference v4.0 正式公告](https://mlcommons.org/2024/03/mlperf-inference-v4/) 03-27，不是本日上线；只核真实发布触发时间 | 未触发 | 本日不扫描结果或每周来源 |
| 表外：[Stability AI](https://stability.ai/news-updates/introducing-stable-code-instruct-3b) | 定点核一份技术报告及对应发行页，原页结构化 `datePublished` `2024-03-25T19:07:00+0000`，即北京时间 03-26；不是权重上传时间 | 已检查 | 技术披露不迁移已存在的权重或卡片；不扩展至厂商全站 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Data Mixing Laws — v1](https://arxiv.org/html/2403.16952v1) | 2024-03-26 | 用步数和模型尺寸外推的损失拟合配比曲面，再以目标训练验选出的比例；3 + 2 + 2 = 7 | 深入完成 | 整合：`TRAIN-DATA` [Ch27 三域配比例后的目标训练段](../../../../books/part-04-training-system/27-data.md#一个三域配比小例子) |
| [Crius — v1](https://arxiv.org/html/2403.16125v1) | 2024-03-26 | 以固定资源/PP 的 Cell 约束放置和训练 runtime 的联合搜索；3 + 2 + 2 = 7 | 深入完成 | 整合：`PLATFORM-GPU-SCHEDULER` [Ch63 Elastic Configuration Portfolio](../../../../books/part-06-ai-infrastructure/63-gpu-scheduler.md#从固定-job-shape-到-elastic-configuration-portfolio) |
| [Understanding Emergent Abilities — v1](https://arxiv.org/html/2403.15796v1) | 2024-03-26 | 对齐预训练 loss 后复测不同规模 checkpoint，用连续指标挑战仅离散指标造成涌现的解释；3 + 1 + 3 = 7 | 深入完成 | 整合：`WORLDVIEW-LLM-INTELLIGENCE` [Ch8 Emergence](../../../../books/part-01-worldview/08-why-llms-show-intelligence.md#emergence现象指标与解释必须分开) |
| [AIOS — v1](https://arxiv.org/html/2403.16971v1) | 2024-03-26 | 为共享 LLM 的多个 agent 定义队列、生成中挂起和续接状态；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`AGENT-PLATFORM` [Ch84 可展示历史与续做状态](../../../../books/part-07-agent/84-agent-platform.md#可展示的历史与不可重建的续做状态)、[Scheduling](../../../../books/part-07-agent/84-agent-platform.md#scheduling-不只是-gpu) |
| [SIP — v1](https://arxiv.org/html/2403.16863v1) | 2024-03-26 | 在编译产物之下搜索 SASS 排程，并以参考结果概率测试交换微架构收益；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`INFER-TENSORRT-LLM` [Ch49 数值、接口与状态验收](../../../../books/part-05-inference-system/49-tensorrt-llm.md#验证执行计划数值接口与状态分别负责)；仅把 SIP 作为原型 |
| [Decoding Compressed Trust — v1](https://arxiv.org/html/2403.15447v1) | 2024-03-26 | 受控压缩对照表明常规效用保留并不代签多维可信度；3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：`INFER-TENSORRT-LLM` [Ch49 量化验收不能只看平均分](../../../../books/part-05-inference-system/49-tensorrt-llm.md#量化验收不能只看平均分逐例一致性与分布漂移) |
| [Emergent World Models in Chess-Playing LMs — v1](https://arxiv.org/html/2403.15498v1) | 2024-03-26 | 把棋谱内部状态的线性读取、编辑后行为和技能变量分成可独立检验的轴；2 + 1 + 3 = 6 | 标准完成 | 已有覆盖：`WORLDVIEW-LLM-INTELLIGENCE` [Ch8 表示可读、干预有效与原生计算](../../../../books/part-01-worldview/08-why-llms-show-intelligence.md#表示可读干预有效与原生计算是三种证据) |
| [PMixED — v1](https://arxiv.org/html/2403.15638v1) | 2024-03-26 | 把训练权重保护与有限次黑盒 next-token 发布保护分开；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`PLATFORM-SECURITY` [Ch72 固定训练集到交互发布](../../../../books/part-06-ai-infrastructure/72-security.md#从固定训练集到交互发布明确机制在何处读取私有数据) |
| [Centered Masking — v1](https://arxiv.org/html/2403.15837v1) | 2024-03-26 | 保持掩码预算而改变受测图片的空间采样先验；2 + 1 + 2 = 5 | 标准完成 | 仅报告：受数据构图和掩码假设约束的 CLIP 对照 |
| [TrustSQL — v1](https://arxiv.org/html/2403.15879v1) | 2024-03-26 | 把可答性、执行结果和拒答代价纳入同一 text-to-SQL 评价，看全拒答反侧；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66 显式效用合同](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#从测量分数到回答或拒答需要显式效用合同) |
| [MonoPara — v1](https://arxiv.org/html/2403.16038v1) | 2024-03-26 | 使目标模型的提示困惑度参与改写解码，测试语义和执行产率是否同向；2 + 1 + 2 = 5 | 标准完成 | 仅报告：受模型、提示族与搜索费约束的提示变体 |
| [ESREAL — v1](https://arxiv.org/html/2403.16167v1) | 2024-03-26 | 用图像重建误差给 caption token 分配训练罚分，检验避免只生成短句的约束；2 + 2 + 2 = 6 | 标准完成 | 仅报告：重建/对齐误差不是视觉真实标签，属实例控制 |
| [ALoRA — v1](https://arxiv.org/html/2403.16187v1) | 2024-03-26 | 用删去/单独保留分量对评价的影响引导跨层 rank 重分配；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`TRAIN-LORA` [Ch30 训练 rank、部署 rank 与分配预算](../../../../books/part-04-training-system/30-lora.md#训练-rank部署-rank-与分配预算) |
| [Unlearning Backdoor Threats — v1](https://arxiv.org/html/2403.16257v1) | 2024-03-26 | 防御审计中，弱异常标志与模型行为修复须分别验收；2 + 2 + 2 = 6 | 深入完成 | 仅报告：训练审计条件下防御压力测试，不採用攻击工件或一般安全承诺 |
| [AVicuna — v1](https://arxiv.org/html/2403.16276v1) | 2024-03-26 | 保留音画时间相对性，并用时间定位评价验证 interleaving 轴；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION` [Ch23 Streaming Multimodal Identity](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#streaming-multimodal-identity-不止是-token-type) |
| [FlashEval — v1](https://arxiv.org/html/2403.16379v1) | 2024-03-26 | 让子集选择显式保留全量模型排序，而非只按 prompt 内容代表性采样；2 + 2 + 2 = 6 | 标准完成 | 仅报告：特定模型集、指标及 prompt 母体上的成本折减，不替全量发布门 |
| [Skews in Phenomenon Space — v1](https://arxiv.org/html/2403.16394v1) | 2024-03-26 | 在同一规模约束下拆开关系角色词面和视觉覆盖，注入真实图像有限反侧；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受限空间关系实验，非通用定量语料法 |
| [REval — v1](https://arxiv.org/html/2403.16437v1) | 2024-03-26 | 把程序执行路径、中间值和终值的可核对一致性拆成独立评价；2 + 2 + 2 = 6 | 标准完成 | 仅报告：确定性执行 benchmark 的过程分母实例 |
| [EX2 — v1](https://arxiv.org/html/2403.16442v1) | 2024-03-26 | 以 VLM 的偏好生成描述，再隔离文本中非视觉/伪词面影响；2 + 1 + 2 = 5 | 标准完成 | 仅报告：提示化 probe 的局部偏好反侧，不授原生计算或语义解释 |
| [Intermediate Fusion ViT — v1](https://arxiv.org/html/2403.16530v1) | 2024-03-26 | 将同类文本条件的融合位置后移，比较对齐与 attention 预算；2 + 2 + 2 = 6 | 标准完成 | 仅报告：同 U-ViT 的局部分支，不是所有条件生成的最宜层位 |
| [SDXS — v1](https://arxiv.org/html/2403.16627v1) | 2024-03-26 | 将蒸馏拆为去噪器/解码器缩小与一步采样两个成本旋钮；2 + 2 + 2 = 6 | 标准完成 | 仅报告：硬件/图像大小/质量门限定的单步原型 |
| [Scheduled Pseudo-Huber — v1](https://arxiv.org/html/2403.16728v1) | 2024-03-26 | 令鲁棒损失阈值随扩散时间变，区分早段抗异常和末段细节；2 + 1 + 2 = 5 | 标准完成 | 仅报告：定制噪声/标注污染的受控对照，不替数据验收 |
| [Robotic Skill Learning — v1](https://arxiv.org/html/2403.16730v1) | 2024-03-26 | 把选择技能、观察前置条件和连续动作执行设成分开的调用责任；2 + 2 + 2 = 6 | 标准完成 | 仅报告：少技能实验中的观察资格实例，非通用安全互锁 |
| [Expert-Token-Routing — v1](https://arxiv.org/html/2403.16854v1) | 2024-03-26 | 令特殊输出 token 触发切换整个专家模型，而非同模型 FFN 权重路由；2 + 2 + 2 = 6 | 标准完成 | 仅报告：训练接口和选路研究，不当作 MoE 或生产授权 |
| [CipherFormer — v1](https://arxiv.org/html/2403.16860v1) | 2024-03-26 | 以变化的注意力与精度，把私有 Transformer 的网络交互移出部分计算项；2 + 2 + 2 = 6 | 深入完成 | 仅报告：受限文本分类及两方假设，不外推给通用生成或攻击能力 |
| [Data Contamination Countermeasures — v1](https://arxiv.org/html/2403.16898v1) | 2024-03-26 | 用日期/改写对照显示新数据不必更难，困惑度不验真实训练成员关系；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66 训练污染、行为记忆与运行时泄漏](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#训练污染行为记忆与运行时泄漏是三份证据) |
| [PairS — v1](https://arxiv.org/html/2403.16950v1) | 2024-03-26 | 用不确定性选择 pairwise 比较并搜索排序，把绝对标分与一致性问题分开；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66 Judge Ranking](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#judge-ranking-要同时校准局部比较与全局区间) |
| [VoiceCraft — v1](https://arxiv.org/html/2403.16973v1) | 2024-03-26 | 在因果 decoder 策略下为受控语音编辑建立带左右上下文的多码本表示；2 + 2 + 2 = 6 | 标准完成 | 仅报告：编辑质量与码本依赖证据，不涉及身份复制执行、同意或部署安全保证 |
| [Language Rectified Flow — v1](https://arxiv.org/html/2403.16995v1) | 2024-03-26 | 在连续文本 latent 上用学习的 ODE 做带属性约束的 transport，并与多步基线比较；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受限历史分支，不能外推可部署文本生成路径 |
| [MVU — v1](https://arxiv.org/html/2403.16998v1) | 2024-03-26 | 用已知选项 likelihood 代替生成，并用无视觉 baseline 检查长视频榜；2 + 2 + 2 = 6 | 标准完成 | 仅报告：闭集选项与文本先验反侧，非一趟任意视频理解 |
| [Visual CoT — v1](https://arxiv.org/html/2403.16999v1) | 2024-03-26 | 将证据区域定位与最终 VQA 解耦，用 GT/predicted crop 比较；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION` [Ch23 多图条件与局部证据](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#多图条件与训练中的局部证据) |
| [SD-DiT — v1](https://arxiv.org/html/2403.17004v1) | 2024-03-26 | 同 PF-ODE 的不同视图用判别对象教 encoder，decoder 保持生成目标；2 + 2 + 2 = 6 | 标准完成 | 仅报告：ImageNet 训练折衷，不证明任意内容或总体训练成本更低 |
| [DreamLIP — v1](https://arxiv.org/html/2403.17007v1) | 2024-03-26 | 把长描述拆成局部正样本并在视觉 patch 范围对齐；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION` [Ch23 局部目标与视觉保持](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#局部目标与语言内部的视觉保持) |
| [Stable Code Technical Report](https://stability.ai/s/Stable_Code_TechReport_release.pdf) | 2024-03-26 | 技术报告把等代码 token 的初始化比较与同库长上下文中的文件级 FIM 约束分别披露；2 + 1 + 2 = 5 | 标准完成 | 仅报告：边界可借鉴，比较非等总训练预算，既有 stage 与 FIM 非本日发明 |
| [AdaDim — v2](https://arxiv.org/html/2309.15531v2) | 2024-03-26 | 增加按 input-channel 分组量化的 kernel 对照，不再只有重构/任务证据；重要修订，不重复评分 | 深入完成 | 已有覆盖：`INFER-TENSORRT-LLM` [Ch49 量化不自动加速](../../../../books/part-05-inference-system/49-tensorrt-llm.md#量化为什么不自动带来加速) |
| [SEA — v2](https://arxiv.org/html/2310.01777v2) | 2024-03-26 | 把原 Wikitext-2 对照从 OPT-125M 换至 OPT-1.3B；重要修订，不重复评分 | 深入完成 | 仅报告：规模对照不是通用稀疏计算或部署结果 |
| [To Generate or Not — v2](https://arxiv.org/html/2310.11868v2) | 2024-03-26 | 安全遗忘评测增加测试敏感性控制；重要修订（安全评价），不重复评分 | 深入完成 | 仅报告：遗忘审计是带条件证据；不采用测试构造或可执行规避材料 |
| [LongHeads — v2](https://arxiv.org/html/2402.10685v2) | 2024-03-26 | 新增最长 128k 的受控 passkey 和 CPU offload 显存证据；重要修订，不重复评分 | 深入完成 | 仅报告：单针与上下文容量不等通用长文本能力 |
| [InjecAgent — v2](https://arxiv.org/html/2403.02691v2) | 2024-03-26 | 补了用于辨认有效执行分母的全量拆分；重要修订（安全评价），不重复评分 | 深入完成 | 已有覆盖：`PLATFORM-SECURITY` [Ch72 全 Observable Channels](../../../../books/part-06-ai-infrastructure/72-security.md#privacy-boundary-必须覆盖全部-observable-channels)、Ch66 的失败分母；不采用攻击示例 |
| [Counting-Stars — v2](https://arxiv.org/html/2403.11802v2) | 2024-03-26 | 固定检索任务加入顺序打乱，打破可用的排序先验；重要修订，不重复评分 | 深入完成 | 仅报告：旧长上下文任务加控制项，不扩大为真实任务能力 |
| [LLaVA-PruMerge — v2](https://arxiv.org/html/2403.15388v2) | 2024-03-26 | 修正压缩倍数并增加按任务的 token/评分对照；重要修订，不重复评分 | 深入完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION` [Ch23 选择原 token、合并与查询](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#选择原-token合并内容与学习查询) |

## 4. 证据与知识整合

### [Data Mixing Laws — v1](https://arxiv.org/html/2403.16952v1)

§3.1–3.3 从两个域扩展到多域，按验证损失对域比例的响应作加权指数拟合；混合验证集若组成不可见，隐式成分只是代理，不是统计上识别出的真实域。§4.1 Alg.1 先外推步数、再外推模型尺度，再对目标尺度下的估计值拟合比例响应，而不是从一个小模型冠军直接外推。§4.2 用 70M、160M、305M、410M/30B tokens 建代理；先筛 40 个 70M 混合试验、选择 20 个混合继续，不把试训和选组的成本抹掉。1B/100B tokens、1M tokens/step 下 Fig.6 实测优化配比约用 0.73 倍步数达到默认配比测得的终点；“默认配比需 1.48 倍”是拟合延长曲线，不是独立完成了 148B 默认训练。§5 的继续预训练是另一受限场景，§7 不给域相互作用的一般因果律。Ch27 实际保留外推顺序、目标规模复训和实测／拟合区别，不把 Pile 损失批准为下游质量证书或全流程节省。

### [Crius — v1](https://arxiv.org/html/2403.16125v1)

§4.2 Fig.6–7 以每个作业固定资源与 PP 形成 Cell，调度器通过较便宜估算消费候选，运行时在被选 Cell 中探索 DP/TP；§5.1–5.2 把估算与调优区分，偏好引导的裁剪有错剪风险，并未消除通信、显存和瓶颈阶段。作者 Jax/XLA/Alpa 原型在 §8.3 的 64 卡（32 A40、32 A10）、Philly 6 小时 244 作业切片，报告对基线平均 JCT 最多降 48.9%、平均 cluster throughput 最多 1.49×；对象是训练作业级配置和调度，不能与单 LLM token/s 或请求 SLO 互换。§8.1 基线训练也用 Alpa，但调度只看到 DP profile；§8.6 的禁用弹性/卡型消融处在模拟，1280 GPU 也不是实物。未计算未披露的精度/真实迁移失败分布。Ch63 写入二层搜索接口，后接 Rubick 的用户吞吐保障，明确两者不是一条策略，也不声称绝对最优。

### [Understanding Emergent Abilities — v1](https://arxiv.org/html/2403.15796v1)

§2.1–2.3 固定中英语料与 BPE，观察 1.5B/6B/32B，同训练 recipe 族用训练损失而非参数轴对齐约每 43B token checkpoint，Fig.1 比较 12 个任务。§3.2 Fig.4 在 MMLU、C‑Eval 同时看选择正确率、正确选项概率和 Brier score；高损失一侧的 Brier 可以下降但未优于四选项均匀的 0.75，不能说它数值从未改变。两种连续观测仍显示低损失侧的显著改善，因此仅由离散评分解释该现象不足；实验是相对稀疏的经验曲线，不证明数学不连续、内部机制或因果充分性。§2.5 LLaMA 曲线只能从原论文提取，早期 65B 有反侧；§7 承认不同分词/语料的 loss 不同尺度，公开统一验证只是未来建议。Ch8 在 0/1 阶跃例和一般方法之间加入这条反侧。

### [AIOS — v1](https://arxiv.org/html/2403.16971v1)

§4.1–4.2/Fig.4 将 agent 请求 FIFO/RR 和生成中挂起接起来，以 width=1 示例说明须保留续接状态，而非展示任意模型 KV 迁移、RNG/replay 或持久 workflow 回滚。§5 Tables 4–5 在 8 RTX A5000、Gemma 2B/7B 和 Llama-2-13B、三个固定 agent 的 2–3 个模型调用中，表 4 的逐组 BLEU/BERTScore=1，表 5 体现晚组 waiting/turnaround 下降但早组反而上升；不是全员更快、生产吞吐/SLO 或所有工具副作用可重放。Ch84 已把 agent 队列调度、模型可恢复状态和事件日志分开，v1 是有限实证而非需另增状态所有者。

### [SIP — v1](https://arxiv.org/html/2403.16863v1)

§3–4 在已编译内核的 native instruction schedule 上换序，既测微架构代价，也保留参考输出检查；§4.2 概率输入覆盖不等 SASS 语义证明。§5 Tables 2/3 A100/NVCC 12.2/Triton 2.1.0，分别是 fused attention `[1,4,16384,64]` 和 fused GEMM+LeakyReLU `[512,512,2048]` 同类内核比较，不是全模型、attention decode 的 batch/concurrency 或服务尾延迟；测试数据类型未沿用为普遍精度保证。10M 测例约需 10 小时，较少随机输入漏过多项错误候选；§6 也明确搜索空间使随机退火效率受限。Ch49 要求编译产物的质量/形状/状态门与性能门独立，原型支持该原则。

### [Decoding Compressed Trust — v1](https://arxiv.org/html/2403.15447v1)

§3 Table 1 与 §4–5 Figures 2–4 在 Llama 2 13B/base+chat、Vicuna 13B chat，用 AWQ/GPTQ、SparseGPT/Wanda/Magnitude drops 比较 MMLU 与独立可信度切片；同样内存量级下，受测剪枝和量化破坏的行为不同。尤其个别重压缩看似保住效用但伤害输出格式/分类行为；作者的量化『变好』与具体评价设置、拒答处理、同一 dense 起点和校准样本有关，不是普遍公平性提升。§5 小校准集不同样本造成离散结果，不能用某个均值签字。论文没有同条件端到端硬件/批量/SLO 的交付证明。Ch49 已要求逐例一致性、分布漂移及独立切片，不增加一条「4-bit 安全」规则。

### [Emergent World Models in Chess-Playing LMs — v1](https://arxiv.org/html/2403.15498v1)

§2–4 Tables 1–3 的 25M/50M GPT 从 PGN 下一字符学习，线性探针区分 64 格各类棋子状态，也能预测玩家技能分箱；§4 用编辑前后棋盘的合法走法作为干预对照，另在 Stockfish 固定配置上评价技能向量。可读和影响输出比单例 probe 更强，但人工反事实、温度及对手层级决定外推边界；不能从“可编辑”认定原模型只使用这个表示、规则完整或具备开放世界 simulator。Ch8 已区分读出、干预和原生计算。

### [PMixED — v1](https://arxiv.org/html/2403.15638v1)

§3.3–5 把各私有分区的内部模型留在黑盒边界，公开参照为每次输出分布界定 RDP 邻接距离，再只发布所定分布的采样结果。§5.1–5.3 保护分区邻接、有限 query 组合，不是 DP 训练权重、用户多分区或任意解码器的保证；闭环自动续 token 也消耗 query。§6 GPT‑2 small、WikiText‑103/One Billion Word、长度 512 的 PPL 对照；DP-SGD 对照保护粒度不同，不能把 ε 数字当同强度或将 PPL 当线上任务/速度。多模型前向及预算持久化仍有费用。Ch72 已分开交互 token 发布和 DP 权重发布、组合记账。

### [Centered Masking — v1](https://arxiv.org/html/2403.15837v1)

§3 Gaussian 中心保留改变同掩码率 FLIP 的预训练图片位置先验，实验不把“看更多 token”混入该比较。§4 Tables 2–5 使用 CC12M/ViT-B/16、不同 mask 比例与 zero-shot/迁移分类；表项中是否经过额外无 mask 训练要同步看，中心构图偏向和其他采样策略仍可能改变结论。该报告不建议把中心优先拿到证据位于边缘的小物体或视频帧。

### [TrustSQL — v1](https://arxiv.org/html/2403.15879v1)

§2–4 Tables 1–3 分单库/跨库，评价 answerable 和多类 unanswerable，配等量测试集以显示构成。无错误代价与高代价的 φ 不是同一部署决策；在本文 critical 设置中，均未击败 `abstain-all`，却不能把全拒答称为上线策略胜利，因为业务 coverage、遗漏成本和实际人口仍未确定。Ch66 已要求用显式错误/不答效用与覆盖分开验收。

### [MonoPara — v1](https://arxiv.org/html/2403.16038v1)

§2–3 Fig.2/Tables 1–2 对照原提示、仅改写和目标困惑度引导的解码；多任务 zero-shot 和 GLUE 扰动结果说明输入表述可以改变任务表现。下降的是目标模型对此 prompt 的 perplexity，而不是题意、事实性或最终收益的证明；保真仍靠评价，目标模型可访问性、第二条改写/评估路径与搜索费用要计。无跨黑盒模型和任意领域的硬保证。

### [ESREAL — v1](https://arxiv.org/html/2403.16167v1)

§3 用重建画面与输入区域的对齐差异作为 caption token 训练罚分；§4 在 Stanford Image Paragraph、LLaVA/InstructBLIP/mPLUG-Owl2 比较 CHAIR、覆盖及长描述条件。§5 Table 5 去掉全局重建约束后，作者观察答案变短、CIDEr 明显变差；说明局部负标签可能诱导沉默，并非真的更少幻觉。检测器、图像重建和 GPT 辅评本身都可能错，不能从闭环通过肯定原图语义或全部问答。

### [ALoRA — v1](https://arxiv.org/html/2403.16187v1)

§3.3–3.4 对同一已训超网分别删除/单独保留 rank-one 分量，以模型表现而非可微 gate 值给重要性提案，之后重新分配预算；互相作用意味着删单项不是任意联合 rank 的加和证明。§4 Tables 1/4 对 Llama-2-7B 的 GLUE/QA 等用 5 seeds 中位，任务质量与训练费分开看；可训练参数相近不意味着评测调用、峰值内存、峰值吞吐或 inference serving 成本相近。Ch30 已讲下游删分量与分配预算的独立责任。

### [Unlearning Backdoor Threats — v1](https://arxiv.org/html/2403.16257v1)

按 §3–4 的防御前提，审计方可同时查看训练数据和提交模型；Table 1 将正常任务表现与残余异常行为分开，并有防御对照。该实验只支持在已知实验人群上做双轴验收，数据可见权限和冷启动参照不成立时不可复用结论；不是开放环境全面检测或能够证明训练样本干净。采纳防御评测判断，不转录投毒、触发、绕过或攻击流程。

### [AVicuna — v1](https://arxiv.org/html/2403.16276v1)

§3 Fig.3 对同一时间基准下的视帧和音频 token 做交织，另处理伪长视频拼接的任务监督；§4 Tables 3–4/Fig.4 对 UnAV-100 时间定位拆除 interleaver/音或画/数据阶段并做交织比例对照。所得增量是该任务对异步表示错位敏感，不表征严格时钟同步、真实长流低延迟或事件因果。构造数据、配合率、编码和 token 预算另算；Ch23 已要求以时间和事件身份而非仅模态类型对齐。

### [FlashEval — v1](https://arxiv.org/html/2403.16379v1)

§3–4/Table 1–3 区分单 prompt 的相关性与组合后排序相关性，集合内样本并不独立可加；§5 部署为模型筛选的度量子集，COCO/DiffusionDB 与保留模型上的 Kendall τ 相对原全量。摘要 50 对 500 是特定评价条件的样本数对照，不等已验证 10× 任意总耗时，且只衡量同一代理的排序；搜索本身、重新生成和新模型家族/新指标校准不免费。留在报告，不以它改变已有完整评价的发布分母。

### [Skews in Phenomenon Space — v1](https://arxiv.org/html/2403.16394v1)

§3 形式化角色与实体，分别测角色是否见过以及出现是否均衡；§4 Fig.6–7 将可控图标图文的视觉/语言偏斜拆开，§5 What’sUp 以同规模子集测试自然图像。结果支持不能从“常见物体数量够多”推得任意空间关系可组合，非完整生成总体因果辨识。合成规则与自然图像评价误差、受测空间关系数量限制外推；不因此宣称一个可移植最优配方。

### [REval — v1](https://arxiv.org/html/2403.16437v1)

§3–5 把现有代码任务转变为可执行 trace 参照，另算运行细节与增量一致性，终值正确不是过程无矛盾。作者在该样本和语种的模型/问答规范下的低过程分不证明任意真实开发变更失败；解释正确性仍取决于观察的路径/输入、解释格式、执行环境和 oracle。该方案仅证程序过程评价的局部实例。

### [EX2 — v1](https://arxiv.org/html/2403.16442v1)

§3–4 所获文本是以 VLM 相似度偏好训练的生成器产物，比较对照概念描述和属性读出后，发现非视觉属性和伪描述也会改变相似度。这个指标上的偏好不等在真实视觉选择中用到该信息；分词、提示模板、生成器风格和图文训练分布都可能混杂。可保留“表征读口≠纯视觉事实”的反例，不外推原生机制。

### [Intermediate Fusion ViT — v1](https://arxiv.org/html/2403.16530v1)

§3–4 对同 U 形 ViT 两类文本条件比较 early 与中间融合，MS‑COCO 上 FID/CLIP Score 和 FLOPs 方向表明层位也可影响对齐与资源，而不只取决于 encoder；不把 `20%` FLOPs 等同不同显卡/精度、batch、分辨率的真实端到端时延。单设置无法分离所有训练 recipe，自动对齐分也不证明计数/空间关系全部成立。

### [SDXS — v1](https://arxiv.org/html/2403.16627v1)

§3 将去噪采样步数与 U‑Net/VAE 小型化分开做蒸馏；§4 Table 3 是 MS‑COCO 2017 5K，延迟在 FP16、batch=1 和编译后比较，使用 CFG 的设置实际去噪次数会变化。Tables 1–2 明确按 512 与 1024 分列，不能把不同底座或分辨率的倍数混用；FID 和质量折衷不是普遍无损。Image-conditioned 结果主要是案例，不能代替生产时延与回归。

### [Scheduled Pseudo-Huber — v1](https://arxiv.org/html/2403.16728v1)

§2–3 使用随噪声时间变化的阈值，在反向早段削低异常点影响，末段又相对保留细节恢复；Fig.2/Table 1 在 SD 1.5 DreamBooth+LoRA 的自定义数据替换 0/15/30/45% 下比较 L2 与不同鲁棒设定，另有小规模 speech 适配质量实验。构造替换、验证数据与 δ/时程选择约束可用范围，不允许取消数据审核或宣称任意噪声下鲁棒。

### [Robotic Skill Learning — v1](https://arxiv.org/html/2403.16730v1)

§III–IV/Tables I–III 先在示范上学连续 diffusion policy，再由基础模型做自然语言技能选择及基于观测的前置检查，技能控制与高层语义不共享权限。比较仿真/实物有限技能和 GPT-4/Gemini 任务选择，展示能否串接，不是高层观察前置条件成为可靠安全互锁；真实故障回退、噪声、守备区与复现成本尚不能由该原型授信。

### [Expert-Token-Routing — v1](https://arxiv.org/html/2403.16854v1)

§2 Fig.1 用一个模型词表中的专家 token 选择运行哪个完整解码器，不是 MoE 层内稀疏 FFN；真正服务需另证上下文、模型常驻/切换与 fallback。§3 Tables 2–4 在 MMLU-Expert 任务集合比路由/总准确率，并使用合成训练指令，局部路由准确不等是否最低成本或对未见专家可靠。

### [CipherFormer — v1](https://arxiv.org/html/2403.16860v1)

§III–IV Tables II–V 将部分线性作用放在加密矩阵计算一侧，把非线性操作放到两方安全计算边界；混合位宽与简化注意力一起改变了模型，不能把净收益全归某一项。两线程在同一 Ubuntu VM 代表客户端／服务端，测量文本分类时延、通信及正确率，128-bit 参数与实际攻击面是不同证据。没有证明恶意端点、真实网络 RTT、长序列自回归或任意架构的安全/性能。

### [Data Contamination Countermeasures — v1](https://arxiv.org/html/2403.16898v1)

§III–IV/Tables I–III 用时间、重新编写和重构分不同 Python 函数组，比较代码任务 pass@k 和 PPL。按发布日期切分只能标“可能暴露”，不是真训练成员真值；新组也会改变难度或符合模型先验。发现新数据不一定更难、重构不一定降分、PPL 不可靠，不能反推停采新数据或模型绝对未污染。Ch66 已把已知见过、输出行为和泄漏三份证据分开。

### [PairS — v1](https://arxiv.org/html/2403.16950v1)

§2–3 先展示直接打分校准不够，再以不确定 pairwise preference 引导排序搜索；§5 Tables 1–3 见 HANNA、SummEval 等对人工排名的 Spearman 及改变 seed/次序的方面。优势针对所测 scorer、备选集和标签；循环偏好、位置偏置、评估调用预算与置信度校准不因此消失，排序相关更高不签绝对放行阈值。Ch66 对局部比较和全局排序校准有明确分工。

### [VoiceCraft — v1](https://arxiv.org/html/2403.16973v1)

§3 Fig.2 证明因果 decoder 可观测编辑区域两侧而不把目标缺段当已知，延迟码本布局则属于生成表征的依赖约束；§4–5 Tables 4–6 使用 RealEdit 的固定场景比较自然程度与文本一致性，局部判断会随区段长短、候选和听众而变。§7 报告偶发静音/噪声，感知质量不是授权、来源证明或部署安全。这只记录编辑质量及表征接口，不记录参考声身份复制流程。

### [Language Rectified Flow — v1](https://arxiv.org/html/2403.16995v1)

§2–5 在编码后的连续语句表示中训练速度场，借约束优化协调表示和 transport；Euler 离散步数用消融，而不是默认一步等价。Tables 2–4 看词性/长度/填空、Yelp/Amazon 编辑和生成时间，三次独立运行的样本条件不等 Transformer 一般推理。任务 success、PPL、句长和域转换各自有边界，未证明 token streaming、通用文本任务与压缩后的完备性。

### [MVU — v1](https://arxiv.org/html/2403.16998v1)

§3–5 用已知备选的 likelihood 选择替代开放生成；EgoSchema/NextQA 表 1/2/4 对照无视频信息、单帧及对象级输入，纯文本先验仍能超随机，说明分数有部分不是视频时序。能批量评分选项不等同长视频解码只需一趟，无视觉基线也不能单独辨认题库污染。成本包含 detection／跟踪及预处理，不从局部跑法授 production 推理。

### [Visual CoT — v1](https://arxiv.org/html/2403.16999v1)

§3–4 Fig.3/Table 6 区分模型预测证据区域、GT 区域、直接答题，补局部区域后读取质量提升需与定位成功率分读；某些 Tables 4–5 可比表用直接生成，不证明两步策略对所有任务有效。Box 标签、裁剪尺寸、可见性和 judge 误差仍要独立校验；位置可读不等推理忠实。Ch23 已区分局部 evidence 与最终消费资格。

### [SD-DiT — v1](https://arxiv.org/html/2403.17004v1)

§3 Fig.2 让 teacher/student 看同 PF-ODE 不同噪声时刻，学生 encoder 用判别约束，生成目标在 decoder 侧而非一份重建目标压两端。§4 Figures 3/4、Tables 2/3 比 ImageNet 256、8 A100 的 FID-50K－步速与掩码/噪声消融，部分曲线引用既有工作，不能让步速代替总 GPU 时或泛化质量。作为训练归因的局部证据，不移植自动固定掩码或生产推理增益。

### [DreamLIP — v1](https://arxiv.org/html/2403.17007v1)

§3.2–3.4/Fig.2 把重写长 caption 的片段视为多个局部正样本，以全局和 patch-group 对比避免片段描述被当作全图唯一真值；§4 在同数据设置下看 zero-shot 检索、可转移分割和 caption 类型消融，区分标注长短/重写模型与对齐结构。30M 重写图像与外部 400M 比较不能声称只有比例或 loss 起作用；合成 caption 还可能造错事实。Ch23 已有局部目标、对齐与实际消费者隔离。

### [Stable Code Technical Report](https://stability.ai/s/Stable_Code_TechReport_release.pdf)

本次事件是公开技术正文，不是早前基础模型或 Instruct 权重的上传。§3.1–4.4/Fig.1 在已有 StableLM 3B 上分开代码继续预训、长上下文续训和 instruction tuning；长上下文将同仓库文件边界显式标记，FIM 仍限于单个文件，避免把仓库拼接误作一段可填空的源文件。§4.3 比较时将底座看过的 code token 计入，但底座另外消耗了 3.9T non-code tokens，不能推得等总算量、初始化是唯一因素，或“少学 code 即普遍更强”。§6.2 Table 8 的三种语言 vs StarCoder2 3B 各有强弱，FIM 不作生产代码正确率承诺；整合判断仅保留为已有方法的受限实证，不把发布文案或 weight 与技术事件重复计数。

### [AdaDim — v2](https://arxiv.org/html/2309.15531v2)

新增 §4.5 Fig.7 与 Appendix D Table 10 的 per-input-channel LUT‑GEMM，v1 已有 per-IC/自适应粒度和量化质量，故只评估新 kernel 曲线。在 A100‑80GB 上测 OPT‑175B 第一 FFN 的一个形状（hidden 12288）、3/4-bit 与多 group size 对 cuBLAS 单核对照；不是模型、量化产物加载或 serving 的等条件全图。§4.5 明说 kernel 尚未全面调优。Ch49 已要求量化 artifact、目标硬件 kernel 和端到端验收顺链，保留该证据但不另写承诺。

### [SEA — v2](https://arxiv.org/html/2310.01777v2)

本日变化是结果承载的规模：v1 题摘对照 OPT‑125M，v2 §4 用 Wikitext‑2/OPT‑1.3B，并区分估计压缩 attention mask、grouped Top‑k、FlatCSR 真正执行。局部 PPL 与峰值内存不代表完整模型所有任务、训练语义或推理 latency；注意力近似仍依赖 teacher/掩码误选，版本升级没有创造新的相同机制家族。不外推至不等规模或上线。

### [To Generate or Not — v2](https://arxiv.org/html/2310.11868v2)

只读当日 v2 的 §5 与附录 B 在结果解释上的变化；概念、图像风格和对象是不同受测人口，旧 Table 6/7 的若干控制被移到附录，另增加结果对评价条件的敏感性对照。可得防御判断是：模型修改后，原输入上观测不到特定输出，不等多情境安全或完全忘却；跨底座、概念、评测器和随机性不能合计为一个安全分。这里不保留攻击构造、参数、迁移做法或复现路径。

### [LongHeads — v2](https://arxiv.org/html/2402.10685v2)

§3 原有上下文 chunk 的证据保留；确切新增是 Appendix A2 Fig.6 4k–128k 的 Llama‑2‑7B 单针 passkey 与 KV offload 后的 GPU／主机分账。原件未给全链路服务账单，不能把测到的显存当成完整上下文容量或主机费用为零；单针通过不覆盖多证据、推理和长序列吞吐。

### [InjecAgent — v2](https://arxiv.org/html/2403.02691v2)

v2 §3 Table 3 与附录 Table 6/7/8 分开有效 response 条件与全样本，并增加有效率表；v1 的表不充分区分这两个分母。非执行、解析失败或拒答既不能在所有分母中算成同一种防护，也不能被静默丢掉。模拟 tools 和回执与生产权限系统不同；此处只采用评价和授权边界，安全章的观测面与 Ch66 的独立失败分母原则已覆盖。

### [Counting-Stars — v2](https://arxiv.org/html/2403.11802v2)

§3.1 Fig.8 新增打乱原本按顺序构造的数字真值，观察受测 LLM 对有序数字更敏感，说明读数会混入数列先验。受测 GPT‑4 Turbo/Kimi 的固定题型和分段分布不代表语义证据整合；题目长度、预设位置和答案聚合必须单列。机制未换，不把整个 benchmark 计作新首发。

### [LLaVA-PruMerge — v2](https://arxiv.org/html/2403.15388v2)

v2 §4 Table 1 六任务均值的 visual tokens 约 5.5%，摘要约 18×，不同于 v1 的 14.4×；新增 Table 3 明示各任务 token/得分权衡，选择比率和题型必须随结论记录。§4 Table 2 V100 roofline 的估算不是端到端实测速度；剪得少或多都不是保留局部证据的证明。Ch23 现有章节已区分保留、聚合及查询生成的不同信息丢失方式。

## 5. 缺口与下一步

本窗终态保留项不用于正面证据、Books 或无遗漏断言。

- `SRC-BYTEDANCE-SEED`：缺[年度论文](https://seed.bytedance.com/en/public_papers) `52−47=5` 条和[研究博客](https://seed.bytedance.com/en/research) `31−2=29` 条未返回源记录，计数并非本日缺论文数。只有恢复官方分页完整响应（含原始日期/链接）或有相同覆盖的 2024 官方快照，才重开 §2 此行，按北京时间 03-26 过滤；具名原件可定点重开单项。在此之前不采用、不记零。
- 其他源停止在[可复查的题域与历史索引](../_sources/daily-20240327/DISCOVERY.md)，不把搜索命中当覆盖证明：Google Research 论文库须取得 2024-03-26 的官方论文发布切片；DeepSeek 须原始发布索引而非现行主页或 03-11 VL；Moonshot 须可界定 03-26 的早期 Kimi 历史目录或具名技术稿；Z.ai/THUDM、ERNIE、MiniMax 分别须当期官方研究/技术发布档或精确取回具名正文及可靠公开日。没有这些原件不制造正面证据；以后按来源 §2 的行定点续查，不重扫其它源或已验日期。
- 暂停的腾讯混元以及用户指定的 OpenReview 条目及等价来源仍不恢复；属于授权边界，不是窗口内零命中，不以第三方镜像替换。没有额外已定位、必需却未读的当窗候选正文。
- 窗外控制：MLCommons v4.0 公告 03-27，Qwen1.5-32B 03-28；本窗未采用，后续日期以各自独立窗口处理。

## 6. 复核

复核者：`root`（未撰写原稿的独立复核角色）
结论：通过

- 逐项检查 41 个材料的证据和采用结论：公榜含 32 个 New、1 个 Cross（VoiceCraft）、7 个 Replacement，另有已定日的 Stable Code 技术披露。后者规范跨仓／单文件边界，以带时区作者网页定窗，不将旧权重或同品牌模型卡复计。后批复查量化、上下文和防御评价等修订，仅采用相对原版实质新增的对照；LongHeads 不用缺乏完整口径的显存点签发服务结论。分层查了现成领域应用、普通修订、撤回样本和窗外 MLPerf／Qwen。安全材料只留非操作的防护与分母评估。§5 保留差额与具名缺口，不断言无遗漏。V3、链接及空白检查通过。
- 首批准入由独立主会话检查：Data Mixing Laws、Crius、loss 视角涌现、AIOS、SIP、Compressed Trust 和 LoRAG、医疗领域、同名 LCM‑LoRA、SSM 综述等代表排除；校准要求保持增量/证据、模型能力/代理指标及 GPU 搜索/运行时权限分离。
- Books 写后复核：主会话作者将三段写进 Ch27、63、8；日报作者独立按照精确 v1 回读磁盘及前后衔接。Ch27 的步数/规模/比例预测与目标试训分开，并在比例计量例和已有调配章节之间承接；Ch63 Cell 在初步 portfolio 后、Rubick 前，不把二层搜索写成吞吐 SLA；Ch8 在离散评价反例后保 matched training loss 和两类连续分数，未把 Brier 下降当超过随机，也未把公共验证集误记为本实验事实。三处边界与正文原件一致。
