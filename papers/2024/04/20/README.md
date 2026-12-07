# Daily Research — 2024-04-20

**规范：** V3
**窗口：** 2024-04-19 ～ 2024-04-19
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-03T12:10:38+08:00

## 1. 结论

本窗三个可复用的设计差额：TriForce 把稀疏历史用在中间提案，完整目标模型仍拥有提交权；LazyDiffusion 把整图编码移出去噪循环，只有掩码覆盖的 latent patches 重复更新；DPO 在 token MDP 中的对数比是软优势，不是逐 token 的真实奖励。三者分别补入 Ch48、Ch24、Ch34，原有完整验证、全图编辑和回答级偏好推导仍成立。EvalGen 的观察用于区分探索时发现新准则与冻结后执行相同准则，未另改书。

本窗 45 个唯一候选家族，39 个首发/厂方发布家族、6 个重要修订家族，共完成 13 项深入、32 项标准审阅。共三处 Books 落地、一项已有覆盖，未运行论文实现或复现。官方宽列表三类共 605 行，只用于主题发现和有界查漏，不当作题摘筛选数或新论文数。历史来源覆盖缺口见 §5。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [官方 RSS](https://openai.com/news/rss.xml) 的 04-14、04-19、04-23 相邻项与 [Instruction Hierarchy](https://openai.com/index/the-instruction-hierarchy/) 的精确 [v1](https://arxiv.org/abs/2404.13208v1) | 已检查 | 网页标 04-19，RSS 19:00 GMT 换算北京时间 04-20，不在本窗 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)、[Alignment News](https://www.anthropic.com/news?subjects=alignment) 的 04-02～04-23 邻近条目及 [Circuits Updates](https://www.anthropic.com/research/circuits-updates-april-2024) author date | 受阻 | 04-26 interpretability 月报不归本窗；历史 Research 04-19 全切片未见 |
| SRC-GOOGLE-AI | [DeepMind p9](https://deepmind.google/blog/page/9/) 四月邻接段、[Google Research 四月页](https://research.google/blog/2024/04/) 月卡读完及两家作者原件；联查同作品的 arXiv 原稿 | 已检查 | Ethics 首发 PDF 与 Gboard 作者 Blog 两族；后发稿/前版不重复 |
| SRC-META-AI | [Meta AI Blog p8](https://ai.meta.com/blog/?page=8) 的原 04-15～04-18 Llama 3 和相邻页日期；[Llama 3 04-18 官方帖](https://ai.meta.com/blog/meta-llama-3/) 与原板署名论文去重 | 已检查 | 列表切片及作者页未见另一窗内独立 Blog 机制，不把 Llama 3 04-18 拖入 |
| SRC-QWEN | [Qwen blog p8](https://qwenlm.github.io/blog/page/8/) 邻接 CodeQwen1.5 04-16 与 110B 04-25，按模型架构/训练/多模态入口定点 | 已检查 | 可见作者档案未命中窗内发布 |
| SRC-DEEPSEEK | [Research](https://www.deepseek.com/)、[VL](https://github.com/deepseek-ai/DeepSeek-VL#2-release)、[V2](https://github.com/deepseek-ai/DeepSeek-V2#2-news)、[API 日志](https://api-docs.deepseek.com/updates/) 拿 03/05 月锚及定点 04-19 | 受阻 | 未恢复历史 04-19 研究流或另一个具名原件 |
| SRC-MOONSHOT | [Kimi Platform Blog](https://platform.kimi.com/blog) 档案最早可见 05-29；[MoonshotAI](https://github.com/MoonshotAI) 长上下文、Agent 的具名材料查日 | 受阻 | 未取得跨目标日档案；后来系列不能代证 |
| SRC-TENCENT-HUNYUAN | 维持暂停，不检查官方或替代入口 | 不适用 | 不在授权范围 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)、[GLM-4 更新](https://github.com/zai-org/GLM-4#project-updates)、[官方日志](https://docs.z.ai/release-notes/new-released) 四月日期与 GLM 架构/应用定点 | 受阻 | 未恢复跨目标日 Research 档；04-14 命名不能当 2024 时间证据 |
| SRC-BYTEDANCE-SEED | [论文目录](https://seed.bytedance.com/en/public_papers)、[Research/Blog](https://seed.bytedance.com/en/research) 分 types 1/2 的 offset 0、20、40 给出的北京时间切片 | 受阻 | 终页提示却只恢复论文 47/52、Blog 2/31；在手记录无 04-19 独立首发证据，不能作零命中声明 |
| SRC-BAIDU-ERNIE | [技术 Blog](https://ernie.baidu.com/blog/zh/)、[官方项目](https://github.com/PaddlePaddle/ERNIE) 定点检查 04-19 及训练/部署 | 受阻 | 当前目录与更新段不覆盖所需历史切片 |
| SRC-XIAOMI-MIMO | [MiMo 官方仓](https://github.com/XiaomiMiMo/MiMo)、[初代 v1](https://arxiv.org/abs/2505.07608v1) 定点时间边界 | 不适用 | 家族 2025 才公开，不把新来源追溯为本窗有效 |
| SRC-MINIMAX | [英文](https://www.minimax.io/blog)/[中文](https://www.minimaxi.com/blog) 与 [Agent Blog](https://agent.minimax.io/docs/techblog)、[官方项目](https://github.com/MiniMax-AI)；已知 [abab6.5](https://www.minimax.io/news/abab65-series) 04-17 | 受阻 | 04-19 原始历史技术档未得 |
| SRC-ARXIV | [原始公告](https://web.archive.org/web/20240419044123id_/https://arxiv.org/list/cs/new) 同日 New/Cross/Replacements 三组读至末尾，按[说明](../_sources/daily-20240420/DISCOVERY.md)限定主题、定位精确版本与查漏 | 已检查 | 宽板 345/30/230，未声称全文或全学科召回 |
| 表外：[Reka](https://reka.ai/news/reka-core-our-frontier-class-multimodal-language-model) | 按 arXiv 新行核 [作者技术报告](https://publications.reka.ai/reka-core-tech-report.pdf) 与同事件首发作者页 | 已检查 | 技术报告已随 04-15 的作者发布公开，不以 04-19 arXiv 再计 |
| 补检：[学术搜索](https://arxiv.org/search/) | 对主候选准确标题、ID、精确 v1 与作者/项目入口查更早同核心原件；不把提交日期或后发表日期作新事件 | 已检查 | 仅用于同族核验，不证明全站遗漏为零 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [TriForce](https://arxiv.org/html/2404.11912v1) | 2024-04-19 | 把小 drafter、同权重但读检索 KV 的中间层、完整 target 串成两级核验，分别摊薄权重与历史读取；2 + 2 + 3 = 7 | 深入完成 | 整合：`INFER-SPECULATIVE-DECODING` [Ch48 验证与历史读取](../../../../books/part-05-inference-system/48-speculative-decoding.md#verification-可以稀疏化但-exactness-不能稀疏化) |
| [From r to Q*: Your Language Model is Secretly a Q-Function](https://arxiv.org/html/2404.12358v1) | 2024-04-19 | 把完整回答偏好在确定性 token MDP 中重写为 soft advantage 的望远镜和，区分累计 reward 与逐 token 奖励身份；3 + 2 + 3 = 8 | 深入完成 | 整合：`TRAIN-DPO` [Ch34 Reward Difference](../../../../books/part-04-training-system/34-dpo.md#从-reward-difference-到-policy-difference) |
| [LazyDiffusion](https://arxiv.org/html/2404.12382v1) | 2024-04-19 | 把全画布上下文编码移出反复去噪，再以不要求连成矩形的 mask latent 集合作为迭代执行单位；2 + 2 + 3 = 7 | 深入完成 | 整合：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24 可编辑状态](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#可编辑状态从-token-槽扩展到时空区域) |
| [EvalGen — Who Validates the Validators?](https://arxiv.org/html/2404.12272v1) | 2024-04-19 | 把人观测错误样例后新增准则和改变原阈值显式分开，要求区分准则发现、判分校准与冻结回归；2 + 2 + 3 = 7 | 深入完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66 Rubric Formation](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#rubric-formationcriterion-execution-与-ranking-必须分层) |
| [MemLLM](https://arxiv.org/html/2404.11672v1) | 2024-04-19 | 在长文生成中将关系三元组的记忆读写时点交给显式生成接口，得以分开定位写错与读错；2 + 2 + 2 = 6 | 标准完成 | 仅报告：关系抽取试验不赋予写入真值或授权 |
| [Joint Calibration and Representation](https://arxiv.org/html/2404.11683v1) | 2024-04-19 | 用机器人自运动给视觉重建补绝对尺度和坐标身份，避免把图像 correspondence 自身当度量几何；2 + 2 + 2 = 6 | 标准完成 | 仅报告：手眼标定配置下的条件分支 |
| [Retrieval-Augmented Embodied Agents](https://arxiv.org/html/2404.11699v1) | 2024-04-19 | 让外部 memory 提供可条件化的领域轨迹片段，而不是直接把近邻动作交给执行；2 + 2 + 2 = 6 | 标准完成 | 仅报告：限具身模仿与特定记忆库 |
| [Language Models Still Struggle to Zero-shot Reason about Time Series](https://arxiv.org/html/2404.11757v1) | 2024-04-19 | 把预测精度、解释生成过程与双序列问答拆开，用无序列条件暴露题面旁路；2 + 2 + 2 = 6 | 标准完成 | 仅报告：合成单变量序列下的评价诊断 |
| [QGen](https://arxiv.org/html/2404.11769v1) | 2024-04-19 | 把 QAT 扰动带来的泛化间隙和精度损失分开，而不假设位数越低越有益；2 + 1 + 2 = 5 | 标准完成 | 仅报告：受假设约束的量化训练诊断 |
| [NonGEMM Bench](https://arxiv.org/html/2404.11788v1) | 2024-04-19 | 把同一模型在 CPU 与 eager GPU 的非 GEMM 占比分开，显示融合与 launch 会改变瓶颈判断；2 + 2 + 2 = 6 | 标准完成 | 仅报告：实测分解不代签优化后 LLM serving |
| [RED-VILLM](https://arxiv.org/html/2404.11865v1) | 2024-04-19 | 保留图像对齐模块的空间先验，把时间适配与视频 token pooling 置于图像支路，减少从头视频预训需求；2 + 2 + 2 = 6 | 标准完成 | 仅报告：窗口和数据源窄，未证明一般视频理解 |
| [LLMs Plan Travels with Formal Verification](https://arxiv.org/html/2404.11891v1) | 2024-04-19 | 将语言约束编译交给 SMT，再用不可满足原因支持有限交互修复；2 + 2 + 2 = 6 | 标准完成 | 仅报告：具体 simulator 与约束模板 |
| [EdgeFusion](https://arxiv.org/html/2404.11925v1) | 2024-04-19 | 在已经压小的扩散 student 上对照 LCM 的数据/蒸馏组合，指出直接移植快采样可能损害质量；2 + 2 + 2 = 6 | 标准完成 | 仅报告：特定 edge 栈，不当通用 NPU 性能 |
| [LD-Pruner](https://arxiv.org/html/2404.11936v1) | 2024-04-19 | 用删单算子后的潜变量变化预先对生成模型做结构剪枝排序，再单独做恢复训练；2 + 1 + 2 = 5 | 标准完成 | 仅报告：潜变量代理不保证多组件或目标语义表现 |
| [Aligning LMs to Explicitly Handle Ambiguity](https://arxiv.org/html/2404.11972v1) | 2024-04-19 | 把模型能否自补充分信息后的不确定度变化用作训练选例，不把所有歧义都写成同一标签；2 + 1 + 2 = 5 | 标准完成 | 仅报告：模型相依训练代理，不当线上真值判定 |
| [CompAct](https://arxiv.org/html/2404.12013v1) | 2024-04-19 | 使常见动词和名词的边际近似保留、组合分布变化，单独看多模态时序泛化；2 + 1 + 2 = 5 | 标准完成 | 仅报告：组合 split 的受限跨模态评价 |
| [Hidden Transfer Parallel Decoding](https://arxiv.org/html/2404.12022v1) | 2024-04-19 | 从中间层生成未来位置的伪 hidden，交最终模型树验证，替代单纯最后层多头草稿；2 + 1 + 2 = 5 | 标准完成 | 仅报告：受限验证与小批生成，不当普遍采样结论 |
| [LongEmbed](https://arxiv.org/html/2404.12096v1) | 2024-04-19 | 把可输入更长 token、保住原来短位置编码和真正找到分散证据区分开；2 + 2 + 2 = 6 | 标准完成 | 仅报告：检索模型和重新索引条件限定 |
| [Structured Neuron-level Pruning](https://arxiv.org/html/2404.11630v1) | 2024-04-19 | 将 Q/K 对应通道视为联合剪枝单元，并用 attention score 的保留目标区分可独立剪的 V；2 + 1 + 2 = 5 | 标准完成 | 仅报告：ViT 的结构剪枝证据 |
| [Planning with Language Models Through the Lens of Efficiency](https://arxiv.org/html/2404.11833v1) | 2024-04-19 | 在可复用小域中一次生成后继函数与目标测试，避免每个搜索节点重新调用 LLM；2 + 2 + 2 = 6 | 标准完成 | 仅报告：重复任务上的局部成本反例 |
| [EN-TensorCore](https://arxiv.org/html/2404.11887v1) | 2024-04-19 | 把阵列复用的乘数编码移出单 PE 重复路径，改变 PE 内门面积与能耗取舍；2 + 1 + 2 = 5 | 标准完成 | 仅报告：综合比较不是 LLM 端到端结果 |
| [FreeDiff](https://arxiv.org/html/2404.11895v1) | 2024-04-19 | 把编辑 guidance 的频带与去噪时段联动，约束局部编辑对低频背景的破坏；2 + 1 + 2 = 5 | 标准完成 | 仅报告：经验频带不是真实空间边界 |
| [AgentCoord](https://arxiv.org/html/2404.11943v1) | 2024-04-19 | 把角色、任务依赖及消息对应提升为人的可检查、可编辑中间表示；2 + 1 + 2 = 5 | 标准完成 | 仅报告：可视化编排不证明多 Agent 可靠执行 |
| [CHANGE](https://arxiv.org/html/2404.12014v1) | 2024-04-19 | 用字形/字音等关系约束模型识别中文字符变体，检验鲁棒性与干净样例代价；2 + 1 + 2 = 5 | 深入完成 | 仅报告：防御型 PLM 局部证据 |
| [StyleBooth](https://arxiv.org/html/2404.12154v1) | 2024-04-19 | 将文本编辑与图例风格放在统一条件接口，并显式构造内容近似保持的成对监督；2 + 1 + 2 = 5 | 标准完成 | 仅报告：风格与内容约束只在训练对照范围内 |
| [How to Benchmark Vision Foundation Models for Semantic Segmentation?](https://arxiv.org/html/2404.12172v1) | 2024-04-19 | 用可比设置检查 probe、端到端微调和域移位是否改变骨干排名；2 + 2 + 2 = 6 | 标准完成 | 仅报告：评价约束不授权全模型最优配置 |
| [Lightweight ViT with Masked Image Modeling](https://arxiv.org/html/2404.12210v1) | 2024-04-19 | 分离下游样本规模和高层表示短板，选择在哪一层增加 distillation 的预训练监督；2 + 1 + 2 = 5 | 标准完成 | 仅报告：小型视觉骨干上的迁移边界 |
| [Length Generalization of Causal Transformers without Position Encoding](https://arxiv.org/html/2404.12224v1) | 2024-04-19 | 以逐 head attention scale 调整随长度变散的读取，区分去掉位置编码与具备无限泛化；2 + 1 + 3 = 6 | 标准完成 | 仅报告：NoPE 小模型和具体长任务约束 |
| [De-DSI](https://arxiv.org/html/2404.12237v1) | 2024-04-19 | 对分片可学习索引做跨模型合并，显露同一 docid 排名与各 shard 自信不可交换；2 + 2 + 2 = 6 | 标准完成 | 仅报告：低规模的分片校准反例 |
| [AlphaLLM](https://arxiv.org/html/2404.12253v1) | 2024-04-19 | 用变长 option、可合并状态及轻 rollout 限制语言树搜索，再让轨迹反馈进入再训练；2 + 2 + 2 = 6 | 标准完成 | 仅报告：绑定可自动评价的数学题、搜索和训练预算 |
| [Self-Denoised Smoothing](https://arxiv.org/html/2404.12274v1) | 2024-04-19 | 让防御模型先处理被扰输入再聚合判断，分开衡量经验稳健与可认证的局部半径；2 + 2 + 2 = 6 | 深入完成 | 仅报告：受限文本任务的防御取舍 |
| [FedEval-LLM](https://arxiv.org/html/2404.12273v1) | 2024-04-19 | 用参与方本地的评委集合监控共享模型，分开报告可判样本比例和可判集准确率；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受限联邦模拟及评委筛选，不认证隐私 |
| [iRAG](https://arxiv.org/html/2404.12309v1) | 2024-04-19 | 将深视频描述推迟到查询触发，明确冷请求和复用之间的费用转移；2 + 2 + 2 = 6 | 标准完成 | 仅报告：预处理与冷热查询对照，不当视频 QA 真值 |
| [Customizing Text-to-Image Diffusion with Camera Viewpoint Control](https://arxiv.org/html/2404.12333v1) | 2024-04-19 | 用目标相机位姿渲染条件特征，而不是让姿态只从文字或身份 embedding 中涌现；2 + 2 + 2 = 6 | 标准完成 | 仅报告：少量物体的生成控制，不是物理几何真值 |
| [Transformer Tricks: Removing Weights for Skipless Transformers](https://arxiv.org/html/2404.12362v1) | 2024-04-19 | 用可逆投影重参数化共享或组合 attention 投影，并明确 MQA/GQA 下非方形路径不能照搬 MHA；2 + 1 + 2 = 5 | 标准完成 | 仅报告：受 skipless 和代数条件约束 |
| [RoboDreamer](https://arxiv.org/html/2404.12377v1) | 2024-04-19 | 将语言组合拆作可重组的 video diffusion 条件，分开视频计划生成与动作实现；2 + 2 + 2 = 6 | 标准完成 | 仅报告：目标条件想象不是任意干预下的转移 |
| [BLINK](https://arxiv.org/html/2404.12390v1) | 2024-04-19 | 用视觉对应、深度顺序与多视角感知切片检查 dense caption 是否能替代原视觉证据；2 + 2 + 2 = 6 | 标准完成 | 仅报告：感知测量与一般多模态榜单分开 |
| [The Ethics of Advanced AI Assistants](https://storage.googleapis.com/deepmind-media/DeepMind.com/Blog/ethics-of-advanced-ai-assistants/the-ethics-of-advanced-ai-assistants-2024-i.pdf) | 2024-04-19 | 把评价宾语分到模型、长期用户交互、部署后的系统影响，说明静态模型代理的盲区；1 + 2 + 2 = 5 | 标准完成 | 仅报告：作者评估框架，不作已验证机制 |
| [Gboard — Private Federated Analytics](https://research.google/blog/improving-gboard-language-models-via-private-federated-analytics/) | 2024-04-19 | 作者发布将词表维护所需的开域统计，分别约束在客户端、只可见匿名聚合的服务端和在研 TEE 路径；2 + 2 + 2 = 6 | 深入完成 | 仅报告：保证按邻接单位和可见域限定 |
| [Can We Edit Multimodal Large Language Models? v5](https://arxiv.org/html/2310.08475v5) | 2024-04-19 | 重要修订：把 reliability 和文字 generality 的连续代理与 exact-match/accuracy 检查并列；不重复评分 | 深入完成 | 仅报告：扩充的是编辑评价，不是新编辑器 |
| [TimesFM v4](https://arxiv.org/html/2310.10688v4) | 2024-04-19 | 重要修订：补小比例目标数据微调和预训练 PatchTST 比较，评价输出 patch 的替代设计；不重复评分 | 深入完成 | 仅报告：时序 foundation 的协议范围 |
| [Beyond Human Data / ReST-EM v4](https://arxiv.org/html/2312.06585v4) | 2024-04-19 | 重要修订：加相同可解题、等条数 human/self 轨迹与每轮 restart/continue 对照；不重复评分 | 深入完成 | 仅报告：可验证任务中条件成立的反例 |
| [ViGoR v2](https://arxiv.org/html/2402.06118v2) | 2024-04-19 | 重要修订：新增多模态长描述之外的 MMHal-Bench 短答评价切片；不重复评分 | 深入完成 | 仅报告：跨输出样式而非通用事实保证 |
| [Chimera v2](https://arxiv.org/html/2402.15758v2) | 2024-04-19 | 重要修订：扩写树验证的 greedy 与 typical 接受语义，排除将二者统称逐采样分布无损；不重复评分 | 深入完成 | 仅报告：精确与近似路径分别核对 |
| [Language Imbalance Can Boost Cross-lingual Generalisation v2](https://arxiv.org/html/2404.07982v2) | 2024-04-19 | 重要修订：加跨语言对应 token 的层级 hidden cosine，补充并限定不均衡比例的内部证据；不重复评分 | 深入完成 | 仅报告：克隆语与自然异语不能互换 |

## 4. 证据与知识整合

以下 arXiv 技术命题只取各链接精确版本的作者证据，未披露或未测试的服务精度、批量、并发和 SLO 不补造，不把论文示例读取当 artifact 核验。两篇机构材料按官方发布日期与公开载体归并。

### [TriForce](https://arxiv.org/html/2404.11912v1)

§3.1–4.3、Fig.3–4、Alg.1：完整 KV 按 chunk 留存；用 query 对块内平均 key 打分后收集原 KV，构造中间 cache，最近条目更新并按 stride/接受信号重建。小模型先加速中间分布的草稿，中间方案近似而非原分布；完整 target 的二次校正仍独占提交。T1 的注意力/acceptance 对照前两层例外并用了 120K/4K，实际实现全层稀疏；needle 上固定淘汰退步，不能把理想 Top-K 做实测。§5 以 Llama2-7B-128K、LWM 和 JF68M，PG-19/NarrativeQA 各 100 条，122K/127K 输入、256 输出，对照 A100 驻留与 4090 CPU offload 各自基线。两种硬件/分母不能相乘；构造索引、全历史驻留、双草稿状态与拒绝回滚仍付费。未测服务到达、SLO 或实现数值等同。Ch48 区分嵌套 proposal 和改变 final target 的稀疏验证；短上下文、低接受或读价不抵时原 spec/AR 继续合理。

### [From r to Q*: Your Language Model is Secretly a Q-Function](https://arxiv.org/html/2404.12358v1)

§3.1、§4.1–4.2、Eq.5–10 与附录证明：状态是完整前缀、动作追加 token、EOS 终止；同起点轨迹、有限终止/边界与 reference 支持下，`β log(π*/πref)=Q*−V*` 是软 advantage，而 `r=Q*−V*(next)`。两者差一个势函数；轨迹级差分能消起点，却不识别唯一 token 奖励。理论称可表示 reward 的等价类，不保证有限模型/离线偏好已学到理想解。§5 的 beam likelihood、训练时代理奖励轨迹与选定开放模型/偏好数据只作例证；更宽 beam 的收益也不证明一般最优，likelihood 对齐并非外部正确性。Ch34 保留 bandit 推导和有限策略集反例，补 token 级解释，不引入每 token 真值。

### [LazyDiffusion](https://arxiv.org/html/2404.12382v1)

§3.1–3.3/Fig.4：mask 与原图经 VAE/ViT 全局编码一次，只交付孔洞相应 encoder outputs；decoder 用原位置、文本和局部全局摘要反复更新被 mask 的 patch，scatter/融合仍单独付费。不等于把背景裁掉，也不承诺 codec 后像素逐点不变。§4.1–4.3/Fig.5 的 1024²、单 A100、通常 50 步 DDPM、同 PixArt 家族再训练全图/512² crop，对照约 10% mask 的全图倍数与大 mask crop 的反转，后者还改变输出锐度；内部 220M、生成掩码和联合训练限制归因。Ch24 在 EditCtrl 等局部分责旁补“全局一次编码 → 非矩形掩码执行”；设备、并发、SLO 等未公开或未测，不把 denoiser 省算当整个 pipeline 性能。

### [EvalGen — Who Validates the Validators?](https://arxiv.org/html/2404.12272v1)

§3.1、4.2 的文本准则先由人选择/编辑，再生成多候选 code/LLM checker，用非逐准则的 thumbs-up/down 校准；好样例被任一断言误拒与坏样例被找到是不同指标。§5.2/T1 两组有限离线流程与 SPADE 对比，标准选择和断言筛选同变。§6–7.3.1、8.1 的 9 人、主要为 NER 的定性观察同时发现新准则与重新解释原准则，且选项内所有实现都可能误译同一意图；既不证明发生频率，也不证明回归集应该跟随模型自改。Ch66 已明确 formation 与执行、版本/holdout 和修改 authority，并警告冻结可能固定误解；此报告保留“探索样例修订后另立版本并重标回归”的具体例证，不重复改章。

### [MemLLM](https://arxiv.org/html/2404.11672v1)

§3.1–3.3、Fig.2–3：以文本及向量存关系，句级写焦点句，读取时发带一个缺槽的关系查询并条件生成；空或过宽结果丢弃。§4.1/T1 在 DocRED 比较普通与微调基线、注入 oracle 写入/查询位置等，首现实体 PPL 改善不能等同事实正确率；oracle 扣除组件不是上线可得信号。读写查找、训练、歧义和陈旧信息存储有成本。Ch77 已分写入、可见性与 commit，论文未给新的长期准入授权。

### [Joint Calibration and Representation](https://arxiv.org/html/2404.11683v1)

§IV-B/C、Alg.1、§V/T1/Fig.4：预训练三维模型输出相对位姿/点云，手臂观测提供末端运动，联合估计尺度和相机外参后转回机器坐标。单 Unitree Z1+廉价 RGB 的桌面点云/尺度与 COLMAP 对照，低图数 COLMAP 可发散；依赖末端位姿及有辨识度的运动，不证明动态场景、低分辨率普遍有效或闭环动作安全。

### [Retrieval-Augmented Embodied Agents](https://arxiv.org/html/2404.11699v1)

§3.2–3.3 的多模态双编码器加多样性约束，检出动作/本体状态后以 cross-attention 条件化 BC 策略；相似 instruction 重复可浪费检索预算。§4/Fig.5–6/T1–4 对模拟 Franka Kitchen、Meta-World/ManiSkill-2 与有限真实 Franka 任务，含模态与同/跨 embodiment 来源消融。记忆覆盖、格式对齐和 BC 共同作用；不是通用跨本体可执行承诺。

### [Language Models Still Struggle to Zero-shot Reason about Time Series](https://arxiv.org/html/2404.11757v1)

§3–6/T1、Fig.3：GPT-4 产数据生成程序及描述不是采集真实因果；四选一病因判断很多模型近随机，单序列 QA 去除序列仍可能作答，手工扰动题与两序列任务更能定位不足。人读无线轴标的图、模型多用数值文本，界面并不等同；context-aided forecasting 的误差改变也不证明理解时间序列机制。

### [QGen](https://arxiv.org/html/2404.11769v1)

§3.1 的局部展开假设独立、零均值量化扰动；§4/T1–4 比较 CIFAR/ImageNet 的 CNN/ViT、失真测试与 sharpness proxy；训练—测试 gap 变小不自动提升绝对准确率，更低位数会改变失真和失败模式。它不验证 LLM 权重分布、PTQ、低比特执行或吞吐。

### [NonGEMM Bench](https://arxiv.org/html/2404.11788v1)

§3/T1–3 定义模型与 profile，§4.4/Fig.8–12 在不同 CPU/GPU 配置（含数据中心 A100）对 GPT2、BERT、Llama2-7B 做分解；显式 GELU/归一化的 eager 路径可能拆成多个 launch。占比不是同一绝对时延，也不能外推编译融合、量化、prefill/decode 调度和生产并发。

### [RED-VILLM](https://arxiv.org/html/2404.11865v1)

§3.2–3.4 的时空 pooling 与 temporal adapter；§4.1–4.4/T3–7 在 LLaVA/Qwen-VL 与 100k ActivityNet 指令（中文翻译/审查）比较模块去除、帧数/ token 数。仅空间特征在部分 spatial 指标接近但时序不足；不同数据、判分和采样不是等预算训练证明。

### [LLMs Plan Travels with Formal Verification](https://arxiv.org/html/2404.11891v1)

§3.1–3.2 将数据、约束生成和检查分责，由 solver 判翻译后的公式。§5/T2–4 有 180 validation/1,000 test 可解查询与 39/12 小组不可解实验，对照无理由/反馈/solver；交互主要是模拟偏好及有限迭代。即使 satisfiable，误译需求、错数据和真实预订仍未验证。

### [EdgeFusion](https://arxiv.org/html/2404.11925v1)

§3–4、附录 E/T11：以 BK-SDM 为 student，比普通抓取数据与强生成器合成图文，再做 LCM 蒸馏与部署优化；COCO two-step 对照能定位迁移失败，但训练来源、量化和设备路径同时影响结果。设备的单例测量并非任意 NPU、尺寸、编译后端或并发 SLO。

### [LD-Pruner](https://arxiv.org/html/2404.11936v1)

§2/Fig.2 隔离改算子，比较原始和扰动生成 latent 的分布距离，再联合裁剪与微调。§3–4/T1–3 在 SD/COCO、无条件脸图/音频检查速度与 FID，保留从头训练严重反侧；一次删改的排序不等组合最优。校准采样、重训和全采样工作仍计费，未核服务并发。

### [Aligning LMs to Explicitly Handle Ambiguity](https://arxiv.org/html/2404.11972v1)

§3.1–3.4 用 self-disambiguation 后的平均 token entropy 差挑样，本质是被测模型的代理不是语义信息增益真值。§4–6/T1–3 比较 Llama2、Mistral 的 AmbigQA 与 OOD，真值选样在部分域更好，随机选择较差；保留过度要求澄清与短答质量的权衡，不能一般化到更大模型。

### [CompAct](https://arxiv.org/html/2404.12013v1)

§2.1 对 EK-100 厨房数据以 MCD 构造 atom 近、compound 远的分割；§3–6/T1–5 分下一叙述、atom 分类、随机 split。声画/物体信息可帮助而随机切分明显更容易；厨房端域及预训练背景混杂，不推普遍视觉因果或机器人执行。

### [Hidden Transfer Parallel Decoding](https://arxiv.org/html/2404.12022v1)

§3.2–3.3 把过去 hidden 映射至未来伪状态后继续经过模型后段，同时保留验证路径的因果 tree mask。§4/T1 的有限模型数据和 Medusa/自推测对照给 accepted progress 与墙时，不能把中层草稿、更优接受长度或验证名义推广到任意温度、精度和服务排队。

### [LongEmbed](https://arxiv.org/html/2404.12096v1)

§3 两项合成及四项现实检索任务；§4.2/Fig.4 通过原位置重用/插值初始化，额外训练可只更新新增 APE rows，在旧位置、同其他参数下保持旧映射；§4.3–5 区分 RoPE 的 NTK/SelfExtend、仅分块和额外训练。32K 尺寸不等任意证据召回；输入池化、吞吐和 embedding/索引兼容需独立回归。

### [Structured Neuron-level Pruning](https://arxiv.org/html/2404.11630v1)

§3.2–3.3 同一通道的 Q/K 外积参与相关性排序，SVD 比较目标不是保持所有 softmax 值；V 用另一冗余准则。§4 的 DeiT/ImageNet、RTX3090/Jetson Nano 对照提供有限质量/速度取舍；标定排序及微调费用未反映在推理数字中，不签任意 decoder/GQA。

### [Planning with Language Models Through the Lens of Efficiency](https://arxiv.org/html/2404.11833v1)

正文 Complexity/Proposed Approach 与 Fig.1 对比按节点询问的上界账本。24 点由 DeepSeek-Coder-33B 在人工辅助下生成两个函数，5 组实现由 BFS 查 1362 实例，与 ToT 题集相对照；有解、无解和总时钟口径限此域，无跨环境可移植或自动安全声明。

### [EN-TensorCore](https://arxiv.org/html/2404.11887v1)

§3.1/Fig.3 将重复乘数前编码在阵列侧共享，再导入乘法单元；复用与分发受拓扑条件制约。§4 比对仿真/综合的多档 TCU，计面积和能效变化；未测真实 LLM kernel 的 launch/内存、规格变化对频率或服务的综合结果。

### [FreeDiff](https://arxiv.org/html/2404.11895v1)

§4.1–4.2/Fig.2–4 的 Stable Diffusion v1.5 诊断支持前期 guidance 低频偏置；随后按时段改引导频带，而非更换全图模型。§5 对多种编辑器/图像、保真与目标遵从作对照，经验设置及频谱先验不等无限场景可用，不认证遮罩外像素精确。

### [AgentCoord](https://arxiv.org/html/2404.11943v1)

§3 的形成研究与 §4–6 原型/用户实验对比，生成初始协调计划后人工可改角色、依赖、输出关系，再观察执行。可理解性与实验任务体验不等计划可验证或授权正确；不从可视化获取对执行安全或治理自动化的结论。

### [CHANGE](https://arxiv.org/html/2404.12014v1)

仅采用防御侧。§3 的字符变体图和训练接口，§5.2/T1–3 分报 Tnews、AFQMC、Message 内容的干净与受扰 macro-F1；干净分并非项目全域拉升。§6 域迁移及图维护限制；不是 LLM 助手注入防护或通用认证，不引用制造规避的样例。

### [StyleBooth](https://arxiv.org/html/2404.12154v1)

§3.1–3.2/Fig.2–3：图例 patch 经对齐层加入文本条件，训练用 style–destyle 回路与质量筛选形成配对。§4 的文本/图例/组合编辑和数据质量对照支持接口可用；样本来自生成及筛选流程，不能保证未见内容、实例真值或主体与背景真正解耦。

### [How to Benchmark Vision Foundation Models for Semantic Segmentation?](https://arxiv.org/html/2404.12172v1)

§3.2–3.4 与 §4 比 frozen encoder/linear probe、端到端、线性/Mask2Former、patch 尺度和 ADE20K、VOC、Cityscapes/GTA V；端到端简单 decoder 可节省受测费用，但线性 probe 和域移位的顺序不稳定。patch 重采样和数据依赖限制所有 VFM 或多模态任务外推。

### [Lightweight ViT with Masked Image Modeling](https://arxiv.org/html/2404.12210v1)

§III 比 ViT-Tiny 的 MAE、BEiT、BootMAE、MaskFeat 与 MoCo/DINO，以及数据足/少时微调；§IV 以线性探针/层间表示诊断高层不足，§V 蒸馏结合原目标。不同配方和师模型额外成本限制单因素解释；不是大模型统一预训练结论。

### [Length Generalization of Causal Transformers without Position Encoding](https://arxiv.org/html/2404.12224v1)

§2.3–3.2/Fig.2–4 的 entropy 观察与分 head 训练仅改 attention scale；§4 在 1.1B TinyLlama 配方的 100B/2K 训练与 passkey、语言建模、LongBench 对照，基线仍有学习率差异。单一全局 scale 有长度上限；部分消融 PPL 好却回读差，NoPE 尚不及强 RoPE 且不省二次 attention。

### [De-DSI](https://arxiv.org/html/2404.12237v1)

§IV-A/B 用 T5-small 拟合 query→docid，固定原有文档上的新查询不是端到端文档新增；10 shard 并行再合并在 Top-5 接近、Top-1 明显跌于单模型/已知 shard。负侧提示比分校准和 fan-out 要另算，不证明生产网络可用、内容访问权限正确或新文档即时可检索。

### [AlphaLLM](https://arxiv.org/html/2404.12253v1)

§4.3–4.5 的 option/重要性预算、state merge 和多 critic，把路径奖励与采样结果分开；§5/T2 用 GSM8K、MATH 小测试子集、LLaMA-2 70B/WizardMath 与最终答案信号、一定设置的外部工具。轨迹、搜索、初始评估与二次优化都计费；所谓自举不是无监督，数学分数不证明任意任务能自评。

### [Self-Denoised Smoothing](https://arxiv.org/html/2404.12274v1)

仅审防御协议。§3–4 的扰动后去噪加聚合与 §4 认证口径不同；证书绑定指定词级距离、分类对象和置信条件，不证明自由生成或真实工具操作安全。附录 B/§7 显示拒绝与误读会混淆安全分，重复调用/认证和去噪有额外成本。

### [FedEval-LLM](https://arxiv.org/html/2404.12273v1)

§2.6–2.7 先检查同一对答案交换顺序后的一致性，丢弃矛盾判断，再按有效评委投票及有效人数权重合并，对比本地和共享模型。§3 的八客户 LLaMA-7B 模拟、十轮与两个任务上把「有效多少」与「只在有效样本上有多准」分开；按此筛选会换分母，且一致票可能同源有偏。报告内保本地评估拓扑与人工比较，不由不调用外部服务推出形式隐私或真实跨机构安全。

### [iRAG](https://arxiv.org/html/2404.12309v1)

§III–IV 持久保存轻量物体索引，查询重排后详细描述选中 clip，缓存回填；FAISS/DETR/GRiT pipeline 的 ingest 至 query 的开销转移在前几问最明显。VQA-v2 拼接序列与 MSRVTT 的 recall@k 是和预处理 baseline 的 clip 重叠，后者并非人工真值；选错 coarse clip 仍会丢信息，不背书重要事件完整检出。

### [Customizing Text-to-Image Diffusion with Camera Viewpoint Control](https://arxiv.org/html/2404.12333v1)

§3.2/Fig.2–3 的 FeatureNeRF 用多视图/位姿聚合生成目标射线特征，再消费给 SDXL 优化；§4 用新视角与文字控制的保真/对齐对照。训练/参考需要物体视图与位姿，超出覆盖姿态可失真，也不构成多次生成 3D 一致性或可动作的环境模型。

### [Transformer Tricks: Removing Weights for Skipless Transformers](https://arxiv.org/html/2404.12362v1)

§1–3/Fig.1–3 区分平行/串行及方阵要求；§4 只指出有限数值验证及 Mistral 方阵可逆。原有 residual 拓扑、不可逆/病态投影和低精度执行不是这条代数条件；参数减少数只在设定的 skipless 反事实，不是普通 Mistral 实测延时。

### [RoboDreamer](https://arxiv.org/html/2404.12377v1)

§2.1/3.1–3.3 把解析出的简单语言关系组合成 diffusion scores，可与目标图/草图联合；不是直接 action-conditioned transition。§4/T1–2 比 AVDC、HiP 和无解析，同文字比较主要 RT-X 目标组合、视频偏好和模拟执行；组成分布内与合成无冲突是前提，物理真实或普遍 compositionality 未验证。

### [BLINK](https://arxiv.org/html/2404.12390v1)

§3–4/Fig.6–7/T1–2，3,807 道、14 项视觉任务；dense caption+文本 GPT-4 在此近随机，却更能解某些旧榜。图拼接、visual prompt 参数、答案解析和有限人类/专业模型比较影响难度；不从特定评测推出语言倒逼因果或感知已全部缺失。

### [The Ethics of Advanced AI Assistants](https://storage.googleapis.com/deepmind-media/DeepMind.com/Blog/ethics-of-advanced-ai-assistants/the-ethics-of-advanced-ai-assistants-2024-i.pdf)

[同日官方发布](https://deepmind.google/blog/the-ethics-of-advanced-ai-assistants/)链接 2024-04-19 PDF；[后发 arXiv](https://arxiv.org/abs/2404.16244v1) 不重复计。作者 Ch19.2–19.4、尤其 pp.191–193 说明模型层指标能预警，不能直接证长期用户/人群结果，提出分层、纵向及分 actor 的采证。没有新受控原型、基准或效果证明；当前 Ch66/Ch84 已区分局部评价、真实交互及部署证据，不引伦理综述作工程验收。

### [Gboard — Private Federated Analytics](https://research.google/blog/improving-gboard-language-models-via-private-federated-analytics/)

作者 04-19 文章分别公开 linguist 词表更新、开域 OOV 的 LDP/匿名聚合与稀疏人群条件下的在研 TEE。限定支撑来自 [精确 v2](https://arxiv.org/html/2404.11607v2) §2–4、Alg.2、Thm.1–2，分 item-level 与 user-level、单条本地保证与在仅见聚合时可推的中心界；用途是词的频数，不是 LLM→用户原始文本。分支还需 cohort、贡献上限/聚合信任与小语种样本。英/印 OOV 覆盖与西班牙词典效果是不同干预，不合并。更早 [v1](https://arxiv.org/html/2404.11607v1) 已有 trie、同数值及匿名条件；本窗把厂方部署/在研路径报告和 v2 说明合并为一族，不称 v2 首创新机制、不据此断言现实中采用了某特定中央信任方案。

### [Can We Edit Multimodal Large Language Models? v5](https://arxiv.org/html/2310.08475v5)

同板替换事件。[v4](https://arxiv.org/html/2310.08475v4)→v5 §4.1 表补 exact-match/accuracy 以对照原替代分数；有非零代理但 exact 等于零的行，不能直接拿容忍部分匹配的编辑指标给行为承诺。保不同模态输入、泛化与 locality 的分母，不把表值变化写成参数化机制变了。

### [TimesFM v4](https://arxiv.org/html/2310.10688v4)

[v3](https://arxiv.org/html/2310.10688v3)→v4 §5/T1、附录 A.3–4/T2 增 pretraining mixture、ETT 10% 数据 adaptation 和预训练 PatchTST 对照；组合了训练混合、模型与 horizon，不能视为只改 patch 的隔离消融。Zero-shot 和已见目标训练切片须分开，covariate 及概率预测限制保留。

### [Beyond Human Data / ReST-EM v4](https://arxiv.org/html/2312.06585v4)

[v3](https://arxiv.org/html/2312.06585v3)→v4 §5.3/Fig.6–8；同约 5K 已能生成正确解的题，每题一条 human 或模型解，并比较多样本/更多轮。PaLM 2-S* 的每轮基座重启与连续微调在 APPS 近、HumanEval transfer 不同。筛到的可解题、验证器、生成预算和测试人口不代表未解题或不可验证任务，不能广义宣称机器数据一定更优。

### [ViGoR v2](https://arxiv.org/html/2402.06118v2)

[v1](https://arxiv.org/html/2402.06118v1)→v2 §4.4/T2 加 96 道 OpenImages 短答，保 COCO 长描述 GPT-4V 排名与 POPE/MME 规则评价各自身份；与仅 RLHF 版本的 LLaVA-RLHF 比较不匹配全部数据预算，短答参照/评委不能代签事实真值。不是新 reward mechanism。

### [Chimera v2](https://arxiv.org/html/2402.15758v2)

[v1](https://arxiv.org/html/2402.15758v1) 已含两类解码实验；v2 §4.3–4.4 进一步明示 greedy 与 typical 的候选过滤，§5.3/T2–3 不提供 exact rejection/residual sampling 的分布证明。相同 verifier 输出 logits 不保证经过阈值后的发射 law；仅核论文声明，未验代码或硬件，不把文字补述当算法更换。

### [Language Imbalance Can Boost Cross-lingual Generalisation v2](https://arxiv.org/html/2404.07982v2)

[v1](https://arxiv.org/html/2404.07982v1)→v2 新 T2 用并行、token 对应可知的 clone/EN/FR 检查层级相似；中层可变近，末层可不随之增加，真实不同语言的梯度反侧仍在附录 F。这是代理诊断而非数据比例唯一因果，不能把更易对齐的合成词表外推训练配方。

## 5. 缺口与下一步

本窗终态保留项不用于正面证据、Books 或无遗漏断言。

- [Anthropic](https://www.anthropic.com/research) 与 [DeepSeek](https://www.deepseek.com/)：可查邻接官宣不覆盖各自 04-19 Research；需要各家的当期目录页，或可核公开日期的同窗正式技术正文，才分别重开对应来源。
- [Kimi](https://platform.kimi.com/blog)、[Z.ai](https://www.zhipuai.cn/zh/research)、[ERNIE](https://ernie.baidu.com/blog/zh/) 与 [MiniMax](https://www.minimax.io/blog)：现有历史边界和具名项目不足以证明其 04-19 研究流；只在各自可复查的当期历史技术目录或带公开日期的具名原件到手后重开对应行，不以新版型号、当前首页或二手报道代替日期证据。
- [ByteDance Seed](https://seed.bytedance.com/en/public_papers)：需要覆盖 04-19 且能解释 Type 1/2 总数差的官方分页，或具名 Seed 窗内原文。当前不能确定缺的是实际记录、过滤条件还是迁移档案。暂停源不在恢复范围。

窗外定点交接：OpenAI Instruction Hierarchy 的官方 RSS 在北京时间 04-20，交报告日 04-21 核验公开正文与 arXiv 事件顺序；Reka 04-15 官方报告不进此日，若其真实窗口需处理，只重开对应日报，不改既有归属。

## 6. 复核

复核者：`root`（未撰写原稿的独立复核角色）。
结论：通过

核对当日原榜、机构首公开和全部候选的证据/处置，定点比较重要修订，及同家族的 Gboard v1 研究与次日官方部署说明。抽检 Reka 早公开、工程范围外条目、窄实验、版本包装与非防御增量的排除，未把 DeepMind 的分层评价建议写为实验证明。三处 Books 由主会话写入，报告作者非写作者独立核对实际段落、精确原文和上下文。核实保持完整 KV 的最终提交权、终止势条件、局部 latent 改写与最终像素的区别；章节不采无条件净提速、逐 token 独立真奖励或像素硬不变。
