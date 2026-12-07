# Daily Research — 2025-02-27

**规范：** V3
**窗口：** 2025-02-26 ～ 2025-02-26
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-02T16:39:06+08:00

## 1. 结论

一个发布和两类约束变化值得分开看。DeepGEMM 初版将 Hopper 的细粒度 FP8、两级累加和 MoE token 布局做成算子接口；它不替服务端做量化、packing、路由通信，不能从核函数表推出端到端收益。Ethereal v2 补的是拓扑及故障条件下的对照，不是任意网络单路径可替包喷。AUP‑RLHF 则修改相邻关系：同一用户的多条比较放在一起计，不能用逐条随机响应的隐私保证代替人级保证。这个边界已写入 Ch31。

本窗 54 个独立材料家族：新材料或本日发布 51 项、重要修订 2 项、既有家族的明确新增评价 1 项。逐项做证据审阅，其中深入 15 项、标准 39 项；Books 实际整合 1 项、已有覆盖 18 项、仅报告 35 项。原始列表不等初筛队列，隔离的历史缺口不支持“无遗漏”。

## 2. 来源覆盖

入口、实际查询、停点与代表性排除见[原始发现记录](../_sources/daily-20250227/DISCOVERY.md)。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/) → [官方 RSS](https://openai.com/news/rss.xml) 的近窗日期，另比对 SWE-Lancer v3 变更。 | 已检查 | 北京 02-25 Deep research System Card / 02-27 GPT‑4.5 System Card 夹窗；SWE-Lancer v3 仅致谢。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research) 和 [Newsroom](https://www.anthropic.com/news?subjects=alignment) 定点，02-24 产品发布与 02-27 的记录相邻。 | 受阻 | 不能由当下目录恢复 02-26 可复查的连续 Research 切片。 |
| SRC-GOOGLE-AI | [DeepMind Publications p3](https://deepmind.google/research/publications/page/3/) 和 [Research Blog 02 月](https://research.google/blog/2025/02/) 主线日期与题名定点。 | 受阻 | Bandits 定点关闭；未恢复 Google Research 论文目录同日完整切片。指定暂停家族不访问。 |
| SRC-META-AI | [FAIR](https://ai.meta.com/research/) 与 [AI at Meta Blog p6](https://ai.meta.com/blog/?page=6) 可恢复日期边界 02-19／02-28；[SWE-RL](https://github.com/facebookresearch/swe-rl) 作者稿与早期工件定点。 | 受阻 | SWE-RL 已归并；不从 Blog 邻接推断全机构无其他本日论文。 |
| SRC-QWEN | [官方 Blog RSS](https://qwenlm.github.io/blog/index.xml) 近窗 [QwQ-Max-Preview](https://qwenlm.github.io/blog/qwq-max-preview/) 为北京时间 02-25 02:00:04；停于后续 Blog 条目。 | 已检查 | 02-25 的产品/权重相关事件不移窗。 |
| SRC-DEEPSEEK | [官方 News](https://www.deepseek.com/en/news/) 与 [Open-Source Week](https://github.com/deepseek-ai/open-infra-index#202502-open-source-week)，限 Day 3 及相邻日期。 | 已检查 | 同家族 DeepGEMM 记一次；Day 2 DeepEP 在 02-25，后续工件不回填。 |
| SRC-MOONSHOT | [Kimi Blog](https://platform.kimi.com/blog) 02-19 MoBA／03-03 Muon 夹窗，另定点 [Moonlight 作者工件](https://github.com/MoonshotAI/Moonlight/commits/master/?until=2025-02-26)。 | 已检查 | 后续对已公开 Moonlight 的目录或例行提交不等新的机制。 |
| SRC-TENCENT-HUNYUAN | 用户暂停整源、明确关联或不可隔离材料；未访问、检索或寻找镜像。 | 受阻 | 暂停范围不参与覆盖断言，待用户解除。 |
| SRC-ZAI | [官方 Research](https://www.zhipuai.cn/zh/research) 和 [发布说明](https://docs.z.ai/release-notes/new-released) 近窗定点；历史入口失败见发现记录。 | 受阻 | 首屏最早 2025-12 附近，未恢复 02-26 的官方研究日段。 |
| SRC-BYTEDANCE-SEED | [Papers](https://seed.bytedance.com/en/public_papers) → [type1 p60](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2025&count=20&page_token=60&order_desc=true) 和 type2 技术博客 p20，正文事件单独核。 | 已检查 | ID227 的 02-26 目录登记指向 2024 年已有 SeTok；不当首次公开。 |
| SRC-BAIDU-ERNIE | [技术博客](https://ernie.baidu.com/blog/zh/) 和现 Research／[ERNIE 仓](https://github.com/PaddlePaddle/ERNIE) 定点；已知 4.5 技术发布在 03 月。 | 受阻 | 旧博客迁移后当前页面和能定位的近年存档不足以复原本日技术目录。 |
| SRC-XIAOMI-MIMO | [MiMo](https://mimo.xiaomi.com/) 和 [作者仓](https://github.com/XiaomiMiMo/MiMo) 的早期实体创建字段为 2025-04-26。 | 不适用 | 检查源公开起点晚于本日；不外推小米其他团队。 |
| SRC-MINIMAX | [中](https://www.minimaxi.com/blog)／[英](https://www.minimax.io/blog) Blog、[Agent](https://agent.minimax.io/docs/techblog) 定点；[MiniMax‑01](https://www.minimax.io/news/minimax-01-series-2) 01-15 与 [Image‑01](https://www.minimax.io/news/image-01) 02-28。 | 受阻 | 两侧日期原件不等同可恢复的当日技术目录。 |
| SRC-ARXIV | [官方 cs/new 原始快照](https://web.archive.org/web/20250227001511id_/https://arxiv.org/list/cs/new)，本窗 New/Cross/Replacement 在 12 类中按题目、同义和焦点摘要补查，早稿与替换事件分责。 | 已检查 | 全页 862 项是原始列表规模，不是待逐项审阅；CLIP 早稿增量缺口另列。 |
| SRC-DEEPGEMM | 只核 Day 3 [首树](https://github.com/deepseek-ai/DeepGEMM/tree/a6d97a1c1b48a7a9d7994d0e155ee6f11d0a3f07) 及 [近首外部 issue](https://github.com/deepseek-ai/DeepGEMM/issues/1)，读初版接口和对照。 | 已检查 | 不读取当前版本/未来架构表来解释初版。 |
| SRC-OPENREVIEW | 仅定点核独立的 SeTok/CLIP 早稿，不扫会议名单；指定暂停条目未打开或镜像。 | 受阻 | Forum/Note 返回 challenge；只采用可核早稿片段和 arXiv 可核变化，见 §5。 |
| 表外：[Amazon Alexa+ 发布会](https://www.aboutamazon.com/news/devices/amazon-2025-devices-alexa-event-live-updates?p=alexa-connects-to-thousands-of-services-and-devices-to-take-action-for-customers) | 只核当晚公开技术主张与独立技术文的真实日期。 | 已检查 | 直播只有架构边界描述；技术文北京 02-27，不越日回填。 |
| 表外：[Ai2 olmOCR](https://allenai.org/blog/olmocr) | 对作者首发和 02-26 arXiv 同家族定点去重，不扫周度目录。 | 已检查 | 原首发 02-25；只保 02-26 arXiv v1 §5.3 的独立下游评价，不重计首发。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [DeepGEMM: a clean and efficient FP8 GEMM library](https://github.com/deepseek-ai/DeepGEMM/blob/a6d97a1c1b48a7a9d7994d0e155ee6f11d0a3f07/README.md) | 2025-02-26 | 把细粒度 FP8 scale、Hopper 两级累加和 MoE M 轴布局放在同一 JIT kernel 合同，区分 dense、contiguous、masked 三条入口。 2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`INFER-TENSORRT-LLM` [Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md#deepgemm-是专用分支不是-cublas-的线性替代) |
| [CoKV: Optimizing KV Cache Allocation via Cooperative Game](https://arxiv.org/html/2502.17501v1) | 2025-02-26 | 把固定 KV token 预算分给贡献不同的 heads，不让全层统一配额替代分配。 2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`INFER-KV-CACHE` [Ch45](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#从统一额度到随-workload-变化的保留预算) |
| [Recurrent Knowledge Identification and Fusion for Language Model Continual Learning](https://arxiv.org/html/2502.17510v1) | 2025-02-26 | 在顺序 LoRA 更新时反复重估参数重要度，并分开历史保留和任务共享更新。 2 + 1 + 2 = 5 | 标准完成 | 仅报告：具体序列、replay 资源与压缩权衡。 |
| [SAE-V: Interpreting Multimodal Models for Enhanced Alignment](https://arxiv.org/html/2502.17514v1) | 2025-02-26 | 按视觉／语言激活估计 SAE feature 的跨模态性，把表示探针变成对齐数据筛选信号。 2 + 2 + 2 = 6 | 标准完成 | 仅报告：特定 SAE 和模型的筛选验证。 |
| [Towards User-level Private Reinforcement Learning with Human Feedback](https://arxiv.org/html/2502.17515v1) | 2025-02-26 | 把相邻关系从一条标签改为同一用户的全部标签，并改用用户级梯度聚合与私有集中度检查。 2 + 2 + 3 = 7 | 深入完成 | 整合：`TRAIN-RLHF` [Ch31](../../../../books/part-04-training-system/31-rlhf.md#输入证据长背景与可更换的评分资产) |
| [Training a Generally Curious Agent](https://arxiv.org/html/2502.17543v1) | 2025-02-26 | 在交互任务上以轨迹偏好和任务课程训练利用反馈来探索，而不只拟合静态解答。 2 + 2 + 2 = 6 | 标准完成 | 仅报告：有限合成环境与固定基座。 |
| [How Do Large Language Monkeys Get Their Power (Laws)?](https://arxiv.org/html/2502.17578v1) | 2025-02-26 | 从逐题成功率分布推重复采样的聚合曲线，解释为什么同一单题关系不保证所有测试集为幂律。 2 + 2 + 3 = 7 | 深入完成 | 已有覆盖：`MODEL-SAMPLING` [Ch20](../../../../books/part-02-model/20-sampling.md#覆盖目标样本相关性与候选来源) |
| [Hallucination Detection in LLMs Using Spectral Features of Attention Maps](https://arxiv.org/html/2502.17598v1) | 2025-02-26 | 将 attention 矩阵变为图谱特征，再用监督 probe 检验错答信号。 2 + 1 + 2 = 5 | 标准完成 | 仅报告：内部探针与受测错答标签。 |
| [MEDA: Dynamic KV Cache Allocation for Efficient Multimodal Long-Context Inference](https://arxiv.org/html/2502.17599v1) | 2025-02-26 | 按跨模态注意力熵分配 layer KV 名额，再区分选中与合并策略。 2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`INFER-KV-CACHE` [Ch45](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#从统一额度到随-workload-变化的保留预算) |
| [PICASO: Permutation-Invariant Context Composition with State Space Models](https://arxiv.org/html/2502.17605v1) | 2025-02-26 | 对各检索块预存 SSM 状态和传播项，构造不受检索返回顺序扰动的组合。 2 + 2 + 3 = 7 | 深入完成 | 仅报告：排列聚合在既有模型上的时延/质量条件，不把它与现有 state-soup 或精确 replay 合并。 |
| [Synthetic Text Generation for Training Large Language Models via Gradient Matching](https://arxiv.org/html/2502.17607v1) | 2025-02-26 | 合成数据改为拟合目标监督梯度，并显式处理从连续嵌入投影回离散文本的损失。 2 + 2 + 3 = 7 | 深入完成 | 仅报告：小规模目标任务的梯度代理收敛与实证，不把必要假设升级为数据发布规范。 |
| [Evaluating the Effect of Retrieval Augmentation on Social Biases](https://arxiv.org/html/2502.17611v1) | 2025-02-26 | 固定生成器，换证据集合并分模糊／明示问题核偏差；低偏差基座不足以覆盖检索风险。 2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`AGENT-RAG` [Ch76](../../../../books/part-07-agent/76-rag.md#多语言证据要分开候选覆盖与语言偏向) |
| [Yes, Q-learning Helps Offline In-Context RL](https://arxiv.org/pdf/2502.17666v1) | 2025-02-26 | 固定离线交互数据时，引入值/奖励目标可能超过只模仿学习轨迹。 2 + 2 + 2 = 6 | 标准完成 | 仅报告：受控 offline ICRL 目标与经验组成的交互。 |
| [Knowledge Distillation with Training Wheels](https://arxiv.org/html/2502.17717v1) | 2025-02-26 | 训练学生学习何时委派，并显式设定调用教师比例，而不只把教师当固定监督源。 2 + 2 + 2 = 6 | 标准完成 | 仅报告：特定 teacher/student 对与委派协议。 |
| [Aligning Compound AI Systems via System-level DPO](https://arxiv.org/html/2502.17721v1) | 2025-02-26 | 把系统成对偏好落实到实际生成 trace 的 LLM 与扩散组件，而非把联合结果全归最后一段。 2 + 2 + 3 = 7 | 深入完成 | 已有覆盖：`TRAIN-DPO` [Ch34](../../../../books/part-04-training-system/34-dpo.md#从完整回答转向-token-或分段反馈) |
| [LLM Inference Acceleration via Efficient Operation Fusion](https://arxiv.org/html/2502.17728v1) | 2025-02-26 | 把 LayerNorm 和 Softmax 的子操作归并为核内读写，验证局部 launch/HBM 上限。 2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`INFER-TENSORRT-LLM` [Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md#execution-plan-必须联合逻辑稀疏tensor-lifetime-与硬件数据流) |
| [Your Language Model May Think Too Rigidly: Achieving Reasoning Consistency with Symmetry-Enhanced Training](https://arxiv.org/html/2502.17800v1) | 2025-02-26 | 用同一知识的表述/依赖顺序变体训练提取，区别于只增强答案推理链。 2 + 2 + 2 = 6 | 标准完成 | 仅报告：结构对称增广的合成对照。 |
| [A General Framework to Enhance Fine-tuning-based LLM Unlearning](https://arxiv.org/html/2502.17823v1) | 2025-02-26 | 在冻结基座的表示编辑中把目标判别与输出抑制分开，并单查误抑制。 2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`TRAIN-DATA` [Ch27](../../../../books/part-04-training-system/27-data.md#来源撤回之后unlearning-要对齐-counterfactual-optimizer-state) |
| [UniGS: Unified Language-Image-3D Pretraining with Gaussian Splatting](https://arxiv.org/html/2502.17860v1) | 2025-02-26 | 把优化过的 Gaussian 几何与外观载体对齐到共享 2D/语言空间，并分开测试点云输入。 2 + 2 + 2 = 6 | 标准完成 | 仅报告：对齐接口与指定 3D 表示/任务切片。 |
| [RankCoT: Refining Knowledge for Retrieval-Augmented Generation through Ranking Chain-of-Thoughts](https://arxiv.org/html/2502.17888v1) | 2025-02-26 | 把多篇检索候选和来源采样成证据整合轨迹，以有排序的训练替代无差别全文堆入。 2 + 2 + 2 = 6 | 标准完成 | 仅报告：作者 QA 设计下的中间证据加工。 |
| [Scaling LLM Pre-training with Vocabulary Curriculum](https://arxiv.org/html/2502.17910v1) | 2025-02-26 | 在训练阶段交替可预测块合并与 checkpoint 续训，而非设好全程词表再估计开销。 2 + 2 + 3 = 7 | 深入完成 | 已有覆盖：`MODEL-TOKENIZER` [Ch11](../../../../books/part-02-model/11-tokenizer.md#vocabulary-adaptation-是-tokenizer-与-checkpoint-的联合迁移) |
| [C-LoRA: Continual Low-Rank Adaptation for Pre-trained Models](https://arxiv.org/html/2502.17920v1) | 2025-02-26 | 共享低秩基底，用可学习的路由和正交约束分配顺序任务更新。 2 + 1 + 2 = 5 | 标准完成 | 仅报告：适配器设计示例与视觉增量边界。 |
| [Advantage-Guided Distillation for Preference Alignment in Small Language Models](https://arxiv.org/html/2502.17927v1) | 2025-02-26 | 蒸馏教师的相对偏好分布，不只拟合一条完成的教师文本。 2 + 2 + 2 = 6 | 标准完成 | 仅报告：受测教师与学生的分布级训练对照。 |
| [Language Models' Factuality Depends on the Language of Inquiry](https://arxiv.org/html/2502.17955v1) | 2025-02-26 | 在同事实跨语言测试中区分事实召回、跨语迁移及上下文反事实遵循。 2 + 2 + 2 = 6 | 标准完成 | 仅报告：给定事实簇和答案对齐方式的评估边界。 |
| [Unveiling the Key Factors for Distilling Chain-of-Thought Reasoning](https://arxiv.org/html/2502.18001v1) | 2025-02-26 | 比较教师推理链的表示粒度与小学生的训练收益，避免只按链是否很长决定。 2 + 2 + 2 = 6 | 标准完成 | 仅报告：学生规模与 trace 颗粒度的局部对照。 |
| [ViDoRAG: Visual Document Retrieval-Augmented Generation via Dynamic Iterative Reasoning Agents](https://arxiv.org/html/2502.18017v1) | 2025-02-26 | 合并图像和文本检索信号后独立分配生成探索预算，检验候选质量与读者干扰。 2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`AGENT-RAG` [Ch76](../../../../books/part-07-agent/76-rag.md#packing-提交的是有预算的实际证据而非完整排名) |
| [Verdict: A Library for Scaling Judge-Time Compute](https://arxiv.org/html/2502.18018v1) | 2025-02-26 | 把自动评委拆成可组合的复核、并行裁判和聚合单元，使 judge 的计算预算可配置。 2 + 2 + 2 = 6 | 标准完成 | 仅报告：评委编排的有限设计与算力比较。 |
| [Detecting Knowledge Boundary of Vision Large Language Models by Sampling-Based Inference](https://arxiv.org/html/2502.18023v1) | 2025-02-26 | 把是否启动外部检索当学得的请求级决策，而不是固定无检索或总做检索。 2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`AGENT-RAG` [Ch76](../../../../books/part-07-agent/76-rag.md#retrieval-control-应成为-reader-外部的-typed-state) |
| [Towards Thinking-Optimal Scaling of Test-Time Compute for LLM Reasoning](https://arxiv.org/html/2502.18080v1) | 2025-02-26 | 在同一基座上分别引入思考长度训练和测试预算，比较过长反退而非把新模型差异归给多 thinking。 2 + 2 + 3 = 7 | 深入完成 | 已有覆盖：`MODEL-SAMPLING` [Ch20](../../../../books/part-02-model/20-sampling.md#test-time-budget-是-runtime-policy不是免费能力) |
| [Stackelberg Game Preference Optimization for Data-Efficient Alignment of Language Models](https://arxiv.org/html/2502.18099v1) | 2025-02-26 | 把偏好分布失配变成 Wasserstein 邻域的内层最坏权重，外层仍更新 policy。 2 + 2 + 3 = 7 | 深入完成 | 已有覆盖：`TRAIN-DPO` [Ch34](../../../../books/part-04-training-system/34-dpo.md#多目标偏好需要分别保存排序权重与可行性) |
| [Uncertainty Quantification in Retrieval Augmented Question Answering](https://arxiv.org/html/2502.18108v1) | 2025-02-26 | 以模型加入各段前后的答题效用估计不确定性，区别于只看答案置信。 2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`AGENT-RAG` [Ch76](../../../../books/part-07-agent/76-rag.md#效用监督落到-retriever-以后第一阶段召回仍要独立检查) |
| [SpargeAttn: Accurate Sparse Attention Accelerating Any Model Inference](https://arxiv.org/html/2502.18137v1) | 2025-02-26 | 把低代价块预测和 online softmax 中继续跳过工作分开，两层近似共同决定质量/性能。 2 + 2 + 3 = 7 | 深入完成 | 已有覆盖：`INFER-TENSORRT-LLM` [Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md#query-specific-approximation-risk-决定稀疏路径是否可提交) |
| [Can LLMs Explain Themselves Counterfactually?](https://arxiv.org/html/2502.18156v1) | 2025-02-26 | 用模型对反事实输入的实际作答重新检验模型自己写的解释。 2 + 2 + 2 = 6 | 标准完成 | 仅报告：受测分类任务中的解释验收差额。 |
| [Synthesizing Consistent Novel Views via 3D Epipolar Attention without Re-Training](https://arxiv.org/html/2502.18219v1) | 2025-02-26 | 用已知相机几何缩小扩散生成时可读的参考画面，区别于视觉相似度全局检索。 2 + 2 + 2 = 6 | 标准完成 | 仅报告：已知 pose 的正常图像生成和重建。 |
| [Unveiling and Causalizing CoT: A Causal Pespective](https://arxiv.org/html/2502.18239v1) | 2025-02-26 | 将中间推理文本的受控调整和最终答复分账，避免直接把语言流畅推成推理过程已验证。 2 + 2 + 2 = 6 | 标准完成 | 仅报告：受控输入与终答差分；未验证内部因果。 |
| [Beyond In-Distribution Success: Scaling Curves of CoT Granularity for Language Model Generalization](https://arxiv.org/html/2502.18273v1) | 2025-02-26 | 在含 shortcut 的组合任务中区分答案监督、细粒度过程监督和域外结构依赖。 2 + 2 + 3 = 7 | 深入完成 | 已有覆盖：`TRAIN-DATA` [Ch27](../../../../books/part-04-training-system/27-data.md#从样本数量到-coverage-contractcurriculum-必须同时管理内容能力与环境) |
| [Self-Adjust Softmax](https://arxiv.org/html/2502.18277v1) | 2025-02-26 | 随序列长度调整 softmax 缩放，以固定位置编码对照拆开注意力熵与位置外推。 2 + 2 + 2 = 6 | 标准完成 | 仅报告：长度与归一化的受测组合。 |
| [RefuteBench 2.0 — Agentic Benchmark for Dynamic Evaluation of LLM Responses to Refutation Instruction](https://arxiv.org/html/2502.18308v1) | 2025-02-26 | 在多轮评估中把临时更改与需要保存的更正分离，并复测原任务。 2 + 2 + 2 = 6 | 标准完成 | 仅报告：受测更正范围与保留评价。 |
| [Accelerated Training on Low-Power Edge Devices](https://arxiv.org/html/2502.18323v1) | 2025-02-26 | 同一功耗上限下联合调 GPU 频率与 batch，按达到目标的训练时间而不是单步时间选配置。 2 + 1 + 2 = 5 | 标准完成 | 仅报告：边缘负载的功耗—收敛控制样本。 |
| [Correlating and Predicting Human Evaluations of Language Models from Natural Language Processing Benchmarks](https://arxiv.org/html/2502.18339v1) | 2025-02-26 | 同批比传统任务分数与人评，显示代理可能适用于部分轴而在可靠性类轴反向。 2 + 2 + 2 = 6 | 标准完成 | 仅报告：当前模型人口与真人评价的残差。 |
| [WebGames: Challenging General-Purpose Web-Browsing AI Agents](https://arxiv.org/html/2502.18356v1) | 2025-02-26 | 为离线界面动作建立确定可测的终态，减少实时站点变化对浏览操作评估的混杂。 2 + 2 + 2 = 6 | 标准完成 | 仅报告：隔离 UI harness 的被测操作，不涉及外部权限。 |
| [ART: Anonymous Region Transformer for Variable Multi-Layer Transparent Image Generation](https://arxiv.org/html/2502.18364v1) | 2025-02-26 | 用匿名区域和按层裁剪的 token 路径产生可变的透明层，避免每个 layer 重做整图注意力。 2 + 2 + 2 = 6 | 标准完成 | 仅报告：可分层资产生成与执行代价。 |
| [How Far are LLMs from Real Search? A Comprehensive Study on Efficiency, Completeness, and Inherent Capabilities](https://arxiv.org/html/2502.18387v1) | 2025-02-26 | 将模型对候选的排序与明确的合法转移及回退搜索分开，完备性不来自模型自信。 2 + 2 + 3 = 7 | 深入完成 | 已有覆盖：`AGENT-PLANNING` [Ch79](../../../../books/part-07-agent/79-planning.md#search-based-planning-的边界) |
| [Monte Carlo Temperature: a robust sampling strategy for LLM's uncertainty quantification methods](https://arxiv.org/html/2502.18389v1) | 2025-02-26 | 把抽样温度当不确定性估计的实验变量，从温度分布采样与固定温度/事后 oracle 分开比较。 2 + 2 + 2 = 6 | 标准完成 | 仅报告：对温度选择的稳健性比较。 |
| [The FFT Strikes Back: An Efficient Alternative to Self-Attention](https://arxiv.org/html/2502.18394v1) | 2025-02-26 | 对 FFT 后频谱做可学习筛选与非线性，提供不同于逐 token pair 的全局混合。 2 + 1 + 2 = 5 | 标准完成 | 仅报告：非因果频谱混合的有限替代。 |
| [Kitsune: Enabling Dataflow Execution on GPUs](https://arxiv.org/html/2502.18403v1) | 2025-02-26 | 跨算子做空间流水而非仅垂直融合，资源和 buffer 合同决定 CTA 生产/消费是否并行。 2 + 2 + 3 = 7 | 深入完成 | 已有覆盖：`INFER-TENSORRT-LLM` [Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md#execution-plan-必须联合逻辑稀疏tensor-lifetime-与硬件数据流) |
| [AgentRM: Enhancing Agent Generalization with Reward Modeling](https://arxiv.org/html/2502.18407v1) | 2025-02-26 | 同一政策可把额外计算花给不同 reward model 和搜索，检验奖励迁移与重训策略的取舍。 2 + 2 + 2 = 6 | 标准完成 | 仅报告：有限政策/奖励组合的部署前对照。 |
| [Rank1: Test-Time Compute for Reranking in Information Retrieval](https://arxiv.org/html/2502.18418v1) | 2025-02-26 | 用推理型教师蒸馏 query–passage 级相关重排，将长推理收益与新增长度成本一并核对。 2 + 2 + 2 = 6 | 标准完成 | 仅报告：指定重排资源和难例对照。 |
| [MAPoRL: Multi-Agent Post-Co-Training for Collaborative Large Language Models with Reinforcement Learning](https://arxiv.org/html/2502.18439v1) | 2025-02-26 | 用讨论中的可判定纠错和终答共同训练多模型，独立比较现成模型讨论与训练出的协作。 2 + 2 + 2 = 6 | 标准完成 | 仅报告：两代理受限联合训练的因子证据。 |
| [SWE-RL: Advancing LLM Reasoning via Reinforcement Learning on Open Software Evolution](https://arxiv.org/html/2502.18449v1) | 2025-02-26 | 普通软件演进记录可提供可计算的 RL 监督；比较 RL 与 SFT 时固定维修 scaffold。 2 + 2 + 2 = 6 | 标准完成 | 仅报告：公开软件历史、固定基座和训练信号的对照。 |
| [DRAMA: Diverse Augmentation from Large Language Models to Smaller Dense Retrievers](https://arxiv.org/html/2502.18460v1) | 2025-02-26 | 以剪枝语言模型做小 dense retriever，独立比较教师数据扩展和模型选择。 2 + 2 + 2 = 6 | 标准完成 | 仅报告：小 retriever 在作者范围内的质量裁剪。 |
| [olmOCR: Unlocking Trillions of Tokens in PDFs with Vision Language Models](https://arxiv.org/html/2502.18443v1) | 2025-02-26 | 重要修订（已处理家族由技术公告扩展至 v1 论文）：同上游 PDF、同基座与 token 预算下新增下游评价。 不重复评分 | 深入完成 | 仅报告：新增下游数据效用比较，未改变既有采集机制。 |
| [Ethereal: Divide and Conquer Network Load Balancing in Large-Scale Distributed Training](https://arxiv.org/html/2407.00550v2) | 2025-02-26 | 重要修订 v2：改变 application-level 切分和路径选择的故障恢复边界，而不是重列 v1。 不重复评分 | 深入完成 | 仅报告：指定拓扑、故障模型与模拟对照。 |
| [Generalization error bound for denoising score matching under relaxed manifold assumption](https://arxiv.org/html/2502.13662v2) | 2025-02-26 | 重要修订 v2：增加 no data noise／有界支撑的样本误差速率，不修改一般情形的原结论。 不重复评分 | 深入完成 | 仅报告：受限生成模型理论条件的修订。 |

## 4. 证据与知识整合

下列论文链接是当期精确版本；作者测试和模拟不是本次复现。未披露的部署并发、实际流量/SLO 或费用不推定，非服务实验也不转换为线上吞吐。

### [DeepGEMM: a clean and efficient FP8 GEMM library](https://github.com/deepseek-ai/DeepGEMM/blob/a6d97a1c1b48a7a9d7994d0e155ee6f11d0a3f07/README.md)

[初树原件](https://github.com/deepseek-ai/DeepGEMM/tree/a6d97a1c1b48a7a9d7994d0e155ee6f11d0a3f07) README 的 Requirements / Interfaces / Performance、初树测试的 cast/scale：Hopper `sm_90a`、LHS 行×128、RHS 128×128 块，LHS scale 需为转置的 TMA 对齐布局；NT 输入 FP8、结果 BF16，沿 K 维分段用 CUDA core 提升累加。共享 N/K 时只变各 expert 的 M，contiguous 需对齐各段，masked 路径在图运行时只计算有效部分。表是 H800、NVCC 12.8、指定 V3/R1 shape、无 TP，对照作者内部 CUTLASS 3.6，有接近 1× 情况；预转换、pack/padding、JIT、路由通信和整服务不在 GEMM 表内。Ch49 已写专用内核的 scale/layout、dense/MoE 分路和 cuBLAS(Lt) 共存，并将 kernel 名义峰值与实际 shape/端到端分开；未把后续实现能力回填初树。

### [CoKV: Optimizing KV Cache Allocation via Cooperative Game](https://arxiv.org/html/2502.17501v1)

§§3–4、Table 1 与附表 4–5：在固定 cache token 数测试 Llama‑3‑8B‑Instruct 等，按 head 对集合价值的边际贡献重分预算，比较固定／已有选择策略。局部质量改善取决于预算和样本；估计贡献与异形 head 的执行开销不是服务 TPS。 Ch45 已把每层、每头的留存名额定义为依赖请求/预算的执行决策，并要求同时看 selection 与实现成本；本篇的贡献估计作为可变实例保留。

### [Recurrent Knowledge Identification and Fusion for Language Model Continual Learning](https://arxiv.org/html/2502.17510v1)

§3 的内层动态评分和外层知识融合与 §4 Tables 1–2 对读。T5-large 的多个任务次序用 OP/BWT 衡量保留，消融显示只替换融合或删动态评分会改变结果；与使用生成 replay 的更强对照不等预算。附录 B.5 时间比较限定 backbone，额外循环不免费。

### [SAE-V: Interpreting Multimodal Models for Enhanced Alignment](https://arxiv.org/html/2502.17514v1)

§2.2、§§3.1–3.2、§4 和 Fig. 2：跨模态权重给样本评分；对比直接复用文本 SAE 和对多模态激活训练 SAE 的重建，再看子集对齐及消融。Chameleon、Anole 与 LLaVA-NeXT 的稀疏/重建不同，筛选增益不是任一 feature 可解释、因果或数据价值已认证。

### [Towards User-level Private Reinforcement Learning with Human Feedback](https://arxiv.org/html/2502.17515v1)

§3.2 和 §4：同一用户的标签向量整体可替换，逐标签随机响应需分摊 ε；§5 Algs. 1–2 按用户抽样，先平均组内梯度，再私有检查集中度、聚合与加噪。§6 用 Gemma‑2‑2B、LLaMA‑2‑7B 在 IMDb／TL;DR 与随机响应、user-wise DP-SGD 等比较，后者评价为 GPT-4 代理。§8 强凸与 Lipschitz 假设、上界额外维度因子和 SGD 成本保留；不保护公开 prompt/候选、用户成员资格，也不证明部署零泄漏。Ch31 实际新增两段，非写入者读回前文的逐条 RR、新用户级构造和后文的污染次序，和精确原稿一致。

### [Training a Generally Curious Agent](https://arxiv.org/html/2502.17543v1)

§§3.2–3.4 的合成轨迹、DPO 和采样任务优先级分离，§4 在 Llama‑3.1‑8B-Instruct 与未专训基座/训练变化对照；Table 2 的既有任务能力不是转移测试，成本瓶颈主要在收集有用交互。只采用受控无外部权限环境的泛化及训练代价，不外推线上行动能力。

### [How Do Large Language Monkeys Get Their Power (Laws)?](https://arxiv.org/html/2502.17578v1)

§§2–3，式 (10) 先逐题计算独立采样未命中概率 `(1-p)^k`，再对题目分布求均值；近零的尾部决定大预算表现，含不可解/极低概率题的比例不能由平均 pass@1 恢复。只核普通任务测试和附录分布推导。Pass@k 是有验证器承认至少一次的上限，不是多数票、相关尝试、正确性无法判定的线上 rate 或实机费用。 Ch20 明确把一组候选的覆盖能力、题间成功率和候选相关性作为抽样解释变量，而非用更多样本承诺 selector 选中正确答案；此处更窄的尾部理论保在日报。

### [Hallucination Detection in LLMs Using Spectral Features of Attention Maps](https://arxiv.org/html/2502.17598v1)

§§4–6、Tables 1–2 在标注 QA 上，比较谱特征、注意力统计及其他 probe 的 AUROC；报告包括 Llama‑3.1‑8B，不同温度、层集合和提示会改变指标。一次实验拟合、回答正确标签和额外 attention/eigensolve 成本限制了部署，不能把 probe 高分当事实检查。

### [MEDA: Dynamic KV Cache Allocation for Efficient Multimodal Long-Context Inference](https://arxiv.org/html/2502.17599v1)

§§3–5、Tables 1–4 对比完整 cache、压缩策略与合并方式，MileBench 与长视频分别用指定压缩率；§5.5 仅为 LLaVA‑Video‑7B caption 路径，不当成 workload 无关的吞吐。熵只是额度代理，选取与合并均有工作量；未证明长上下文内容都可恢复。 Ch45 已说明层/头的重要性与 workload 不同，允许固定总预算而调整各处用量，不能把局部代理换算成真实 TPOT。

### [PICASO: Permutation-Invariant Context Composition with State Space Models](https://arxiv.org/html/2502.17605v1)

§3.3 Prop. 1 的有序 CASO 是单层仿射更新合成；多层内前层输出会变，故不精确。PICASO 的排列聚合不是对原始末状态简单取平均。§§5–7、Figs. 3–4/Table 1 用 Mamba‑2 2.7B、WikiText‑V2 和 MSMARCO 区分零样本差距、专门训练后质量以及 A100 的组合时间；预先编码、在线聚合与生成分别计费，零样本仍落后重拼，有序任务与 hybrid KV 不继承。全排列和仅循环旋转是两种不同的不变性，检索命中集合变动不在承诺中；不采用 §4 的平方距离上界。

### [Synthetic Text Generation for Training Large Language Models via Gradient Matching](https://arxiv.org/html/2502.17607v1)

§4.2–4.5 的分裂优化在嵌入梯度目标与低困惑度离散 token 间交替，用高维梯度近似及过滤；只支持指定误差/收敛假设下到参考微调解的邻域。§5 Table 1 的 Phi 分类对照含同规模合成零／少样本、real subset 和去组件分析；梯度获取、合成和筛选全计，未做大模型预训练、开放文本生成或隐私证明。

### [Evaluating the Effect of Retrieval Augmentation on Social Biases](https://arxiv.org/html/2502.17611v1)

§§3–4、Tables 2–5：无检索、全量、偏见/反偏见集合可与同一生成器比较；BBQ、CBBQ、JBBQ 分母和语料构造不同，机器翻译可能混杂。不同 generator/retriever 的指标不能合并，不声称任意 RAG 放大或消除偏差。 Ch76 已将检索覆盖、候选语言/来源的分布与读者偏向拆开，要求固定读者和上下文对照，而不由语言偏差推普适效果。

### [Yes, Q-learning Helps Offline In-Context RL](https://arxiv.org/pdf/2502.17666v1)

v1 PDF §§3–4，Figs. 2–5：GridWorld/MuJoCo 比较 AD、IC‑DQN、CQL、IQL 等；按新目标、覆盖、行为质量与是否保留历史顺序分层。随机和按 return 排序在个别环境、求解器下反向，不是离线 RL 一律更优；NAUC 是交互回报，不是语言模型能力或真实机器人部署。

### [Knowledge Distillation with Training Wheels](https://arxiv.org/html/2502.17717v1)

§§2–3 与 Table 1 区分训练数据、权重和可选委派；按目标 teacher-use 与任务质量比较调节效果。只采用学得的路由是可调控制、需用预算曲线衡量；评估调用教师时付教师生成，不能归类为 teacher-free 单模型或等价 speculative verification。

### [Aligning Compound AI Systems via System-level DPO](https://arxiv.org/html/2502.17721v1)

§§2–3 的推导把系统候选对应模块轨迹与冻结 reference 连起来，扩散用可优化的去噪损失；不是已知每个模块的真实因果功劳。§4 Table 1 在多模态 progression 比不对齐、只更新部分组件及合成偏好条件，Preference Score/Order Consistency 非独立人类偏好。采样、储存 trace 和联合更新增加成本。 Ch34 的分段偏好已说明系统级单一 pair 不能代替句段或组件级目标，必须显式约束训练分配与代理边界；本篇具体联合 LLM/扩散损失只作受限验证。

### [LLM Inference Acceleration via Efficient Operation Fusion](https://arxiv.org/html/2502.17728v1)

§II‑A/B 对比归约前后的中间读写和线程协作；§III 以给定 GPU 的功能内核测量考察矩阵尺寸，不把局部 LayerNorm/Softmax 核加速当 autoregressive 全链路吞吐、跨 CTA 任意融合或标准 FlashAttention 外推。 Ch49 已承载把中间状态留在片上减少 HBM，以及受归约/sync 和物理执行成本限制的反例；报告不再复制局部 kernel 样例。

### [Your Language Model May Think Too Rigidly: Achieving Reasoning Consistency with Symmetry-Enhanced Training](https://arxiv.org/html/2502.17800v1)

§§4–5、Tables 1–2 比原始拓扑序、随机、反序与链增广/推理时投票；Llama‑3.2‑3B 的合成逻辑和算术中，增强主要避免只贴合原序。表面等价需要题目构造规则，VoV 变小不保证判题等价或任意语言迁移。

### [A General Framework to Enhance Fine-tuning-based LLM Unlearning](https://arxiv.org/html/2502.17823v1)

§§3–5 和 Table 2 的受控 TOFU 切片比较 gate、ReFT、目标份额与保留用途；有 gate 也可能误抑制正常请求。不采用不可隔离的评价或重现，局部输出受控不等删除训练贡献、无法恢复或上线隐私保证。 Ch27 在撤回小节已分开观测抑制、反事实训练状态与对其他用途的伤害，输出改善不证明训练影响已消除。

### [UniGS: Unified Language-Image-3D Pretraining with Gaussian Splatting](https://arxiv.org/html/2502.17860v1)

§3.2–3.5 和 §4 Tables 1–4：预训练图文空间、Gaussian-aware guidance、训练数据汇总和 backbone 是不同改变；看文本检索、zero-shot 和 SUN RGBD 子集以及从头训练标记。效果不能单归 3DGS，也不支持世界动态、碰撞或闭环行动。

### [RankCoT: Refining Knowledge for Retrieval-Augmented Generation through Ranking Chain-of-Thoughts](https://arxiv.org/html/2502.17888v1)

§§3–5 将文档、候选推理轨迹、答案检查形成筛选训练信号，区分检索结果不变与压缩器变化；在知识密集 QA 用 EM/答案匹配的比较不能认证每条生成解释逐句有出处。中间生成也占预算，丢弃原始文档可能损失否定证据。

### [Scaling LLM Pre-training with Vocabulary Curriculum](https://arxiv.org/html/2502.17910v1)

§3.1–3.2：读取当前模型的字符级条件熵，找可合并单元并重编码；新词表不是旧 checkpoint 原位热换。§4 的 enwiki8、10M GPT、五次扩张对照按迭代匹配且采用 BPC，模型更换词表会改变每步原文覆盖和 head 工作量，不等 wall-clock、FLOPs 或语言无关 scaling law；更大词表有反退。 Ch11 已明确词表、分词行为与 checkpoint/embedding/output head 共同迁移；逐次课程在单一 10M 实验中，不新增通用预训练处方。

### [C-LoRA: Continual Low-Rank Adaptation for Pre-trained Models](https://arxiv.org/html/2502.17920v1)

§III‑B–D、§IV‑A–C 区分路由系数、共享 subspace 和保持旧任务，比较预训练 ViT 上不同增量段和去组件。重用部分参数不等无忘却，预训练是否覆盖类目也是混杂；未给 LLM 文本/服务的同样证据。

### [Advantage-Guided Distillation for Preference Alignment in Small Language Models](https://arxiv.org/html/2502.17927v1)

§3.2–3.3、§4 Tables 1–3：DCKD 的双 KL 和 ADPA 的 token 级 advantage 是不同目标。用 LLaMA3.2‑1B 学生、LLaMA3.1‑8B 教师比较 DPO 等与移除部件，AlpacaEval/MT-Bench 的打分不替独立人评；教师推断和额外训练成本不等 PPO 与蒸馏全程可比。

### [Language Models' Factuality Depends on the Language of Inquiry](https://arxiv.org/html/2502.17955v1)

§§3–4、Tables 1–3 检查 13 种语言的国家相关事实及 Llama 等模型，让同一事实随问法语言变化，单列 FRS/KTS/X‑FAKT。低资源语言的译名和接受同义答案规则会影响分数；不以输出偏差证明语言参数如何储存事实。

### [Unveiling the Key Factors for Distilling Chain-of-Thought Reasoning](https://arxiv.org/html/2502.18001v1)

§§3–5、Table 1 用 Gemma 2B/LLaMA3.2 3B/BLOOM 3B 和七个测试从仅答案到不同颗粒度对照。学生和任务的收益分布不同，颗粒度和输出 token 预算仍须分别验；不把样本平均优劣解释为所有教师更忠实或固定时延改善。

### [ViDoRAG: Visual Document Retrieval-Augmented Generation via Dynamic Iterative Reasoning Agents](https://arxiv.org/html/2502.18017v1)

§§5–7、Tables 2–3 与 time efficiency/ablation 分开检索、生成和测试时迭代。ViDoSeek 上增大检索量可提高召回却扰动答案；作者构造数据与评价限定结果，不能把全部收益归 GMM、agent 数量或普遍 OCR/检索替代。 Ch76 已强调 top-k 召回与打包后由读者实际消费是两个对照变量，错误/冗余候选会妨碍生成。

### [Verdict: A Library for Scaling Judge-Time Compute](https://arxiv.org/html/2502.18018v1)

§3.3–3.4、§4.2 和 §5.2–5.3 可见组合方式比较事实核对和幻觉标签。在有限标签数据上，更多调用/不同模型可能改善一致性，但不同 evaluation 的设置不可合并，评委依赖和调用预算没有被消除；不借安全样例证明可上线。

### [Detecting Knowledge Boundary of Vision Large Language Models by Sampling-Based Inference](https://arxiv.org/html/2502.18023v1)

§§2–4、Tables 1–4：在 Qwen‑VL/DeepSeek‑VL 的采样答案上造边界标签，比无／全检索及按边界切换；分开 Qwen‑Max 裁定及 token 匹配，代理跨模型结果有限。训练需多次生成、阈值与外部知识切片相关，置信/停检不等知识完整。 Ch76 已覆盖 reader 之外显式检索控制和失败回退，预测需求不取得接受权。

### [Towards Thinking-Optimal Scaling of Test-Time Compute for LLM Reasoning](https://arxiv.org/html/2502.18080v1)

§3.1 的跨模型观察不是因果；§3.2–3.3 更换长度条件，§§4–5/Tables 1–2 在 Qwen2.5‑32B 的数学任务比较不同 effort、保留短正确轨迹与后续迭代。较长链在部分域有效、部分域退化；最短正确是在训练可用的 verifier 和候选集内，不是线上 oracle 或规定上限即能获得同准确度。 Ch20 已把测试时预算视为可停止的控制、区分每条长度/预算和反馈可靠性，不越域复用同一长度策略。

### [Stackelberg Game Preference Optimization for Data-Efficient Alignment of Language Models](https://arxiv.org/html/2502.18099v1)

§2.2–2.4 与 §3 区分有限半径下的理论 regret 和实际自标注、重权重优化；理论不保证实际训练找到均衡或感知所有噪声。§4 Tables 1–3 使用 2K 同种子偏好、Mistral‑7B/LLaMA3‑8B 的 evaluator 分数及半径敏感性，自产标签与人类真偏好不是同一个人口。 Ch34 同节已经分开人口、输入、标签的扰动范围及 Wasserstein 权重与固定 pair 翻转，对风险半径与噪声假设的边界有明确承载。

### [Uncertainty Quantification in Retrieval Augmented Question Answering](https://arxiv.org/html/2502.18108v1)

§3 的效用学习和聚合、§§4–5 Tables 1–2 在六种短 QA 和指定 Gemma2/Llama/Mistral 比较采样方法及轻量 predictor。AUROC 是排序非校准，效用是同 QA 模型条件下的代理；未证明长生成事实、证据充分性或遇到缺证据可自动接受。 Ch76 已说明效用要绑定预测模型、证据及消费/召回人口，并保留证明效果的独立验证；分数不能替代 reader 的证据身份。

### [SpargeAttn: Accurate Sparse Attention Accelerating Any Model Inference](https://arxiv.org/html/2502.18137v1)

§§3.2–3.7 的块相似性过滤先估计可跳过的矩阵块，warp 侧用 softmax 状态再筛；低位 SageAttention 组合不是单纯稀疏收益。§4 Tables 1–4 分 attention 层、端到端与预测开销，并验证 permutation 的相似性效应。阈值由模型/层校准，保不合条件的 dense fallback；不承认 Any 字样的普适速度/无损。 Ch49 已判断近似证据、候选筛选和物理 kernel 必须分别验收，预测失败时保 dense 参考。

### [Can LLMs Explain Themselves Counterfactually?](https://arxiv.org/html/2502.18156v1)

§§3–5/Tables 1–3 把能否生成反事实、是否改变实际分类及约束/最小性分账，固定提示和温度再比较；解释不成立不代表原类别一定错，反事实通过也不足以识别模型内部因果。

### [Synthesizing Consistent Novel Views via 3D Epipolar Attention without Re-Training](https://arxiv.org/html/2502.18219v1)

§4.1–4.4 对极线候选、对应搜索与参考 feature 注入分账；§5 Tables 2–5 比位姿已给的固定/自由拍摄、16/32 视图及逐件消融。遮挡、错位位姿和无重叠不能凭此恢复真几何；采样和跨视图读取仍付费。

### [Unveiling and Causalizing CoT: A Causal Pespective](https://arxiv.org/html/2502.18239v1)

§§3–4 的 SCM 假设下改变提供给 LLM 的中间推理/输入并评估输出，Table 1 对照所测 QA 模型的 exact match。可检验的是给定文本压力下输出分布改变，构造假设和干预对象不隔离真实内部变量；不作为通用因果说明或忠实性认证。

### [Beyond In-Distribution Success: Scaling Curves of CoT Granularity for Language Model Generalization](https://arxiv.org/html/2502.18273v1)

§§3–4 的特定任务结构、shortcut 与 recap 条件限定理论结论；§5 Tables 1–2 控制 LIS、路径计数、方程恢复及组合偏移。近满分 ID 与增加 QA 数据未消除 OOD 退化；较细轨迹与位置提示贡献需对比，轨迹 token 与监督构造成本不能只按训练样本数换算。 Ch27 已要求将内容/环境覆盖与特定流程依赖写入 synthetic curriculum，不用相同样本量或 ID 分数推泛化。

### [Self-Adjust Softmax](https://arxiv.org/html/2502.18277v1)

§3 与 §4 Table 1 按 Kerple、FIRE、RoPE、DAPEV2 条件比较所测 arXiv/Books 的 PPL，和普通位置改动分别计算；较好困惑度不证明更准确检索或原始 token 的等价权重，外推需按实际模型、序列和部署成本重验。

### [RefuteBench 2.0 — Agentic Benchmark for Dynamic Evaluation of LLM Responses to Refutation Instruction](https://arxiv.org/html/2502.18308v1)

§3、§4.2–4.4/Table 1 与 §5.1–5.3：相对 1.0 增加临时/持久交互、自动 refuter 和 evaluator，用抽取样本做 human meta-eval；短期遵循不同于多轮后仍保存，原任务也可能退步。模型生成更正/裁定不能当真实用户授权或外部记忆。

### [Accelerated Training on Low-Power Edge Devices](https://arxiv.org/html/2502.18323v1)

§§3–5，Tables 2–4 的 Jetson Nano/TX2NX 对照覆盖分类和六层小 Transformer 的字符预测微调，比较仅限频与 batch/频率联合、proxy 与较完整配置估计；设备 profiling、微调数据与功率区间限定结果，不是多卡 LLM 训练或通用能源倍数。

### [Correlating and Predicting Human Evaluations of Language Models from Natural Language Processing Benchmarks](https://arxiv.org/html/2502.18339v1)

§§2–4 比四组 Chat Llama 2 与模型尺度，汇集 160 个 NLP benchmarks 及单/多轮偏好，分矩阵相关和回归预测。安全/可靠性类部分负向或无关，部分匹配不使某个自动指标取代独立人评，跨模型家族的预测未建立。

### [WebGames: Challenging General-Purpose Web-Browsing AI Agents](https://arxiv.org/html/2502.18356v1)

§§2.1–2.2、§3 的客户端环境、ground truth、交互限额与人类比较提供正常 UI 技能的可重放接口。只用隔离的无外部权限题作证；量化差值含输入/操作接口，不能外推线上越权、安全、泛化或人机一致预算。

### [ART: Anonymous Region Transformer for Variable Multi-Layer Transparent Image Generation](https://arxiv.org/html/2502.18364v1)

§3.1–3.3 与 §4.1–4.2 比透明层 autoencoder、匿名/语义布局、局部裁剪及全注意路径；合成后 FID 与单层透明度/冲突指标不同，layout planner 和全部解码另计。有限图层分布不支持通用局部编辑等价或任意数量加速。

### [How Far are LLMs from Real Search? A Comprehensive Study on Efficiency, Completeness, and Inherent Capabilities](https://arxiv.org/html/2502.18387v1)

§§3–4 将 search efficiency 与 completeness 分开：学习步骤引导分支，SeaL‑C 按保留的搜索条件恢复覆盖。§6 Tables 1–3 的 24 点、积木等具可检验约束，比较 DFS/模型策略；搜索状态数不是总 tokens/时间，完备性依赖真实合法邻接与未被过滤的分支，有限预算不保证解出所有题。 Ch79 已明确合法转移与公平覆盖取得完备性，模型排序/猜测没有接受权；不新增 SeaL benchmark 条目。

### [Monte Carlo Temperature: a robust sampling strategy for LLM's uncertainty quantification methods](https://arxiv.org/html/2502.18389v1)

§§3–5、Table 1：同 QA/model 的多样本 UQ 比固定随机温度、跨任务平均和用测试集选的 oracle。接近 oracle 是所测 AUROC 条件，不是已校准的正确率或 sampling 免费；答案判定及 NLI 模型另有误差。

### [The FFT Strikes Back: An Efficient Alternative to Self-Attention](https://arxiv.org/html/2502.18394v1)

§3.2–3.9、§4 LRA/ImageNet 比固定 Fourier/FNet、普通注意力和模块消融；FFT 时域与频域变换及滤波复杂度不代表实测训练、decode 或数据移动。双向全局输入不继承自回归流式状态、因果 mask 或任意 pair-dependent 注意力。

### [Kitsune: Enabling Dataflow Execution on GPUs](https://arxiv.org/html/2502.18403v1)

§§3–5 比把多个操作绑进同一 CTA 与为各操作分配 CTA、用队列交接的空间流水；独立的物理支持改善片上相邻 stage 数据流，但队列容量、并行负载不均与编译调度要付费。§6 的训练/推理基准、真实现有 GPU 上可实现的队列和拟议硬件的模拟归不同证据，分别对照 vertical fusion，不声称已商用或任意 LLM 会净加速。 Ch49 已分离同时驻留的生产/消费任务、硬件分配与同步预算；不把拟议硬件的空间流水测量改写为现有部署保证。

### [AgentRM: Enhancing Agent Generalization with Reward Modeling](https://arxiv.org/html/2502.18407v1)

§§3–5、Tables 1–4：对普通隔离语言/推理任务比较显隐式 reward、judge、best-of‑N 和步骤级搜索，以及不训练／专训政策。训练/测试共享环境、policy 与 evaluator 费用要单计；奖励代理未等价真实任务状态，也不认证外部权限和安全。

### [Rank1: Test-Time Compute for Reranking in Information Retrieval](https://arxiv.org/html/2502.18418v1)

§§2–3.6 的 R1 trace 数据和 BRIGHT、NevIR、FollowIR 对照，将 pointwise、listwise 的候选数、评分和时间轴分开。量化减小 footprint 但有质量取舍；展示理由不替相关标注，所测检索初始候选分布和吞吐限制支配迁移。

### [MAPoRL: Multi-Agent Post-Co-Training for Collaborative Large Language Models with Reinforcement Learning](https://arxiv.org/html/2502.18439v1)

§4.1–4.3、§5.3–5.7/Tables 1–4，比 off-the-shelf、带不同改答奖励的联合训练及 SFT。有限数学/NLI 与两代理短讨论有扩展成本、奖励代理和整组计算混杂；不从同伴改答推协作在真实多 Agent 环境必然增益。

### [SWE-RL: Advancing LLM Reasoning via Reinforcement Learning on Open Software Evolution](https://arxiv.org/html/2502.18449v1)

§§2.1–2.2、§3 Tables 1–3 区分参考修订相似度的训练代理、预定位文件的 repair-only 和同 scaffold 的末端测试；对 Llama‑3.3‑70B 的五个域外任务作有限对照。对照不足以把总成功全归给 RL；参考相似非行为正确，修订测试也不是生产安全验证。仅审一般维修，不含漏洞、复现或进攻工作流。

### [DRAMA: Diverse Augmentation from Large Language Models to Smaller Dense Retrievers](https://arxiv.org/html/2502.18460v1)

§§4–6 Tables 1–2 的跨任务、语言及长检索比较注明是否有 long-context 训练；分 pruning、增强、pooling 和训练人口，不把全部差异归教师生成。效果是 nDCG/向量资源的具体工作点，不保证线上检索延迟或全部语言。

### [olmOCR: Unlocking Trillions of Tokens in PDFs with Vision Language Models](https://arxiv.org/html/2502.18443v1)

v1 §5.3/Table 6 与 [02-25 原公告](https://allenai.org/blog/olmocr) 分责。作者用上游同批 peS2o PDF 对照 Grobid+rules 和 olmOCR，OLMo‑2‑7B‑1124 pre-mid-training 起点一致、各继续训练 50B tokens，六项均值 +1.3pp，但 MMLU 持平、NQ/WinoG 反退。token 数对齐不证明原文字符曝光或总预处理成本相同；不把平均改善推任意语料、不重算首发与作者人评。同上游文件的论文对照是作者陈述，不是本次逐文件核验。

### [Ethereal: Divide and Conquer Network Load Balancing in Large-Scale Distributed Training](https://arxiv.org/html/2407.00550v2)

v2 §3.3／§4 Fig. 7 对 [v1](https://arxiv.org/html/2407.00550v1) 的实际差异：在保持 RoCE 丢包恢复时，只对受到影响的流改变路径，应用层维护路径可用状态，不等于活跃流全局重平衡。Astra‑Sim/Chakra 的 CLOS 集体通信、同类等长流及特定故障切片与 packet-spraying/REPS 对照，适用拓扑和选择开销/queue pair 需求都有限；不采测试触发方法，也不外推到生产 NIC 认证或任意拥塞。

### [Generalization error bound for denoising score matching under relaxed manifold assumption](https://arxiv.org/html/2502.13662v2)

v2 §3.3 Theorem 3.6、§5.3 与 App. C Lemma C.1：在 `σ_data=0` 的有界支持下，Bernstein 型论证改进样本量的上界指数，忽略 log 时从 `−2β/(4β+d)` 到 `−2β/(2β+d)`；`d` 是内在维度，`β` 是作者设定的光滑度。与 v1/v2 一般界分开，不证明有噪数据、所有模型生成分数、采样速度或硬件效果。

## 5. 缺口与下一步

以下为本窗终态保留项；不用于候选、正面证据、Books 或无遗漏断言。仅在指定原件或授权变化后定点重开：

- Anthropic、Google Research、Meta/FAIR、Z.ai、百度文心和 MiniMax 的官网历史目录不连续。已经用本窗相邻时间标、可用的技术首页/历史入口、站内主题及具名工件核对；未恢复的部分不写“零命中”。只在取得本日的官方 RSS/分页存档、真实有日期的原始作者页或等证力的连续切片后，按[发现记录的对应入口](../_sources/daily-20250227/DISCOVERY.md#机构目录和同日具名事件)定点重开。
- [CLIP Frequency workshop](https://openreview.net/pdf?id=NDXoM1wYgl)：只核到了 2024 同核心的索引原文，Forum、Note 与直接 PDF 遇到 challenge；缺 Workshop 精确的 §3.3／附录与版本对照，不能确定本窗 synthetic control 是否有足够新增证据。只在能取到作者冻结旧稿的对应页或明确差异说明时重开该事件，不重审已确认的同核心首发。
- [SeTok](https://arxiv.org/abs/2406.05127) 的 Seed 未指定版本登记不足以支持新正文。OpenReview 的历史版本未能验证，只有可定期的、确实改变机制/实验/约束的当日精确正文或作者差异才重开；不因为登记日期追扫整届。

窗外不阻塞：[Alexa+ 技术文](https://www.aboutamazon.com/news/devices/new-alexa-tech-generative-artificial-intelligence) 与 SeTok arXiv v4 的日程均指向北京 02-27 或更晚，分别按精确日期/真实增量由对应日报判定。腾讯混元及指定暂停材料只在用户恢复授权后处理。

## 6. 复核

复核者：主会话（非本日报作者）；Ch31 的实际正文由本日报作者（非写入者）独立对读。

结论：通过

核对 14 个日源与实际触发入口、公告页主题过滤和停止位置；逐项核对 54 个家族在候选与证据中的对应、日期、版本、贡献、证据边界和 Books 处置。分层抽查技术关联偏弱的通用微服务、bandit、边缘设备、模拟与期内替换，抽检不声称覆盖原始列表每条。收紧 LR²Bench 与普通替换的准入、WebGames 的隔离边界和 PICASO 的排列范围，不采该文 §4 的可疑平方上界；确认 olmOCR 只保新增同源 PDF 的续训对照、不重算首发，Ethereal 与 score matching 只纳入精确修订差量。暂停来源不以零命中或不适用替代。Ch31 写后对读核实标签邻接单位、抽样与聚合顺序、假设及代价，与前后的逐标签随机响应及数据污染讨论衔接。V3 结构、候选与证据映射、本地链接和空白检查通过；隔离缺口见 §5。
