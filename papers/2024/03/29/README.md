# Daily Research — 2024-03-29

**规范：** V3
**窗口：** 2024-03-28 ～ 2024-03-28
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-03T09:44:00+08:00

## 1. 结论

三个结论进入 Books。异构训练集群不能把同一设备权重给所有作业：OEF 先按租户和卡型换算有效训练速率，再把公平约束下的分数分配落实为实际整卡。开放长答案的「说得对」与「说得够」也不是一个分母：SAFE 用证据支持率衡量前者，以预设受支持事实量代理后者。AxoNN v2 则展示一个训练分账：在同一步内保留首次 all-gather 的参数视图，可跳过重算前向的第二次传输，但不免除重算。

RankMamba 提供一个硬件反例：512-token reranking 对照中，SSM 的训练吞吐未兑现复杂度优势。视频 SSM v2 将具名实验扩到 400 帧，改变受测内存可行边界；Qwen1.5-MoE 的总权重、每 token 激活量和实际吞吐仍须分别验收。

原榜 419 条 New、44 条 Cross-list、272 条 Replacement 是发现入口，不是当天新增主线研究数。52 个家族完成证据、Books 处置和独立复核（38 个 arXiv New 家族、12 个重要修订、Qwen 与 llama.cpp 各一）。本次未复现实验。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/) 与 [官方 RSS](https://openai.com/news/rss.xml) 取 03-26～30 原日标签；03-28 [Zelma](https://openai.com/index/zelma/) 是现有 GPT-4 工具与检索的教育案例，未披露新机制；Synthetic voices 标签 03-29 | 已检查 | 无已知必要项 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research) 与 [官方档案](https://www.anthropic.com/news?subjects=alignment) 限 03-27～29 与模型、对齐、Agent；近界 03-25 政策文章与 04-02 安全研究不并入 | 已检查 | 官方域具名可见范围 |
| SRC-GOOGLE-AI | [Google March](https://research.google/blog/2024/03/) 与 [DeepMind](https://deepmind.google/research/publications/) 限 03-27～29；AutoBNN 为时序预测包；One Continuous Video Stream 卡非首发；两个 03-27 书目卡回到 03-28 arXiv New | 受阻 | DTV 有更早稿线索，见 §5；其他具名入口已处理 |
| SRC-META-AI | [Research](https://ai.meta.com/research/) 与 [历史 Blog](https://ai.meta.com/blog/?page=8)，按 03-27～29 及模型、表征定点；03-28 Quantized Factors 卡所指正文早于本窗，03-20 SceneScript 是近邻 | 已检查 | 官方域具名可见范围 |
| SRC-QWEN | [Blog](https://qwenlm.github.io/blog/page/8/) 与 [MoE 正文](https://qwenlm.github.io/blog/qwen-moe/) 核中英原日和权重；32B 不与 MoE 合并 | 已检查 | 早上传 commit 不证当时外部可见性 |
| SRC-DEEPSEEK | [官网](https://www.deepseek.com/) 与 [DeepSeek-VL 官方发布](https://github.com/deepseek-ai/DeepSeek-VL)；03-11 模型、03-14 demo 及近窗 LMDeploy 兼容线索定点排除 | 已检查 | 非全站历史目录 |
| SRC-MOONSHOT | [Blog](https://platform.kimi.com/blog) 与 [MoonshotAI](https://github.com/MoonshotAI)，检索 03-27～29 的 200 万字、长上下文与 API | 受阻 | 未恢复当日技术正文；见 §5 |
| SRC-TENCENT-HUNYUAN | 用户明确暂停主站、仓库与不可分同源入口 | 受阻 | 显式授权恢复后才重开 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)、[组织](https://github.com/zai-org)、[发布说明](https://docs.z.ai/release-notes/new-released) 做 GLM／多模态／推理技术切片 | 已检查 | 仅官方可恢复具名条目 |
| SRC-BYTEDANCE-SEED | [Research](https://seed.bytedance.com/en/research)、[Public Papers](https://seed.bytedance.com/en/public_papers)、[组织](https://github.com/ByteDance-Seed)；Seed 441 分页见原始记录 | 受阻 | 可见唯一项差额 5／29，见 §5 |
| SRC-BAIDU-ERNIE | [ERNIE](https://ernie.baidu.com/blog/zh/) 与 [仓库](https://github.com/PaddlePaddle/ERNIE)；03-28 [千帆模型更新](https://cloud.baidu.com/doc/qianfan/s/Kmh4stnjp) 的上架及抢占式 SKU 说明未披露新架构／调度 | 已检查 | 无已知必要项 |
| SRC-XIAOMI-MIMO | [MiMo](https://mimo.xiaomi.com/) 与 [小米一季报](https://ir.mi.com/static-files/ad8fe815-6b9f-4ee5-bd3c-5a83c1c76f9a) 核首个开源模型于 2025-04 推出 | 不适用 | 无 |
| SRC-MINIMAX | [英文](https://www.minimax.io/blog)、[中文](https://www.minimaxi.com/blog)、[MiniMax-AI](https://github.com/MiniMax-AI)、[Agent Tech Blog](https://agent.minimax.io/docs/techblog) 按 03-27～29 与架构／长上下文／生成定点 | 受阻 | 目录未完整覆盖历史，至可恢复具名入口截止 |
| SRC-ARXIV | [03-28 完整历史官网原榜](https://web.archive.org/web/20240329013307id_/https://arxiv.org/list/cs/new)；New／Cross-list／Replacement 三段止于 419／44／272；按注册主题筛选、题名查漏、重要修订作精确差分 | 已检查 | 不声称全学科召回；必要个案见 §5 |
| SRC-LLAMA-CPP | [主干合入查询](https://github.com/ggml-org/llama.cpp/commits/master/?since=2024-03-27T16%3A00%3A00Z&until=2024-03-28T15%3A59%3A59Z) 以带时区合入字段重筛；看实际修复，不追所有 PR | 已检查 | 静态 patch；无运行回归 |
| SRC-MLCOMMONS | MLPerf 4.0 具名线索回到 [官方日期](https://mlcommons.org/2024/03/mlperf-inference-v4/) 03-27 | 未触发 | 无 |
| SRC-OPENREVIEW | DTV 只用有独立身份的 [ICLR 会刊](https://proceedings.iclr.cc/paper_files/paper/2024/hash/0a79ecda13603817de4cdfc68b417e89-Abstract-Conference.html) 定点，不扫描会议，不访问暂停对象 | 受阻 | 静止授权边界及 DTV 日期见 §5 |

[原始发现与筛选记录](../_sources/daily-20240329/DISCOVERY.md)。未扫描每周组或 arXiv Catchup；无实际按需触发不扩扫。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Qwen1.5-MoE-A2.7B](https://qwenlm.github.io/blog/qwen-moe/) | 2024-03-28 | Dense FFN 切细并解耦常开和按 token 选择的容量，提供 upcycling 模型实例；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：MODEL-MOE [Ch21 共享/路由边界](../../../../books/part-02-model/21-moe.md#shared-first-与-routed-residual-是另一种容量分工) |
| [COIG-CQIA](https://arxiv.org/html/2403.18058v1) | 2024-03-28 | 中文指令语料新增分来源训练和人评，见到数据组合差异；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：TRAIN-SFT [Ch29 数据质量](../../../../books/part-04-training-system/29-sft.md#sft-数据质量比格式整齐更难) |
| [Oh! We Freeze](https://arxiv.org/html/2403.18159v1) | 2024-03-28 | 低比特蒸馏比较冻结高敏感注意力投影后的恢复效果；2 + 2 + 2 = 6 | 标准完成 | 仅报告：绑定模型及量化规则 |
| [Mechanisms of Non-Factual Hallucination](https://arxiv.org/html/2403.18167v1) | 2024-03-28 | 干预区分事实表征不足与后层读取错；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受限事实探针 |
| [Visual Table](https://arxiv.org/html/2403.18252v1) | 2024-03-28 | 连续视觉 patch 之外，比较可读的实体／属性／知识表示；2 + 2 + 2 = 6 | 标准完成 | 仅报告：有偏文本中介不等视觉替代 |
| [RegionVLM](https://arxiv.org/html/2403.18260v1) | 2024-03-28 | 用空间对齐监督让全图 VLM 接收用户指示区域；2 + 1 + 2 = 5 | 标准完成 | 仅报告：区域条件的特定对照 |
| [RankMamba](https://arxiv.org/html/2403.18276v1) | 2024-03-28 | 反证线性状态结构必然有高于优化 attention 的训练吞吐；2 + 2 + 2 = 6 | 深入完成 | 仅报告：512-token reranker 边界 |
| [Few-Shot Recalibration](https://arxiv.org/html/2403.18286v1) | 2024-03-28 | 总体校准掩盖切片偏差，离线学习由少量无标签样本预测切片操作曲线；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：PLATFORM-EVALUATION-SYSTEM [Ch66 分数、校准和放行](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#排序概率校准与放行阈值承担不同责任) |
| [Training-free Dynamic Adapter](https://arxiv.org/html/2403.18293v1) | 2024-03-28 | 测试时正／负伪标签状态替代梯度更新；2 + 2 + 2 = 6 | 标准完成 | 仅报告：CLIP 流式分类 |
| [Dual Instruction Tuning](https://arxiv.org/html/2403.18295v1) | 2024-03-28 | 恢复中间步骤和反向重建题目分别监督；2 + 1 + 2 = 5 | 标准完成 | 仅报告：数学 SFT 配方 |
| [Can LLMs Converse Formally?](https://arxiv.org/html/2403.18327v1) | 2024-03-28 | 为形式翻译引入双向逻辑等价检查；2 + 1 + 2 = 5 | 标准完成 | 仅报告：不代人审真实规格 |
| [IterAlign](https://arxiv.org/html/2403.18341v1) | 2024-03-28 | 用已观察失效汇总规则，再验证监督修正；2 + 2 + 2 = 6 | 深入完成 | 仅报告：只保防御评估和规则修订边界 |
| [MORE: Unimodal Bias](https://arxiv.org/html/2403.18346v1) | 2024-03-28 | 干预图／题，区分跨模态依赖和单模态捷径；2 + 2 + 2 = 6 | 标准完成 | 仅报告：依赖题构造与干预协议 |
| [RLKF](https://arxiv.org/html/2403.18349v1) | 2024-03-28 | 从重复作答估知识边界转为偏好，改变答错与拒答的训练分账；2 + 2 + 2 = 6 | 标准完成 | 仅报告：仅数学实验 |
| [BLADE](https://arxiv.org/html/2403.18365v1) | 2024-03-28 | 冻结黑盒主模型，用其得分优化小模型产出的上下文；2 + 2 + 2 = 6 | 标准完成 | 仅报告：双模型交换的闭合题验证 |
| [Attributed Text Generation via Preference Learning](https://arxiv.org/html/2403.18381v1) | 2024-03-28 | 以引用错误和遗漏构建分粒度偏好，区分答案／出处训练目标；2 + 2 + 2 = 6 | 标准完成 | 仅报告：合成偏好与评估协议受限 |
| [Image Grid VLM](https://arxiv.org/html/2403.18406v1) | 2024-03-28 | 带时序的图网格为视频 QA 提供免训练对照；2 + 1 + 2 = 5 | 标准完成 | 仅报告：静态帧非完整动作观察 |
| [Line Search for Transformer Fine-tuning](https://arxiv.org/html/2403.18506v1) | 2024-03-28 | 以局部 Armijo 动态调整学习率，比较短训练下是否回本；2 + 1 + 2 = 5 | 标准完成 | 仅报告：训练规模与预算有限 |
| [OEF: Heterogeneous GPU Clusters](https://arxiv.org/html/2403.18545v1) | 2024-03-28 | 以租户×卡型表现换算有效分配，拆开公平目标、放置和累计差额；3 + 2 + 2 = 7 | 深入完成 | 整合：PLATFORM-GPU-SCHEDULER [Ch63 Fairness](../../../../books/part-06-ai-infrastructure/63-gpu-scheduler.md#gangqueue-与-fairness) |
| [PrimeVul](https://arxiv.org/html/2403.18624v1) | 2024-03-28 | 去重、时间拆分与标签审计揭示旧防御评价过度乐观；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：PLATFORM-EVALUATION-SYSTEM [Ch66 污染和泄漏](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#训练污染行为记忆与运行时泄漏是三份证据) |
| [SDSAT](https://arxiv.org/html/2403.18647v1) | 2024-03-28 | 同主干受训位置 token 提出并行草稿，与串行 target 比较；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：INFER-SPECULATIVE-DECODING [Ch48 分布合同](../../../../books/part-05-inference-system/48-speculative-decoding.md#lossless-verification-是分布契约) |
| [Scaling Laws for Dense Retrieval](https://arxiv.org/html/2403.18684v1) | 2024-03-28 | 用连续对比困惑度比较模型大小与标注投入，不与 top-k 指标混同；2 + 2 + 2 = 6 | 标准完成 | 仅报告：代理和任务特定拟合 |
| [Instruction Contrastive Decoding](https://arxiv.org/html/2403.18715v1) | 2024-03-28 | 把对照扰动换到 instruction，比较可减弱的语言先验；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：MULTIMODAL-REPRESENTATION [Ch23 视觉写入与语言读取](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#object-hallucination-需要分开视觉写入与语言读取) |
| [MLDT](https://arxiv.org/html/2403.18760v1) | 2024-03-28 | 按目标／任务／动作分解，检验长轨迹失败条件；2 + 1 + 2 = 5 | 标准完成 | 仅报告：仿真不替代闭环验收 |
| [Constraints as Terminations](https://arxiv.org/html/2403.18765v1) | 2024-03-28 | 把约束写成未来收益存活概率，区分训练偏好与物理硬约束；2 + 2 + 2 = 6 | 标准完成 | 仅报告：实体反侧不支持通用安全保证 |
| [CheckEval](https://arxiv.org/html/2403.18771v1) | 2024-03-28 | 布尔 checklist 替代直报标量，检验不同 judge 一致性；2 + 1 + 2 = 5 | 标准完成 | 仅报告：单 SummEval |
| [Long-form Factuality / SAFE](https://arxiv.org/html/2403.18802v1) | 2024-03-28 | 原子命题证据与长度偏好的代理召回从真实缺项分离；3 + 2 + 2 = 7 | 深入完成 | 整合：PLATFORM-EVALUATION-SYSTEM [Ch66 Inventory](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#验证没有遗漏必须先建立应出现事实的-inventory) |
| [Is Modularity Transferable?](https://arxiv.org/html/2403.18804v1) | 2024-03-28 | 同族复用与异宽坐标匹配实证测 PEFT 组件何时可迁；2 + 2 + 2 = 6 | 标准完成 | 仅报告：非通用 adapter ABI |
| [Mini-Gemini](https://arxiv.org/html/2403.18814v1) | 2024-03-28 | 低分辨率 query 读本地高分辨率特征，解耦像素与语言 token 预算；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：MULTIMODAL-REPRESENTATION [Ch23 信息责任](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#固定预算要先分配信息责任再选择具体-token) |
| [Supervisory Prompt Training](https://arxiv.org/html/2403.18051v1) | 2024-03-28 | 比较同时改进提示生成者和评改者，而非只优化单个 prompt；2 + 1 + 2 = 5 | 标准完成 | 仅报告：额外优化预算与任务范围限定 |
| [ShapeGrasp](https://arxiv.org/html/2403.18062v1) | 2024-03-28 | 用几何部件图将语义择取与物理候选分开，验证部件对操作是否有用；2 + 2 + 2 = 6 | 标准完成 | 仅报告：静态家庭物体与有限实机 |
| [ViTAR](https://arxiv.org/html/2403.18361v1) | 2024-03-28 | 多级共享合并与位置扰动，让视觉编码器分开处理输入尺寸和主干 token 数；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：MULTIMODAL-REPRESENTATION [Ch23 分辨率合同](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#representation-artifact-必须携带分辨率与下游容量合同) |
| [Debiasing Sentence Embedders](https://arxiv.org/html/2403.18555v1) | 2024-03-28 | 训练成对输入保持表示邻近，并用非线性读口检验线性 debias 漏检；2 + 1 + 2 = 5 | 标准完成 | 仅报告：探针和特定替换对不认证公平 |
| [Fact Checking Beyond Training Set](https://arxiv.org/html/2403.18671v1) | 2024-03-28 | 领域迁移分别约束检索器与 reader，分开解释召回和判分退化；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受测领域适配与独立 oracle reader |
| [NL-ITI](https://arxiv.org/html/2403.18680v1) | 2024-03-28 | 由线性单 token 探针转到非线性和多 token 的表示干预分支；2 + 1 + 2 = 5 | 标准完成 | 仅报告：选择题分数、漂移代理并非事实保证 |
| [DC-ViT](https://arxiv.org/html/2403.18708v1) | 2024-03-28 | 不必整层剪除；按实际结构及可恢复性选择 attention 与 MLP 通道；2 + 2 + 2 = 6 | 标准完成 | 仅报告：少样本 ViT 局部压缩 |
| [ConstraintFlow](https://arxiv.org/pdf/2403.18729v1) | 2024-03-28 | 将 certifier 的 transfer function 与健全性检查解耦，容纳用户定义的抽象域；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受限 DSL/图／算子不认证 LLM 完整行为 |
| [CYCLE](https://arxiv.org/html/2403.18746v1) | 2024-03-28 | 从一次性生成转为按单元测试反馈训练普通代码修订，检验与多样搜索的互补；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Python 题库与已有测试 |
| [World-English On-Device LM](https://arxiv.org/html/2403.18783v1) | 2024-03-28 | 端侧共享语音识别 LM 用很小的方言 adapter 替代多套模型，比较位置和全路径成本；2 + 2 + 2 = 6 | 标准完成 | 仅报告：FOFE 第一遍解码，不外推大模型 |
| [AxoNN v2](https://arxiv.org/html/2305.13525v2) | 2024-03-28 | 重要修订；缓存已聚合参数、增加带宽争用的估计，不重复评分 | 深入完成 | 整合：TRAIN-TENSOR-PARALLEL [Ch37 参数、Activation 与 Communication](../../../../books/part-04-training-system/37-tensor-parallel.md#参数activation-与-communication) |
| [NaturalSpeech 3 v2](https://arxiv.org/html/2403.03100v2) | 2024-03-28 | 重要修订；新增评价读口与声音主体同意限制，不重复评分 | 深入完成 | 仅报告：测试集指标及作者披露 |
| [SSM Meets Video Diffusion Models v2](https://arxiv.org/html/2403.07711v2) | 2024-03-28 | 重要修订；长帧内存和质量边界变化，不重复评分 | 深入完成 | 仅报告：绑定 MineRL 和所比实现 |
| [Sabiá-2 v2](https://arxiv.org/html/2403.09887v2) | 2024-03-28 | 重要修订；BRACEval 由绝对 judge 改为交换顺序配对，不重复评分 | 深入完成 | 已有覆盖：PLATFORM-EVALUATION-SYSTEM [Ch66 局部与全局 Judge](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#judge-ranking-要同时校准局部比较与全局区间) |
| [A-LoL v4](https://arxiv.org/html/2305.14718v4) | 2024-03-28 | 重要修订；补在线基线和奖励与多样性的反侧，不重复评分 | 深入完成 | 仅报告：语料、代理 reward 和调参绑定 |
| [D-ODE v2](https://arxiv.org/html/2309.16421v2) | 2024-03-28 | 重要修订；比较更大的历史 denoising 输出组合是否有益，不重复评分 | 深入完成 | 仅报告：基准特定的历史拟合反侧 |
| [Generalized Logit Adjustment v3](https://arxiv.org/html/2310.08106v3) | 2024-03-28 | 重要修订；加入特征向量估计先验与域条件实验，不重复评分 | 深入完成 | 仅报告：先验代理依赖目标域 |
| [PEMA v2](https://arxiv.org/html/2311.08590v2) | 2024-03-28 | 重要修订；匹配相同插值策略的检索 LM 对照，分清增益来源，不重复评分 | 深入完成 | 仅报告：受限 offsite 条件、不证隐私 |
| [CBQ v3](https://arxiv.org/html/2312.07950v3) | 2024-03-28 | 重要修订；更正全 2-bit 和混精配置区别并移除部分结果，不重复评分 | 深入完成 | 仅报告：精确量化身份变动 |
| [HVDM v2](https://arxiv.org/html/2402.13729v2) | 2024-03-28 | 重要修订；增加频率监督对照和同协议显存/时延反侧，不重复评分 | 深入完成 | 仅报告：所测视频表示和 3090 负载 |
| [Problem Elaboration Prompting v2](https://arxiv.org/html/2402.15764v2) | 2024-03-28 | 重要修订；更换/扩大模型和分解对照，补输入改写丢信息的反证，不重复评分 | 深入完成 | 仅报告：数学任务与提示预算约束 |
| [Low-Resource Language ICL v2](https://arxiv.org/html/2403.16512v2) | 2024-03-28 | 重要修订；增加翻译质量与跨语言 ICL 的分项对照，不重复评分 | 深入完成 | 仅报告：特定模型/语言，不凭译分推 ICL |
| [llama.cpp 当日主干修正](https://github.com/ggml-org/llama.cpp/commit/0308f5e3d7bf9879f818b1a4ae589ff36b242af5) | 2024-03-28 | 按需输出图形状、后端初始化及信号处理需单验错误路径；2 + 2 + 1 = 5 | 深入完成 | 仅报告：精确 commit 行为，不扩充服务保证 |

## 4. 证据与知识整合

### [Qwen1.5-MoE-A2.7B](https://qwenlm.github.io/blog/qwen-moe/)

Architecture：从 Qwen-1.8B upcycle；4 份公共专家容量始终运行，60 份 routed 每 token 选 4。14.3B／2.7B／2.0B 分别是总量、激活量、激活非 embedding。MT-Bench 7.17 对 Qwen1.5-7B 7.60，而 MMLU 62.5 对 61.0，不是全面等质。单 A100-80G、vLLM、Chat、1000 入／1000 出报 2.01 对 1.15 req/s；精度、量化、batch、并发、SLO Not Disclosed，不外推生产 tail。训练节省混合复用权重、架构与 token 数，未隔离单因。Ch21 已区分共享容量、稀疏选择与执行费用。

### [COIG-CQIA](https://arxiv.org/html/2403.18058v1)

v1 §§3、5–6 / Tables 1–4。分来源中文指令训练与混合对照，显示知识、改写与对话表现不随样本数一致增长；人评提供补充，不证明最佳组合或完全排除 judge、规模和语料难度影响。早期 dataset 上传不作为论文实验公开日；Ch29 已要求按交互分布和错误模式检查数据质量。

### [Oh! We Freeze](https://arxiv.org/html/2403.18159v1)

v1 §§3–4 / Figs. 2–3、Tables 1–2。全精度教师指导 W4 Llama-2-7B-Chat；O/V 投影固定在 PTQ 权重，其余继续优化。比较不同冻结部位；WikiText 的 weight-only 困惑度与另施 INT16 activation PTQ 的 W4A16 常识量表是两套测量。后者作者报平均准确率不到 0.7 个百分点损失，不是端侧延迟。梯度范数、有限模型和量化规则不支持普遍冻结处方。

### [Mechanisms of Non-Factual Hallucination](https://arxiv.org/html/2403.18167v1)

v1 §§4–6、8 / Figs. 2–5。替换不同表述下的模型内部表征，并用词表投影区分低层 MLP 的主体信息不足与后层 attention/MLP 对目标选择失误。Pythia 检查点上两种分型变化不总同步；投影是近似，研究限定简单 subject–relation 查询，不足以解释自然对话所有错误或作为生产检测。

### [Visual Table](https://arxiv.org/html/2403.18252v1)

v1 §§3、4.1–4.2 / Tables 1–2。GPT-4V 注释另训生成器把场景、实例属性和知识写成文字，重训 LLaVA-1.5 可消费表、embedding 或联合。比较有任务分项反侧；高质量注释表消融不等实际生成表的成本或质量。知识可能来自注释模型而非图像，不能代替细节证据。

### [RegionVLM](https://arxiv.org/html/2403.18260v1)

v1 §§3.2–3.4、4 / Tables 1–3。Localized Narratives 的指针轨迹和同时叙述提供空间条件监督，保留全图上下文。单次 run 的 RefCOCO 零样本对照有收益，但 GRef 对所比弱监督方法及 GQA 字段有反侧；限定区域交互与训练配置。

### [RankMamba](https://arxiv.org/html/2403.18276v1)

v1 §§3.3–3.5、4、6 / Tables 2–3、Fig. 1。MSMARCO reranker，统一截断 512 tokens、AdamW、自动混合精度和一 epoch、较大模型用 rank 32 LoRA；Mamba 的 TREC DL 排名有竞争力，但在同一 A6000 服务器上训练吞吐低于所比 FlashAttention-2 路径。骨干、规模和预训练不完全同，且不测长序列或 serving，故不外推 SSM 普遍慢。

### [Few-Shot Recalibration](https://arxiv.org/html/2403.18286v1)

v1 §§2–5 / Figs. 1–3、Tables 1–3。将阈值与该阈值以上的实际 precision 连成操作曲线，以带标注的合成域混合训练 LLaMA-7B 校准器，部署切片只取少量无标签样本。MMLU 与 XNLI 的成功率及 ECE 是局部实验，所比校准器使用标签的条件不同；低 ECE 不是单请求保证。Ch66 已分清切片校准与准入。

### [Training-free Dynamic Adapter](https://arxiv.org/html/2403.18293v1)

v1 §§3–4 / Tables 1–3、Figs. 2–3。缓存流入图像特征与正、负伪标签，用相似度加权修订原 CLIP 分类分数，不走测试时梯度。与 TPT/DiffTPT 的时间差还受数据增强和推理设置影响；不等 decoder KV，错误伪标签、顺序相关和重置不会由准确率平均消失。

### [Dual Instruction Tuning](https://arxiv.org/html/2403.18295v1)

v1 方法、Table 1、Fig. 4。以 MathInstruct 构建补推理步骤与反向补条件/问题的任务。CodeLlama 7B/13B 相对原训练的增益依数据集、mask 和混合比，难以完全隔离辅助目标与增加样本成本；不是形式推理校验。

### [Can LLMs Converse Formally?](https://arxiv.org/html/2403.18327v1)

v1 §§2–3 / Figs. 1–3。生成公式，转自然语言再回译，用逻辑等价检查代替字符串比较。受测复杂公式易失败；两次转换可能互相抵消错误，程序生成式与工程要求也不同。只采用往返边界，不给中间文本忠实性保证。

### [IterAlign](https://arxiv.org/html/2403.18341v1)

v1 §§4.1、4.3–4.5、5.5–5.9 只保防御判断：从已观察的失败整理准则，用它修订回复并继续训练。TruthfulQA、另设标注与不同 Llama/Vicuna 对照有改善和反退；准则生成、修订与自动 judge 可能共偏，不推出迭代单调变安全或开放应用权限。

### [MORE: Unimodal Bias](https://arxiv.org/html/2403.18346v1)

v1 §§2–5 / Fig. 6、Tables 2–3。以图和题的条件变化构造多步 VQA 和两种评测：开放生成、多项选择。对照分解核验/微调后，观察依赖偏差分项变化，但因果路径解释依赖认知图假设与受控替换，不能识别模型真实内部因果。

### [RLKF](https://arxiv.org/html/2403.18349v1)

v1 §§3–5 / Fig. 4、Tables 1–2。用同题多次答题结果近似模型知识边界，另训奖励模型、策略，使模型更常在未知时拒答。Llama-2-chat-7B 的算术及 GSM8K precision/accuracy/拒答间有权衡，强提示也可能过拒；数学可判性和有限采样决定标签，不外推一般领域事实。

### [BLADE](https://arxiv.org/html/2403.18365v1)

v1 §§3.2–3.4、4.4–4.6 / Tables 1–3。冻结黑盒主模型，无梯度搜索小模型的 soft prompt，以主模型任务得分为反馈。JEC-QA 与 CaseHOLD 等闭合题有增益，仍支付小模型训练及两路调用；不证明生成补充是可追溯证据、超过等预算 RAG 或可用于专业建议。

### [Attributed Text Generation via Preference Learning](https://arxiv.org/html/2403.18381v1)

v1 §§4.3–4.5、6.2 / Tables 2–3。按照证据错误／误合成／遗漏造偏好，分粒度优化；删不同错误组损不同指标，vanilla DPO 也能改善。ASQA 训练题族与测试任务同源，引用 F1、可读性和未给出的证据正确性必须分开。

### [Image Grid VLM](https://arxiv.org/html/2403.18406v1)

v1 §§3、5 / Tables 4–5。按均匀六帧的空间位置提示时间顺序，在现有图像 VLM 无新增视频训练地比较一张随机帧与网格。多个 QA 对照有收益，但帧数与分辨率相互约束；没有捕获的短事件不可能由网格本身恢复。

### [Line Search for Transformer Fine-tuning](https://arxiv.org/html/2403.18506v1)

v1 §§III、V / Fig. 7、V-C。对 Adam 按网络单元作 Armijo 路径试探，小数据／短训练更快取得部分指标，长训练差别变小且 loss/accuracy 排序不完全一样。额外前向付费，有限 encoder 设置不等大型 decoder 的完整墙钟收益。

### [OEF: Heterogeneous GPU Clusters](https://arxiv.org/html/2403.18545v1)

v1 §§2.2–2.4、4.1–4.3、5。代表工作速度矩阵使同一 GPU 份额在不同租户项中有不同效用；合作与非合作机制不共用全部公平保证。分数分配经整卡舍入并累积差额，少于最小 job worker 数本轮可为零。受测 profile、集群和 trace 不等任意共置、拓扑、恢复或尾延迟；[Ch63](../../../../books/part-06-ai-infrastructure/63-gpu-scheduler.md#gangqueue-与-fairness) 已吸收目标与物理分配的窄区分。

### [PrimeVul](https://arxiv.org/html/2403.18624v1)

v1 §§II–IV、V-B、VI / Tables I–III。只取防御评估：标签审计、去重和时间分离改变模型能力估计。7B 在不同测试集 F1 反退伴随标签、类分布及评价协议共同改变，不能独归一个因素；时间分割不证明完全消除训练数据污染。Ch66 已区分训练污染、重复与运行时泄漏。本次不采用实例或复现流程。

### [SDSAT](https://arxiv.org/html/2403.18647v1)

v1 §§2–3 / Figs. 3–4、Tables 1–4。额外 adaptive tokens 在同一网络并行提出草稿，再走 verify；所测 13B CodeLlama HumanEval greedy 105.1 对 29.54 output tok/s，单 A100、batch 1、作者选最好 k，温度与任务改变净收益。量化／精度、固定长度与 SLO Not Disclosed。不同模型和分项略异，不能声称原权重及任意 processor 下保持分布；Ch48 已将草稿、验证与提交分开。

### [Scaling Laws for Dense Retrieval](https://arxiv.org/html/2403.18684v1)

v1 §§3.5、4–5 / Figs. 2–7。以依赖对比负例的连续困惑度替代受 top-k 截断的评价，分别拟合模型与标注样本轴。MS MARCO/T2Ranking 的拟合用 test perplexity 监测报告最优点且不是 NDCG/MAP 等价；不能把作者系数或固定标注成本搬到另一语料和推理预算。

### [Instruction Contrastive Decoding](https://arxiv.org/html/2403.18715v1)

v1 §§3.2–3.3、4 / Table 1、Fig. 4。正常 instruction 与扰动 instruction 的 logits 做对照；对 POPE／MME 的改善和 VCD 对照限定于所用 VLM 与题型，LLaVA-Bench 主要是例证性分析。额外前向开销、不稳定概率和失去输入依据须另验；Ch23 已区分视觉证据写入与语言读出。

### [MLDT](https://arxiv.org/html/2403.18760v1)

v1 §§4–5 / Table 2、Fig. 7。将独立子目标分解为任务与动作，联合目标敏感数据和微调；VirtualHome 分别计可执行及成功，长轨迹相对基线有收益。训练与测试处在同环境族，有限真机示例不等开放环境规划安全。

### [Constraints as Terminations](https://arxiv.org/html/2403.18765v1)

v1 §§III、V / Tables II–III。违例按概率削减未来未取的回报，不是部署时强制终止。仿真 Baseline 比较与 Solo-12 障碍实机试验都看成功和违例；某配置成功更高、扭矩违例时间比例也更高。只收塑形证据，不向其他机器人或部署风险范围泛化。

### [CheckEval](https://arxiv.org/html/2403.18771v1)

v1 §§3–4 / Tables 1–2。把 rubric 拆成布尔问题并计 Yes 比例，观察 SummEval 分项相关和三种 judge 的 Fleiss kappa；更多/更相似 judge 可同偏，细拆也不把主观标准变真值。不据单基准声称评分一致性普遍改善。

### [Long-form Factuality / SAFE](https://arxiv.org/html/2403.18802v1)

v1 §§3–5、8 / Figs. 1、4–5。拆命题并补足语境，外部搜索判支持 S、未支持 N；S/(S+N) 与 min(S/K,1) 分账，K 是事实量偏好、非应出现的事实集合。16,011 条 72% 一致来自**已人工拆分**事实；76% 只在抽取的 100 个分歧项上复核，众包与复核的搜索信息不同。检索、重复、拆分和判分错误都影响结果；[Ch66 Inventory](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#验证没有遗漏必须先建立应出现事实的-inventory) 保留有权威清单时的单项漏检要求，也已整合开放题代理量的互补分支。

### [Is Modularity Transferable?](https://arxiv.org/html/2403.18804v1)

v1 §§2–4 / Tables 2–3。同族蒸馏模型可对齐后复用任务模块；异宽独立模型需用配对激活相关性和 assignment 切参数，深层对齐减弱、部分任务下降。维度可对齐不是模块语义相同，必须绑定底座血缘与独立质量回归。

### [Mini-Gemini](https://arxiv.org/html/2403.18814v1)

v1 §§3.1–3.2、4.3 / Fig. 3、Tables 2–3。LR patch query 只读对应 HR 区域，再写回固定数量的视觉 token；同训练设置 patch 对照保留，更多 token 或换数据、骨干另计。视觉编码与显存并未免除，Ch23 已区分表示预算与编码成本。

### [Supervisory Prompt Training](https://arxiv.org/html/2403.18051v1)

v1 §§3.2–3.3、4.4、5 / Tables 1–2。用得分反馈选择提示候选，同时允许更新生成训练反馈的 corrector 提示；与只改生成侧的配置分开。GPT-4 数学提升幅度不能平移到 Llama 或 MMLU；搜索多付模型调用，且各设置不构成完整等预算消融。选中的指令结构不等训练出新基础能力。

### [ShapeGrasp](https://arxiv.org/html/2403.18062v1)

v1 §§III–V / Figs. 1–3。由静态 RGB-D 的目标几何产生部件图，语言模型选择家庭任务所需部件，物理端另判可抓姿态；实机选择正确部件不等抓取成功。遮挡、几何分解、可操作性和视角会影响结果，受测对象不够证明开放环境可用。

### [ViTAR](https://arxiv.org/html/2403.18361v1)

v1 §§3.2–3.4、4.5 / Tables 7–8。共享近邻合并块按输入网格尺寸反复运行直到目标粒度，FPE 在训练期给位置表示扰动。固定后续 token 数的 AvgPool 对照帮助区分合并器收益，位置消融对不同分辨率也不同；巨幅分类准确率与 MAC/显存测试不代表任意高分辨率保持像素细节或 MLLM 推理可加速。

### [Debiasing Sentence Embedders](https://arxiv.org/html/2403.18555v1)

v1 §§3–5 / Tables 1–3。以成对的受控词语替换约束句向量距离，配合线性、非线性探针测试相应读出。GLUE 与 occupation 对照含五轮重复，但被替换词上下文不一定真等义，探针残余信息与下游分类准确率分开，不能由局部读口认证公平。

### [Fact Checking Beyond Training Set](https://arxiv.org/html/2403.18671v1)

v1 §§3、5、7 / Figs. 3–4、Tables 2–4。分别学习目标域证据检索和抵抗输入顺序变化的 reader，读者独测使用假设齐备的证据，端到端另测。英语、多域由既有数据重切，标签偏移未处理；不能把 oracle reader 结果当真实检索和已判全。

### [NL-ITI](https://arxiv.org/html/2403.18680v1)

v1 §§2.1、3.4–3.5 / Figs. 1–3、Tables 1–2。TruthfulQA 标签训练非线性 probe 筛 attention head，另改变取样位置和白盒偏移位置。LLaMA-2-chat-7B 的 MC1 与 KL 衡量两个维度，所报改善依赖位置与强度选择，OOD 部分有反侧；不能从 probe 可分辨推出事实储存位置或生成内容真实。

### [DC-ViT](https://arxiv.org/html/2403.18708v1)

v1 §§3–4、App. A / Figs. 2–4、Tables 1、6、8。相比丢整个 block，去 attention 但保留部分 MLP 形成更密的 MAC 选项，依据恢复代理排序逐层压缩并以少量输入恢复。合成 metric set 是排序工具，尺寸、图像任务和压缩粒度决定结果；ViT-Base 局部 latency 不外推大模型或在线 SLO。

### [ConstraintFlow](https://arxiv.org/pdf/2403.18729v1)

v1 §§3–6 / Table 1 与 §6.3。独立写 abstract shape/transfer，再把是否覆盖真实算子的结果降为 SMT 约束；DeepPoly 等实例检验的是指定算子模型和有界邻接上的过近似，不是任意运行时神经网络已安全。覆盖、算术语义和资源预算须另核，不能从小份 DSL 本身推运营认证。

### [CYCLE](https://arxiv.org/html/2403.18746v1)

v1 §§3、5.2–5.4、7 / Table 1。按普通软件测试反馈构造修订训练及多轮比较；与同骨干的一次性正确答案微调和多候选选择不同。Python 编程题依赖 canonical 解和既有单元测试，多轮还支付执行与重生成成本；通过题库不表示通用修订可靠或代码无缺陷。

### [World-English On-Device LM](https://arxiv.org/html/2403.18783v1)

v1 §§2.2–4 / Tables 1–3。FOFE 第一遍 ASR 解码中尝试不同方言 adapter 位置，单个投影前窄 adapter 可在多种英语变体的 WER、设备延迟／存储权衡实际比较。适配训练收益随测试集变化，三次本设备 runtime 量测不是大模型或并发 SLO。

### [AxoNN v2](https://arxiv.org/html/2305.13525v2)

v1 已有混合张量＋数据并行。v2 §IV-E 在参数不变的两次前向间缓存已完成 all-gather 的视图，用驻留换取激活重算时少一次通信；[Ch37](../../../../books/part-04-training-system/37-tensor-parallel.md#参数activation-与-communication) 已吸收条件机制，不改变 Ch39 的参数/optimizer 所有权。§V/Table I 用跨节点带宽争用估计缩小实测范围；Perlmutter A100、20B/40B GPT、65k token batch、2048 序列的 AP@5 衡量候选排名，不证明最优 walltime；ring 与大消息假设、拓扑变化仍须实测。

### [NaturalSpeech 3 v2](https://arxiv.org/html/2403.03100v2)

相对 v1，v2 §4.2、A.4 增补 LibriSpeech test-clean 的另一 ASR 读口与 UTMOS，§6 明确假定声音主体同意并记录滥用风险。主表原读数不重计；客观 proxy、听感、许可与防御不同，作者假设不构成音频身份的生产授权或实际防滥用保证。

### [SSM Meets Video Diffusion Models v2](https://arxiv.org/html/2403.07711v2)

v2 §§5.1–5.3 / Tables 2–3，MineRL Navigate 32×32 改用 64／200／400 帧。400 帧的普通 attention 在作者 A100 **训练**超显存、linear attention 与 SSM 都能跑；200 帧的普通 attention FVD 优于 SSM。边界限定所测序列、模型和实验，不是高分辨率视频或生产速度保证。

### [Sabiá-2 v2](https://arxiv.org/html/2403.09887v2)

v2 §5、Fig. 6、Appendix C 替换 BRACEval 对话打分：GPT-4 作配对 judge，交换回答顺序，不一致按 tie。不能与 v1 绝对分直接对比，也不消灭 judge 偏好。Ch66 已拆局部评分、配对、tie 与全局不确定性。

### [A-LoL v4](https://arxiv.org/html/2305.14718v4)

v4 App. B.5、C.3/Table 7 新增重要性裁剪统计与 Reddit 反馈的 PPO 对照；总 reward 可在输入无关的常用回答上变好、多样性反退，新增的是明确的 proxy 失败而非旧的离线训练机制。PPO 使用 HHA 上的已选超参，不能作充分调参预算下的通用算法排名；只保对照聚合结果。

### [D-ODE v2](https://arxiv.org/html/2309.16421v2)

v2 §10.4 / Table 2 新增 D-DDIM-All，对先前多个去噪输出来作联合估计。在 CIFAR-10 noise model，10/25/50 NFE 的 FID 均劣于单邻接差分形式；不能把更灵活的同历史拟合当更准确。早期 D-EDM 整体计时数据没有变化，不在本窗重计，也不从 NFE 直接推硬件墙钟。

### [Generalized Logit Adjustment v3](https://arxiv.org/html/2310.08106v3)

v3 §§III-C、IV-B、VIII-A：除 v2 优化估计外，加入由 zero-shot 预测矩阵求特征向量的先验估计。OpenCLIP 的 LAION 切片与 DomainNet photo/sketch 比较说明预训练代理不能自动跨下游风格；8 类、所选数据与分类器下的代理不等真实训练分布或社会偏见的全局认证。

### [PEMA v2](https://arxiv.org/html/2311.08590v2)

v2 App. I–K/Table 13 将 Gradual Unrolling 同时用于 PEMA 与 kNN-LM。GU 单加到 kNN 在 OPT-1.3B 机器翻译改善，但不同风格迁移指标有反侧，不能将完整方案的提升归给单一组件；同版新增 few-shot 和改写试验限定任务语义。权重局部可访问的训练流程不证明外部缓存或训练数据的隐私。

### [CBQ v3](https://arxiv.org/html/2312.07950v3)

v2→v3 Tables 1–2：删除 OPT 的一组 2-bit 结果，LLaMA1-30B W2A16 把全量 2-bit 与首 block 的 FC2 保 4-bit 的 CBQ* 分列；后者部分任务更高，不能当全模型统一 2-bit 的证据。旧量化标识、模型家族和新表差分只记录为评价修订，未见目标服务 kernel/混合格式可执行路径的确认。

### [HVDM v2](https://arxiv.org/html/2402.13729v2)

v2 Table 5、App. C/Table 8 分别增加频率监督的重构证据和推理分账。按作者单 RTX 3090、batch 1、256×256、DDIM 100 步的 16/128 帧，HVDM 对所比 PVDM 的质量优势不等时延与显存优势（128 帧 151.4 秒／12.1 GB 对 137.8 秒／10.1 GB）；精度/量化、并发/SLO Not Disclosed。不能把改动出现在生成模型的两个环节只归于频率监督。

### [Problem Elaboration Prompting v2](https://arxiv.org/html/2402.15764v2)

v2 §§4–5 / Tables 3、6–8 新增/重排模型对照和错误分析。GSMIC 有改进但也有子组反退，Mistral-7B 的平均对照下降；两步展开会改写/遗漏原题条件，不能将输入预处理视为语义恒等变换。同一数字不跨模型版本及采样预算比较。

### [Low-Resource Language ICL v2](https://arxiv.org/html/2403.16512v2)

v2 App. E/Table 8 新设 NLLB 的 chrF++ 与翻译后 XGLM/BLOOMZ 的 zero/few-shot 得分的关系。不同模型与任务对译质的反应并不一致；同低 chrF++ 仍可有 ICL 改善，高值也不排除质量反侧。只是观察性切片，不把翻译或 source-language 混合后的提升归为普遍的低资源策略。

### [llama.cpp 当日主干修正](https://github.com/ggml-org/llama.cpp/commit/0308f5e3d7bf9879f818b1a4ae589ff36b242af5)

[Command-R #6367](https://github.com/ggml-org/llama.cpp/pull/6367) 在末层相关路径一致选请求行；[MobileVLM #6364](https://github.com/ggml-org/llama.cpp/pull/6364) 修 projector 张量轴；[SYCL #6339](https://github.com/ggml-org/llama.cpp/pull/6339) 在设备选择路径保证初始化；[server #6348](https://github.com/ggml-org/llama.cpp/pull/6348) 对 SIGTERM 注册原 SIGINT handler，不能称为请求排空或故障恢复。静态证据，按一个代码家族多个事件计。

## 5. 缺口与下一步

本窗终态保留项不用于正面证据、Books 或无遗漏断言。没有尚可执行的窗内待办。

- [Seed](https://seed.bytedance.com/en/public_papers) type 1／2 分别只可见 47/52、2/31。需能给缺失对象身份、日期和主线分类的官方导出或历史页面；定点补本日站点切片，差额不支持零遗漏或 Books。
- [DTV](https://arxiv.org/abs/2403.18120v1) 在 arXiv New，但作者仓库的会议引用提示可能有较早稿，citation key 年不是日期。需独立非暂停的带日期作者稿、会议公开正文日期，或同等证据；只重开日期和同家族实际差分，不作正面证据。
- [Moonshot](https://platform.kimi.com/blog) 的当日技术正文未恢复，二手线索对 200 万字日期不一致，不采纳容量宣传；需要作者当日稿或带日期原始 artifact。MiniMax 历史索引不完整，重开需有具名原件；均不支撑全覆盖声明。
- 暂停腾讯混元及指定 OpenReview 对象，只在用户明确恢复授权时按源或精确 ID 重开，不用等价入口补。

窗外：Qwen 32B base 与 Chat 的 HF 权重上传分别落北京 04-03 和 04-04，实际发布和可见性仍须与短标签分开核，不改既有候选归属。03-29 Synthetic voices 及 DeepMind 单流 camera-ready 提交不并入。

## 6. 复核

复核者：`root`（未撰写原稿的独立复核角色）。
结论：通过

核了 14 个每日入口及实际触发记录，与原版 419/44/272 的停止点对账；对全部 52 项核日期、准入贡献、审阅边界及处置，50 个 arXiv ID 对应 38 New、12 Replacement，未见重复入列。重点核 Qwen 的发布时间与权重事件分离、两个 DeepMind 书目日与正文公告分离、DBRX 已公开事件去重；复核同日重要修订的旧基线、主要表与对照身份，不因格式更新重收。分层抽检时间序列应用、废物分选、领域社交游戏、双路径语音分离、旧出版鏡像，以及具名纠错和安全信号；未把宽表当成全量审阅。RankMamba 明确以同一 A6000 服务器测受限训练，不外推 serving；PrimeVul 仅作防御测量，不取操作性实例。OEF、SAFE、AxoNN 由 `mar29` 按精确版本独立复核 Ch63/66/37 的实际写入及上下文，三处处置与正文一致。V3、Markdown 路径和空白检查通过，§5 保留项不视为证据覆盖。
