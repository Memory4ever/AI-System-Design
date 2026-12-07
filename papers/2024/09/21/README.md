# Daily Research — 2024-09-21

**规范：** V3
**窗口：** 2024-09-20 ～ 2024-09-20
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-02T19:29:00+08:00

## 1. 结论

北京时间 09-20 的 arXiv 当日公告有 317 个新稿位置、61 个跨投位置和 243 个替换位置。两份当期原榜字节相同。本窗完成作者审阅 46 个独立家族，14 项深入、32 项标准。FP8 训练的门控中间峰值与 Adam 矩状态采用不同的数值约束，Ch28 已窄补并通过独立写后复核。Anthropic 当窗技术报告补同一上下文化机制的四域检索及重排证据。独立复核已通过，外部保留项及重开条件见 §5。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [RSS](https://openai.com/news/rss.xml) 09-19 Genmab 应用至 09-23 邻接公告、[开发者日志](https://developers.openai.com/api/docs/changelog)的 09-17 o1 限制及后一更新。 | 受阻 | 可见窗口无本日新原模型；未恢复当日可列举 Research 切片。 |
| SRC-ANTHROPIC | [目标窗 02:19 BJT 原新闻回放](https://web.archive.org/web/20240919181905id_/https://www.anthropic.com/news)、[API 历史](https://platform.claude.com/docs/en/release-notes/overview)和 [Contextual Retrieval](https://www.anthropic.com/research/contextual-retrieval)正文。 | 受阻 | Contextual Retrieval 的 [公开机制 PR #92](https://github.com/anthropics/claude-cookbooks/pull/92) 属前日，本窗同提交合并只增交付角色，不重计独立技术候选；完整旧研究日窗未恢复。 |
| SRC-GOOGLE-AI | [DeepMind Publications p4](https://deepmind.google/research/publications/page/4/)、[Blog p9](https://deepmind.google/blog/page/9/)、[Google Research 年筛](https://research.google/pubs/?category=2024)、[Gemini API 日志](https://ai.google.dev/gemini-api/docs/changelog)。 | 受阻 | 本日 arXiv 有 Google 作者的技术原文；前日机构摘要及全年目录不替当日完整索引。 |
| SRC-META-AI | [FAIR](https://ai.meta.com/research/)、[Blog p9–10](https://ai.meta.com/blog/?page=9)和 [9 月工程档](https://engineering.fb.com/2024/09/)夹读 Bento、LlamaCoder、之后的 Connect。 | 受阻 | 未恢复 FAIR 当期可按日复查的原目录。 |
| SRC-QWEN | [项目博客 p6](https://qwenlm.github.io/page/6/)、[Qwen #934](https://github.com/QwenLM/Qwen3/pull/934)和 [Qwen2-VL 例程修订](https://github.com/QwenLM/Qwen3-VL/commit/46b5a0e0031a345596fe75bce34f11dbf877b6cc.patch)。 | 已检查 | 更新已有模型的示例接口和 ID，未发布新的模型或独立运行语义。 |
| SRC-DEEPSEEK | [API 更新](https://api-docs.deepseek.com/updates/) 09-05→09-26 和 [V2.5 工件](https://huggingface.co/api/models/deepseek-ai/DeepSeek-V2.5/commits/main)的当日邻接。 | 已检查 | 没有当日独立模型或 API 变更的具名原件。 |
| SRC-MOONSHOT | [Blog](https://platform.kimi.com/blog)、[日志](https://platform.kimi.com/blog/posts/changelog) 08-28→09-30、[Mooncake 主干](https://github.com/kvcache-ai/Mooncake/commits/main/?since=2024-09-19&until=2024-09-21)。 | 受阻 | `$web_search` 的当期记录只给月份，等具名同期接口版本或公告。旧验证停点保留。 |
| SRC-TENCENT-HUNYUAN | 整源和同身份按用户指示停止。 | 受阻 | 只在用户明确恢复且原入口可读时重开。 |
| SRC-ZAI | [Research p2](https://www.zhipuai.cn/zh/research?page=2)、[公司新闻 p3](https://www.zhipuai.cn/zh/news?page=3)和 [CogVideo #317](https://github.com/zai-org/CogVideo/pull/317)公开时间线与静态工程差分。 | 受阻 | #317 实际训练接口已存；旧研究目录未恢复，另一个 authored 分支不自动认为本窗已公开。 |
| SRC-BYTEDANCE-SEED | [论文目录](https://seed.bytedance.com/en/public_papers)和英文 2024 论文／博客接口页标 0/20/40/60。 | 受阻 | 论文分段未回条目但列总数 52；博客首段 2 条、其余空，响应总数随页 43 与 31 不一致。不能认证零项。 |
| SRC-BAIDU-ERNIE | [博客](https://ernie.baidu.com/blog/zh/)、[release](https://github.com/PaddlePaddle/ERNIE/releases)与 [v1.5 限日历史](https://github.com/PaddlePaddle/ERNIE/commits/release/v1.5/?since=2024-09-19&until=2024-09-21)。 | 受阻 | 旧支无同日公开事件，日目录缺可复查条目。 |
| SRC-XIAOMI-MIMO | [首次模型原稿](https://arxiv.org/abs/2505.07608v1)和项目入口的 2025 启始。 | 不适用 | 无。 |
| SRC-MINIMAX | [英文 p9](https://www.minimax.io/api/news?page=9&locale=en)、[中文 p9](https://www.minimax.io/api/news?page=9&locale=zh)到 p10 空，以及 [Video-01 原厂](https://www.minimax.io/news/video-01)。 | 受阻 | 仅有下界和早产品身份，缺本窗可定档技术接口及目录。 |
| SRC-ARXIV | [当期官方原榜](https://web.archive.org/web/20240920032117id_/https://arxiv.org/list/cs/new)加晚窗同字节回放及发行方 DataCite。 | 已检查 | 按项目主线完成题摘筛选、首次和重要修订精确原件检查；DataCite 515 仅作补检，见 §5。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [FP8 训练的 SwiGLU 尾部与 Adam 状态](https://arxiv.org/html/2409.12517v1) | 2024-09-20 | 长程训练把 SwiGLU 中间峰值和参数状态的动态范围分别验证。3 + 3 + 2 = 8 | 深入完成 | 整合 `TRAIN-PRETRAINING` [Ch28](../../../../books/part-04-training-system/28-pretraining.md#原生低比特训练可以来自参数几何而不只是额外缩放补丁)，独立确认实际落盘。 |
| [CritiPrefill 的分段近似与付费](https://arxiv.org/html/2409.12490v1) | 2024-09-20 | 对每个 query 段用少量代表估计重要 KV blocks，改变 Prefill 的实际可见集合。3 + 2 + 2 = 7 | 深入完成 | 仅报告：应用于 Ch43 已有的注意力核与稀疏可见边范围，保此版本的近似和失配。 |
| [SCoRe 将首轮能力和两轮纠错分开](https://arxiv.org/html/2409.12917v1) | 2024-09-20 | 显式控制首轮分布，再把第二轮从错到对及从对到错纳入优化。3 + 2 + 2 = 7 | 深入完成 | 仅报告：Ch33 的首轮、后续轨迹与信用分配已有边界，原任务特有的双阶段实证留本日。 |
| [Michelangelo 用潜在结构校准长上下文](https://arxiv.org/html/2409.12640v1) | 2024-09-20 | 把有效上下文转移与无关填充的长度分开，评价分散状态、共指和应拒答。2 + 2 + 2 = 6 | 标准完成 | 已有覆盖 `PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)。 |
| [Dr. Mo 重用视频中间的运动关系](https://arxiv.org/html/2409.12532v1) | 2024-09-20 | 将少数真实去噪帧的关系沿时序传播，并独立选择什么时候返回真正逐帧去噪。2 + 2 + 2 = 6 | 标准完成 | 仅报告：版本限定的帧间 latent 重用实施。 |
| [HyperCloning 保留初始化函数并验长程收敛](https://arxiv.org/html/2409.12903v1) | 2024-09-20 | 扩宽用可重复的权重映射先保初函数，再分辨训练是否打破由拷贝带入的对称性。2 + 2 + 2 = 6 | 标准完成 | 仅报告：受测训练增量而非普遍扩参处方。 |
| [语言世界模型把前提、效果与状态匹配分开](https://arxiv.org/html/2409.12278v1) | 2024-09-20 | 以局部动作条件和全局可复用前提决定合法动作，再预测状态变化。2 + 2 + 1 = 5 | 标准完成 | 仅报告：受控符号环境的被测接口。 |
| [线性求解的 in-context 泛化条件](https://arxiv.org/html/2409.12293v1) | 2024-09-20 | 区分任务先验变化、输入 covariance 漂移和可由线性 Transformer 恢复的解算器。2 + 2 + 2 = 6 | 标准完成 | 仅报告：低维有界条件数和论文设定中的理论证据。 |
| [RAG-Modulo 将示范、评论器和环境执行分开](https://arxiv.org/html/2409.12294v1) | 2024-09-20 | 由局部交互片段选择参考并在既有约束下核计划，不把检索结果当环境真值。2 + 2 + 2 = 6 | 标准完成 | 仅报告：普通模拟任务的受控代理评估。 |
| [Llama-AVSR 的音视频压缩边界](https://arxiv.org/html/2409.12319v1) | 2024-09-20 | 同一转录任务下把各模态时间压缩和 encoder/LoRA 选择分开。2 + 2 + 2 = 6 | 标准完成 | 仅报告：受测转录训练量和唇音切片。 |
| [TTS 偏好训练将对齐指标与序列长度分开](https://arxiv.org/html/2409.12403v1) | 2024-09-20 | 让已有 LM-TTS 消费同一文本的质量偏好对，并检查长短、配对策略和未见评价器。2 + 2 + 2 = 6 | 标准完成 | 仅报告：受测语音质量与普通合成。 |
| [零标注示例自举单列无效演示](https://arxiv.org/html/2409.12425v1) | 2024-09-20 | 不用黄金标签时将候选生成、置信筛选及逐轮加入示例分开，并反验伪标签。2 + 2 + 1 = 5 | 标准完成 | 仅报告：不从自动自举推学习到真值。 |
| [FaviComp 的证据压缩和模型熟悉度](https://arxiv.org/html/2409.12468v1) | 2024-09-20 | 并用原证据和参数先验作为压缩候选约束，另验无原文支持时的失误。2 + 2 + 2 = 6 | 标准完成 | 仅报告：原作者五套 QA 的受控压缩。 |
| [自回归蒸馏把训练人口和优化距离分开](https://arxiv.org/html/2409.12512v1) | 2024-09-20 | 同一学生的自采输出可改变教师标签消费，同时另验散度和训练显存。2 + 2 + 2 = 6 | 标准完成 | 仅报告：受测自回归语言模型的蒸馏路径。 |
| [TinyVLA 的轻量视觉骨干与动作头](https://arxiv.org/html/2409.12514v1) | 2024-09-20 | 将视觉语言骨干的冻结权重／LoRA 与可训练去噪动作头分开，核指令、视角和运行速度。2 + 2 + 2 = 6 | 标准完成 | 仅报告：限定普通仿真和真实台架。 |
| [MEXMA 为句向量引入 token 训练证据](https://arxiv.org/html/2409.12737v1) | 2024-09-20 | 跨语句对齐与 token 重建互相约束，从而可分别测挖掘、分类和相似度。2 + 2 + 2 = 6 | 标准完成 | 仅报告：覆盖语言与特定平行语料。 |
| [VLATest 从静态平均转为受控的操作扰动](https://arxiv.org/html/2409.12894v1) | 2024-09-20 | 固定普通模拟任务再分环境、表述和物体条件，比较不同 VLA 的失效分布。2 + 2 + 2 = 6 | 标准完成 | 仅报告：受控良性模拟与评价条件。 |
| [FRAMES 将答案、证据和推理分开验](https://arxiv.org/html/2409.12941v1) | 2024-09-20 | 同一问题比较无证据、给定证据与真实检索，附带检索轮数和文档数的费用。2 + 2 + 2 = 6 | 标准完成 | 已有覆盖 `PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)。 |
| [视频 LLM 延长序列靠 token 重排与中间表征](https://arxiv.org/html/2409.12963v1) | 2024-09-20 | 将视频 embedding 的时空重排与语言侧估计分开，审核长视频时间和质量。2 + 2 + 2 = 6 | 标准完成 | 仅报告：受测架构和近似时间。 |
| [CogVideoX LoRA 的文本编码器与调度器边界](https://github.com/zai-org/CogVideo/pull/317) | 2024-09-20 | 去掉文本编码器训练分支，新引入 DeepSpeed optimizer／scheduler 选择，并有静态配置差额。重要修订，不重复评分 | 深入完成 | 仅报告：Ch41 承载 runtime ownership，本修订只证版本配置风险。 |
| [LLaMA-Adapter 的跨编码器评价](https://arxiv.org/html/2303.16199v3) | 2024-09-20 | 在原 ViT/RoBERTa 证据外增加新多模态基准和 CLIP base→novel 测试。重要修订，不重复评分 | 深入完成 | 仅报告：现有低风险初始化思想实例，限作者任务设置。 |
| [NeuJeans 的卷积密文布局在更多网络上重验](https://arxiv.org/html/2312.04356v2) | 2024-09-20 | 将卷积与刷新流程的收益扩展到更多 CNN，并保准确率、密文执行和客户端费用。重要修订，不重复评分 | 深入完成 | 仅报告：FHE 密文数值与所选 CNN 实验。 |
| [QCRD 补负推理与评价人群的消融](https://arxiv.org/html/2405.13014v2) | 2024-09-20 | 新增受噪答案标签、判别分布、负例生成时机和训练时间的对照。重要修订，不重复评分 | 深入完成 | 仅报告：限蒸馏的数学与文本任务。 |
| [WallFacer 的 DiT 扩展与单卡容量核验](https://arxiv.org/html/2407.00611v3) | 2024-09-20 | 将环套环的序列并行扩展到 DiT 实际集群与单卡序列界。重要修订，不重复评分 | 深入完成 | 已有覆盖 `TRAIN-DISTRIBUTED-TRAINING` [Ch36](../../../../books/part-04-training-system/36-distributed-training.md) 的局部驻留、拓扑与通信账。 |
| [PAL 在另一个负载人口下改变局部性惩罚](https://arxiv.org/html/2408.11919v2) | 2024-09-20 | 同一放置机制在第二种 trace 量化 locality-sensitive 作业的 JCT。重要修订，不重复评分 | 深入完成 | 已有覆盖 `PLATFORM-GPU-SCHEDULER` [Ch63](../../../../books/part-06-ai-infrastructure/63-gpu-scheduler.md) 的容量、放置与工作负载验证。 |
| [HASS 补 draft 对齐目标与候选并行度](https://arxiv.org/html/2408.15766v2) | 2024-09-20 | 把 context/分布对齐、训练数据来源和候选树预算的接受收益分开。重要修订，不重复评分 | 深入完成 | 已有覆盖 `INFER-SPECULATIVE-DECODING` [Ch48](../../../../books/part-05-inference-system/48-speculative-decoding.md) 的 draft/target 成本分账。 |
| [小模型数学任务中的演算表示](https://arxiv.org/html/2409.12393v1) | 2024-09-20 | 固定数学数据和评测，比只写方程与加自然语言过程的泛化。2 + 1 + 2 = 5 | 标准完成 | 仅报告：指定 GSM8K 与模型。 |
| [形变对象的视觉和触觉共享状态](https://arxiv.org/html/2409.12419v1) | 2024-09-20 | 让几何先验与普通触觉条件合在形状 latent，分开已见形变、受力和未见物体。2 + 2 + 2 = 6 | 标准完成 | 仅报告：普通软体台架和受测分布。 |
| [用最小句对子测内部语言差异](https://arxiv.org/html/2409.12435v1) | 2024-09-20 | 将现象对的激活差而非原向量相似拿来比较，检查与意义相近的混淆。2 + 2 + 2 = 6 | 标准完成 | 仅报告：固定模型、层与受测语言结构。 |
| [用关系图控制合成逻辑样本结构](https://arxiv.org/html/2409.12437v1) | 2024-09-20 | 按路径与子图采样改变推理链的监督，再检查有限真实 benchmark 与提示混杂。2 + 2 + 1 = 5 | 标准完成 | 仅报告：合成题和持出规模。 |
| [RAD-Bench 按对话回合检查检索证据](https://arxiv.org/html/2409.12558v1) | 2024-09-20 | 构造会话中何时依资料和何时不靠当前取回，按检索文本融合和答案支持评价。2 + 2 + 2 = 6 | 标准完成 | 仅报告：所测对话长度、检索信号与评委。 |
| [WebMath 的文本数学与图文数学材料筛选](https://arxiv.org/html/2409.12568v1) | 2024-09-20 | 数据入口、去重和高精度过滤分开，并看文本与图文训练人口的不同指标。2 + 2 + 2 = 6 | 标准完成 | 仅报告：所报公开语料和标准任务。 |
| [学习展开 Bayes AMP 的稳定性条件](https://arxiv.org/html/2409.12947v1) | 2024-09-20 | 分开单层学习误差与跨迭代传播，给训练学到去噪器逼近 Bayes 迭代的明确条件。2 + 2 + 2 = 6 | 标准完成 | 仅报告：高维随机模型、信号先验与受限误差界。 |
| [JourneyBench 检查反常对象组合中的跨模态依赖](https://arxiv.org/html/2409.12953v1) | 2024-09-20 | 把常见对象放进新组合，分别看单视图、多视图和互补文本的错误。2 + 2 + 1 = 5 | 标准完成 | 仅报告：合成图条件下的评价设计。 |
| [3DTopia-XL 分开 3D primitive 和 latent 预算](https://arxiv.org/html/2409.12957v1) | 2024-09-20 | 对形状、纹理和材质的局部表示分别编码，并比较 primitive 数量和单元分辨率。2 + 2 + 2 = 6 | 标准完成 | 仅报告：受测合成 3D 和资产管线。 |
| [MURI 从输出反推低资源任务指令](https://arxiv.org/html/2409.12958v1) | 2024-09-20 | 用已有可阅读输出反推有明确目标的指令，并在不同语言核对请求和回答能否匹配。2 + 2 + 1 = 5 | 标准完成 | 仅报告：作者语言集合、标注及随机基线。 |
| [CodePlan 把代码形式计划和答案表面实现分开](https://arxiv.org/html/2409.12452v1) | 2024-09-20 | 用同一语言主干先监督结构化计划，再条件生成自然语言或任务输出。2 + 2 + 1 = 5 | 标准完成 | 仅报告：保计划标签、执行与结果的证据边界。 |
| [LLM 的子目标完成判断与产生目标要分开](https://arxiv.org/html/2409.12798v1) | 2024-09-20 | 局部观察帮助审给定子目标，却可能使开放的子目标生成变差。2 + 2 + 1 = 5 | 标准完成 | 仅报告：普通 MiniHack 代理的有条件评价。 |
| [3DGS-LM 用隐式雅可比乘法改变优化费用](https://arxiv.org/html/2409.12892v1) | 2024-09-20 | 先以 Adam 增密，随后以阻尼最小二乘优化固定集合，缓存局部梯度并避免物化完整雅可比。2 + 2 + 2 = 6 | 标准完成 | 仅报告：适用于原渲染和几何预算，不改通用训练优化器。 |
| [LogicPro 用运行所得中间值监督自然语言推导](https://arxiv.org/html/2409.12929v1) | 2024-09-20 | 以正常算法题生成 test case，从代码执行提取中间变量，再与自然语言轨迹监督分开。2 + 2 + 1 = 5 | 标准完成 | 仅报告：人工定义程序任务的可验证局部状态。 |
| [CLAIR-A 把参考文本裁判、tie-break 和理由分开评](https://arxiv.org/html/2409.12962v1) | 2024-09-20 | 音频字幕以参考文字对候选作语义比较，另查平局及理由能否匹配人工意见。2 + 2 + 1 = 5 | 标准完成 | 仅报告：见所列语种、参考和人工人口。 |
| [Allspark 增 PIM 拓扑绑定的同图对照](https://arxiv.org/html/2403.15069v2) | 2024-09-20 | 在既有贪心放置中加 DDAM 整数规划的同依赖图与子阵列比较。重要修订，不重复评分 | 深入完成 | 仅报告：受限 PIM 编译器策略与 NoC 账。 |
| [UniMS-RAG 把新增 GPT-4o 当教师和检索基线分别比较](https://arxiv.org/html/2401.13256v2) | 2024-09-20 | 在原多源规划、检索、生成路径中换匹配信号与外置检索器，分别看两种角色。重要修订，不重复评分 | 深入完成 | 仅报告：所选对话证据人口和注释边界。 |
| [Contextual Retrieval 的四域检索与重排独立评价](https://www.anthropic.com/research/contextual-retrieval) | 2024-09-20 | 补同一派生文本进入 dense 和 BM25 后的四域对照，并验证另付重排的收益。重要修订，不重复评分 | 深入完成 | 已有覆盖 `AGENT-RAG` [Ch76](../../../../books/part-07-agent/76-rag.md#词面扩展要说明发生在文档侧查询侧还是用户建议侧)。 |
| [LUFY 在相同留存量级下分别验回忆与体验](https://arxiv.org/html/2409.12524v1) | 2024-09-20 | 把对话记忆选择、检索到原记忆以及用户体验拆成三个可评结果。2 + 2 + 1 = 5 | 标准完成 | 仅报告：受测窄对话人口和作者保留率。 |
| [AirGapAgent 核查防护标签的一致性](https://arxiv.org/html/2405.05175v2) | 2024-09-20 | 在原隐私防护和评价之外补四模型标注一致性，另查分歧理由。重要修订，不重复评分 | 深入完成 | 仅报告：采用守方评价和弱标签界限。 |

## 4. 证据与知识整合

### [FP8 训练的 SwiGLU 尾部与 Adam 状态](https://arxiv.org/html/2409.12517v1)

[目标原榜 New #143](https://web.archive.org/web/20240920032117id_/https://arxiv.org/list/cs/new#item143)。§§3–4.4 Figures 2–4：标准 FP8 长程 loss 与 BF16 分离，W3 前 SwiGLU 输出是定点敏感项。取消该处量化是反事实分支，Smooth-SwiGLU 则在中间乘积前后配对 per-channel s 与 1/s，再量化，实数等价不保证舍入相同。§5 Figure 5 将 Adam 一阶 E4M3、二阶 E5M2 的选择作为独立实验，100M 选择不能单独推动 7B。§6.1 正文报告 RedPajama 2T token 与 256 Gaudi2，但 exact v1 Figure 6 只展示同代 300B loss 轨迹，不能把 2T 总描述重报成已见全程曲线。Table 3 的约 34% 吞吐提升和禁 W3 量化的约 27% 在 8 台配置；Table 4 的内存另用 ZeRO‑1。保持硬件、误差、运行区段和总成本。Ch28 已把 SwiGLU 线性支路、逆尺度与局部高精度反证写入 FOG 后、统一旋转前。

### [CritiPrefill 的分段近似与付费](https://arxiv.org/html/2409.12490v1)

[目标原榜 New #134](https://web.archive.org/web/20240920032117id_/https://arxiv.org/list/cs/new#item134)。§2.3 Algorithms 1–2 用段内逐元素 max/min 代表估相关 KV block，再由同 query 段共用稀疏计划，旧候选还可跨层融合。§3 Table 1、Figures 4–5 把双任务效果、Prefill 时延和有无 layer fusion 分开；512 query 段／32 KV 块／1024 预算是受测配置。剪的是当前 Prefill 注意力路径，不证明 KV 能物理删除、后续 decode 无损或任意 TTFT。必须计入选择、稀疏执行及长文非针任务反例。

### [SCoRe 将首轮能力和两轮纠错分开](https://arxiv.org/html/2409.12917v1)

[目标原榜 New #294](https://web.archive.org/web/20240920032117id_/https://arxiv.org/list/cs/new#item294)。§4 Tables 1–2 与 §5 Figures 5–6：自采单轮/改稿 SFT 可能改善当轮准确但不能稳定学习后续纠错。Stage I 用强 KL 抑制首轮分布漂移并提高次轮反馈，Stage II 同时优化两轮，在第二轮另加按 correctness transition 定义的变化奖励。§6 Tables 3–5 分数学、良性代码与自身消融，保修对、改错、整体准确和计算预算。论文只验证一个修订轮次，不能外推多轮自动修错或关闭外部验证。

### [Michelangelo 用潜在结构校准长上下文](https://arxiv.org/html/2409.12640v1)

[目标原榜 New #192](https://web.archive.org/web/20240920032117id_/https://arxiv.org/list/cs/new#item192)。[前日 DeepMind 条目](https://deepmind.google/research/publications/117639/)只给摘要和同一精确 arXiv 链接，技术正文按本日原榜。本版 §§2.1–3.3 以 relevant updates 控制潜在结构复杂度，再往记录插不会改变答案的填充。§4 分 Latent List、MRCR 与 IDK，由受控评估人口检查多个上下文跨度。合成任务难度、拒答定义和评分器分别绑定；不能把文字长度或单题命中迁移为完整复杂工作流能力。

### [Dr. Mo 重用视频中间的运动关系](https://arxiv.org/html/2409.12532v1)

[目标原榜 New #150](https://web.archive.org/web/20240920032117id_/https://arxiv.org/list/cs/new#item150)。§§2.2–3.3 用两参考帧的中间去噪残差和 motion transform 预测后续，而 selector 决定什么时候不再用这个代理。§4.1–4.4 Table 1/Figures 7–8 中，切换过早或过晚分别影响内容细节及运动，coherence 改变合适点。报告绑定 SD1.5、WebVid-10M、帧数／分辨率及不同基线，FVD 和单个秒数不替端到端等质量性能。

### [HyperCloning 保留初始化函数并验长程收敛](https://arxiv.org/html/2409.12903v1)

[目标原榜 New #289](https://web.archive.org/web/20240920032117id_/https://arxiv.org/list/cs/new#item289)。§§2–3.2 复制嵌入、hidden 和投影，按新的复制重数平衡重建贡献；初函数相等与优化器随后如何更新不同。§§3.3–3.6 比随机初始化、其他扩张、基座质量和预算，统计多数指定层的相似度下降；OLMo 中早遗忘保为反例。基座训练费用、扩张条件和有效质量目标不能混入理想初值，作者没有由这些图验证任意扰动或规模。

### [语言世界模型把前提、效果与状态匹配分开](https://arxiv.org/html/2409.12278v1)

[目标原榜 New #30](https://web.archive.org/web/20240920032117id_/https://arxiv.org/list/cs/new#item30)。§§3.1–3.3 先拆前提、后果与匹配器，§4 Tables 1–2 的自动指标区分匹配、合法动作和状态转移。分别 200 项的 holdouts 受构造及评委相似度约束，合法性精度不能合成可用多步计划或真实世界动力学。

### [线性求解的 in-context 泛化条件](https://arxiv.org/html/2409.12293v1)

[目标原榜 New #33](https://web.archive.org/web/20240920032117id_/https://arxiv.org/list/cs/new#item33)。§§2.1–2.4 明定输入由有限维线性系统和椭圆 PDE 离散得到，推理消费带解示例；§3 的训练样本、上下文数与分布漂移假设分别控制误差，§4 的可控数值实验并非一般语言预训练。不能由可证层替代任意非线性算子或任意 OOD 决策。

### [RAG-Modulo 将示范、评论器和环境执行分开](https://arxiv.org/html/2409.12294v1)

[目标原榜 New #34](https://web.archive.org/web/20240920032117id_/https://arxiv.org/list/cs/new#item34)。§IV 用多粒度的交互记忆区分历史证据、当前状态和评论器，§§V–VI Tables I–II 比 BabyAI／AlfWorld 的成功、不可执行和长度。改变示范数量、检索粒度或启动初始专家都改变结果与成本。只采用受控判定分工，不扩展真实无人值守执行。

### [Llama-AVSR 的音视频压缩边界](https://arxiv.org/html/2409.12319v1)

[目标原榜 New #49](https://web.archive.org/web/20240920032117id_/https://arxiv.org/list/cs/new#item49)。§II 先用模态各自预训编码、时间压缩与各自的模态投影，再交 Llama 解码。§III-B/C 在 LRS3 固定 433h 与更大 1,756h 分别比较 A/V/AV，另对 Whisper、AV-HuBERT、压缩率和 LoRA 放置做限定消融。WER 不代表身份验证、视频理解或统一模型时延。

### [TTS 偏好训练将对齐指标与序列长度分开](https://arxiv.org/html/2409.12403v1)

[目标原榜 New #88](https://web.archive.org/web/20240920032117id_/https://arxiv.org/list/cs/new#item88)。§II-B 采用原系统的多次生成与按质量配对，§III-B.1/.3/.6 及 Figs.1–3 对照配对、长度归一与数据量，Tables I–III 报总体、指标/SFT 及分布外测试。LibriSpeech 与 VCTK 分开，多个未用于构造的自动指标仍不是所有人群听感或说话人身份安全。

### [零标注示例自举单列无效演示](https://arxiv.org/html/2409.12425v1)

[目标原榜 New #99](https://web.archive.org/web/20240920032117id_/https://arxiv.org/list/cs/new#item99)。§2.2 迭代用模型提高演示质量，§3.3–3.4 Tables 1–3 区分 Llama-3-8B、Mistral-7B 的分类、数学和无效演示反侧。每轮输入/标签及重复利用的预算变化，模板和 verbalizer 也是人工结构，不把零黄金标签理解为零任务约束。

### [FaviComp 的证据压缩和模型熟悉度](https://arxiv.org/html/2409.12468v1)

[目标原榜 New #124](https://web.archive.org/web/20240920032117id_/https://arxiv.org/list/cs/new#item124)。§§2.2–2.3 对检索上下文与模型常识的生成分数加权，§4 Tables 1–2、Figures 2–3 衡量 token 压缩、答对与有／无原始证据命中的切片。更熟悉的写法并不提供来源支持，依原 Retriever、解码模型和问题选择；须回读原始证据。

### [自回归蒸馏把训练人口和优化距离分开](https://arxiv.org/html/2409.12512v1)

[目标原榜 New #141](https://web.archive.org/web/20240920032117id_/https://arxiv.org/list/cs/new#item141)。§§III–IV 把 on-policy 学生轨迹与固定预训练文本分开，§§IV-B/C 的任务分布说明 reverse KL 的统计倾向；§IV-C Table I、§V-A Table IV 与 §V-D Tables V–VI 分暴露偏差代理、损失和模型条件。GPT‑2 与 Table III 的 LLaMA‑2 及选定生成评价不等任意模型、少算力和保持真实偏好。

### [TinyVLA 的轻量视觉骨干与动作头](https://arxiv.org/html/2409.12514v1)

[目标原榜 New #142](https://web.archive.org/web/20240920032117id_/https://arxiv.org/list/cs/new#item142)。§III-A/B 将视觉语言输入与动作时序输出分成不同消费模块，§IV 的普通机械台架、双臂、视角与未见指令分层。相对其它 VLA 的速度同时受骨干、求解器、动作块和真实设备影响，不能用相同任务名字批准部署质量或操作安全。

### [MEXMA 为句向量引入 token 训练证据](https://arxiv.org/html/2409.12737v1)

[目标原榜 New #229](https://web.archive.org/web/20240920032117id_/https://arxiv.org/list/cs/new#item229)。§3 同时使用句子关系、token 级梯度和跨语言重建，§§4–5 Tables 1–5 分别测 bitext mining、MTEB 及分支消融。底座/词表、平行句分布和样本权重都参与，不能把句检索强度迁移成端到端 RAG 或逐词语义正确。

### [VLATest 从静态平均转为受控的操作扰动](https://arxiv.org/html/2409.12894v1)

[目标原榜 New #285](https://web.archive.org/web/20240920032117id_/https://arxiv.org/list/cs/new#item285)。§§3–4 定义测试条件，§5 Tables 2–3 报 ManiSkill2 模拟台架按模型、任务及条件的成功与失效。扰动范围、prompt 与输入设备都限制归因；报告只保各条件导致不同任务失效的防御性评估，不从模拟计算实机可靠性。

### [FRAMES 将答案、证据和推理分开验](https://arxiv.org/html/2409.12941v1)

[目标原榜 New #303](https://web.archive.org/web/20240920032117id_/https://arxiv.org/list/cs/new#item303)。§§2–3 Tables 1–3 与 Figures 4–5 人工给必要页面，区分参数能力、ground-truth docs 和查询。受控搜索轮数与 top documents 共同变化，且有 Wikipedia 污染与标注筛选限制。记录多证据同题的受控对照，不能从单一准确率推任意线上检索。

### [视频 LLM 延长序列靠 token 重排与中间表征](https://arxiv.org/html/2409.12963v1)

[目标原榜 New #317](https://web.archive.org/web/20240920032117id_/https://arxiv.org/list/cs/new#item317)。§§3.2–3.4 分开 token 重排与模型内部插值，普通版本成本分别计 visual 预提取、LLM attention 与最终解码；附加 KV cache 的训练后量化是另一个配置。§4 Tables 2–4 评价任务与采样帧数，Table 1 的 A100 时间来自 roofline 估算，非实测。保长序列承载与时间推断的区别，不能称端到端任意延长或无损。

### [CogVideoX LoRA 的文本编码器与调度器边界](https://github.com/zai-org/CogVideo/pull/317)

原 GitHub 时间线 05:39:37Z 打开、05:39:51Z 合入，同 BJT 自然日。[精确 patch](https://github.com/zai-org/CogVideo/pull/317.patch)删除文本 encoder 的训练 CLI、optimizer group 和运行分支，仍用冻结的 text encoder 提供条件，prompt 长度改为读 transformer 配置。DeepSpeed optimizer 选择检查配置中是否已有 `optimizer`。同补丁在 `scheduler` 缺席时构造 `DummyScheduler`，但没给 callable；当键存在时却构造真实 Python scheduler。[同期 Accelerate v0.34.2 的检查分支](https://github.com/huggingface/accelerate/blob/v0.34.2/src/accelerate/accelerator.py#L1707-L1722)明确区分这两类配置，并拒绝不满足契约的组合。只按指定版本的静态行为；未运行训练，不能认该分支可直接启动，也不声称所有版本都报相同错误。

同日另有 [Diffusers #9482](https://github.com/huggingface/diffusers/pull/9482) 06:53:15Z 的 I2V LoRA 公开草稿。[初始 commit](https://github.com/huggingface/diffusers/blob/8cba16a0a781541743d67f4c4600e0d7f363758a/examples/cogvideo/train_cogvideox_image_to_video_lora.py)已用 I2V pipeline，另编码视频第一帧并尝试给时轴补齐后拼入通道，权重保存也走 I2V adapter 接口。初始化稿仍调用不存在的张量实例 `zeros_like`，不能当日运行；09-21 的后续草稿与 10 月正式合入不能回填。与 #317 的 T2V 微调变更是同一家族的不同实现角色，保持一家族。


### [LLaMA-Adapter 的跨编码器评价](https://arxiv.org/html/2303.16199v3)

[目标原榜 Replacement #397](https://web.archive.org/web/20240920032117id_/https://arxiv.org/list/cs/new#item397)。v2 已有 PEFT、零初始化、ViT/VTAB 和 RoBERTa/SQuAD 对照。v3 新增 §4.2 Table 3 的 MME、MMBench 和 LVLM-eHub，以及 §4.4 Table 8 的 CLIP base-to-novel 评价。ViT 和 RoBERTa 留作较早证据。模型、任务、finetune 参数与 A100 费用分开，不由零初始化启动稳定推一套跨模态普适方法。

### [NeuJeans 的卷积密文布局在更多网络上重验](https://arxiv.org/html/2312.04356v2)

[目标原榜 Replacement #428](https://web.archive.org/web/20240920032117id_/https://arxiv.org/list/cs/new#item428)。v1 §§4–5 已有切换编码并融合 Conv2d 与 bootstrapping。v2 §VI Tables II、IV 将 ResNet50、MobileNetV2 的图像分类纳入总预算比较。旧版 §VII Table V 已有发送和接收开销，服务器同态时间、分类准确率与客户端费用各自读。只保同一密文协议内的执行代价，不由 CNN 推 LLM、任何隐私威胁条件下的安全或实际部署吞吐。

### [QCRD 补负推理与评价人群的消融](https://arxiv.org/html/2405.13014v2)

[目标原榜 Replacement #482](https://web.archive.org/web/20240920032117id_/https://arxiv.org/list/cs/new#item482)。v1 已有正负 rationale、样本数、温度以及同一 GPT‑3.5 两两裁判。v2 新增 §4.2 Table 3 的带噪 LLM 答案标签、§5.5 Fig.6 的 discriminator 分数分布、App.A.2 Table 3 的固定、self-consistency 与迭代前负例、App.A.5 Table 6 的单 A100 时间（增加 9 或 6 小时，依方案）。作者的自动核签分数与可执行真值分别计，只用所测生成/教师预算，不视为实际隐链正确。

### [WallFacer 的 DiT 扩展与单卡容量核验](https://arxiv.org/html/2407.00611v3)

[目标原榜 Replacement #505](https://web.archive.org/web/20240920032117id_/https://arxiv.org/list/cs/new#item505)。v2 已有多环调度、GPT 类与原 H100 scaling。v3 §§4.2–4.3 的 Table 4 单列 A100 80GB 的序列可容纳性，RingAttention 部分沿引用结果。Figs.9–10 则是 DiT 模型在 A100 40GB 集群的实测扩展。算力、序列、互联与模型维度共同变化，不能把固定长度时每卡样本数或 DiT 性能搬到 LLM 训练全程。

### [PAL 在另一个负载人口下改变局部性惩罚](https://arxiv.org/html/2408.11919v2)

[目标原榜 Replacement #525](https://web.archive.org/web/20240920032117id_/https://arxiv.org/list/cs/new#item525)。v1 已有 profile 估计、Sia 类 trace 和 Synergy 模拟。v2 §V-C.2 Figure 20 将 Synergy 工作负载的跨节点惩罚从 1.0 扫到 1.7，把性能异质性和本地性设成两个变量。所用 trace 是模拟，不能把该 JCT 变化称真实重调度或集群容量节省。

### [HASS 补 draft 对齐目标与候选并行度](https://arxiv.org/html/2408.15766v2)

[目标原榜 Replacement #532](https://web.archive.org/web/20240920032117id_/https://arxiv.org/list/cs/new#item532)。v1 已训练 draft context 对齐并报 acceptance length。v2 §4.2.2–4.2.3 Table 3 单列不同 top-k 归一损失和混合项，附录 Tables 6–9 分 EAGLE-2 冻结出发点、固定与 target 生成数据，以及树深/候选数。增加 draft tokens 在 Table 6 的部分组反而退步，Table 8 的 13B/HumanEval 自蒸馏也可低于原组。保温度、任务、接受长度与实际墙钟的差异。

### [小模型数学任务中的演算表示](https://arxiv.org/html/2409.12393v1)

[目标原榜 New #83](https://web.archive.org/web/20240920032117id_/https://arxiv.org/list/cs/new#item83)。§3/Table 1 的 equation-only 与自然语言条件结果表明，解释 token 的增加在小模型不必然有益。各组差异同时涉及训练输出表示、解码长度和目标标签；论文只支持指定 small LM 算术，不推纯方程能代替所有语言推理。

### [形变对象的视觉和触觉共享状态](https://arxiv.org/html/2409.12419v1)

[目标原榜 New #96](https://web.archive.org/web/20240920032117id_/https://arxiv.org/list/cs/new#item96)。§III-A–E 以显式表面读出和隐变量收敛区分形变状态。§IV-C–E 比已知形变、用分量新力和物体泛化，输入质量和观测区间影响结果。对形状的重建不证明材料的真实动力学或安全动作。

### [用最小句对子测内部语言差异](https://arxiv.org/html/2409.12435v1)

[目标原榜 New #105](https://web.archive.org/web/20240920032117id_/https://arxiv.org/list/cs/new#item105)。§§3.1–3.2 对同对中的句子做表征差后比较，§4.1 核英中俄 104 模型，§§4.3–4.4 Tables 1–2 分语义相似和英语/汉语句法。相近激活差只支持所测读出相关，样本规格与 token 化会改所测方向，不能推出模型内部调用了人类抽象规则。

### [用关系图控制合成逻辑样本结构](https://arxiv.org/html/2409.12437v1)

[目标原榜 New #106](https://web.archive.org/web/20240920032117id_/https://arxiv.org/list/cs/new#item106)。§§2.1–2.3 先生成关系图与子图，再把控制的结构文本化。§4 按 CLUTRR/StepGame、提示和普通 benchmark 报告，长度/模板、采样数据库与训练量伴随改变，不能从此得到一般组合推理或逻辑正确性。

### [RAD-Bench 按对话回合检查检索证据](https://arxiv.org/html/2409.12558v1)

[目标原榜 New #161](https://web.archive.org/web/20240920032117id_/https://arxiv.org/list/cs/new#item161)。§§3.1–3.3 把需评能力、候选问题、所给证据和参考答复显式拆开，§4 Table 1 后按模型和场景报告。生成问答、引用支持和检索工作负载受构造器与 evaluator 影响，不推真实用户对话可靠性。

### [WebMath 的文本数学与图文数学材料筛选](https://arxiv.org/html/2409.12568v1)

[目标原榜 New #165](https://web.archive.org/web/20240920032117id_/https://arxiv.org/list/cs/new#item165)。§3.1 的语言/数学抽取、高召回、去重与高精度过滤独立，其他段处理图文数据。Tables 1–2 将文本继续预训练和 MathVerse 多模态评价分开，Tables 3–4 分两个规模与训练阶段，Table 5 为 We-Math；不同来源 token 配额与模型身份不混合，报告仅支持样本构造和比较边界。

### [学习展开 Bayes AMP 的稳定性条件](https://arxiv.org/html/2409.12947v1)

[目标原榜 New #305](https://web.archive.org/web/20240920032117id_/https://arxiv.org/list/cs/new#item305)。§§2.1–2.3 的压缩感知与秩一估计各设测量和原始先验。§3 对 product prior 的压缩感知用状态演化和最优 denoiser 的正则/稳定性控制叠加误差。秩一仅有 §4.3 数值对照，§5 未从证明直接推广。

### [JourneyBench 检查反常对象组合中的跨模态依赖](https://arxiv.org/html/2409.12953v1)

[目标原榜 New #309](https://web.archive.org/web/20240920032117id_/https://arxiv.org/list/cs/new#item309)。§§3.1–3.5 把图像筛选、caption、细粒度检索与互补输入任务分开。§4 Tables 1–2 及后续结果仍依生成器偏差和评委人口；非日常组合减少部分语言捷径，不能据此证明底座未见或可部署视觉证据链。

### [3DTopia-XL 分开 3D primitive 和 latent 预算](https://arxiv.org/html/2409.12957v1)

[目标原榜 New #311](https://web.archive.org/web/20240920032117id_/https://arxiv.org/list/cs/new#item311)。§§3.1–3.3 将 PrimX 表征压缩和 latent diffusion 自身分开。§4 Tables 1–2 比形状/材质表达、局部分辨率及参数成本；可渲染材质不是实测真实采集物理，训练集和重建预算不支持任意艺术资产处理质量。

### [MURI 从输出反推低资源任务指令](https://arxiv.org/html/2409.12958v1)

[目标原榜 New #312](https://web.archive.org/web/20240920032117id_/https://arxiv.org/list/cs/new#item312)。§§3.1–4.2 和 Tables 1–3 给 wiki/普通 NLP 源别及人工评价，§6/Table 4 的多语 MMLU 为 31 语言，Okapi 为 25-shot，其他比较为 5-shot。语料可见性、翻译和评审者一致性都限制推广，不把规模直接视为无噪声监督。

### [CodePlan 把代码形式计划和答案表面实现分开](https://arxiv.org/html/2409.12452v1)

[目标原榜 New #115](https://web.archive.org/web/20240920032117id_/https://arxiv.org/list/cs/new#item115)。§§2.1–2.3 的显式代码形式计划来自训练教师，p(plan|input) 与 p(answer|input,plan) 共用一套参数。§3 Table 3 对比直接监督和自然语言 Plan-and-Solve prompting，§3.6 Fig.4 才是同训练管线对比，Fig.5 中可执行 CodeReason 在较简单的 SVAMP 更佳。计划文本可写控制结构，但论文模型文本化逐步实现，未由普遍的代码运行真值担保。

### [LLM 的子目标完成判断与产生目标要分开](https://arxiv.org/html/2409.12798v1)

[目标原榜 New #251](https://web.archive.org/web/20240920032117id_/https://arxiv.org/list/cs/new#item251)。§§4.1–4.3 与 §5.1–5.1.1 的 Tables 1–4 同一普通游戏比完整屏幕与局部观察、有外给目标与需自提目标。局部输入有利于部分确认任务，产生目标时可能表现较差。用人工同一目标集比分还有偏置，不以此担保现实动作执行或策略提高。

### [3DGS-LM 用隐式雅可比乘法改变优化费用](https://arxiv.org/html/2409.12892v1)

[目标原榜 New #284](https://web.archive.org/web/20240920032117id_/https://arxiv.org/list/cs/new#item284)。§§3.1–3.3/Figs.2–3 把原 3DGS 初始化和 densification 与后续 LM/PCG 分开，避免完整存储 J，以像素/高斯局部缓存算 Jv、Jᵀv。§4 的重建时间、图像指标和显存取舍须按具体场景及初始点读，不能推广到离线生成或任意几何。

### [LogicPro 用运行所得中间值监督自然语言推导](https://arxiv.org/html/2409.12929v1)

[目标原榜 New #300](https://web.archive.org/web/20240920032117id_/https://arxiv.org/list/cs/new#item300)。Steps 1–4、Figs.2–3 分 test case、题面、执行中间变量及生成文本，Tables 1–2 对照普通逻辑资料与直接添加代码。程序状态是具体算法任务的参考，不认证模型的自然语言每步真实、其他领域任务或测试题隔离。

### [CLAIR-A 把参考文本裁判、tie-break 和理由分开评](https://arxiv.org/html/2409.12962v1)

[目标原榜 New #316](https://web.archive.org/web/20240920032117id_/https://arxiv.org/list/cs/new#item316)。§§II–III、Tables I–V 分人工对比、跨语种、平局与理由。评审看的是候选和参考文本，Table IV 随机破平局已明显影响结果，语义文本量尺只在其上有限改善。Table V 的解释一致性也不能验证真实音频来源。

### [Allspark 增 PIM 拓扑绑定的同图对照](https://arxiv.org/html/2403.15069v2)

[目标原榜 Replacement #463](https://web.archive.org/web/20240920032117id_/https://arxiv.org/list/cs/new#item463)。v1 §VII 已有贪心放置。v2 §VII-B.2 Table III 新增同一图和规则子阵列上 DDAM 的 ILP 对照，正文报告较短规划时间，Table III 列各阶段较低的 NoC 平均 hop。图规则、子阵列、静态视觉 Transformer 与候选绑定限定两项量尺，hop 不等端到端延迟或硬件验证。

### [UniMS-RAG 把新增 GPT-4o 当教师和检索基线分别比较](https://arxiv.org/html/2401.13256v2)

[目标原榜 Replacement #437](https://web.archive.org/web/20240920032117id_/https://arxiv.org/list/cs/new#item437)。v1 已有规划、来源 token、检索损失及生成。v2 §§VI-B–C Tables IV–V 加 GPT‑4o 作为独立检索基线与训练相似信号，角色分别计，DPR 的若干生成结果仍较好。DuLeMon 常无需外部来源，同过程和不同人口限制差值，不把更换教师当架构增量或普遍质量。

### [Contextual Retrieval 的四域检索与重排独立评价](https://www.anthropic.com/research/contextual-retrieval)

[官方同期新闻原档](https://web.archive.org/web/20240923001116id_/https://www.anthropic.com/news)的原 `publishedOn=2024-09-19T19:21:00Z` 对应北京时间 09-20 03:21。方法在[前日报告](../20/README.md)已按公开 notebook 取证，主支本日合并只增交付。正文 Methodology、Appendix I 与 Reranking 使用 Gemini Text 004，在作者选四类数据上 top‑20 1−recall 为 5.7%（原）、3.7%（dense 加前缀）、2.9%（再加 contextual BM25）；对候选 150 项重排留 20 项后为 1.9%。属检索失败率，原文缓存假设下的制备成本与端到端答复成本另计。Ch76 双索引共享错误及原文回读段已同时覆盖，独立复核原同期日期及四条件。

### [LUFY 在相同留存量级下分别验回忆与体验](https://arxiv.org/html/2409.12524v1)

[目标原榜 New #148](https://web.archive.org/web/20240920032117id_/https://arxiv.org/list/cs/new#item148)。§§3–4 分重要性拟合、保留/遗忘与问答检索。§5 比 17 人多场对话、两种只保约 10% 的设计与全留基线，两种约 10% 系统同时改变读取排序，未分离留存本身。Tables 4、7–9 分人工脚本评价、前 k 命中、precision/recall 与标注一致性。人工评价、检回和最后答复各有分母，序列和人口受限；丢出检索库存不保证删除源记录。

### [AirGapAgent 核查防护标签的一致性](https://arxiv.org/html/2405.05175v2)

[目标原榜 Replacement #477](https://web.archive.org/web/20240920032117id_/https://arxiv.org/list/cs/new#item477)。v1 §§4、6 已有数据最小化、上下文隔离和主要聚合结果。v2 Appendix A.5 Tables A1–A2 新增多标注模型比较；208 个配对切片里 153 个四模型一致。更换模型标签只检一致性，不能把共识当真实隐私偏好或扩大自动防护保证。仅采用非操作性的守方评价依据，不展开攻击材料。

## 5. 缺口与下一步

[原始证据和停止点](../_sources/daily-20240921/SOURCE_EVIDENCE.md)。

**本窗终态保留项。** OpenAI、Anthropic、Google Research、FAIR、Z.ai、Seed、ERNIE、MiniMax 的当期研究目录仅恢复 §2 切片，Kimi 旧联网搜索只获月份，CogVideo 稍晚的 `1f6d903` 只有工件提交时钟，技术主路径已按 #317 比对。恢复材料分别为对应原日可分页列表或可定日具名原件、Kimi 首次技术文档、以及同 SHA 的当窗原公开事件。腾讯混元整源和已停止的 OpenReview 同身份维持原范围，待用户明确恢复且原件可访问。保留项不用于正面证据、Books 或无遗漏断言，材料到达后仅定点重开 §2 对应范围。

## 6. 复核

复核者：/root/week_acceptance、/root/weekly_org、/root/weekly_projects（均为非作者）

结论：通过

首批六项和棋类排除由 week_acceptance 复核，另以 Anthropic 同期新闻原字段对读四域检索、重排和费用。weekly_projects 独立比对第二、三批 23 个 New 的每个原榜号和精确证据，改蒸馏表定位、视频 LLM 的 roofline 估算和 KV PTQ、Bayes AMP 的 product-prior 范围、普通模拟反例和其他指针。weekly_org 核其余六个 New、九组重要版本、CogVideo #317 的原补丁和 Accelerate v0.34.2 检查，并抽核十余项早期重复、排除和纠错。weekly_projects 还从独立的 09-29 去重工作定位 #9482 的本窗原 PR 和首稿，核实开帖日期、首帧编码补齐、张量调用缺口及后续版本误归，作为同家族第二事件定点补记。以上覆盖所有 46 个候选。普通题域排除仅抽样，未用旧目录空响应支撑无遗漏。

Ch28 由 weekly_org 作独立写前及实际写后。精确 §§4.1–4.4 Eqs.1–5/Figs.2–4，书稿仅增加该段及空行，前后文和 index `14e46c374ca4a500e46f440b3a54eb265c662c33` 保持。V3、相对链接、范围和 Git 空白检查通过。
