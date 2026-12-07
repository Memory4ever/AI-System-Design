# Daily Research — 2024-04-03

**规范：** V3
**窗口：** 2024-04-02 ～ 2024-04-02
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-03T10:10:00+08:00

## 1. 结论

推理和评价这两端各有一个容易错用的等价关系：QuaRot 保持的是未量化网络的代数函数，低位舍入和实际 kernel 还须另验；FABLES 的评审器即使看见整书也会放过不忠实的声明，不能把上下文可见性、反证检出与摘要覆盖合并成一个分数。后一点已进入 Ch66。语音缩放、代码生成预算重分配和事实解码反例，都只在各自 tokenizer、验证器或编辑协议下成立。

本窗 58 个候选家族（45 篇当日首公开论文、1 项机构披露、12 项重要修订）均已完成证据审阅与独立复核，1 项整合、1 项已有覆盖，其余为限定报告结论。DeFT 已恢复 03-05 的 OpenReview 公开证据，不计本窗候选。原榜全量不等于研究漏斗，也不由可见目录推全覆盖。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [官方 RSS](https://openai.com/news/rss.xml) 03-29 至 04-04 可见记录，核本日 [Harvey 案例](https://openai.com/index/harvey) 和近窗 API 更新 | 已检查 | 本日案例不披露可比机制或独立新对照；04-04 服务变更窗外 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)／Alignment 近窗目录及 [04-02 具名披露](https://www.anthropic.com/research/many-shot-jailbreaking)，只采防御评测边界 | 已检查 | 不采攻击构造和复现，不按推广贴重定日期 |
| SRC-GOOGLE-AI | [DeepMind Blog 第 9 页](https://deepmind.google/blog/?page=9) March/April、[Google Research 四月归档](https://research.google/blog/2024/04/) 月初及作者论文定点 | 已检查 | 可见月初目录无另行发表的同窗博客；Google Research 的私密级联论文按 arXiv 公告家族计一次 |
| SRC-META-AI | [Research](https://ai.meta.com/research/)／[Blog 第 8 页](https://ai.meta.com/blog/?page=8) SceneScript→Llama 3 及作者域限日检索 | 已检查 | 近窗可见目录不等完整实验记录 |
| SRC-QWEN | [Qwen Blog 第 8 页](https://qwenlm.github.io/blog/page/8/) 与 [Qwen1.5-MoE](https://qwenlm.github.io/blog/qwen-moe/)、[CodeQwen1.5](https://qwenlm.github.io/blog/codeqwen1.5/) 核前后边界 | 已检查 | 可见近窗没有本日独立研究发布 |
| SRC-DEEPSEEK | [模型目录](https://deepseek.com/en/transparency/)和 [DeepSeek-VL](https://github.com/deepseek-ai/DeepSeek-VL)、[DeepSeek-V2](https://github.com/deepseek-ai/DeepSeek-V2) 近邻与作者关联定点 | 已检查 | 现站非 2024 历史快照；不能从使用 DeepSeek 检查点反推机构新发布 |
| SRC-MOONSHOT | [Kimi Blog](https://platform.kimi.com/blog) 到可见边界、[MoonshotAI](https://github.com/MoonshotAI) 与 04-02 具名限日补检 | 受阻 | 未恢复本日可重放历史目录或原作者技术文；见 §5 |
| SRC-TENCENT-HUNYUAN | 按本批授权暂停，不访问或替代访问 | 受阻 | 未获恢复授权；见 §5 |
| SRC-ZAI | [官方 Research](https://www.zhipuai.cn/zh/research)、[发布说明](https://docs.z.ai/release-notes/new-released) 与 THUDM/GLM 作者原稿定点 | 已检查 | ChatGLM-RLHF 以同一篇论文记一次，不把当前研究目录补录当新事件 |
| SRC-BYTEDANCE-SEED | [Research](https://seed.bytedance.com/en/research)／[论文](https://seed.bytedance.com/en/public_papers) 2024 API 论文 0/20/40，博客 0/20 至可见尾，作者域和 arXiv 限题名补查 | 受阻 | 仅返回 47/52 论文、2/31 博客，可见记录无本日源页；见 §5 |
| SRC-BAIDU-ERNIE | [文心技术博客](https://ernie.baidu.com/blog/zh/)、[ERNIE 仓库](https://github.com/PaddlePaddle/ERNIE) 和本日具名检索 | 受阻 | 不能由现目录证明 2024 本日未发；见 §5 |
| SRC-XIAOMI-MIMO | [公司回顾与财报](https://ir.mi.com/static-files/ad8fe815-6b9f-4ee5-bd3c-5a83c1c76f9a#page=3) 对照项目起点 | 不适用 | MiMo 首个开源推理模型在 2025 年，晚于本窗 |
| SRC-MINIMAX | [英文博客](https://www.minimax.io/blog)／[中文博客](https://www.minimaxi.com/blog) 可见档、[MiniMax-AI](https://github.com/MiniMax-AI) 与 [Agent Tech Blog](https://agent.minimax.io/docs/techblog) 本日定点 | 受阻 | 未恢复本日作者历史技术流水；见 §5 |
| SRC-ARXIV | [原 CS 公告](https://web.archive.org/web/20240402065359id_/https://arxiv.org/list/cs/new)，New 681/Cross 67/Replacement 546，尾 `#item1294`；只查相关主题和具名修订，[台账](../_sources/daily-20240403/DISCOVERY.md) | 已检查 | 并非全学科召回 |
| SRC-OPENREVIEW | 具名 DeFT AGI workshop 首公开线索，限定 HqfLHoX8bR；[真实 forum 存档](https://web.archive.org/web/20240721211444id_/https://openreview.net/forum?id=HqfLHoX8bR)确认 03-05 公开 | 已检查 | 另有用户暂停对象不计覆盖；不以 workshop accept 日期代替公开日 |
| SRC-TENSORRT-LLM | 三月末 EA、[v0.9.0 精确 release](https://github.com/NVIDIA/TensorRT-LLM/releases/tag/v0.9.0) 和 [PyPI](https://pypi.org/project/tensorrt-llm/0.9.0/) 定点辨期 | 已检查 | v0.9.0 PyPI/GitHub 均在本窗之后，不拿底层 TensorRT EA 冒充同一事件 |
| 表外：[Stability AI](https://stability.ai/news-updates/introducing-stable-code-instruct-3b) | 核早期模型发布及官方首稿 PDF 链，与本榜 2404.01226 对读 | 已检查 | 模型与作者报告有更早公开，不按 arXiv 编号重新归属 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [VLM Bias with Counterfactuals](https://arxiv.org/html/2404.00166v1) | 2024-04-02 | 固定文字、配对改变图像属性，拆开文本侧与视觉侧的偏差线索；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [Conceptual and Unbiased Reasoning](https://arxiv.org/html/2404.00205v1) | 2024-04-02 | 让抽象规律和具体代入分工，显露直接回答掩盖的泛化落差；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [Injecting New Knowledge via SFT](https://arxiv.org/html/2404.00213v1) | 2024-04-02 | 相同增量文字量可反复覆盖少数已知事实，而逐事实分配改变量测对象；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [Factuality Decoding and Knowledge Editing](https://arxiv.org/html/2404.00216v1) | 2024-04-02 | 在已有事实评测上较好的解码会压制编辑后该说的新事实；2 + 2 + 2 = 6 | 深入完成 | 仅报告 |
| [InfLoRA](https://arxiv.org/html/2404.00228v1) | 2024-04-02 | 冻结骨干不保证新任务无干扰，冻结适配器一侧子空间以保护旧表征；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [Grid Diffusion Models](https://arxiv.org/html/2404.00234v1) | 2024-04-02 | 把时间换成网格布局及递归插帧，单次显存与完整生成成本分离；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Your Co-Workers Matter](https://arxiv.org/html/2404.00246v1) | 2024-04-02 | 固定共享环境下分级测独立/依赖任务，协作不能由单体 grounding 推出；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [DiLM](https://arxiv.org/html/2404.00264v1) | 2024-04-02 | 将合成蒸馏样本重新变成文本，避免和蒸馏骨干的 embedding 坐标绑定；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Automated Vulnerability Localization](https://arxiv.org/html/2404.00287v1) | 2024-04-02 | 防御定位实验区分判别训练和生成式输出，不能用通用代码能力背书定位；2 + 1 + 2 = 5 | 深入完成 | 仅报告 |
| [ST-LLM](https://arxiv.org/html/2404.00308v1) | 2024-04-02 | 将时序建模交给语言主干，保全 token 与动态掩码、长视频局部保真分账；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Compound Nouns in VLMs](https://arxiv.org/html/2404.00419v1) | 2024-04-02 | 用含组成名词的干扰图，把视觉组合语义与单词识别拆开测；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [QuaRot](https://arxiv.org/html/2404.00456v1) | 2024-04-02 | 以等价坐标旋转减少 outlier，形成同时量化权重、激活和 KV 的可选路径；3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：`INFER-TENSORRT-LLM` [量化前诊断分布](../../../../books/part-05-inference-system/49-tensorrt-llm.md#量化前先诊断分布保持代数等价不等于保持量化结果) |
| [NumeroLogic](https://arxiv.org/html/2404.00459v1) | 2024-04-02 | 将位数显式前置，使递归读取数字时可获位权，并用输入/输出消融分责；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [Zero-shot Safety Prediction with Foundation World Models](https://arxiv.org/html/2404.00462v1) | 2024-04-02 | 将预测评价从像素差移到受控状态与安全事件，但不等真实可达性或审定；2 + 2 + 2 = 6 | 深入完成 | 仅报告 |
| [Linguistic Calibration](https://arxiv.org/html/2404.00474v1) | 2024-04-02 | 校准长回答引发的下游预测，而不把内部 token 概率当作读者风险；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Prompt-SAW](https://arxiv.org/html/2404.00489v1) | 2024-04-02 | 压缩对象由单 token 变为关系图的证据单元，测试可读性与任务损失；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [DOVE](https://arxiv.org/html/2404.00530v1) | 2024-04-02 | 反馈允许比较不同 instruction 的完整二元组，目标不再只在同提示下排序；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [ParaICL](https://arxiv.org/html/2404.00570v1) | 2024-04-02 | 将演示上下文打散成并行分支再合并读出，减少单 prompt 顺序耦合；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Self-Contrast](https://arxiv.org/html/2404.00604v1) | 2024-04-02 | 多个筛过的自生成负例可抵一部分外部配对，但筛选过严会丢强负例；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [RQ-RAG](https://arxiv.org/html/2404.00610v1) | 2024-04-02 | 让检索改写、分解、消歧成为可选择动作，并区分分支潜力与实际选择；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Learning to Plan for Language Modeling](https://arxiv.org/html/2404.00614v1) | 2024-04-02 | 自监督预测未来写作动作并用显式 planner 条件化 token 解码；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [WavLLM](https://arxiv.org/html/2404.00656v1) | 2024-04-02 | 两种语音读口和按 prompt 套用的适配，分测单任务和复合指令损失；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Observations on Technical-Document RAG](https://arxiv.org/html/2404.00657v1) | 2024-04-02 | 用句粒度命中、段粒度撑证据的小样本反例区分排序与生成阶段；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [Token Expansion](https://arxiv.org/html/2404.00672v1) | 2024-04-02 | 训练中逐层改变 ViT token 数，反侧是前期重复和过晚保留 token 的冗余；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [Scaling Properties of Speech Language Models](https://arxiv.org/html/2404.00685v1) | 2024-04-02 | 损失与下游语法/语义斜率分开拟合，tokenization 会改变以 FLOP 衡量的模态差；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Code Generation via Budget Reallocation](https://arxiv.org/html/2404.00725v1) | 2024-04-02 | 固定推理预算，小模型多样本的优势随可用验证器而变；2 + 2 + 2 = 6 | 深入完成 | 仅报告 |
| [JacHess](https://arxiv.org/html/2404.00758v1) | 2024-04-02 | 以层特定曲率正则换局部稳健性，仍单测误校准与域移位；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [MoCL](https://arxiv.org/html/2404.00790v1) | 2024-04-02 | 无回放的模块并不必隔离：以任务原型加权组合旧模块并用未知任务压力测试；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [Do Language Models Plan for Future Tokens?](https://arxiv.org/html/2404.00859v1) | 2024-04-02 | 切断向过去位置回传的梯度，区分提前计算与未来位置复用当前有用表征；2 + 2 + 2 = 6 | 深入完成 | 仅报告 |
| [Model-Agnostic Human Preference Inversion](https://arxiv.org/html/2404.00879v1) | 2024-04-02 | 优化可复用的起始噪声分布，而不是重训图像模型或在每次采样中用 scorer；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [Towards Memorization-Free Diffusion Models](https://arxiv.org/html/2404.00922v1) | 2024-04-02 | 利用采样期检测门控选择性施加防记忆 guidance，质量与相似性阈值须分账；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [ChatGLM-RLHF](https://arxiv.org/html/2404.00934v1) | 2024-04-02 | 同一工业管线中异任务 reward 方差和参考奖励直接影响 policy 优化轨迹；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Prior Constraints-based Reward Model](https://arxiv.org/html/2404.00978v1) | 2024-04-02 | 除成对方向外给分差加先验，减少 pair 排序在下游 PPO 中的分数自由度；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [Source-Aware Training](https://arxiv.org/html/2404.01019v1) | 2024-04-02 | 持续预训练时绑定文档 ID，测试参数化来源报告与真正外部引证的边界；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [ARAGOG](https://arxiv.org/html/2404.01037v1) | 2024-04-02 | 检索相关性改善未必带来回答相似度改善，同实验对照呈现反序；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [Private Model Cascades](https://arxiv.org/html/2404.01041v1) | 2024-04-02 | 级联不直接上传原样本，分开评价教师协助收益与经验隐私暴露；2 + 2 + 2 = 6 | 深入完成 | 仅报告 |
| [Regularized Best-of-N](https://arxiv.org/html/2404.01054v1) | 2024-04-02 | 在样本重排时约束偏离，使扩大候选池少放大 proxy reward 的错误；2 + 2 + 2 = 6 | 深入完成 | 仅报告 |
| [Influential Data for Mathematical Reasoning](https://arxiv.org/html/2404.01067v1) | 2024-04-02 | 在数学/通用混合中拆开数据量、质量和多样性选择，不用最强结果反推唯一配比；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [UFID](https://arxiv.org/html/2404.01101v1) | 2024-04-02 | 无模型内部访问时仍可测防御检测信号，但误报和生成成本是独立上线门；2 + 1 + 2 = 5 | 深入完成 | 仅报告 |
| [Structured Attention Initialization](https://arxiv.org/html/2404.01139v1) | 2024-04-02 | 把卷积的局部归纳偏置放在初值而非硬编码到注意力图；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [The Fine Line](https://arxiv.org/html/2404.01204v1) | 2024-04-02 | 多检查点下不同能力曲线并不同步，单一损失不宜替代阶段化下游验收；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Video LMM Preference Optimization from LM Reward](https://arxiv.org/html/2404.01258v1) | 2024-04-02 | 将视频描述当评审证据代理，必须测遗漏与复用同一代理的评价偏差；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [FABLES](https://arxiv.org/html/2404.01261v1) | 2024-04-02 | 区分长文逐声明反证、人工不可判定与内容遗漏，实测整书 judge 仍漏反证；3 + 2 + 2 = 7 | 深入完成 | 整合：`PLATFORM-EVALUATION-SYSTEM` [Ch66 声明级 provenance](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#从-run-level-evidence-到-claim-level-provenance) |
| [IsoBench](https://arxiv.org/html/2404.01266v1) | 2024-04-02 | 对同题同指令改变输入表示，测非文本入口导致的能力差而非换一套题；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Large Motion Model](https://arxiv.org/html/2404.01284v1) | 2024-04-02 | 统一动作表示后显式建模关节分组的 interaction，兼顾跨任务训练与专用退路；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Anthropic 长上下文安全披露](https://www.anthropic.com/research/many-shot-jailbreaking) | 2024-04-02 | 短输入安全基准不能替代部署许可长上下文下的防御回归；2 + 2 + 2 = 6 | 深入完成 | 仅报告 |
| [LUT-GEMM v4](https://arxiv.org/html/2206.09557v4) | 2024-04-02 | 重要修订，不重复评分；比较多卡 AWQ 与端到端解码，验证查表路径的整机限制 | 深入完成 | 仅报告 |
| [DistFlashAttn v2](https://arxiv.org/html/2310.03294v2) | 2024-04-02 | 重要修订，不重复评分；补少量或不规则 KV 头、RSA 和 Ring Attention 对照 | 深入完成 | 仅报告 |
| [In-context Learning and Gradient Descent Revisited v4](https://arxiv.org/html/2311.07772v4) | 2024-04-02 | 重要修订，不重复评分；补未训练骨干的 similarity sanity check 与任务/层约束 | 深入完成 | 仅报告 |
| [Identifying Linear Relational Concepts v2](https://arxiv.org/html/2311.08968v2) | 2024-04-02 | 重要修订，不重复评分；逐关系对比显示线性读口并非全关系胜过 SVM | 深入完成 | 仅报告 |
| [ARES v2](https://arxiv.org/html/2311.09476v2) | 2024-04-02 | 重要修订，不重复评分；外部归因和真实 RAG 排序对比检验 judge 迁移 | 深入完成 | 仅报告 |
| [RS-DPO v2](https://arxiv.org/html/2402.10038v2) | 2024-04-02 | 重要修订，不重复评分；追加控制样本数的筛选对照 | 深入完成 | 仅报告 |
| [SVD-LLM v3](https://arxiv.org/html/2403.07378v3) | 2024-04-02 | 重要修订，不重复评分；新增校准集／模型族对照与压缩制备成本 | 深入完成 | 仅报告 |
| [ZigMa v2](https://arxiv.org/html/2403.13802v2) | 2024-04-02 | 重要修订，不重复评分；追加位置编码和局部扫描路径对照 | 深入完成 | 仅报告 |
| [LLaVA-PruMerge v3](https://arxiv.org/html/2403.15388v3) | 2024-04-02 | 重要修订，不重复评分；PruMerge+ 先补空间均匀 token，与已有聚类合并分开，部分报告点纠正 | 深入完成 | 仅报告 |
| [PMixED v2](https://arxiv.org/html/2403.15638v2) | 2024-04-02 | 重要修订，不重复评分；重组隐私分析，明确分片加入/删除邻接及采样放大 | 深入完成 | 仅报告 |
| [LLM-Streamline v2](https://arxiv.org/html/2403.19135v2) | 2024-04-02 | 重要修订，不重复评分；新增替代 block 的类型和参数共享消融 | 深入完成 | 仅报告 |
| [Sparse Feature Circuits v2](https://arxiv.org/html/2403.19647v2) | 2024-04-02 | 重要修订，不重复评分；补 surrogate 与精确干预、可解释性人评和消融上参照 | 深入完成 | 仅报告 |

## 4. 证据与知识整合

### [VLM Bias with Counterfactuals](https://arxiv.org/html/2404.00166v1)

v1 §§2–3、表 1–2：固定文本侧输入，按构造的对照图交换描绘的人物属性，比较开放文本的 MaxToxicity、词汇及拒答，不混成一种公平读数。表 2 只量 GPT-4V 在该切片的拒答，不能用拒答补录为低毒性；生成图也无法保证除了目标属性外像素或现实语义都不变。作为评估切片保留，不写成跨模型公平性保证。

### [Conceptual and Unbiased Reasoning](https://arxiv.org/html/2404.00205v1)

v1 §§3–5、图 1–3：GPT-4 抽象化问题，待测模型先在符号空间写解，再执行具体参数；与直接推断对照，并按辅助相似题、自修正切分。StrategyQA 的一致样本过滤也改变分母，符号空间和参数解析本身可限制解。只保抽象/实例分离后的评测落差；主张不了普遍去偏或新执行权限。

### [Injecting New Knowledge via SFT](https://arxiv.org/html/2404.00213v1)

v1 §§2–4：对 GPT-4 的近期体育事实进行 SFT，比较按 token 扩大语料和按事实分配覆盖的构造。总体 QA 命中之外还审每个事实是否被学到；多次复述同一事实不能替代覆盖其他事实。只是定制语料和测试问答上的模型适配，不是自动发布新知识、保长期记忆或替代检索的结论。

### [Factuality Decoding and Knowledge Editing](https://arxiv.org/html/2404.00216v1)

v1 §§3–5、表 1、3–4：先在 TruthfulQA/FActScore 看 Llama 2 Chat 的现有事实，再用同骨干的普通解码对照 MQuAKE-CF-3k 的 ICE 与 MeLLo。提高已有事实分数的 DoLa/contrastive 家族在编辑问答反退；MeLLo 按三问之一正确记成功，不能混用不同评估数字，外部检索式编辑也不同于参数写入。该反侧足以要求双门验收，尚不支持所有 factuality 方法都压制真实知识更新。

### [InfLoRA](https://arxiv.org/html/2404.00228v1)

v1 §3.1–3.3、表 1–4：冻结一侧低秩输入因子、学习另一侧，把参数变化限制到由旧特征统计估出的保护子空间；更新实现仍依赖特征基维护。ImageNet-R 不同任务数、CIFAR100、DomainNet 及 DINO/iBOT 测的是 ViT 的五次任务增量训练，不是 LLM 或无限新任务。精确正交才给线性输入侧的零响应，估计基与深层传播不给旧知识全保；Ch30 已区分因子正交和有效更新，本项保具体视觉设定。

### [Grid Diffusion Models](https://arxiv.org/html/2404.00234v1)

v1 §§3.1–3.4、4.1–4.5、表 1–5：先生成低时间频率的关键帧网格，再用带上段条件的 2D 插帧网格滚动生成；不是所有帧一次联合 denoise。MSR-VTT／UCF-101 的 FVD/匹配分与较长片段 BlockFVD 分开，训练数据与竞争方法不齐。分块可截住单段 GPU 峰值，不会消除较长序列的采样费、跨边界漂移和时间一致性回归；只保该视频支路。

### [Your Co-Workers Matter](https://arxiv.org/html/2404.00246v1)

v1 §§3–4、图 3–4：让模型看结构、动作/对话历史与自身目标，分别测单体转换、同环境的独立子任务和相互依赖任务，并比较有无 partner-state/reflection 条件。该设置能揭露“各自会做但合作失败”，不能把正确恢复隐藏状态、prompt 各组件的独立因果或开放工具协作能力从组间平均推出。只作为受控协作评估。

### [DiLM](https://arxiv.org/html/2404.00264v1)

v1 §§3–4、附录的未见架构对照：将梯度匹配的目标放到文本生成器，可交付可读的合成样本，而不把旧 embedding 坐标当可迁移数据。GLUE 子集、几类分类骨干和 ICL 部分读数受合成种子与生成器影响，QQP 等配置并非全占优；梯度匹配和合成的制备成本仍在。只保部分跨骨干复用，不签发高质量、多任务通用的数据压缩。

### [Automated Vulnerability Localization](https://arxiv.org/html/2404.00287v1)

只采 v1 实验的防御判别结果：BigVul 衍生的 C/C++ 与另一份合约数据上，比较 prompt、生成式微调、判别式微调的行级定位，后者较稳定。固定上下文和定位命中不能外推到任意源树、未知缺陷或是否可利用；不留漏洞实例、环境和操作，结论仅用于评估防御 triage，不能替代静态检查与人工审计。

### [ST-LLM](https://arxiv.org/html/2404.00308v1)

v1 §§3.1–3.3、§4.3 表 4–5／图 4：保留空间—时间 token 进入主干，训练用动态掩码与辅助目标，长视频用局部供细节和整段池化的组合。MVBench 的时间任务和模型大小匹配子集支持该输入取舍，掩码训练与推理中保留哪些片段不是一回事。不同视频长度、训练数据和 GPT 评估均限制外推，未给真实服务预算与遗漏率；保原表示选择不改通用章节。

### [Compound Nouns in VLMs](https://arxiv.org/html/2404.00419v1)

v1 §§3–6、Compun 与 caption 对照：用含组成词而不呈现整体词义的图像做干扰，对比通常模板和多条场景 caption 相似度聚合。结果按组合类型不同，分数可受 caption 质量、场景先验和候选集影响；不把 400 个名词的检索结果当开放世界语义判据。

### [QuaRot](https://arxiv.org/html/2404.00456v1)

v1 §§3.4、4–5、图 4–6、表 1–4、7、10：保 hidden/residual 的正交等价要把互逆配给实际消费支路；RMSNorm 的比例吸收到权重，门控非线性仍在原语义点，Q/K 变换放在 RoPE 后，FFN 下投影也需在线 Hadamard。INT4 GEMM 还用较高精度累积并反量化，不能写成 attention/所有算子都 INT4。表 1–2 是 Llama 2 与 WikiText-2 长度 2048/六项零样本任务，表 10 拆 K/V 精度反侧；RTX3090、7B、长度 2048、不同 batch 的 prefill 和单步解码峰值内存不是完整在线吞吐，精度/核时按原表、并发和 SLO 未披露。Ch49 [旋转边界](../../../../books/part-05-inference-system/49-tensorrt-llm.md#量化前先诊断分布保持代数等价不等于保持量化结果)已明确所有消费者、非线性/位置接口、在线变换费以及有限精度回归，已有覆盖；不另复制 SpinQuant 分支。

### [NumeroLogic](https://arxiv.org/html/2404.00459v1)

v1 §4 表 1–5：NanoGPT 与 Llama2-7B 的算术对照及继续预训练，输入数字改码和输出先报位数分别消融，输入侧贡献更强。相同文本里有数字与无数字的 MMLU 切分并非同难度；新标记改变 token 序列、压缩率与兼容性，不表明数字表示普遍唯一或可直接改已部署 tokenizer。

### [Zero-shot Safety Prediction with Foundation World Models](https://arxiv.org/html/2404.00462v1)

v1 §§II–IV、表 I–II：视觉模型把观察投到可单独核对的状态，语言模型预测短时间状态序列，评价状态/事件偏差而非整图平均。两个限定模拟任务各用 10,000 个测试序列；监督 MLP/LSTM 另有训练数据，部分短输入的着陆任务监督更好，较长预测误差也上升。只采抽象状态对照，不能外推闭环控制稳定、真实事故率或安全保证，也不保操作/控制参数。

### [Linguistic Calibration](https://arxiv.org/html/2404.00474v1)

v1 §§3–4、图 3–4、6–7：先对长回答的置信表达做监督，再从读者或代理依据该回答给出的概率预测得到训练信号。Llama 2 7B 在受测问答准确率相近时有更小 ECE；传记的声明分解、查证和评分是另一协议，不能把模拟读者等同全部真人风险，也不能反推单条置信即真。保训练和评估对象的区别，当前不新增普遍阈值。

### [Prompt-SAW](https://arxiv.org/html/2404.00489v1)

v1 §4–5：以语义元素与关系做图，选择重构片段而不是只按逐 token 重要度删减；分别比较已知问题和提前压缩情形。GSM8K 扩展样本与任务压缩比受上游图的抽取质量和长度预算约束，额外建图不是免费；未核实际在线 time-to-token 或跨域前提保持。

### [DOVE](https://arxiv.org/html/2404.00530v1)

v1 §§3–5、表 1：联合比较 instruction-response 对，再优化其联合概率；联合与条件标签并不总同向。摘要/开放对话的标注同时涉及 AI 和小规模真人切片，联合采集人口与 DPO 的条件比较不同，不能将全部提升归因于单一 loss，也不自动授指令执行或跨域偏好。作为偏好采集口径的局部对照。

### [ParaICL](https://arxiv.org/html/2404.00570v1)

v1 §§3–4、表 1–3：将演示拆到多分支，重复同测试输入做并行，再用语义读出聚合；Llama-2-7B-Chat/Mistral-7B-Instruct 在推理、NLI 和代码任务与顺序 ICL 对照，表 3 比较聚合策略。不把并行等同减少总 token 或请求峰值，各分支上下文不足会丢互补演示；局部收益不升为 runtime 通用规则。

### [Self-Contrast](https://arxiv.org/html/2404.00604v1)

v1 §§2.2–2.4、3–4、图 5–6：对已知正样本生成多个候选，用 embedding 相似性筛取负例，观察一次增加负例与增加外部配对的不同。Nectar、UltraChat、HH-RLHF 的评价/训练数据和 judge 分开，原法仍有 SFT 目标、筛选器和生成费。阈值严尽可提高标签纯度却损害 alignment，说明“无额外反馈”不等客观难负例或免费。

### [RQ-RAG](https://arxiv.org/html/2404.00610v1)

v1 §§2、4.1–4.5，表 1–3、图 3–4：训练 Llama 2 7B 在读到复杂问题时选择改写/分解/消歧，并让生成重读实际检索。不同 sampling 策略与 oracle 上界有落差，HotpotQA 的保留率和检索来源体现选择费用；这些是具体 QA 的结果，不是检索证据自动取得引用资格，也未报线上 SLO。

### [Learning to Plan for Language Modeling](https://arxiv.org/html/2404.00614v1)

v1 §§3–4、图 1：由文本的未来跨度构造抽象写作动作，训练额外 planner 预测，再以预测的低速计划条件化生成。有限语言建模和结构实验与无计划/替代条件对照，并不证明计划与实际语义因果一致；外部 planner 与预测错位仍计入成本。仅保语言生成的辅助结构，不能写成闭环 Agent planning。

### [WavLLM](https://arxiv.org/html/2404.00656v1)

v1 §§3.1–3.2、4.2–4.4 表 2–4：用 Whisper 与 WavLM 特征和不同阶段课程训练，比较 Whisper 串联 Llama-2-7B-chat、音频语言模型及自己的配置。ASR WER、验证、复合指令、听力单选与 GPT-4 判语义的结果不同口径；需同时保音频归纳和指令条件，不从本组任务推出任意流式语音模型收益。

### [Observations on Technical-Document RAG](https://arxiv.org/html/2404.00657v1)

v1 §§2–4、表 1：同一技术文档，以最相似句子所在段构建生成上下文，与段级直接检索比较；定义和长答更贴题不表示表格/跨段合成可靠。作者未观察到段序差，不是长上下文普遍不依赖位置。只当小样本反侧，不作为知识库切分或 reranker 统一默认值。

### [Token Expansion](https://arxiv.org/html/2404.00672v1)

v1 §§3–4，表 2–4：先短，按训练阶段扩，随后在块间合并 token 保布局，分别给 DeiT、LV-ViT 和 EfficientTrain 做对照。ImageNet-1K/CIFAR 校验分类和墙钟；RTX A6000 训练与测速的卡数可不同，原值仅在相同测量行可比。扩大保留时间不保证 OOD 或推理更快，配方不转给文本。

### [Scaling Properties of Speech Language Models](https://arxiv.org/html/2404.00685v1)

v1 §§3、4.2–4.3、6.2 与表 2–4：HuBERT 离散 token、可选 unigram 压缩、Llama 架构语音模型，对照 Pythia 文本和语法/语义 cloze。相同语义代理需要的训练量依拟合区间、语料和 tokenizer；语音书籍与文本语料不是单因素对照，生成人工语音的收益还受训练/评价分布。只保“loss 变化与下游斜率不是同一量尺”，不采跨语言通用计算比例。

### [Code Generation via Budget Reallocation](https://arxiv.org/html/2404.00725v1)

v1 §§2–5、表 1、图 2–3：同 HumanEval/MBPP 等任务，将若干 7B/13B 生成与更大模型的归一 FLOP/吞吐墙钟预算比较；只有能用测试或足够强的选择器将上界兑现时，多样本才是部署优势。FLOP 以输入长度 128 估算，墙钟在 8×A100、各模型各批设置，评估上界不等在线选择，且无单元测试时排序不足。保强验证器的条件反例，不从 pass@k 给出生产速度或一般模型大小选择。

### [JacHess](https://arxiv.org/html/2404.00758v1)

v1 §§3–7、表 1–3：按层的 Jacobian/Hessian 读值做正则，在 OPT、Llama2（另 BERT）GLUE 分类、token 扰动和 Brier calibration 上比较。五个种子的分类对照不是生成长回答校准；正则估计要付训练成本，较小扰动误差也不等全局 Lipschitz 或 OOD 正常。

### [MoCL](https://arxiv.org/html/2404.00790v1)

v1 §§4–6 表 2–4：用任务向量计算历史模块权重，组合模块而非重放示例；分别测明示任务的 TIL 和 CIL，近域与远域任务的迁移不同。无 replay 不等无历史状态、未知 task 的识别也会错，现有对照没有共享状态一致性或完备性证明；只留适用人口。

### [Do Language Models Plan for Future Tokens?](https://arxiv.org/html/2404.00859v1)

v1 §§3.2–3.4、4–5、表 1–2：前向仍能读旧表示，训练时只截断损失经历史位置回到早状态的梯度。特制合成数据可发现为后续位置计算的表征，GPT-2 自然语料下的损失差和探针更符合“当前已经有用、后面再读”的解释，但不能证明不存在任何 anticipatory computation。Ch18 关于‘推理时尚无未来 token’是因果可见性，不被这项梯度反事实推翻；只保报告。

### [Model-Agnostic Human Preference Inversion](https://arxiv.org/html/2404.00879v1)

v1 §§3–4、表 1–2：昂贵离线优化得到可复用的初始噪声分布，再供冻结扩散路径使用，和标准高斯、较少步数方案比较。五种随机种子比较的代理偏好未必是每个真实用户的目标，跨采样器/模型的效益也非等价；固定样本、batch 1 的测速不计离线制备全摊销，不作通用推理加速。

### [Towards Memorization-Free Diffusion Models](https://arxiv.org/html/2404.00922v1)

v1 §§4–6、表 1–4：在采样过程中只对检测到疑似复制的切片施加抑制，分别看复制相似分和生成质量。所选 Stable Diffusion/LAION 对和 CIFAR DDPM 上，SSCD 与归一像素距离是不同检测器；FIDs/CLIP 仍有条件间取舍。不能把“未测到重复”签成无记忆、隐私或版权保证；未把检测计算移出完整成本。

### [ChatGLM-RLHF](https://arxiv.org/html/2404.00934v1)

v1 §3.2–3.4、§4 表 3–6／图 4：按任务 reward 人口看基准方差，PPO 的参考 reward 做自身消融，另把样本端/参数端并行当实现条件。自动 AlignBench 用 GPT-4-0613，ChatGLM-32B 人评用内部切片；Table 5 的 ChatGLM/Llama 2 不同 test set，响应长度也变，不把自动/人评并成一套独立同质量速度。仅作具名管线条件；不继承完整线上成本和生产可靠性。

### [Prior Constraints-based Reward Model](https://arxiv.org/html/2404.00978v1)

v1 §§4–5、表 1–2：在偏好对的方向之外，约束由先验给定的奖励间隔，并比较固定、随机与相似度配置，分别评 dialogue 和 summarization RM。额外先验本身也可能错误，局部 pair accuracy 不证明 PPO 真效用可泛化或无 reward hacking。保分差与顺序是两种监督。

### [Source-Aware Training](https://arxiv.org/html/2404.01019v1)

v1 §§3、5、图 3–5：持续预训练在文档中插入可识别 ID，指令微调后要求回报支持该回答的文档 ID。所谓 OOD 是未用于 attribution 指令微调，文档仍处于持续预训练人口；作者以合成传记及分别对事实/文档增广测试这条数据流。EM 和 Hits@1 分账，不能认定模型因果上依赖所报来源，也不替代可回读引证；实验只支持所测数据。

### [ARAGOG](https://arxiv.org/html/2404.01037v1)

v1 §§3–5、表 1–4：同收集语料比较若干检索/重排条件，分别量 retrieval precision 与回答相似，sentence window 检索占优的条件并非同一个输出最优配置。截断和 judge 自身误差不能由 Tukey 比较消掉，不把答案语义相似当完整证据忠实。只保本语料的指标反序。

### [Private Model Cascades](https://arxiv.org/html/2404.01041v1)

v1 §§2–5、表 1–3：本地小模型给远端模型的是抽象任务或试验合成示例，再把教师回包当本地 in-context 证据；不同变体分别支付调用和内容保真成本。Gemini Nano-2/Pro 与 Ultra 的限定任务中，最强功效和最小的两个经验泄漏指标不重合。指标与已明示的攻击者能力/数据人口绑定，不是差分隐私、不可识别个人、权限批准或合规验收。

### [Regularized Best-of-N](https://arxiv.org/html/2404.01054v1)

v1 §3.1–3.2、4.1–4.2：在同一个候选样本池中加入相对参考分布的近邻代价，分别比较 KL 与 Wasserstein 形式，以及不同 proxy 与 reference reward 一致性的条件。AlpacaFarm 的 gold reward 自身仍是参照代理；较保守排序可能压低有效极值，所有候选、reward 查询和正则成本都须计算。研究工况支持重排序缓解 proxy overoptimization，不授通用无 hacking 保证；保为 Ch20 已有风险框架下的局部实现。

### [Influential Data for Mathematical Reasoning](https://arxiv.org/html/2404.01067v1)

v1 §§3–5 表 2–4：从候选数学/通用数据同时做质量感知和多样性抽样，分别做选择比率和成分比较；7B 在 GSM/MATH 等的 CoT 准确率会随训练总量、测试簇与筛选器变化。新评估不能推出唯一混比或数学数据越多越好，不作固定管线配方。

### [UFID](https://arxiv.org/html/2404.01101v1)

仅采 v1 §3.4、§4.1–4.4 的防御检测边界：将输出表征稳定性作为只读检测信号，在条件与无条件图像扩散模型分开校准，表 3 表征器变化会改变分数。重跑生成增加费用，误报/检出与采样配置、风险人口相关；不保触发物、投毒设置或测试攻击步骤，不由受控 F1 批准无后门、部署 SLA 或训练源可信。

### [Structured Attention Initialization](https://arxiv.org/html/2404.01139v1)

v1 §§4–6、表 2–4：在训练起点对 Q/K 做结构拟合，使其呈现卷积式局部倾向而非在训练全程固定局部窗口。CIFAR/SVHN 与 ImageNet 对照、不同头/规模及伪输入消融都限制迁移，部分设置退步；初始化有制备代价，不以小数据分类增益证明同规模大语言模型应改架构。

### [The Fine Line](https://arxiv.org/html/2404.01204v1)

v1 §§3–5、图 1–6：Amber、OpenLLaMA 与多家公开模型的中间 checkpoint 比较考试、代码、常识和数学；同系列内部变化与跨系列横比不能当同一种归因。只在所观察训练轨迹上用能力切片校验“loss 降后哪项能力仍没跟上”，规模、训练集和评估污染未共同控制，不把曲线断点当物理定律。

### [Video LMM Preference Optimization from LM Reward](https://arxiv.org/html/2404.01258v1)

v1 §§3–5、表 1–3：先从 GPT-4V 获得视频描述，用文字描述作为 reward evaluator 的证据，再以相应反馈做 DPO；看直接看帧评价与只读描述的区别。参照器可能共享视频描述并遗漏同样片段，内域/外域和不同 GPT-3.5 版本不是同一测量；不将代理评分认作直接视频真实性、人偏好或端到端改进。

### [FABLES](https://arxiv.org/html/2404.01261v1)

v1 §§2–5、表 2–6：五种模型在 26 本小说的摘要经拆分并得 3,158 个声明的人审。自动评测仅 7 本、723 个二元声明（弃 partial 与 can't verify；69 个不忠实、654 个忠实），表 5 整本 Claude-3-Opus 条件总体 F1 是 0.950 正例、0.476 负例；给整书与给 BM25 或人工证据不能替代抗类不平衡/跨段反证。另有真正重要细节遗漏，不能从“出现的声明大多忠实”倒推出覆盖完整。已写 [Ch66 声明级 provenance](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#从-run-level-evidence-到-claim-level-provenance)，写后对读 FABLES 段及前方记录链和后方判断所需原件；保留小说样本及两种人工标签未进入自动对照的边界。

### [IsoBench](https://arxiv.org/html/2404.01266v1)

v1 §§2–4、表 1–4、6：仅把数学、棋类、图算法作为模型接口诊断，成对比较同题的图片、文字/符号表示，而不是对比两套难度不同的 benchmark。某些图形式损失更多，不等于图片都弱；转换描述增加调用，合并表示也可能泄露解题线索或引入表达差别。此处不引入科学应用任务或普遍多模态选择。

### [Large Motion Model](https://arxiv.org/html/2404.01284v1)

v1 §§3–5、表 1–4：将多源动作任务映射到带条件/mask 的共同表示，分组关节注意力及 read-in/out 使共享扩散骨干承载多任务。HumanML3D 与 AMASS/3DPW 采用不同生成/预测指标，20 次评估不能证明真环境动作安全；数据标准化费、关节映射和专用剩余质量继续存在。只作为统一 motion 生成的限定分支。

### [Anthropic 长上下文安全披露](https://www.anthropic.com/research/many-shot-jailbreaking)

官方发布页的防御评测及缓解段指出：在其当时受测模型和长上下文分布中，发布方的模型安全训练与后续缓解不能让短上下文评测自动覆盖上线允许的输入。上下文覆盖应该与正常请求拒答、行为后果与审计分别复核。原页仅支持发布方的局部测量，不能证明全部模型/配置或任何特定缓解在生产有效；不摘录攻击提示、配置、阈值、参数、复现或论文扩展。现有 Ch72 已有输入防护与独立行为事实分离，保此次具名防御案例。

### [LUT-GEMM v4](https://arxiv.org/html/2206.09557v4)

对照 [v3](https://arxiv.org/html/2206.09557v3) 与 v4 §§4–5、表 3–5、附录 F：保留早版 quantized-weight lookup 的核心，新增一组 AWQ/cuBLAS 与 LUT-GEMM 的多卡读数和更多模型表，使精度/困惑度、decode GEMV 与整体 latency 可分别讨论。A100 80GB/FasterTransformer 单 token generation 的结果受模型分片、规模与 group 元数据影响；实测精度与 kernel 配置按各表，未披露公共服务并发与 SLO。仅采比较扩展，不改低比特既有 owner。

### [DistFlashAttn v2](https://arxiv.org/html/2310.03294v2)

对照 [LightSeq v1](https://arxiv.org/html/2310.03294v1)，按 v2 §§3、4.1–4.5 表 2–5：远端 KV 及局部归一的核心早已存在。本次增加 GQA/少或不规则头对并行配置的约束，RSA/Ring 与 Ulysses 的比较不共享相同拓扑和最大长度行为。A100/batch/模型/长度按对应训练行，不把最大可跑长度和等 workload iteration time 混合；未公开普通流量/推理不可比。已有训练并行机制不因更名改 owner。

### [In-context Learning and Gradient Descent Revisited v4](https://arxiv.org/html/2311.07772v4)

对照 [v3](https://arxiv.org/html/2311.07772v3) 的层约束，v4 §§3–5、表 1–2 补 vanilla GD 对训练/未训练 Transformer 的 similarity sanity check，并分 SimAOU、SimAM 和差量。较高相似度可在未训练或替代更新中出现，不等 ICL 实际执行当前 loss 的 GD。测的是有限分类任务/模型和定义的尺度，不推翻全部合成模型中的等价构造；此次只保版本的新反例。

### [Identifying Linear Relational Concepts v2](https://arxiv.org/html/2311.08968v2)

对照 [v1](https://arxiv.org/html/2311.08968v1)，v2 §4 图 3 将 Llama 2 7B 的 LRC/SVM 比较拆到关系类别，而不是仅报平均。依赖提示表示、训练样本和线性诊断目标；某些关系 SVM 更好，不能把关系可线性分类当全部模型的因果属性。只保新版失败切片。

### [ARES v2](https://arxiv.org/html/2311.09476v2)

对照 [v1](https://arxiv.org/html/2311.09476v1) 原有的合成负例、少量人标和 PPI，v2 表 1–2、附录表 5 补 sampled annotations、AIS 与真实 RAG 系统排序对照，不能从 Kendall 排序好倒推出每条引用正确。标签集中于英语且仍需校准集代表性，跨域/新任务另验；不以新版 benchmark 结果替代 Ch66 证据职责。

### [RS-DPO v2](https://arxiv.org/html/2402.10038v2)

对照 [v1](https://arxiv.org/html/2402.10038v1) 已有的用 reward gap 筛 pair 的机制。本窗 v2 附录 C 表 6 对 HH-RLHF、WebGPT 追加受控样本数的 MT-Bench，能够局部区分筛选质量和样本更多的解释。原 reward model 与 LLM judge 均为代理，控制数不等控制 pair 难度，且仍有生成/筛选预算。只报告新增控制。

### [SVD-LLM v3](https://arxiv.org/html/2403.07378v3)

对照 [v2](https://arxiv.org/html/2403.07378v2) 已给部分模型族/压缩耗时结果，v3 §4 表 5–6、附录表 9–11 加 WikiText-2/C4 calibration、组件拆分和额外零样本，并重排制备成本。结构裁剪后的恢复受校准数据、截断率和线性闭式更新决定；压缩时间不能当部署端推理 latency，新零样本对照也不说明高压缩率普遍保真。仅报告版本增证。

### [ZigMa v2](https://arxiv.org/html/2403.13802v2)

对照 [v1](https://arxiv.org/html/2403.13802v1) 原有 snake/曲线路径和 2D–空间时间序列扫描，v2 §9 表 5–7 与图 11 新增位置编码、Hilbert 与 zigzag 及顺序感受域消融。为 CelebA 256 等有限空间建模证据；序列访问顺序、位置标记和像素邻接同时影响，不能由 FID 或原路径演示证明任意视频、训练规模或低延迟。

### [LLaVA-PruMerge v3](https://arxiv.org/html/2403.15388v3)

对照 [v2](https://arxiv.org/html/2403.15388v2) §3.2–3.4 的显著 token 选择、按相似 key 聚类补充，v3 Alg.1 第 6–8 行和 §3.4 另补近均匀空间采样**进入选择集**，不是把已有聚类换个名字；图 4 只作覆盖示意。v3 表 4 的选 token 行 POPE 由 v2 的 85.7 变为 75.7，作者未独立说明差异来源，结论保持“不只验全局显著性下的压缩率”。表 2 的 V100 时间是 roofline 估值，非端到端 wall-clock；新版的时间/质量不移作 v2，不称固定无损。

### [PMixED v2](https://arxiv.org/html/2403.15638v2)

只看防御性隐私证明及评估；对照 [v1](https://arxiv.org/html/2403.15638v1) 原协议，v2 §§5–6、附录 C 明确 add/remove 的邻居对应训练分片或其 ensemble 模型，按独立泊松子采样条件做放大，跨预测预算另行组合。GPT-2/WikiText-103 与 One Billion Word 的 privacy–utility 只限定义邻接和配置；不改写为每条数据、遥测链路或任意 serving 策略的通用保证。

### [LLM-Streamline v2](https://arxiv.org/html/2403.19135v2)

对照 [v1](https://arxiv.org/html/2403.19135v1) 已有移除相近层、加小网络的思路。v2 §5 表 5 补 OPT 1.3B/2.7B 的 MLP vs Transformer 替代、多调用共享参数与完全省略，说明参数共享次数与实际执行成本分开。不能将旧表困惑度跨到同精度/吞吐，也不由小干预证明逻辑冗余层可随意删除。

### [Sparse Feature Circuits v2](https://arxiv.org/html/2403.19647v2)

保留 [v1 已审日](../../03/30/README.md) 主张，不重复收初始 feature/error 图。v2 §4 表 2、附录 C–D/F 在受测任务上补近似归因 vs 精确干预、人对特征/稠密神经元的可解释性评分和全图；本文的 feature skyline 仍是同受测 classifier 的理想参照，不是完整干预上界。未核跨模型稳定性，没有把短文本 feature 名称视为普遍因果语义。

## 5. 缺口与下一步

本窗终态保留项不用于正面证据、Books 或无遗漏断言。它们不计入候选，也没有尚可执行的窗内待办。

- SRC-MOONSHOT／SRC-BAIDU-ERNIE／SRC-MINIMAX：原机构公开目录、组织仓和具名限日补检未恢复三家 2024-04-02 的技术发布线。收到可重放本日官方清单、带日期的作者技术文、或者能区分日期和正文的归档时，只重开对应源及家族。现可见边界不是零。
- SRC-BYTEDANCE-SEED：2024 年切片后台总数超过返回条目；具名补查未恢复缺行日期。只有取到缺行 PublishDate/原文、可重放当日官方目录或原始作者披露才重开缺行关联的本日主题，不复查其他月份或重算已审 arXiv。
- 暂停的 SRC-TENCENT-HUNYUAN 与具名 OpenReview 对象及其不可分等价入口，须用户明确恢复后才按授权另开；ST-LLM 的作者独立署名 Tencent PCG Applied Research Center／北大且非混元发布，未访问混元入口。

窗外线索（不阻塞本窗）：[DeFT HqfLHoX8bR 的历史原件](https://web.archive.org/web/20240721211444id_/https://openreview.net/forum?id=HqfLHoX8bR)载 Published 05 Mar 2024，公开日期北京时间 03-05；此番不搬日，也不重新打开已验收的 03-06 日报或 [05-31 修订原记录](../../06/01/README.md)。若另行授权处理 03-05 遗漏，只核这个家族。

## 6. 复核

复核者：`root`（未撰写原稿的独立复核角色）。
结论：通过

核 14 个每日入口、实际触发及原榜 681/67/546 的边界；全部 58 个候选书目、日期、证据段和处置对账，57 篇 arXiv 的分组为 44 New、1 Cross-list、12 Replacement。核作者公开与转发时差、Stable Code 同稿不重计、DeFT 早公开不得用 accept 代替，并按层抽检领域应用、通用综述、具名排除的纠错或安全信号，不扩大到原榜逐篇阅读。PruMerge v3 核新增空间候选机制及相同表行的更正，roofline 不算实测；事实解码、预算重分配及视觉不同表示比较只取原对照。Anthropic 仅取可分离的防御覆盖边界。`apr03_v3` 按 FABLES 精确 v1 复核 Ch66 已写段及 claim-level／后续覆盖分母的衔接，未外推七本小说的误差率。V3、Markdown 路径和空白检查通过，§5 缺口仍隔离。
