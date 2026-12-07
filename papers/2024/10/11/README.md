# Daily Research — 2024-10-11

**规范：** V3
**窗口：** 2024-10-10 ～ 2024-10-10
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-03T00:45:56+08:00

## 1. 结论

原榜有 941 New、117 Cross、634 Replacement，本日按模型、系统和评价机制筛出 64 个已录候选，18 项深入、45 项标准、1 项关闭。整日非作者独立复核通过。Books 1 项实际整合、2 项已有覆盖，其余按各自证据边界保留在报告。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/)、[新闻 RSS](https://openai.com/news/rss.xml)、[API 日志](https://developers.openai.com/api/docs/changelog)的 10-08→10-15 以及 [当日 MLE-bench 原文](https://openai.com/index/mle-bench/)和 N883 exact v1。 | 受阻 | MLE-bench 日期与协议已核；没有目标日完整 Research 切片。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)、[News](https://www.anthropic.com/news)和 [API 历史](https://platform.claude.com/docs/en/release-notes/overview) 10-08→10-22 相邻条目。 | 受阻 | Batches 为 10-08；完整历史日级研究栏目不足。 |
| SRC-GOOGLE-AI | [DeepMind 论文 p4](https://deepmind.google/research/publications/page/4/)、[Blog p9](https://deepmind.google/blog/page/9/)、[Research 2024](https://research.google/pubs/?category=2024)、[Vertex](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/release-notes)与 [D-MPC 研究页](https://deepmind.google/research/publications/93097/)。 | 受阻 | D-MPC 机构摘要标 10-09，首次可证的 exact arXiv 正文角色属本窗。Google Research 无同日完整日档；已停身份保持停止。 |
| SRC-META-AI | [Research](https://ai.meta.com/research/)、[博客 p10/9](https://ai.meta.com/blog/?page=10)、[10 月工程](https://engineering.fb.com/2024/10/)、[Llama Models 0.0.41](https://pypi.org/pypi/llama-models/0.0.41/json)。 | 受阻 | 包发在 UTC 17:27Z，BJT 10-11。FAIR 完整日切片未恢复。 |
| SRC-QWEN | [作者 p6](https://qwenlm.github.io/page/6/)、[72B AWQ](https://huggingface.co/api/models/Qwen/Qwen2-VL-72B-Instruct-AWQ/commits/main)及 [Qwen2-VL 旧仓](https://github.com/QwenLM/Qwen3-VL/commits/main/?since=2024-10-09&until=2024-10-11)核当期。 | 已检查 | 限已读博客、主支和权重工件，未见本日实际变化。 |
| SRC-DEEPSEEK | [Research](https://www.deepseek.com/)、[API 历史](https://api-docs.deepseek.com/updates/) 09-05→12-10、[V2.5 工件](https://huggingface.co/api/models/deepseek-ai/DeepSeek-V2.5/commits/main)及 [V2 主支日期](https://github.com/deepseek-ai/DeepSeek-V2/commits/main/?since=2024-10-09&until=2024-10-11)。 | 已检查 | 10-08 只是元数据，所见相邻窗无新技术。 |
| SRC-MOONSHOT | [技术博客](https://platform.kimi.com/blog)、[日志](https://platform.kimi.com/blog/posts/changelog) 09-30→11-04 与当期组织现有入口。 | 已检查 | 本窗无独立具日技术条目。 |
| SRC-TENCENT-HUNYUAN | 整源与已识别同身份按用户停止。 | 受阻 | 仅解除相关停止后定点恢复。 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)、[News p3](https://www.zhipuai.cn/zh/news?page=3)、[release](https://docs.z.ai/release-notes/new-released)、[CogVideo exact commit](https://github.com/zai-org/CogVideo/commit/da5fc1c1cab3b1451c866b1f9111eeec9d0410e4)及 [技术报告版本](https://arxiv.org/abs/2408.06072)。 | 受阻 | 10-10 的 README 只宣布更新，材料审阅取本窗确切版本。未取得完整旧 Research 日档。 |
| SRC-BYTEDANCE-SEED | [Research](https://seed.bytedance.com/en/research)、[论文](https://seed.bytedance.com/en/public_papers)、[官方年筛](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2024&page_token=0&count=20&order_desc=true)的 US locale 与默认返回。 | 受阻 | 论文有效 47/52，博客 2/31；目标日及近邻具名索引和实际原文分别核验。 |
| SRC-BAIDU-ERNIE | [技术博客](https://ernie.baidu.com/blog/zh/)、[千帆 2024 年 10 月历史](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj)、[release](https://github.com/PaddlePaddle/ERNIE/releases)和 [默认 release/v1.5 日期片](https://github.com/PaddlePaddle/ERNIE/commits/release/v1.5/?since=2024-10-09&until=2024-10-11)。 | 受阻 | 查到 10-10 调优开放与 API 文档，默认分支日期片为空，完整历史博客仍缺。 |
| SRC-XIAOMI-MIMO | [官网](https://mimo.xiaomi.com/)和[可证初稿](https://arxiv.org/abs/2505.07608v1)。 | 不适用 | 登记来源首期在 2025 年。 |
| SRC-MINIMAX | [双语博客](https://www.minimax.io/blog)、[Tech Blog](https://agent.minimax.io/docs/techblog)、双语 news 第 8～10 页。 | 受阻 | 中文最近旧条在 10-23，英文已见范围至 2025；缺当日历史日档。 |
| SRC-ARXIV | [Thursday 10 October 原榜](https://web.archive.org/web/20241010072207id_/https://arxiv.org/list/cs/new)，941 New／117 Cross／634 Replacement，1,692 个唯一身份。按十二个主题分类开展题摘筛选，保精确版与实际入口。 | 已检查 | 配套 DOI 1907 是所有分类注册总数而非当天 cs 论文数。 |


[原始入口、日期及停止点](../_sources/daily-20241011/SOURCE_EVIDENCE.md)。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [HiRT：慢语义条件与快控制步](https://arxiv.org/html/2410.05273v1) | 2024-10-10 | 慢速视觉语言模型的 latent 缓冲可被更高频控制器读取。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 证据限文中具体模型、边界或角色 |
| [CaLMFlow：用已走轨迹近似流积分](https://arxiv.org/html/2410.05292v1) | 2024-10-10 | 用因果读取的历史状态修正逐步积分，不只由当前时间和状态决定步。 2 + 1 + 2 = 5 | 标准完成 | 仅报告 · 证据限文中具体模型、边界或角色 |
| [PalmBench：端侧质量和设备时间分账](https://arxiv.org/html/2410.05315v1) | 2024-10-10 | 在手机量化模型上把受测精度、模型配置、速率及内存放进同一评价设定。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 证据限文中具体模型、边界或角色 |
| [ToCa：去噪中按 token 决定刷新](https://arxiv.org/html/2410.05317v1) | 2024-10-10 | 逐 token 维护缓存复用风险并刷新高风险位置，区分整层全算与局部重算。 3 + 2 + 2 = 7 | 深入完成 | 仅报告 · 证据限文中具体模型、边界或角色 |
| [协同验证：以文本和程序分支给推理候选反馈](https://arxiv.org/html/2410.05318v1) | 2024-10-10 | 用不同类型的验证器比较同任务候选，而不把更多解答当必然正确。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 证据限文中具体模型、边界或角色 |
| [Noise Crystallization：图像扩散生成视频时控制跨帧噪声相关](https://arxiv.org/html/2410.05322v1) | 2024-10-10 | 同一图像扩散器可改变噪声生成的空间／时间关联而保留原模型。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 证据限文中具体模型、边界或角色 |
| [早退分配：设备间分簇与执行出口分开](https://arxiv.org/html/2410.05338v1) | 2024-10-10 | 移动端与云端联合用中间出口改变实际算量而非只迁移同一个完整模型。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 证据限文中具体模型、边界或角色 |
| [Model-GLUE：合并共享知识与运行时模型混合可分别搜索](https://arxiv.org/html/2410.05357v1) | 2024-10-10 | 量化模型组合的不同成本来源，先合组内权重再选下一层混合。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 证据限文中具体模型、边界或角色 |
| [ICRL：把反馈信息与探索策略分开](https://arxiv.org/html/2410.05362v1) | 2024-10-10 | 普通离散任务内，不更新参数也能用上下文历史的动作与奖励调整下次选择。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 证据限文中具体模型、边界或角色 |
| [PhyGenBench：视觉合意与物理线索分别验](https://arxiv.org/html/2410.05363v1) | 2024-10-10 | 同一视频看起来符合 prompt，也会在特定物理事件上错误。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 证据限文中具体模型、边界或角色 |
| [D-MPC：用扩散模型分开动作建议和状态预测](https://arxiv.org/html/2410.05364v1) | 2024-10-10 | 采样生成的动作建议由单独学得的 horizon dynamics 及代价筛选。 2 + 2 + 3 = 7 | 深入完成 | 仅报告 · 证据限文中具体模型、边界或角色 |
| [DIFO：状态转移判别与策略学习分工](https://arxiv.org/html/2410.05429v1) | 2024-10-10 | 只给观察演示时，用条件去噪差判别专家和策略的前向状态转移，为后续策略学习提供奖励。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 证据限文中具体模型、边界或角色 |
| [LEAP：可看额外环境信息的训练教师](https://arxiv.org/html/2410.05434v1) | 2024-10-10 | 可信教师能诊断学生失败，而部署策略仍只消费它本来获准观察的信号。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 证据限文中具体模型、边界或角色 |
| [稀疏依赖任务中的 CoT 监督样本效率](https://arxiv.org/html/2410.05459v1) | 2024-10-10 | 对构造的稀疏依赖分类任务，将分步标签如何减少搜索空间显式化。 2 + 2 + 3 = 7 | 深入完成 | 仅报告 · 证据限文中具体模型、边界或角色 |
| [LevAttention：将高权重注意力化为带误差限的候选集合](https://arxiv.org/html/2410.05462v1) | 2024-10-10 | 以可查询的近似结构捕获稀疏大匹配，而不把所有长序列当稀疏。 2 + 2 + 3 = 7 | 深入完成 | 仅报告 · 证据限文中具体模型、边界或角色 |
| [渐进蒸馏的隐式课程](https://arxiv.org/html/2410.05464v1) | 2024-10-10 | 测中间教师的目标分量何时先被学生学到，而不是只看最终教师精度。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 证据限文中具体模型、边界或角色 |
| [R-Bench：自然扰动下成对测多模态稳定性](https://arxiv.org/html/2410.05474v1) | 2024-10-10 | 用成对参考和扰动图像分开原题正确率及视觉退化敏感性。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 证据限文中具体模型、边界或角色 |
| [可变阶 Markov 的上下文学习](https://arxiv.org/html/2410.05493v1) | 2024-10-10 | 上下文固定训练好的模型可用不同历史长度推新的转移分布，检查固定专家先验限制。 2 + 2 + 3 = 7 | 深入完成 | 仅报告 · 证据限文中具体模型、边界或角色 |
| [自解释评审：把理由与评分训练条件配对](https://arxiv.org/html/2410.05495v1) | 2024-10-10 | 同一评委先学习符合受测标准的原因，再列各细粒度质量判断。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 证据限文中具体模型、边界或角色 |
| [张量图的等价扩展与提取搜索](https://arxiv.org/html/2410.05534v1) | 2024-10-10 | 等价规则扩充候选空间后，用受预算 MCTS 选择张量图。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 证据限文中具体模型、边界或角色 |
| [有限预算的元推理](https://arxiv.org/html/2410.05563v1) | 2024-10-10 | 答题前判断是否增加推理工作，可检验准确和链长权衡。 2 + 1 + 2 = 5 | 标准完成 | 仅报告 · 证据限文中具体模型、边界或角色 |
| [持续预训练：区分源域距离、适配和下游覆盖](https://arxiv.org/html/2410.05581v1) | 2024-10-10 | 额外训练是否有用依目标语料相近度、规模和题目人口而异。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 证据限文中具体模型、边界或角色 |
| [ParallelSpec：单次起草并行提出多个 token](https://arxiv.org/html/2410.05589v1) | 2024-10-10 | 与逐 token draft 区分，在同次前向对多个未来位置提出候选。 3 + 2 + 2 = 7 | 深入完成 | 已有覆盖 `INFER-SPECULATIVE-DECODING` [Ch48](../../../../books/part-05-inference-system/48-speculative-decoding.md#并行草稿的条件依赖与训练目标) · 并行时的草稿依赖与可验证连续前缀 |
| [多任务上下文示例可同时保留到同一提示里](https://arxiv.org/html/2410.05603v1) | 2024-10-10 | 改变单个提示中受控任务的混合组成，直接检测相互干扰。 2 + 1 + 2 = 5 | 标准完成 | 仅报告 · 证据限文中具体模型、边界或角色 |
| [移学习前选择 checkpoint 的近似准则](https://arxiv.org/html/2410.05612v1) | 2024-10-10 | 用训练侧可比较的 free energy 代理缩小要做微调的模型集合。 2 + 1 + 2 = 5 | 标准完成 | 仅报告 · 证据限文中具体模型、边界或角色 |
| [Vector-ICL：冻结编码与解码模型后训练连接](https://arxiv.org/html/2410.05629v1) | 2024-10-10 | 持久的文本外部向量可经轻量投影成为解码模型输入。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 证据限文中具体模型、边界或角色 |
| [DecorateLM：把质量评分、标签和文本编辑分开](https://arxiv.org/html/2410.05639v1) | 2024-10-10 | 语料整理时让各类处理输出能独立与作者标签对读。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 证据限文中具体模型、边界或角色 |
| [TRACE：时间、分数和描述有不同输出路径](https://arxiv.org/html/2410.05643v1) | 2024-10-10 | 时间定位辅助语义生成，而不把评价分数当可见时钟。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 证据限文中具体模型、边界或角色 |
| [持续学习中的 Attention Sink 观测](https://arxiv.org/html/2410.05648v1) | 2024-10-10 | 在不同训练轨迹检查高入度 token 和真正保住的任务能力。 2 + 1 + 2 = 5 | 标准完成 | 仅报告 · 证据限文中具体模型、边界或角色 |
| [视频插帧的双向扩散求解](https://arxiv.org/html/2410.05651v1) | 2024-10-10 | 条件端点相同，双向采样与时序翻转融合的求解路不同。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 证据限文中具体模型、边界或角色 |
| [LLM 作为 actor 和作为奖励反馈的分工](https://arxiv.org/html/2410.05656v1) | 2024-10-10 | 按动作粒度比较直接决策与只产生反馈信号，改变部署职责。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 证据限文中具体模型、边界或角色 |
| [Dense 与 MoE 的 batch、token 和损失工作点](https://arxiv.org/html/2410.05661v1) | 2024-10-10 | 相同模型容量或计算预算下，两类模型最优数据和 batch 拟合不同。 2 + 2 + 3 = 7 | 深入完成 | 仅报告 · 证据限文中具体模型、边界或角色 |
| [文本图像遗忘的多个评价人群](https://arxiv.org/html/2410.05664v1) | 2024-10-10 | 目标概念是否削弱与其邻域、应保留概念和常规生成质量分开。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 证据限文中具体模型、边界或角色 |
| [T2V-Turbo-v2：分开训练数据、运动条件和一致性监督](https://arxiv.org/html/2410.05677v1) | 2024-10-10 | 学生的快速生成可采用带运动条件的教师路径，不把采样导引与数据混合作同一因素。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 证据限文中具体模型、边界或角色 |
| [Core Tokensets：输入不完整需要专门训练](https://arxiv.org/html/2410.05800v1) | 2024-10-10 | 先挑 token 训练不总是可复用的方法，随机置零和模型适配影响覆盖。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 证据限文中具体模型、边界或角色 |
| [EMMA：Mamba 图文状态补多尺度视觉对齐](https://arxiv.org/html/2410.05938v1) | 2024-10-10 | 通过专门输出头处理多尺度视觉特征和像素对应，不由纯文本一致性替代。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 证据限文中具体模型、边界或角色 |
| [主动选题测评置信范围](https://arxiv.org/html/2410.05952v1) | 2024-10-10 | 测度预算有限时，用读取的前序评测数据选择下一批题估总体分。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 证据限文中具体模型、边界或角色 |
| [长上下文 RAG：文档找到了也可能答错](https://arxiv.org/html/2410.05983v1) | 2024-10-10 | 单独统计检索召回和模型吸收多条证据的能力。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 证据限文中具体模型、边界或角色 |
| [QERA：激活统计加权量化误差的低秩修正](https://arxiv.org/html/2410.06040v1) | 2024-10-10 | 补偿方向应参考输入实际分布，矩阵权重量化误差大小本身不决定输出差。 2 + 2 + 3 = 7 | 深入完成 | 仅报告 · 证据限文中具体模型、边界或角色 |
| [TOWER：把复杂指令评价的权重选择显式化](https://arxiv.org/html/2410.06089v1) | 2024-10-10 | 分层条款比简单平均更能追查哪里被违反，权重应独立与人工对比。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 证据限文中具体模型、边界或角色 |
| [受控上下文探索：先验外推和实际探索预算](https://arxiv.org/html/2410.06238v1) | 2024-10-10 | 相同输入下，评价明确的探索动作与由历史反馈形成的利用决策。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 证据限文中具体模型、边界或角色 |
| [骨干与优化器共同影响视觉表示](https://arxiv.org/html/2410.06373v1) | 2024-10-10 | 比较同一骨干换优化后结果，避免把优化器贡献都归给模型结构。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 证据限文中具体模型、边界或角色 |
| [Rotation trick：量化 VQ 的反传使用方向信息](https://arxiv.org/html/2410.06424v1) | 2024-10-10 | 梯度从量化后的解码侧传回编码器输出时，可用该点与选定码向量的角度和尺度变换。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 证据限文中具体模型、边界或角色 |
| [DeCRIM：多约束评论和修订的分工](https://arxiv.org/html/2410.06458v1) | 2024-10-10 | 按条件拆开评论可发现最终答案中少数漏满足要求。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 证据限文中具体模型、边界或角色 |
| [TorchTitan：训练并行、恢复状态和可复现基准](https://arxiv.org/html/2410.06511v1) | 2024-10-10 | 把原生 FSDP/TP/PP 组合与可验收目标训练路径落在同一参考实现。 2 + 2 + 3 = 7 | 深入完成 | 仅报告 · 证据限文中具体模型、边界或角色 |
| [KOR-Bench：要求显式新规则的推理对照](https://arxiv.org/html/2410.06526v1) | 2024-10-10 | 将问题规则放入输入来缩窄预训练记忆对判断的干扰。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 证据限文中具体模型、边界或角色 |
| [扩散适配：先拆任务微调，再选择合并](https://arxiv.org/html/2410.06664v1) | 2024-10-10 | 少量域适配中，原模型知识、一致性目标和个别表示损伤可以分开处理。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 证据限文中具体模型、边界或角色 |
| [混合精度比例需要按算子族标定](https://arxiv.org/html/2410.06722v1) | 2024-10-10 | 固定量化权重/激活预算时，用实际层／matmul 量化比例解释 PPL 曲线。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 证据限文中具体模型、边界或角色 |
| [SWIFT：跳层起草与全层验证](https://arxiv.org/html/2410.06916v1) | 2024-10-10 | 目标模型自身的跳层起草可避免持第二套模型权重，但需要保证验证身份。 2 + 2 + 3 = 7 | 深入完成 | 已有覆盖 `INFER-SPECULATIVE-DECODING` [Ch48](../../../../books/part-05-inference-system/48-speculative-decoding.md) · 同一模型的训练与推理角色分离 |
| [REPA：给扩散的内部表示加冻结视觉教师](https://arxiv.org/html/2410.06940v1) | 2024-10-10 | 用映射后的中间 token 对齐干净图像的冻结自监督表征，让生成目标更早取得语义结构。 3 + 2 + 2 = 7 | 深入完成 | 整合 `MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md) · 首版选早层对齐训练，仅此一段 |
| [ReIFE：对比 instruction-following 的方法与评分器](https://arxiv.org/html/2410.07069v1) | 2024-10-10 | 同题的人工协议、推理模板和具体评委模型分别选择，避免把 judge 当固定金标。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 证据限文中具体模型、边界或角色 |
| [Retrieval-Augmented Decision Transformer：回放经验筛选与当前状态](https://arxiv.org/html/2410.07071v1) | 2024-10-10 | 先召回相似轨迹，再用已知任务身份／回报上下文辅助选取少量读取。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 证据限文中具体模型、边界或角色 |
| [MLE-bench：把普通 ML 任务的过程预算和实测提交分开](https://arxiv.org/html/2410.07095v1) | 2024-10-10 | 75 个冻结竞赛式 ML 任务用本地 grader 判定输出，并和历史人群阈值比较。 2 + 2 + 3 = 7 | 深入完成 | 仅报告 · 证据限文中具体模型、边界或角色 |
| [VHELM：在统一 VLM 评价框架保持不同能力轴](https://arxiv.org/html/2410.07112v1) | 2024-10-10 | 将新模型多维评价和不同 benchmark 的口径保持可追踪。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 证据限文中具体模型、边界或角色 |
| [Stuffed Mamba：用状态容量压力测检索](https://arxiv.org/html/2410.07145v1) | 2024-10-10 | 有限递归状态量改变能恢复的输入，而不是只看长上下文长度或平均损失。 2 + 2 + 3 = 7 | 深入完成 | 仅报告 · 证据限文中具体模型、边界或角色 |
| [Embodied Agent Interface：按能力阶段核目标与动作](https://arxiv.org/html/2410.07166v1) | 2024-10-10 | 抓住状态、目标、计划和实际动作执行的不同错误，不能只给末端成功率。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 证据限文中具体模型、边界或角色 |
| [Glider：任务与局部 token 两级专家选择](https://arxiv.org/html/2410.07172v1) | 2024-10-10 | 任务全局指令给专家先验、局部输入改变路由。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 证据限文中具体模型、边界或角色 |
| [CogVideoX v2：渐进训练配置与图像条件](https://arxiv.org/pdf/2408.06072v2) | 2024-10-10 | 为先前 Video DiT 实现补入可比较的阶段配方和图像条件训练。 重要修订，不重复评分 | 深入完成 | 仅报告 · 证据限文中具体模型、边界或角色 |
| [BRAVO v2：修正语义分割信心与域外评价表](https://arxiv.org/html/2409.15107v2) | 2024-10-10 | 同一挑战的语义正确性和置信筛分需要以各自已纠正指标解读。 重要修订，不重复评分 | 深入完成 | 仅报告 · 证据限文中具体模型、边界或角色 |
| [千帆对 ERNIE-Tiny-128K-0929 的调优入口](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj) | 2024-10-10 | SFT、KTO、DPO 服务将该长输入版本加入可选基座。 1 + 2 + 1 = 4 | 已关闭 | 仅报告 · 证据限文中具体模型、边界或角色 |
| [ReFeR v2：评议流程的分支与视觉评价差异](https://arxiv.org/html/2407.12877v2) | 2024-10-10 | 将已有分层评议拆成生成不同数量回复的 Turbo 与 Lite，并增加视觉对照。 重要修订，不重复评分 | 深入完成 | 仅报告 · 采用范围限已核配置和角色 |
| [子网抽样的预算比例与实际模型形状](https://arxiv.org/html/2410.06479v1) | 2024-10-10 | 在超网训练中按参数网格分配采样，避免组合均匀却在容量上集中。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 · 采用范围限已核配置和角色 |
| [视觉读出与生成判断的诊断](https://arxiv.org/html/2410.06795v1) | 2024-10-10 | 对同一视觉输入分开核检测器、模型视觉编码与生成的标签判断。 2 + 2 + 2 = 6 | 深入完成 | 仅报告 · 采用范围限已核配置和角色 |
| [Falcon Mamba 7B：全序列状态模型的训练披露](https://arxiv.org/html/2410.05355v1) | 2024-10-10 | 作者技术报告增补稳定性和分阶段训练细节。 重要修订，不重复评分 | 深入完成 | 仅报告 · 采用范围限已核配置和角色 |

## 4. 证据与知识整合

### [HiRT：慢语义条件与快控制步](https://arxiv.org/html/2410.05273v1)

§§3.2–3.3/Fig.2 将由指令与抽样场景产生的 latent 缓存，同当前控制步的视觉及本体观测分开。§4 的普通机械操纵对照同时依赖触发频率、设备与动作空间。缓冲条件陈旧时仍需检查真实时间和场景变化，不能由异步缩短延迟推断安全。 [New #1 原榜](https://web.archive.org/web/20241010072207id_/https://arxiv.org/list/cs/new#item1)

### [CaLMFlow：用已走轨迹近似流积分](https://arxiv.org/html/2410.05292v1)

§3.1–3.3 把 ODE 轨迹写作 Volterra 积分近似，因果模型读先前状态序列；连续值通过变分表示进入序列预算。§5.1.1/Table 1 是受控高维分布配对及有限步，比较 Wasserstein/MMD 的统计，不构成任意自然内容更好或墙钟更短。 [New #9 原榜](https://web.archive.org/web/20241010072207id_/https://arxiv.org/list/cs/new#item9)

### [PalmBench：端侧质量和设备时间分账](https://arxiv.org/html/2410.05315v1)

§3.1–3.5/Tables 1–2 和 §4 分开不同移动平台、模型/量化方式、受测评价与执行条件。部分组合运行环境不同，不能把跨硬件 speed 差全部归给权重精度，task accuracy 与首 token 时间也不互代。对用户手机未实测。 [New #23 原榜](https://web.archive.org/web/20241010072207id_/https://arxiv.org/list/cs/new#item23)

### [ToCa：去噪中按 token 决定刷新](https://arxiv.org/html/2410.05317v1)

§§3.3–3.5/Fig.2–3 以 attention 影响、空间及历史复用等信号估刷新优先级。跨步和跨层误差会扩散，局部 token 不达成完整网络一步的高保真。§4 对不同模型、分辨率与采样设置有限；额外评分和更新索引也计时。 [New #24 原榜](https://web.archive.org/web/20241010072207id_/https://arxiv.org/list/cs/new#item24)

### [协同验证：以文本和程序分支给推理候选反馈](https://arxiv.org/html/2410.05318v1)

§§2–3/Table 1/Figs.2–3 比较文本推理和可执行普通数学解法，训练 verifier 和测试时选解分开。指定验证器、更多推理与程序执行预算都影响结果；MATH 的局部胜率不代表任意编程、证明或流程的正确性。 [New #25 原榜](https://web.archive.org/web/20241010072207id_/https://arxiv.org/list/cs/new#item25)

### [Noise Crystallization：图像扩散生成视频时控制跨帧噪声相关](https://arxiv.org/html/2410.05322v1)

§§3–4 把提示与同源噪声的可解释相关分开，跨帧变动在噪声构造阶段进入。效果依受测原始图像模型、提示与运动设计，现有视频对照不证明任意复杂运动守恒或无限时间一致。 [New #26 原榜](https://web.archive.org/web/20241010072207id_/https://arxiv.org/list/cs/new#item26)

### [早退分配：设备间分簇与执行出口分开](https://arxiv.org/html/2410.05338v1)

方法与实验的 early-exit 阈值、分簇和链路容量共同约束延迟与预测分数。当前结果限作者的设备和负载，不把某一阈值同时当普遍最优准确率或真实网络 SLO。 [New #35 原榜](https://web.archive.org/web/20241010072207id_/https://arxiv.org/list/cs/new#item35)

### [Model-GLUE：合并共享知识与运行时模型混合可分别搜索](https://arxiv.org/html/2410.05357v1)

§§3.2–3.3/Figs.2–3 的模型合并、搜索和混合分别依模型可组合性与题域。作者在指定公开模型及评估人口复用 baseline；更多候选与专家状态、搜索本身都耗费预算，不认为模型权重能任意相加。 [New #50 原榜](https://web.archive.org/web/20241010072207id_/https://arxiv.org/list/cs/new#item50)

### [ICRL：把反馈信息与探索策略分开](https://arxiv.org/html/2410.05362v1)

§§3–4/Fig.2 比较不探索、探索及近似并保 held-out 测试，与有监督上下文标签的性能分开。输入格式、任务成立的反馈和历史窗口决定可用信号，不能由固定 benchmark 累积 regret 推任意在线学习。 [New #54 原榜](https://web.archive.org/web/20241010072207id_/https://arxiv.org/list/cs/new#item54)

### [PhyGenBench：视觉合意与物理线索分别验](https://arxiv.org/html/2410.05363v1)

§§3–4/Fig.2 先给要出现的现象再逐层提问时序/局部细节，指定生成器的原视频由多模态 evaluator 核对。人类一致与条件匹配不证可计算状态转移，不用作真实世界动力学。 [New #55 原榜](https://web.archive.org/web/20241010072207id_/https://arxiv.org/list/cs/new#item55)

### [D-MPC：用扩散模型分开动作建议和状态预测](https://arxiv.org/html/2410.05364v1)

§§3.1–3.4 的 learned dynamics/多步 action proposal 工作在滚动 MPC，更新观测再求下一步。§4 在离线数据训练后用基准环境在线滚动控制，Table 2 同时受任务和数据分布约束，不能从离线奖励、预测误差或模拟成功给真实硬件安全。DeepMind 10-09 页面仅摘要角色，同族实原文在本日。 [New #56 原榜](https://web.archive.org/web/20241010072207id_/https://arxiv.org/list/cs/new#item56)

### [DIFO：状态转移判别与策略学习分工](https://arxiv.org/html/2410.05429v1)

§§4.1–4.3 用条件扩散拟合专家的状态→后续状态分布，以专家/agent 条件下的去噪差训练判别，向单独策略提供奖励。§5 的仿真区分示教规模、状态预测差和在线回报；没有对专家的隐含动作直接重新标注或恢复。台架结果不授真实环境的执行可靠性。 [New #71 原榜](https://web.archive.org/web/20241010072207id_/https://arxiv.org/list/cs/new#item71)

### [LEAP：可看额外环境信息的训练教师](https://arxiv.org/html/2410.05434v1)

§§3.1–3.3 与 §4/Table 1 以 ALFWorld 部分观察及环境状态可见性为条件。更复杂的训练数据来源、推断动作与运行成本须分别报告，局部模拟收益不足以授未观察事实或任意代理权限。 [New #76 原榜](https://web.archive.org/web/20241010072207id_/https://arxiv.org/list/cs/new#item76)

### [稀疏依赖任务中的 CoT 监督样本效率](https://arxiv.org/html/2410.05459v1)

§§3.2–3.3 比较受特定 Transformer、端到端监督及链式标签可见的模型条件，指数与多项式差异是该构造的样本复杂度结果。§4 的合成条件不是自然语言 universal CoT 规律。 [New #94 原榜](https://web.archive.org/web/20241010072207id_/https://arxiv.org/list/cs/new#item94)

### [LevAttention：将高权重注意力化为带误差限的候选集合](https://arxiv.org/html/2410.05462v1)

§§3–4 规定响应函数、查询和 relevant keys 的模型，给定映射维度，Softmax 近似还需有限维性质；后续 planted streaming/memory 分析另有假设。Table 1 的受测 ViT 注意力替换不能证明通用 Q/K 常见形状或所有 Softmax 行可无损做此化简。 [New #96 原榜](https://web.archive.org/web/20241010072207id_/https://arxiv.org/list/cs/new#item96)

### [渐进蒸馏的隐式课程](https://arxiv.org/html/2410.05464v1)

§3 的稀疏 parity 提供低度结构和标签条件，§4 比较合成文法及自然文本有限任务。中间教师、数据重排序和受学生容量限制的蒸馏分别计，不能授任何模型的永久分阶段最优顺序。 [New #97 原榜](https://web.archive.org/web/20241010072207id_/https://arxiv.org/list/cs/new#item97)

### [R-Bench：自然扰动下成对测多模态稳定性](https://arxiv.org/html/2410.05474v1)

§§3.1–3.3 和 §4 的 reference/distorted 定义限定采样、失真与回答规则，Table 1 说明与既有 robustness 测试的数据来源差异。局部脆弱性不等所有真实环境，也不能认证任意任务可迁。 [New #103 原榜](https://web.archive.org/web/20241010072207id_/https://arxiv.org/list/cs/new#item103)

### [可变阶 Markov 的上下文学习](https://arxiv.org/html/2410.05493v1)

§§3.1–3.2 与 §4/Fig.2 把神经序列模型和 Context Tree Weighting 在不同生成树先验下比较。题设分布、序列长度及真值可知性使预测误差可解释；不推出普通文本有相同模型或自然出现无限记忆。 [New #113 原榜](https://web.archive.org/web/20241010072207id_/https://arxiv.org/list/cs/new#item113)

### [自解释评审：把理由与评分训练条件配对](https://arxiv.org/html/2410.05495v1)

§§3.1–3.3、§4/Table 1 等比较 judge 数据与 rationale 学习的不同设定。自动合成理由可以提高局部评分一致性，仍共享教师/表述偏差，不能把理由读得通当成真正溯因或事实。 [New #115 原榜](https://web.archive.org/web/20241010072207id_/https://arxiv.org/list/cs/new#item115)

### [张量图的等价扩展与提取搜索](https://arxiv.org/html/2410.05534v1)

等价饱和规则限定可以互换的表达式，搜索在候选图的代价估计下比较实际图。有限卷积或矩阵实验把编译搜寻与执行分开，原搜索最优性未推出任意形状、精度或生产模型的加速。 [New #130 原榜](https://web.archive.org/web/20241010072207id_/https://arxiv.org/list/cs/new#item130)

### [有限预算的元推理](https://arxiv.org/html/2410.05563v1)

Table 1 与 Tables 4–5 的模型、任务和平均置信区间说明受控预算分配。平均质量相近并不认证每题采用合适计算，token 长度和延迟也对应不同对象。 [New #145 原榜](https://web.archive.org/web/20241010072207id_/https://arxiv.org/list/cs/new#item145)

### [持续预训练：区分源域距离、适配和下游覆盖](https://arxiv.org/html/2410.05581v1)

Fig.2 按 OpenWebText 与 M2D2 子域计算 MMD/FD，后续实验比较同一适配设置的域内外结果。分布距离是代理，仍要匹配训练预算并独立测下游。前后 loss 不等目标域能力或免遗忘。 [New #157 原榜](https://web.archive.org/web/20241010072207id_/https://arxiv.org/list/cs/new#item157)

### [ParallelSpec：单次起草并行提出多个 token](https://arxiv.org/html/2410.05589v1)

Fig.2 和方法章节比较自回归与 parallel drafter 训练，接受仍由目标模型按声明的验证协议决定。教师训练、接受前缀、丢弃 work 与端到端延迟分别核验，固定实验的速度不能移到别的 tokenizer、批量和目标模型。 [New #163 原榜](https://web.archive.org/web/20241010072207id_/https://arxiv.org/list/cs/new#item163)

### [多任务上下文示例可同时保留到同一提示里](https://arxiv.org/html/2410.05603v1)

Fig.2 每类样本在人为采样的提示组合下读取正确输出概率；这些分布用于区分熟悉任务和提示构造，不等独立训练参数，也不证明任意组合与多个单任务调用等价。 [New #171 原榜](https://web.archive.org/web/20241010072207id_/https://arxiv.org/list/cs/new#item171)

### [移学习前选择 checkpoint 的近似准则](https://arxiv.org/html/2410.05612v1)

Fig.2 的 WBIC 与固定下游任务的全样本、少样本迁移分别对照。前者的估计、训练分布和 checkpoint 人口会共同影响相关性，不能当普遍因果或替代目标域回归。 [New #175 原榜](https://web.archive.org/web/20241010072207id_/https://arxiv.org/list/cs/new#item175)

### [Vector-ICL：冻结编码与解码模型后训练连接](https://arxiv.org/html/2410.05629v1)

Fig.2 方法把 encoder/decoder 与可训 projector 分开，输入压缩、对齐和通信由不同工件持有。短例迁移实验验证受测表征和任务，不证明任意向量原义、位置信息或上下文长度可无损恢复。 [New #183 原榜](https://web.archive.org/web/20241010072207id_/https://arxiv.org/list/cs/new#item183)

### [DecorateLM：把质量评分、标签和文本编辑分开](https://arxiv.org/html/2410.05639v1)

Fig.2 用评分相关比较局部 rating，后续数据处理的评测受来源文字和教师任务限制。评分一致、标签可靠及改写保存事实是不同义务，语料和训练成本也要分开。 [New #187 原榜](https://web.archive.org/web/20241010072207id_/https://arxiv.org/list/cs/new#item187)

### [TRACE：时间、分数和描述有不同输出路径](https://arxiv.org/html/2410.05643v1)

§§3.2.1–3.2.3/Fig.3 的同一因果序列交错时间、文本及分数 token，时序与分数先各自编码，生成时再按同步标记切换相应解码头。对齐和评分表限数据采样、问句及一组模型，不能证明任意视频所有事件的真实边界或跨帧率校准。 [New #190 原榜](https://web.archive.org/web/20241010072207id_/https://arxiv.org/list/cs/new#item190)

### [持续学习中的 Attention Sink 观测](https://arxiv.org/html/2410.05648v1)

Fig.2 比较 MNLI／SST 中累积 outer degrees 与 attention deviation，连续训练目标与数据次序不能由相关性消除。保只在受测模型中的表示诊断，不推广成一切遗忘原因。 [New #195 原榜](https://web.archive.org/web/20241010072207id_/https://arxiv.org/list/cs/new#item195)

### [视频插帧的双向扩散求解](https://arxiv.org/html/2410.05651v1)

Fig.2 和后续评价在普通插帧的固定分辨率、观测端点、数据上比较。多轮扩散、视觉和高帧率一致性不同，不能从单对帧观感推任意视频运动。 [New #197 原榜](https://web.archive.org/web/20241010072207id_/https://arxiv.org/list/cs/new#item197)

### [LLM 作为 actor 和作为奖励反馈的分工](https://arxiv.org/html/2410.05656v1)

Fig.2 和任务控制将粗细动作与 zero-shot、多次反馈分开；受控环境中好的奖励信号不代动作合法或安全。版本、表达与训练策略一同影响结果，只采用普通良性任务。 [New #200 原榜](https://web.archive.org/web/20241010072207id_/https://arxiv.org/list/cs/new#item200)

### [Dense 与 MoE 的 batch、token 和损失工作点](https://arxiv.org/html/2410.05661v1)

Fig.2 把 batch 与 token 分开估损失曲面，其它明确规模对照依所用专家配置、激活量和训练预算。经验拟合只能用于受测族和配置，不把活跃参数直接当 MoE 端到端时间。 [New #202 原榜](https://web.archive.org/web/20241010072207id_/https://arxiv.org/list/cs/new#item202)

### [文本图像遗忘的多个评价人群](https://arxiv.org/html/2410.05664v1)

Table 1 和受控非敏感集合的定性／定量条件显示路径之间的指标差。只采用独立评价和良性概念人口；不记规避细节，也不授权对任意方式均删去训练信息。 [New #205 原榜](https://web.archive.org/web/20241010072207id_/https://arxiv.org/list/cs/new#item205)

### [T2V-Turbo-v2：分开训练数据、运动条件和一致性监督](https://arxiv.org/html/2410.05677v1)

Fig.2 与作者训练消融把 PF-ODE、运动先验、CFG 及条件组合分开。只采用本次精确论文的训练消融；[原作者代码](https://github.com/Ji4chenLi/t2v-turbo/commit/80cb2ec9dbc073ccf2c66c080e81fac7effdb94b)已由同期 README 标 10-09 公开。只支持受测视频及 reward 设置，节省步数与真实推理延迟和开放场景质量不可互换。 [New #213 原榜](https://web.archive.org/web/20241010072207id_/https://arxiv.org/list/cs/new#item213)

### [Core Tokensets：输入不完整需要专门训练](https://arxiv.org/html/2410.05800v1)

Fig.2 展示指定 ViT-B/16 小号 ImageNet 任务在 partial inputs 下的质量退步，后续方法在同训练环节补缓解。计算、样本选择、回归及训练控制需分别核，不能把随机稀疏泛化成无损省算。 [New #278 原榜](https://web.archive.org/web/20241010072207id_/https://arxiv.org/list/cs/new#item278)

### [EMMA：Mamba 图文状态补多尺度视觉对齐](https://arxiv.org/html/2410.05938v1)

Fig.2 与受测模型对照把中间视觉层融合、cross-attention、像素监督及语言输出分开。多模态任务的损失与资源压力需专门验，不能从测得分割提升推通用图文质量。 [New #340 原榜](https://web.archive.org/web/20241010072207id_/https://arxiv.org/list/cs/new#item340)

### [主动选题测评置信范围](https://arxiv.org/html/2410.05952v1)

Table 1 比较主动策略与 TinyBenchmarks、IRT 预测和受测模型人群。观察过的题、人群与评分误差决定适用范围，省题不保证换分布或新模型方差可控。 [New #346 原榜](https://web.archive.org/web/20241010072207id_/https://arxiv.org/list/cs/new#item346)

### [长上下文 RAG：文档找到了也可能答错](https://arxiv.org/html/2410.05983v1)

Fig.2 的 Gemma-2-9B/e5/BM25 对照把召回、precision 与 answers 分开，较长输入天然有干扰。此结果支持分阶段核查，不说明特定检索器在所有题和版本均最优。 [New #359 原榜](https://web.archive.org/web/20241010072207id_/https://arxiv.org/list/cs/new#item359)

### [QERA：激活统计加权量化误差的低秩修正](https://arxiv.org/html/2410.06040v1)

解析优化按输入二阶量改误差矩阵，后续用两套模型和有量化适配／无适配设置比对。有限低秩、校准域和权重布局的结果不能推出真实采样恒等或加速，代价包括校准与触发时矩阵计算。 [New #387 原榜](https://web.archive.org/web/20241010072207id_/https://arxiv.org/list/cs/new#item387)

### [TOWER：把复杂指令评价的权重选择显式化](https://arxiv.org/html/2410.06089v1)

Table 1 在受测人类排序上比较 LLM tree weighting、DRFR 与人之间一致性。绝对分、顶级错误优先级和未列条件仍有差，并非完整规范或任意评委可靠。 [New #413 原榜](https://web.archive.org/web/20241010072207id_/https://arxiv.org/list/cs/new#item413)

### [受控上下文探索：先验外推和实际探索预算](https://arxiv.org/html/2410.06238v1)

Fig.2 用文本表示 multi-armed/contextual bandit，作者保存 regret 与预算。受控环境不等现实行动资格，奖励噪声和提示分布的变化会失效。 [New #477 原榜](https://web.archive.org/web/20241010072207id_/https://arxiv.org/list/cs/new#item477)

### [骨干与优化器共同影响视觉表示](https://arxiv.org/html/2410.06373v1)

Fig.2 按学习率调整和梯度估计分组件，实验报告几个受测 backbone 的表示质量和实际训练条件。优化器可展开配置轴不意味着所有数据下一致，额外状态和训练成本仍计。 [New #544 原榜](https://web.archive.org/web/20241010072207id_/https://arxiv.org/list/cs/new#item544)

### [Rotation trick：量化 VQ 的反传使用方向信息](https://arxiv.org/html/2410.06424v1)

Fig.2 的可视化和后续比较绑定若干 codebook、encoder 及训练集。方向保持为目标函数局部替代，不等确切离散选择的导数；解码保真、利用率和生成各自核验。 [New #567 原榜](https://web.archive.org/web/20241010072207id_/https://arxiv.org/list/cs/new#item567)

### [DeCRIM：多约束评论和修订的分工](https://arxiv.org/html/2410.06458v1)

Table 1 的负例与后续对照分解、critic 和 refinement 的不同贡献。执行更多 token、使用不同评委及约束含义会改变结果，不能从局部约束组合采通用遵循保证。 [New #585 原榜](https://web.archive.org/web/20241010072207id_/https://arxiv.org/list/cs/new#item585)

### [TorchTitan：训练并行、恢复状态和可复现基准](https://arxiv.org/html/2410.06511v1)

Table 1 是 Llama 3.1 8B、8 GPUs、mixed precision、local 2/global 16，activation checkpoint 设定另计。其它多维组合与单轴不得混算；早期 README 或框架特性不重复，限本 exact 作者系统评估。 [New #617 原榜](https://web.archive.org/web/20241010072207id_/https://arxiv.org/list/cs/new#item617)

### [KOR-Bench：要求显式新规则的推理对照](https://arxiv.org/html/2410.06526v1)

Fig.2、§§3–4 以普通逻辑、操作、谜题和反事实等受控类别固定数据与核验。规则可组合不等排除污染或将榜单解读为一般推理。Seed 的前日索引无公开正文证；本日原榜可证精确论文角色。 [New #629 原榜](https://web.archive.org/web/20241010072207id_/https://arxiv.org/list/cs/new#item629)

### [扩散适配：先拆任务微调，再选择合并](https://arxiv.org/html/2410.06664v1)

Fig.2 的原/后模型在已取 timestep 的蒸馏约束与后续合并不同。有限任务和局部恢复不能表示任意新域与旧域都无退化，追加训练和合并本身占费。 [New #690 原榜](https://web.archive.org/web/20241010072207id_/https://arxiv.org/list/cs/new#item690)

### [混合精度比例需要按算子族标定](https://arxiv.org/html/2410.06722v1)

Fig.2 的 SlimPajama 结果及后续不同设置对照说明容量与低位比例可互相制约；PPL、真实激活范围、速度/硬件内核、模型功能保留都需分验，不从拟合公式推任何设备性能。 [New #723 原榜](https://web.archive.org/web/20241010072207id_/https://arxiv.org/list/cs/new#item723)

### [SWIFT：跳层起草与全层验证](https://arxiv.org/html/2410.06916v1)

Table 1 分支持的验证/采样方式与额外权重或数据，正文区分跳层选择、候选 token 和 exact target 再验。层图和活动 KV 的额外成本、接受率和实际延迟均应在原配置分账。 [New #806 原榜](https://web.archive.org/web/20241010072207id_/https://arxiv.org/list/cs/new#item806)

### [REPA：给扩散的内部表示加冻结视觉教师](https://arxiv.org/html/2410.06940v1)

Fig.2 比较原 SiT 与 DINOv2 的表示差，方法只在训练增加 projection 和 clean-image target；§4 限 ImageNet/SiT／DiT 工作点。选择早层、对齐系数、额外编码和视觉语义与像素细节的取舍需验证，不从 FID 或训练步节省推生产延迟。 [New #812 原榜](https://web.archive.org/web/20241010072207id_/https://arxiv.org/list/cs/new#item812)

### [ReIFE：对比 instruction-following 的方法与评分器](https://arxiv.org/html/2410.07069v1)

Table 1 的数据集差异与后续 crossed factors 原评估共同保留，局部宏平均会掩盖少数题型或配置反退。评委预算、提示、样本分布和真正人工判断分别计。 [New #871 原榜](https://web.archive.org/web/20241010072207id_/https://arxiv.org/list/cs/new#item871)

### [Retrieval-Augmented Decision Transformer：回放经验筛选与当前状态](https://arxiv.org/html/2410.07071v1)

Fig.2 与作者受控任务检查相似度、utility 和额外读取通路。经验可重复利用条件于任务身份，不能证明未知任务下过去高回报动作可直接执行或真环境状态一致。 [New #872 原榜](https://web.archive.org/web/20241010072207id_/https://arxiv.org/list/cs/new#item872)

### [MLE-bench：把普通 ML 任务的过程预算和实测提交分开](https://arxiv.org/html/2410.07095v1)

[作者发布说明](https://openai.com/index/mle-bench/) 与 v1 §§2–4 报告在受限离线 Kaggle 设定，o1-preview+AIDE 达至少铜牌为 16.9%。部分切分不是原赛道、最终提交合法和评分不同，模型、脚手架、运行预算、训练数据污染和人工历史阈值都影响数字。仅采用普通工程任务与评价设计。 [New #883 原榜](https://web.archive.org/web/20241010072207id_/https://arxiv.org/list/cs/new#item883)

### [VHELM：在统一 VLM 评价框架保持不同能力轴](https://arxiv.org/html/2410.07112v1)

Table 1 与评估实现分开数据版本、输入变换和受测模型。安全部分只讨论独立量尺和人群，分数不证明模型已安全或任意图文答复可信。 [New #890 原榜](https://web.archive.org/web/20241010072207id_/https://arxiv.org/list/cs/new#item890)

### [Stuffed Mamba：用状态容量压力测检索](https://arxiv.org/html/2410.07145v1)

Fig.2 按负载与 Mamba-2 checkpoint 做 passkey，方法与实验对状态维度、训练和检查条件拆分。受控长程检索不等普通长文能力，增大状态依然要核内存、算力和部署差。 [New #916 原榜](https://web.archive.org/web/20241010072207id_/https://arxiv.org/list/cs/new#item916)

### [Embodied Agent Interface：按能力阶段核目标与动作](https://arxiv.org/html/2410.07166v1)

Fig.2 和作者模拟任务协议可以分别修改阶段输入和读出，保持设置和实测错误。评价限良性具身任务，不授真实设备安全或任意规划正确。 [New #932 原榜](https://web.archive.org/web/20241010072207id_/https://arxiv.org/list/cs/new#item932)

### [Glider：任务与局部 token 两级专家选择](https://arxiv.org/html/2410.07172v1)

Fig.2 比较 held-in、held-out 的专家选择和 oracle 标签。能力与符合标签可能方向不同，专家驻留、并行和在线 token 不均衡要实测。 [New #938 原榜](https://web.archive.org/web/20241010072207id_/https://arxiv.org/list/cs/new#item938)

### [CogVideoX v2：渐进训练配置与图像条件](https://arxiv.org/pdf/2408.06072v2)

[Replacement #1456 原榜](https://web.archive.org/web/20241010072207id_/https://arxiv.org/list/cs/new#item1456)、[前一 PDF](https://arxiv.org/pdf/2408.06072v1) 与 10-10 三语 README 的具名更新分别核对。v1 已有 3D VAE、拼接 text/video 后按模态调制以及分辨率课程，v2 Appendix A Tables 5–6 补列阶段 batch、采样帧率以及模型结构／精度。附录 D 把图像 VAE latent 与带噪视频在通道拼接，训练给图像条件加噪以应对视频首帧和真实图像的分布差。这是作者论文的训练说明，和此前 Diffusers 脚本实际是否把图像信号交给 VAE 是两件事。相同数据预算、训练运行及任意部署效果未复现。

### [BRAVO v2：修正语义分割信心与域外评价表](https://arxiv.org/html/2409.15107v2)

[组织方 v1](https://arxiv.org/html/2409.15107v1) 已有两类指标以及排名。v2 改 Tables 1、3、4、5、10，Table 4/5 让有效像素的 ECE／错误辨识与另列背景 OOD 的 FPR@95 分开。组织论文与 [选手 v2](https://arxiv.org/html/2409.17208v2) [#1520 同窗原榜](https://web.archive.org/web/20241010072207id_/https://arxiv.org/list/cs/new#item1520)的 ECE/FPR 纠正有同一结果来源，仅作一族评价纠错。较大 backbone 在某些 mIoU 更高但 OOD 检测也有退步，保持选择数据与模型、无普适置信保证。 [Replacement #1514 原榜](https://web.archive.org/web/20241010072207id_/https://arxiv.org/list/cs/new#item1514)

### [千帆对 ERNIE-Tiny-128K-0929 的调优入口](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj)

2024 年 10 月目标日的官方历史明确三种调优入口支持这个基座，逐条输入上限写 128K tokens。当天另一 API 文档说明调优列表/创建任务的基础模型字段。该版本名保留 0929 标签，并未提供模型预训练或长文本有效质量。平台输入上限、服务配额和实际训练运行分别验证。

### [ReFeR v2：评议流程的分支与视觉评价差异](https://arxiv.org/html/2407.12877v2)

v1 已有 peer、critic、area-chair 和 SummEval／TopicalChat。v2 §§2.3.1–2.3.2 追加 area chair 对多条生成回复综合与单条判断的分支，§4.2 AGIQA 新给图像组；Lite 在局部量尺落后 ImageReward/PickScore。原质效比较、复数生成调用和时间成本不能互相替代。 [原榜 #1434](https://web.archive.org/web/20241010072207id_/https://arxiv.org/list/cs/new#item1434)。

### [子网抽样的预算比例与实际模型形状](https://arxiv.org/html/2410.06479v1)

§§3.2/4.1–4.3/Fig.2 分别处理子网形状、规模分层抽样与重要性顺序。§§5.1–5.2/Table 1 只在受测 A100、batch 2、block 512 的实验比 Pareto 工作点及 2:4。搜索、微调与部署速度分开，不能外推不同内核或硬件。 [原榜 #600](https://web.archive.org/web/20241010072207id_/https://arxiv.org/list/cs/new#item600)。

### [视觉读出与生成判断的诊断](https://arxiv.org/html/2410.06795v1)

§2.2/Table 1 的 3,000 条 POPE 在固定 MiniGPT-v2 设置下有 308 条检测对而生成判断错、105 条反向差错。§3–4 的 PATCH 按作者监督把检测线索嵌入虚拟 token，同原骨干与数据对照。只支持读出限定的诊断和受测改进；不同检测器可共错，不能将全部虚假生成归因给语言部分。 [原榜 #751](https://web.archive.org/web/20241010072207id_/https://arxiv.org/list/cs/new#item751)。

### [Falcon Mamba 7B：全序列状态模型的训练披露](https://arxiv.org/html/2410.05355v1)

[8 月作者博文](https://huggingface.co/blog/falconmamba)已公布权重、当时训练量约数及 A10/H100 不同推理测量。v1 §§2/3.1/3.2.2 与 Fig.1 添 256 H100 上 DP＋ZeRO 的训练设置、WSD 热身与 batch 递增、阶段数据混合和稳定性观测。把这些配方保在对应模型与平台范围内，不能把 5.8T 与较早 ~5.5T 的表示差当成本窗重新发布权重。 [原榜 #48](https://web.archive.org/web/20241010072207id_/https://arxiv.org/list/cs/new#item48)。

## 5. 缺口与下一步

**本窗终态保留项。** OpenAI、Anthropic、Google Research、Meta FAIR、智谱、Seed、ERNIE 与 MiniMax 日档或未返页在 §2 精确隔离，恢复需绑定同期原目录、确定公开的技术原件或可读页。保留项不用于正面证据、Books 或无遗漏断言。混元整源与已停 OpenReview 继续停止。只有具名证据可得或停止解除才定点重开。

**具名版本边界。** Falcon Mamba 7B 的 8 月原博文已实际对读，与本日作者报告的训练差额分开。NeurIPS 另有同核 ESPACE 的原稿线索，无法确定更早公开时点及本次正文差额；暂只留日期身份，不作正证。N50 的剖分、合并和混合实证评阅只主张本日可核的精确 arXiv 角色，旧题录日期不认证更早完整正文。Seed 的 Reward-Augmented Data Enhances Direct Preference Alignment of LLMs 当前只得目录时间与 arXiv 身份引线，正文日期不由当日目录时代确定。具名内容只在获得同期公告、正式工件或更早可读原稿时定点重开。与当前日重复的 LayerKV v3 算法和主图同前窗，正文改 Fig.2 定位与解释，P99 已在本周较早原版本，不重复收。


## 6. 复核

复核者：`/root/week_acceptance`（非作者）

结论：通过

复算 14 个固定来源的入口和范围、原榜及两份后续同实体回放、1,692 唯一身份及 DataCite 页数。逐项核 64 个候选或关闭记录，其中 63 个有精确原榜版本，另 1 项核千帆官方产品史。对身份、会程、研究正文与早工件分角色审阅，特别对读 Falcon 8 月早文、T2V-Turbo-v2 早代码、TorchTitan 早系统文、D-MPC 原摘要和本窗论文。核 Llama 包上传与 BJT 日期、Seed 年筛终点及工程分支，补 ERNIE 实际默认分支。缺失的机构旧档、具名身份和已停来源留 §5。

覆盖了当前拟入选和议题反例，逐核已报告修订及定点关闭样本。排除侧抽查训练/推理系统、评价或检索、一般应用和受限安全四层，案例如 R1164/R1257/R1474/R1526、R1215/R1384/R1504、N4/N53/N73 与 N10/N40/N44/N710，仅记录安全条目的身份与范围。核到的两条评价修订实际分开或去重。复核发现的 ReFeR、子网抽样、视觉读出反例和 Falcon 训练披露已由原作者补入。改正 DIFO 的奖励输入和 VQ 反传方向，核准 CaLMFlow、ToCa、TRACE 的精确位置及限制。未将前后自然日、宽榜或机构历史目录作为逐条证据审阅队列。

Ch24 实际仅增加一段，位于既有辅助残差监督和 RouteREPA 的分支之间。/root/weekly_org 读取 exact §3.3/Eqs.8–9 与阶段实验，检查完整前后及阶段限制，独立写前和实际写后通过。工作树 SHA256 65dbf0b7edd1…→417f90149455…，暂存索引仍为 253632229bdf4856c88ab1f7a4a1d5e14f3795c6。本次复核再核原 §3.3、实际新增段、相邻原段和原暂存索引。格式 V3、Markdown 本地引用、工作区及暂存区空白检查通过。本窗没有可继续执行的工作。
