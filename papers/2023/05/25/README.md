# Daily Research — 2023-05-25

**规范：** V3
**窗口：** 2023-05-24 ～ 2023-05-24
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-25T14:02:28+08:00

## 1. 结论

本日验收 63 个首次家族与 17 项实质修订；原榜 847 个 ID 不是候选量。QLoRA 分开低比特权重存储、反向和分页；多路辩论、带错答案续写和独立重问不共享同一正确性读数。Sophia 已整合 Ch28，cuSync 已整合 Ch49，两处实际段均通过独立 POST。MMS、NORM 不重复认领旧正文或产物；[整日独立复核](../_sources/daily-20230525/FINAL_INDEPENDENT.md)通过。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [官方 News RSS](https://openai.com/news/rss.xml)现有 1,492 个条目按原时区过滤北京 05-24，零项 | 已检查 | 仅可见 feed，不证明历史研究目录无遗漏 |
| SRC-ANTHROPIC | 已读 [Circuits 同期真回放](https://web.archive.org/web/20230524180809id_/https://transformer-circuits.pub/2023/may-update/index.html)、[Dreams 真回放](https://web.archive.org/web/20230524193011id_/https://transformer-circuits.pub/2023/interpretability-dreams/index.html)，两者捕获均晚于本窗 UTC 上界；后者是已有研究方向的重述 | 受阻 | Circuits 初步的新实验缺能界定北京时间公开日的一方原件；不使用现代日期迁移的共同午夜推定；缺本窗官方研究目录 |
| SRC-GOOGLE-AI | [官方日期窗 Atom](https://blog.research.google/feeds/posts/default?published-min=2023-05-23T16%3A00%3A00Z&published-max=2023-05-24T16%3A00%3A00Z&max-results=50)一项，代码评审博客 `published=2023-05-23T10:51:00.007-07:00`，落北京 05-24，已准入并核技术证据。Google Publications 05-26 后邻有页，无其静态数据；DeepMind Research 当窗精确 CDX 未恢复 | 受阻 | Atom 不能替代两个研究目录，[查询端点](../_sources/daily-20230525/DISCOVERY.md#机构日期与下次恢复) |
| SRC-META-AI | [Meta Newsroom 日期查询](https://about.fb.com/wp-json/wp/v2/posts?after=2023-05-23T00:00:00&before=2023-05-25T23:59:59&per_page=100&_fields=link,date,date_gmt,title)返回空集；[FAIR 同窗真实回放](https://web.archive.org/web/20230524060553id_/https://ai.facebook.com/research/)只有六条无日期队列的精选；MMS 技术正文在 arXiv #67 | 受阻 | 精选页不代技术目录；尚无定日的更早版本正文 |
| SRC-QWEN | [官方 04-11 Tongyi 介绍](https://www.alibabacloud.com/en/press-room/alibaba-cloud-unveils-new-ai-model-to-support)证已存在；本窗查 Qwen 博客和阿里云 Press Room 精确 CDX，均空 | 受阻 | 缺本窗机构目录或确切日期技术原件 |
| SRC-DEEPSEEK | [DeepSeek](https://www.deepseek.com/)站和 DeepSeek-LLM 仓的精确日期 CDX 均空 | 受阻 | 缺本窗机构目录或确切日期技术原件 |
| SRC-MOONSHOT | [官方 Kimi](https://platform.kimi.com/blog)、Moonshot 旧域及官方 GitHub 精确日期 CDX 均空 | 受阻 | 缺本窗技术发布目录或可裁历史原件 |
| SRC-TENCENT-HUNYUAN | 用户要求暂停，不访问 | 受阻 | 待用户明确解除暂停 |
| SRC-ZAI | [ChatGLM-6B 官方日期页](https://github.com/zai-org/ChatGLM-6B/commits/main?since=2023-05-23&until=2023-05-25)四个北京时间 05-24 的提交；实际对读四份差分，见[侧车](../_sources/daily-20230525/DISCOVERY.md#机构日期与下次恢复) | 受阻 | 所见是 README 说明、中文许可文字及社区收录，不证新技术或执行限制；缺同期机构目录 |
| SRC-BYTEDANCE-SEED | [Seed 2023 年 API](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&page_token=0&count=20&order_desc=true)论文及博客按 US/CN 四切片 11/0/0/0，无下一页。精确 `PublishDate` 北京 05-24 零 | 已检查 | 仅现行年份切片，不代表机构全历史 |
| SRC-BAIDU-ERNIE | [ERNIE develop 日期页](https://github.com/PaddlePaddle/ERNIE/commits/develop/?since=2023-05-23&until=2023-05-25)真实返回 `commitGroups=[]` | 受阻 | 仅单分支；缺同期官方技术发布目录 |
| SRC-XIAOMI-MIMO | [小米官方一季度披露](https://www1.hkexnews.hk/listedco/listconews/sehk/2025/0527/2025052700616.pdf#page=3)明确首代 MiMo 于 2025 年 4 月开源 | 不适用 | 仅 MiMo 来源，不扩大为小米全集团结论 |
| SRC-MINIMAX | [官方 MiniMax Blog](https://www.minimax.io/blog)英文、中文及早期站主页精确日期 CDX 均空 | 受阻 | 缺本窗官方发布目录 |
| SRC-ARXIV | 双真回放为 `announced Wed, 24 May 23`；同序 847 ID，New 538/Cross 59/Replace 250，1–847/847。登记切片 1,036 项、4 页；按[实际主题停止点](../_sources/daily-20230525/DISCOVERY.md#作者来源停止及最后六个-new)查题摘、确版和具名修订，两个 Cross 以实际原榜和独立日期上/下界核定 | 已检查 | 限该榜及实际检索主题；其余宽榜未逐条读摘要或完整版本，登记/提交不充作公告或站外首公开 |

## 3. 候选与判断

验收表：63 个首次家族（60 New、2 Cross、1 机构）和 17 项重要修订；同家族修订不重复评分。Books 处置为 2 整合、3 已有覆盖、75 仅报告。具名排除及范围外线索只留来源侧车。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Measuring and Narrowing the Compositionality Gap in Language Models v2](https://arxiv.org/pdf/2210.03350v2) | 2023-05-24 | 重要修订：新增同模型两种分解方式的生成 token 与任务质量对照；不重复评分 | 深入完成 | 仅报告：只限两项数据和一次较后模型部署，不作为分解策略的普遍成本前沿 |
| [Large Language Models are Better Reasoners with Self-Verification v3](https://arxiv.org/pdf/2212.09561v3) | 2023-05-24 | 重要修订：把后置验证加入 SC/PAL 候选生成分支并披露候选包含正确答案的前提；不重复评分 | 深入完成 | 仅报告：候选排序实验证据，不把同一 LLM 当独立验证器 |
| [Rethinking the Role of Token Retrieval in Multi-Vector Retrieval v2](https://arxiv.org/pdf/2304.01982v2) | 2023-05-24 | 重要修订：增加 LoTTE、MIRACL 两种检验，隔离训练语种、基座规模与跨语种测试；不重复评分 | 深入完成 | 仅报告：对特定检索器适用面的新证据，不改变召回或排序接口，也不等实测服务费用 |
| [Understanding Differential Search Index for Text Retrieval v2](https://arxiv.org/pdf/2305.02073v2) | 2023-05-24 | 重要修订：补无重复文档假设和共享 reranker 偏差限制；不重复评分 | 深入完成 | 仅报告：收窄已有评估，不解释为新增 DSI 机制，也没有验证动态索引身份或真实相关性 |
| [Stateful Memory-Augmented Transformers for Efficient Dialogue Modeling v2](https://arxiv.org/pdf/2209.07634v2) | 2023-05-24 | 重要修订：独立限制段及重放伪代码被删，不能把旧失败证据或复现义务随之移除；不重复评分 | 深入完成 | 仅报告：版本披露与局部复现限制，不证新的记忆状态操作 |
| [MM-SHAP: A Performance-agnostic Metric for Measuring Multimodal Contributions in Vision and Language Models & Tasks v2](https://arxiv.org/pdf/2212.08158v2) | 2023-05-24 | 重要修订：更正同一 foil 例中不同模型对词项贡献的方向；不重复评分 | 深入完成 | 仅报告：局部实例纠错，不是因果、忠实或通用模式判断 |
| [Language Models Meet World Models: Embodied Experiences Enhance Language Models v2](https://arxiv.org/pdf/2305.10626v2) | 2023-05-24 | 重要修订：附录公开不同受测小任务的分项明细及反向结果；不重复评分 | 深入完成 | 仅报告：限善意虚拟环境的迁移证据，不据此修改真实环境、执行或安全机制 |
| [QLoRA: Efficient Finetuning of Quantized LLMs v1](https://arxiv.org/pdf/2305.14314v1) | 2023-05-24 | 冻结 4-bit 基座与可训练适配器分工，量化格式、常数和峰值分页各自计费；3+3+3=9 | 深入完成 | 已有覆盖：`TRAIN-LORA` [Ch30 QLoRA 冻结权重存储](../../../../books/part-04-training-system/30-lora.md#qlora-进一步减少冻结权重存储)，现文已保留反向及三种减存职责 |
| [Sophia: A Scalable Stochastic Second-order Optimizer for Language Model Pre-training v1](https://arxiv.org/pdf/2305.14342v1) | 2023-05-24 | 低频对角曲率估计加逐坐标截幅，在步时更长与总收敛时间之间取舍；3+2+3=8 | 深入完成 | 整合：`TRAIN-PRETRAINING` [Ch28 一次 training step 的状态流](../../../../books/part-04-training-system/28-pretraining.md#一次-training-step-的状态流)，独立 POST 已通过 |
| [Towards A Unified View of Sparse Feed-Forward Network in Pretraining Large Language Model v1](https://arxiv.org/pdf/2305.13999v1) | 2023-05-24 | 分开稀疏 FFN 块大小和路由打分方式，比较理论训练算量、质量和负载风险；2+2+2=6 | 标准完成 | 仅报告：受测块与评分组合，不以计算量代替真实通信/执行 |
| [Query Rewriting for Retrieval-Augmented Large Language Models v1](https://arxiv.org/pdf/2305.14283v1) | 2023-05-24 | 固定搜索器与 reader，独立训练查询改写来适应召回与回答；2+2+2=6 | 标准完成 | 仅报告：具名搜索与 QA 的对照，不以局部 F1 保证普遍召回或授权 |
| [RET-LLM: Towards a General Read-Write Memory for Large Language Models v1](https://arxiv.org/pdf/2305.14322v1) | 2023-05-24 | 用外部写入及查询三元组表达状态，分开参数内化与可查询历史；2+2+2=6 | 标准完成 | 仅报告：定性原型，不能推出持久状态的一致性或规模保证 |
| [Improving Factuality and Reasoning in Language Models through Multiagent Debate v1](https://arxiv.org/pdf/2305.14325v1) | 2023-05-24 | 同底模多个实例互读并改答，分别比较同模型投票与单例反思；2+2+2=6 | 标准完成 | 仅报告：非同调用预算，不把收敛/多数当独立事实验证 |
| [Two Failures of Self-Consistency in the Multi-Step Reasoning of LLMs v1](https://arxiv.org/pdf/2305.14279v1) | 2023-05-24 | 用自输出识别和子解析是否进入整题解析两种反事实拆开正确率与一致性；2+2+2=6 | 标准完成 | 仅报告：四种 GPT-3 尺度和具名模板，不是所有一致性采样失败的结论 |
| [How Language Model Hallucinations Can Snowball v1](https://arxiv.org/pdf/2305.13534v1) | 2023-05-24 | 误答后的自洽解释含可独立否定的后续断言，条件分母与整体错率不同；3+2+2=7 | 深入完成 | 已有覆盖：`AGENT-REFLECTION` [Ch80 检查独立性与可见信息](../../../../books/part-07-agent/80-reflection.md#先分清检查独立性与可见信息)，已区分当前续写与隔离重验 |
| [Do All Languages Cost the Same? Tokenization in the Era of Commercial Language Models v1](https://arxiv.org/pdf/2305.13707v1) | 2023-05-24 | 用同义语料分别看每语 token、上下文和任务质量，价格用当时每 token 口径估计；2+2+2=6 | 标准完成 | 仅报告：当年价目与有限语料的估算，不将成本差当服务价格或能力通则 |
| [Perception Test: A Diagnostic Benchmark for Multimodal Video Models v1](https://arxiv.org/pdf/2305.13786v1) | 2023-05-24 | 将时序、因果、记忆和空间技能拆评；同一标签任务须声明模型实际看到的帧与模态；2+2+2=6 | 标准完成 | 仅报告：小人评和视频抽样协议，不以聚合分估人模全模态差 |
| [Aligning Large Language Models through Synthetic Feedback v1](https://arxiv.org/pdf/2305.13735v1) | 2023-05-24 | 用模型/提示配置形成合成偏好监督，同时留人工偏好和自然语言能力反向切片；2+2+2=6 | 标准完成 | 仅报告：有限偏好代理与训练分工，不替真人真值或部署验收 |
| [WikiChat: A Few-Shot LLM-Based Chatbot Grounded with Wikipedia v1](https://arxiv.org/pdf/2305.14292v1) | 2023-05-24 | 断言验证与外部新信息检索各做一支，按近期、头尾题材分别检查；2+2+2=6 | 标准完成 | 仅报告：具名冻结索引与模拟对话验证，不保事实无错或生产延迟 |
| [Resolving code review comments with ML](https://research.google/blog/resolving-code-review-comments-with-ml/) | 2023-05-24 | 把建议出现、预览、应用及人工解决合并冲突分别记录，验证漏斗不以采用代正确性；2+2+2=6 | 标准完成 | 仅报告：真实但封闭的普通代码编辑工作流，生产率试验尚未完成 |
| [A Framework for Fine-Grained Synchronization of Dependent GPU Kernels v1](https://arxiv.org/pdf/2305.13450v1) | 2023-05-24 | 保不同 kernel，用 tile/row 就绪替整个 producer 的屏障，把尾波与前波重叠；2+3+3=8 | 深入完成 | 整合：`INFER-TENSORRT-LLM` [Ch49 融合范围与调度粒度](../../../../books/part-05-inference-system/49-tensorrt-llm.md#融合范围与调度粒度都受真实资源约束)，独立 POST 已通过 |
| [Small Language Models Improve Giants by Rewriting Their Outputs v1](https://arxiv.org/pdf/2305.13514v1) | 2023-05-24 | 外置小模型不只选已有候选，还能合并和改写；2+1+2=5 | 标准完成 | 仅报告：给定任务与大模型候选成本，改写并非校验 |
| [Not All Image Regions Matter: Masked Vector Quantization for Autoregressive Image Generation v1](https://arxiv.org/pdf/2305.13607v1) | 2023-05-24 | 以图像块重要性减少离散序列，再显式预测位置并恢复网格；2+2+2=6 | 标准完成 | 仅报告：掩码和重建目标的配套代价及局部 FID 边界 |
| [Can Large Language Models Infer and Disagree Like Humans? v1](https://arxiv.org/pdf/2305.13788v1) | 2023-05-24 | 把多数标签正确率和人类分歧分布分开，对比采样与 logprob 的读出；2+1+2=5 | 标准完成 | 仅报告：受测 NLI 标签及人口，不当普遍不确定性校准 |
| [Flexible Grammar-Based Constrained Decoding for Language Models v1](https://arxiv.org/pdf/2305.13971v1) | 2023-05-24 | 将输入相关实体候选送入语法约束并保留有界 beam 的拒真边界；2+2+2=6 | 标准完成 | 已有覆盖：`INFER-SGLANG` [Ch51 结构化生成状态](../../../../books/part-05-inference-system/51-sglang.md#structured-generation-也是-runtime-state) |
| [Memory-Efficient Fine-Tuning of Compressed Large Language Models via sub-4-bit Integer Quantization v1](https://arxiv.org/pdf/2305.14152v1) | 2023-05-24 | 固定整数量化权重，仅适配任务的反量化 scale；2+2+2=6 | 标准完成 | 仅报告：特定量化设置和任务负载，不推出一般 LoRA/QAT 替代 |
| [clembench v1](https://arxiv.org/pdf/2305.13455v1) | 2023-05-24 | 分开受控交互的规则完成率和有效回合上的任务质量；2+1+2=5 | 标准完成 | 仅报告：固定对话游戏及配对，条件质量不替总体成功或执行可靠性 |
| [Instruct-Align v1](https://arxiv.org/pdf/2305.13627v1) | 2023-05-24 | 新语言对齐训练与旧任务回放分别控制，更多回放不保证改善；2+2+2=6 | 标准完成 | 仅报告：BLOOMZ-560M 和具名分类数据，不改变一般持续 SFT 的留出规则 |
| [MixAlign v1](https://arxiv.org/pdf/2305.13669v1) | 2023-05-24 | 先对齐库中对象或字段，缺独立区分信息再澄清；2+2+2=6 | 标准完成 | 仅报告：受控知识和能看到 gold 的模拟用户，未验真实用户澄清收益 |
| [CoAT v1](https://arxiv.org/pdf/2305.13775v1) | 2023-05-24 | 训练时对示例与目标的共享概念及难度分开筛，与同条件随机样本对照；2+2+2=6 | 标准完成 | 仅报告：两阶段 QA 与指定提示协议，不推训练任务广度可普遍替代 |
| [Label Words are Anchors v1](https://arxiv.org/pdf/2305.14160v1) | 2023-05-24 | 同类屏蔽分别施于浅层和深层，并另测注意力与预测的相关性；2+2+2=6 | 标准完成 | 仅报告：原预测保留率不等任务准确率，不从注意力路径推出通用因果解释 |
| [Active Learning Principles for In-Context Learning v1](https://arxiv.org/pdf/2305.14264v1) | 2023-05-24 | 传统训练的高不确定性采样不直接迁移到单次上下文示例选择；2+2+2=6 | 标准完成 | 仅报告：逐题相似索引、可获候选标签和模型范围，不外推至固定总标注预算 |
| [Sequence-Level Knowledge Distillation for Class-Incremental Spoken Language Understanding v1](https://arxiv.org/pdf/2305.13899v1) | 2023-05-24 | 固定旧样本记忆，转录、意图和实体读数检验不同蒸馏位置；2+2+2=6 | 标准完成 | 仅报告：SLURP 的增量学习协议，不推广到任意 ASR 或大模型防退化 |
| [Zemi v2](https://arxiv.org/pdf/2210.00185v2) | 2023-05-24 | 重要修订：新增检索增广与融合门的局部反侧；不重复评分 | 深入完成 | 仅报告：受测多任务/检索器和融合配置，不推检索越多越好 |
| [WavSpA v3](https://arxiv.org/pdf/2210.01989v3) | 2023-05-24 | 重要修订：新增自适应小波三分支的参数与延迟取舍；不重复评分 | 深入完成 | 仅报告：小段输入与另项合成序列验证不授端到端加速 |
| [Chinese CLIP v3](https://arxiv.org/pdf/2211.01335v3) | 2023-05-24 | 重要修订：新增同模型的 PyTorch/ONNX FP16/TensorRT 转换和分别计时；不重复评分 | 深入完成 | 仅报告：本地制品和分支机型的对照，不推生产服务收益 |
| [Paella v2](https://arxiv.org/pdf/2211.07292v2) | 2023-05-24 | 重要修订：细分噪声回置策略，新增开放语料大模型和单列采样配置；不重复评分 | 深入完成 | 仅报告：模型、训练语料和采样一起变，禁止单因素归因 |
| [QEBVerif v2](https://arxiv.org/pdf/2212.02781v2) | 2023-05-24 | 重要修订：新增更深小模型在预算内无法给出证书的例子；不重复评分 | 深入完成 | 仅报告：限防御性验证覆盖与资源，不由未证推出通过或失败 |
| [Multi-View Knowledge Distillation from Crowd Annotations v2](https://arxiv.org/pdf/2212.09409v2) | 2023-05-24 | 重要修订：补同种子校准和聚合标签精确率的分项读数；不重复评分 | 深入完成 | 仅报告：普通序列和推断对照，不将一种软聚合视为通用校准 |
| [EfficientSpeech v1](https://arxiv.org/pdf/2305.13905v1) | 2023-05-24 | 分开端侧 mel 预测与含声码器的波形瓶颈；2+2+2=6 | 标准完成 | 仅报告：固定树莓派、样本和声码器，不把阶段比值当交互延迟或任意边缘硬件保证 |
| [Active Prompting with Chain-of-Thought v3](https://arxiv.org/pdf/2302.12246v3) | 2023-05-24 | 重要修订：新增不同底座上的同模型选样与手工 CoT 对照；不重复评分 | 深入完成 | 仅报告：特定模型和题集，未配平人类标注与采样预算 |
| [Document-Level Literary Translation v3](https://arxiv.org/pdf/2304.03245v3) | 2023-05-24 | 重要修订：新增自动评价与人类译者配对的相关性，并分置信度切片；不重复评分 | 深入完成 | 仅报告：全样本与高置信不同人口、表文不一致，不批准自动量尺替代人评 |
| [A Video Is Worth 4096 Tokens v2](https://arxiv.org/pdf/2305.09758v2) | 2023-05-24 | 重要修订：补生成文本故事供有标签下游读取的证据；不重复评分 | 深入完成 | 仅报告：普通主题分类受限对照，底座与训练标签不同，不证明等预算或替代媒体 |
| [How to Prompt LLMs for Text-to-SQL v2](https://arxiv.org/pdf/2305.11853v2) | 2023-05-24 | 重要修订：更正同一数据呈现的 token/准确率及方向，归一化收益不可沿旧表引用；不重复评分 | 深入完成 | 仅报告：良性 Spider 评估设定；不涉及漏洞、线上 SQL 权限或数据暴露 |
| [Can LLMs facilitate interpretation of pre-trained language models? v1](https://arxiv.org/pdf/2305.13386v1) | 2023-05-24 | 聚类、模型命名和人工验准是三件事；2+1+2=5 | 标准完成 | 仅报告：概念命名精度与机制识别、probe 可读度分开 |
| [Element-aware Summarization v1](https://arxiv.org/pdf/2305.13412v1) | 2023-05-24 | 不改模型输出、只换专家参考即可改变自动指标排序；2+2+2=6 | 标准完成 | 仅报告：新闻摘要和该参考定义，不以 ROUGE 代人评事实准确 |
| [LLM-grounded Diffusion v1](https://arxiv.org/pdf/2305.13655v1) | 2023-05-24 | 布局生成与冻住的图像消费者分开，必须分别验证布局和像素目标；2+2+2=6 | 标准完成 | 仅报告：合成布局任务及少量生成对照，不把布局分数当图像命中率 |
| [LLM-Eval v1](https://arxiv.org/pdf/2305.13711v1) | 2023-05-24 | 单次结构化评价可输出多维度，评分范围与人评分组仍影响相关性；2+2+2=6 | 标准完成 | 仅报告：特定对话评测、代理和调用形状，未证普遍更准或全程更省 |
| [PaD v1](https://arxiv.org/pdf/2305.13888v1) | 2023-05-24 | 训练前按算术执行结果筛蒸馏目标，并量化专门化的通用能力反侧；2+2+2=6 | 标准完成 | 仅报告：受限算术与学生体量，不认可任意自动执行或用答案验内部解释 |
| [Robust Instruction Optimization v1](https://arxiv.org/pdf/2305.13954v1) | 2023-05-24 | 指令搜索可利用未标目标分组，保源与目标指标分别读；2+2+2=6 | 标准完成 | 仅报告：目标样本可见、标签隐藏的受测适配，不是无目标数据迁移 |
| [ReFeed v1](https://arxiv.org/pdf/2305.14002v1) | 2023-05-24 | 初答用于检索反馈，保修订前与修订后输出作不同决策；2+2+2=6 | 标准完成 | 仅报告：局部 QA 及去项，不能把多次生成换来的质量归给一次检索 |
| [Evaluating Factual Consistency of Summaries v1](https://arxiv.org/pdf/2305.14069v1) | 2023-05-24 | 按整篇或句级对齐事实，显式长推理不必提高判别；2+2+2=6 | 标准完成 | 仅报告：来源文档与摘要的二元一致性，不认证外部事实或通用评分器 |
| [Probing in Context v1](https://arxiv.org/pdf/2305.14171v1) | 2023-05-24 | 固定上下文编码器，另训读出以降低对提示措辞的依赖；2+1+2=5 | 标准完成 | 仅报告：分类、验证标签和推理示例成本不配平，不当零样本对照 |
| [LoReTTa v1](https://arxiv.org/pdf/2305.14243v1) | 2023-05-24 | 对不共现的两种模态，经共享第三模态提供训练路径；2+2+2=6 | 标准完成 | 仅报告：人工构造的普通图像、文本、语音；不采用其它领域数据或版本 |
| [Automatic Model Selection with Large Language Models for Reasoning v1](https://arxiv.org/pdf/2305.14333v1) | 2023-05-24 | 同底座不同解法的互补和分歧后裁决是两件事；2+2+2=6 | 标准完成 | 仅报告：双路先生成再选，不当单调用路由或独立真值验证 |
| [Diffusion Hyperfeatures v1](https://arxiv.org/pdf/2305.14334v1) | 2023-05-24 | 用阶段与层的不同特征支持普通语义关键点对应；2+2+2=6 | 标准完成 | 仅报告：冻结底座的反演、标注与时步存储代价；不推生产检测或已验证吞吐 |
| [Neural Functional Transformers v1](https://arxiv.org/pdf/2305.13546v1) | 2023-05-24 | 将神经网络权重作为输入时保隐层神经元置换对称性；2+2+2=6 | 深入完成 | 仅报告：只限所测小网权重读出，不推广至任意模型序列化 |
| [Latent Positional Information without Positional Embeddings v1](https://arxiv.org/pdf/2305.13571v1) | 2023-05-24 | 因果可见前缀能产生分布性位置线索，不等确定坐标；2+2+2=6 | 标准完成 | 仅报告：条件化方差证据不改变 Ch13 的位置接口选型与目标长度回归 |
| [Prompting and Evaluating LLMs for Proactive Dialogues v1](https://arxiv.org/pdf/2305.13626v1) | 2023-05-24 | 主动澄清的召回和正确追问精度可能反向；2+1+2=5 | 标准完成 | 仅报告：只采良性澄清协议和受测上下文，不采其余互动策略 |
| [Optimizing Non-Autoregressive Transformers with Contrastive Learning v1](https://arxiv.org/pdf/2305.13667v1) | 2023-05-24 | 保数据似然、另在模型生成的候选上学习对比约束；2+2+2=6 | 标准完成 | 仅报告：受测训练配方的质量和计算交换，不保服务延迟 |
| [UNIMO-3 v1](https://arxiv.org/pdf/2305.13697v1) | 2023-05-24 | 跨深度门控为图文融合另开读入接口；2+2+2=6 | 标准完成 | 仅报告：跨架构局部证据，不能把差异全归门控 |
| [Knowledge of Knowledge v1](https://arxiv.org/pdf/2305.13712v1) | 2023-05-24 | 同一未知题人口下，召回、精度与总正确率不可互代；2+1+2=5 | 标准完成 | 仅报告：仅报告构造的 known-unknown 识别，不作模型校准 |
| [Co-Prompt v1](https://arxiv.org/pdf/2305.13729v1) | 2023-05-24 | 对固定候选做离线提示搜索，区分生成器大小、重排器与排序质量；2+2+2=6 | 标准完成 | 仅报告：固定池和式样的局部优化，不推免数据或实时增益 |
| [MosaiCLIP v1](https://arxiv.org/pdf/2305.13812v1) | 2023-05-24 | 把文本图的拆解和不同组合的负例纳入图文对比训练；2+2+2=6 | 标准完成 | 仅报告：词序和组合绑定指标分开，不以解析的文本图代真实图 |
| [Control-A-Video v1](https://arxiv.org/pdf/2305.13840v1) | 2023-05-24 | 分开视频时间一致、控制条件匹配和文本对齐；2+2+2=6 | 标准完成 | 仅报告：只限深度条件的小样本比较，不推任意长度和视频上线 |
| [Compositional Text-to-Image via Attention Map Control v1](https://arxiv.org/pdf/2305.13921v1) | 2023-05-24 | 将已训练区域预测和每对象注意力控制分开核查；2+2+2=6 | 标准完成 | 仅报告：有限普通对象、颜色及评估器反侧，不推通用可组合生成 |
| [Preserving Knowledge Invariance in OpenIE v1](https://arxiv.org/pdf/2305.13981v1) | 2023-05-24 | 把单句抽取正确性与同语义组内的稳定性分开；2+1+2=5 | 深入完成 | 仅报告：只报告普通抽取的受控表达变化，不推所有 RAG 或语言模型 |
| [Improved Convergence of Score-Based Diffusion Models via Prediction-Correction v1](https://arxiv.org/pdf/2305.14164v1) | 2023-05-24 | 有限正向时间仍可有 W2 收敛分析，但需要端点修正与矩条件；2+2+2=6 | 标准完成 | 仅报告：连续过程的条件界，不等有限墙钟或数值求解保证 |
| [SEEDS v1](https://arxiv.org/pdf/2305.14267v1) | 2023-05-24 | 反向 SDE 显式传播可解线性部分，随机积分与 score 评价单计；2+2+2=6 | 标准完成 | 仅报告：各自最小 FID 的 NFE 不是同预算或墙时对照 |
| [Weakly-Supervised Learning of Visual Relations v1](https://arxiv.org/pdf/2305.14281v1) | 2023-05-24 | 图结构关系监督的细粒度增益和粗粒度检索回归需分开；2+2+2=6 | 标准完成 | 仅报告：弱标签与底座组合的受测结果，不等普遍图文对齐 |
| [Self-Critique Prompting v1](https://arxiv.org/pdf/2305.13733v1) | 2023-05-24 | 比较相同错误前提样本的一次与多轮审查，未测试正常请求误拒；2+2+2=6 | 标准完成 | 仅报告：只采用防御性汇总指标，不授真实场景安全保证 |
| [SymGen v1](https://arxiv.org/pdf/2305.13917v1) | 2023-05-24 | 把结构化任务的合成数据审核移到训练前，不用同意度代真值；2+2+2=6 | 标准完成 | 仅报告：只采自然语言到 TOP/QDMR 的普通解析，不采用其它执行任务 |
| [CREATOR v1](https://arxiv.org/pdf/2305.14318v1) | 2023-05-24 | 只在受控数学上比较工具描述和求解参数合写或拆写；2+2+2=6 | 标准完成 | 仅报告：只取普通数学聚合，不批准生成代码上线或开放执行 |
| [ChatCoT v1](https://arxiv.org/pdf/2305.14323v1) | 2023-05-24 | 既有工具反馈和检索记忆写入对话的位置不同于直接挂工具；2+2+2=6 | 标准完成 | 仅报告：只报告普通数学或 QA，对检索、反馈与费用不作普遍保证 |
| [DirecT2V v1](https://arxiv.org/pdf/2305.14330v1) | 2023-05-24 | 帧文字条件与时序状态更新分工，固定首帧有阶段性失配；2+1+2=5 | 标准完成 | 仅报告：同底座作者定性去项，仅作接口例证，不判长视频一致性 |
| [The CoT Collection v1](https://arxiv.org/pdf/2305.14045v1) | 2023-05-24 | 同尺寸追加 rationale 训练时，CoT 和直接答读数不一定同向；2+1+2=5 | 标准完成 | 仅报告：不把追加训练或一个读出胜过原模型归因于纯 rationale |
| [COSP v1](https://arxiv.org/pdf/2305.14106v1) | 2023-05-24 | 从同批未标问题产示例，按一致性筛选再验新一轮回答；2+2+2=6 | 标准完成 | 仅报告：匹配采样路径但不等 token、墙钟或单请求无依赖 |
| [Dr. ICL v1](https://arxiv.org/pdf/2305.14128v1) | 2023-05-24 | 已指令调优的模型也能从任务原训练库取例，但需检查重复和边际；2+1+2=5 | 标准完成 | 仅报告：不把已有检索算法再报为新设计，不推无泄漏或真实时延 |
| [Goat v1](https://arxiv.org/pdf/2305.14201v1) | 2023-05-24 | 有限合成算术可从中间结构监督获益，同时保真位与整串外推分开；2+1+2=5 | 标准完成 | 仅报告：只限正整数合成任务，不推普遍可学性或替代精确计算 |
| [Skill-Based Few-Shot Selection v1](https://arxiv.org/pdf/2305.14210v1) | 2023-05-24 | 不改检索编码器，以任务技能改写输入后再取示例；2+2+2=6 | 标准完成 | 仅报告：只限普通语义解析，需计测试时改写及选择波动 |

## 4. 证据与知识整合

### [Measuring and Narrowing the Compositionality Gap in Language Models v2](https://arxiv.org/pdf/2210.03350v2)

Replace #664。[v1](https://arxiv.org/pdf/2210.03350v1)已有子问显式化、Self-Ask 及接搜索；v2 §3.4 新表 2 比较 Self-Ask 与 Least-to-Most。2Wiki 平均输出 569 对 844 token、准确率 35.5% 对 29.0%；MuSiQue 663 对 1020 token、16.3% 对 16.8%，少写 token 不总增质量。表脚注说明与表 1 的 davinci-002 部署不同，不能结合旧表拼净收益。输出 token 不是首尾延迟、全部输入预算或后端 GPU 时间。保留为特定分解与调用口径对照，不能覆盖 Ch79 对可执行计划的要求。

### [Large Language Models are Better Reasoners with Self-Verification v3](https://arxiv.org/pdf/2212.09561v3)

Replace #708。前版 [v2](https://arxiv.org/pdf/2212.09561v2)表 2 与 v3 表 1 的直接 CoT／SV 结果相同；v3 新把自一致采样（SC）或算术程序分支（PAL）的答案交给后置重建条件的打分器。code-davinci-002 的 GSM8K 在 SC 基线 78.00% 上为 78.32%，MultiArith 的 100% 保持不变；PAL 对照只覆盖所列算术任务。限制段指出重排候选不能产生候选集中没有的正确结论，也不验证推理过程；附加调用未配平总体花费。因此报告只留候选和验证组合的局部效果，不放宽 Ch80 对错误放行、拒绝和独立验收的区分。

### [Rethinking the Role of Token Retrieval in Multi-Vector Retrieval v2](https://arxiv.org/pdf/2304.01982v2)

Replace #760。[v1](https://arxiv.org/pdf/2304.01982v1)已有 MS MARCO、BEIR 和开放问答。v2 §4 表 2 后半加 LoTTE，表 4 加 MIRACL 的 18 个语种；固定 base 模型比较时，mXTR 仅用英文 MS MARCO 为 52.2 平均 nDCG@10，加入 MIRACL 16 语种训练为 58.2；后两列德语、约鲁巴语未参与 MIRACL 训练，但不是每语种都同方向改善。训练信号、模型大小和检索器改变不能合成一个单因素结论。文中打分 FLOPs 不含完整索引取数、入队与后续 rerank 延迟。只保留同协议的泛化证据，不改 Ch76 的检索表示/索引验收约束。

### [Understanding Differential Search Index for Text Retrieval v2](https://arxiv.org/pdf/2305.02073v2)

Replace #777。[v1](https://arxiv.org/pdf/2305.02073v1)表 2 已有 TREC DL19/DL20；v2 §2 明示实验简化为文档无重复，不能把内容与 ID 一一对应当成一般索引要求。Limitations 新指出 TCT-ColBERT 与 DSI-QG-Multi 在相关序测量中的较好表现，可能部分来自训练/评价所依赖的相似 BERT reranker；这不是作者针对同源性做了新因果实验。该增量收窄协议，不证明生成 ID 替代显式索引或真实用户相关性提高。

### [Stateful Memory-Augmented Transformers for Efficient Dialogue Modeling v2](https://arxiv.org/pdf/2209.07634v2)

Replace #648。前版 [v1](https://arxiv.org/pdf/2209.07634v1) 明说初步人评未显著、无法据此声称长期对话获益，且在附录 E 给回传重放伪代码；v2 去掉独立限制段与该算法框，未给替代人评，表 5 仍是 arXiv/PG19 子集困惑度。v2 表 8 仍显示额外参数（base 139M 对 183M），附录 E 仍称回传跨度影响 GPU 内存。保持人评与代理量尺分开，披露有删节不等改变算法、参数资产或质量。

### [MM-SHAP: A Performance-agnostic Metric for Measuring Multimodal Contributions in Vision and Language Models & Tasks v2](https://arxiv.org/pdf/2212.08158v2)

Replace #705。[v1](https://arxiv.org/pdf/2212.08158v1) 与 v2 的 Fig. 1 对比同图同 caption/foil，图例蓝色支持对齐、红色抑制。v1 §4.4 的文字把 CLIP 和 ALBEF 的 foil 词项方向写颠倒；v2 更正为该例 ALBEF 的该词抑制对齐、CLIP 推高对齐，两版色块支持此区分。§4.5 的 LXMERT 去模态分及 T-SHAP 都已在父版；贡献是固定模型、测试配对和近似遮盖规则下的读数，不是新学得的定位、忠实解释或所有模态同等重要。

### [Language Models Meet World Models: Embodied Experiences Enhance Language Models v2](https://arxiv.org/pdf/2305.10626v2)

Replace #812。前版 [v1](https://arxiv.org/pdf/2305.10626v1) 已给受控虚拟环境对比，正文指向并未附在该版本参考文献后的明细；v2 表 6–8 展开下游、普通 bAbI 两例提示和去项比较。表 7 的 GPT-J 加模拟训练后，两条支持事实子项从 40.48 到 26.08，三条事实从 22.46 到 30.41。子项反向说明不能以合计填「更会追踪世界状态」；这不是新的真实部署证据，也不用于行动许可或物理任务外推。

### [QLoRA: Efficient Finetuning of Quantized LLMs v1](https://arxiv.org/pdf/2305.14314v1)

New #513。§3：NF4 是冻结基座的表示，计算时反量化，梯度经基座传给 LoRA，不更新该基座；二次量化缩量化常数，分页是少见峰值的管理而不是压权重。§4/Table 3 的 T5-11B 是文献全参 BF16 62.0、LoRA BF16 60.7、NF4+DQ 60.9 ROUGE-L；作者 BF16 replication 在这列空缺，不能作三路等条件复跑。Table 4 才按同 adapter 调参协议对 7/13/33/65B、Alpaca/FLAN-v2 汇总，MMLU 5-shot 平均 BF16 53.0、NF4+DQ 53.1，**不是**同规模全参。单卡 48GB 装入 65B 与上述全参对照分开，§4 明说没有完整分页触发负载测量，batch 16 的特例不能担保长上下文无迁移成本。现 Ch30 已具冻结存储、反量化反向、NF4/DQ/峰值和激活边界，不重写。

### [Sophia: A Scalable Stochastic Second-order Optimizer for Language Model Pre-training v1](https://arxiv.org/pdf/2305.14342v1)

New #535。§2.2/2.3 与 Alg.3：保梯度动量，低频更新对角曲率近似，用正分母地板和逐坐标 clip 限制坏估计；Hutchinson 的 HVP 与 softmax 交叉熵下采样标签的 GNB 代理不等同，GNB 对 Hessian 对角有偏。§3/Figs 4–5 的 OpenWebText GPT-2 125/355/770M、1024 上下文、batch 480、BF16，预设不同终止步数有不同 LR 日程，非同次训练接续。Table 1 的 770M/A100 每步 AdamW 3.25s、Sophia-H 3.40s、Sophia-G 3.42s；较少步到近似同验证 loss 才可能抵过单步增时，并不授其他模型或完整调参/重训省一半。Ch28 在块尺度分析后补低频曲率刷新、按坐标截幅与恢复状态，保留 AdamW 回退，[独立 POST](../_sources/daily-20230525/SOPHIA_POST_INDEPENDENT.md)通过。

### [Towards A Unified View of Sparse Feed-Forward Network in Pretraining Large Language Model v1](https://arxiv.org/pdf/2305.13999v1)

New #347。§3.2–3.3 把 FFN cell 组合成不同大小的块，区分按独立门打分与按块中 key 的均值。Table 4 的 16 专家组近同总参数：Avg-K 的 4096→64 cell 档，域外验证 PPL 16.59→15.11、估算训练 0.212→0.214 ZFLOPs；同粗档 Switch 是 16.00，不能说平均 key 总好。作者 Limitations 未实测细粒度的跨卡墙钟；块选择、路由热点、每设备 token 和通信都另计，不以理论算量发生产吞吐结论。

### [Query Rewriting for Retrieval-Augmented Large Language Models v1](https://arxiv.org/pdf/2305.14283v1)

New #494。§3.1–3.3：搜索器与 reader 固定，先生成可检索查询，另一个小可训改写器用监督起点及 reader 回传任务奖励。Table 2 HotPotQA 的只读 43.05、检索后读 41.34、提示改写 43.85、学习改写 44.87 F1；没把单加检索总当改善。Table 3 的 AmbigNQ 单独控制 snippet/BM25，含答案过滤是事后可见 oracle，而非许可上线的免费 reranker。按全链的改写、搜索、reader、奖励与训练计费；没有所有索引和请求负载的证明。

### [RET-LLM: Towards a General Read-Write Memory for Large Language Models v1](https://arxiv.org/pdf/2305.14322v1)

New #518。§§3.1–3.3、Fig.2 中 controller 持有关系三元组并解析读写 API；模型生成调用，读回到上下文才作答，调用/数据写入不同于参数编辑。§4/Figs 3–4 比较一个原 Alpaca-7B 看得到素材却误答、经已提取关系读回后答对的实例，另用时间变化事实展示局部用途。原文是定性例、用同类模板产生；无规模化对照、冲突/并发写入顺序与一致性验收。保 LoRA 训练、读取/核对及存储成本，不借表格调用形式推实际权限。

### [Improving Factuality and Reasoning in Language Models through Multiagent Debate v1](https://arxiv.org/pdf/2305.14325v1)

New #521。§2–3 与 Table 1，同 ChatGPT 底模开三个实例，两轮共享彼此回复后重答；普通算术多数投票 69.0%、辩论 81.8%，小学数学 81.0% 对 85.0%，均非等调用和等上下文 token。§5 明确长轮次忽略早期输入并会一致地得出错答；同模型回复相关，不构成独立的事实源。额外并行采样、串行辩论轮次和外部核验分别计费；不把共识转成可执行权限或更强单模型的等费替代。

### [Two Failures of Self-Consistency in the Multi-Step Reasoning of LLMs v1](https://arxiv.org/pdf/2305.14279v1)

New #490。§2/Fig.2 将原完成作为一项，在五选一转换后问同模型会怎么续写；text-davinci-003 的 Wikipedia 为 26–31%，与其它模型接近随机的现象分开。§3/Fig.4 要求独立子问题的解析正确且仍是整题解析的子树；最强受测模型在普通算术低于 30%、GeoQuery 低于 50%，整题准确率并不替它通过。模板与有限解码/候选、额外解析、重问成本要独立记，不把这两个诊断等同采样投票或常态自相矛盾率。

### [How Language Model Hallucinations Can Snowball v1](https://arxiv.org/pdf/2305.13534v1)

New #76。仅取普通航班连通题。§3.3、App. Tables 6–7 中两个模型各答 500 题，ChatGPT 错 410、GPT-4 错 442；再逐错误样本取其航线解释，用航段和原图信息另开会话问同一模型，人工按样本判定是否识别错误，分别为 396/410 和 417/442。分母不是航段或原子断言数，也不是一次用户请求的自纠率。可独立核验图结构和把问题隔离重问是不同能力，后者仍非独立 verifier；Ch80 已承载这个接口边界。

### [Do All Languages Cost the Same? Tokenization in the Era of Commercial Language Models v1](https://arxiv.org/pdf/2305.13707v1)

New #182。§§3/4.1–4.3 固定平行内容或同任务，用具体 tokenizer 计输入 token，再按当时模型价目估计，部分非拉丁文字语种同一内容接近英语的五倍，不是所有语言或任何 API 账单。I/O tokens、上下文可容纳示例和真实效用分别受输出长度、任务/提示、模型与价格影响；训练语料组成的解释是作者假说。获取平行数据、计费与任务质量检验都需付费，不把观察外推成当代定价、绝对质量或语言次序。

### [Perception Test: A Diagnostic Benchmark for Multimodal Video Models v1](https://arxiv.org/pdf/2305.13786v1)

New #225。§任务定义、Table 5/9 与 Fig.2 把音视输入的任务和实际视觉-only 的 Flamingo 区分；每秒 1 帧、至多 30 帧、较长视频取中间段且舍音频。mc-vQA Table 9 中 3B 43.6%（零样本）/45.8%（八样本），80B 41.6%/45.4%。正文称 test set、表注称 validation split，保数值和冲突，不替原文定拆分。human 91.4% 来自另抽 126 题、30 人、每题十答，不当与模型同读取预算的整体差。固定片段、模态、示例和标签权限后再比较；仅读文本及表，不播放媒体。

### [Aligning Large Language Models through Synthetic Feedback v1](https://arxiv.org/pdf/2305.13735v1)

New #198。§2.1–2.3 用大小模型和不同提示制造偏好代理，训练 RM、SFT 再 PPO；它消费模型和过滤规约，不等无先验监督。Table 3 在同一 Helpful-base 切片评测：训练分别用 13,687 合成对、43,835 全人工对、11,738 人工单轮子集，准确率为 65.2%、71.8%、65.2%，来源和训练集规模不配平。Table 2 中 7B 从 SFT 到 PPO 的零样本 MMLU 31.5→28.9、LAMBADA 68.0→65.4；不能用 GPT-4 偏好评价抵销通用能力切片。采样、教师、过滤、奖励模型和独立人审各计费；不把合成偏好当事实标签、无代价或人类采纳。

### [WikiChat: A Few-Shot LLM-Based Chatbot Grounded with Wikipedia v1](https://arxiv.org/pdf/2305.14292v1)

New #499。§3 先提取/核查生成断言，再从问题检索可补的新近信息，判据不止「有引用」。§4/6 Table 1 的近期题材人评事实正确为 WikiChat 86.6、GPT-3.5 58.3、Atlas 64.7；相关性、详尽程度等是另一人群口径的 GPT-4 评分。用户模拟器可从提供的维基原段纠正对话，引入后续可见证据，不能当未监督真实用户。索引日期、重排/原文回读与所有模型调用需独立验收；不以模拟分宣称真实事实率及服务时延。

### [Resolving code review comments with ML](https://research.google/blog/resolving-code-review-comments-with-ml/)

同窗 Atom 原 `2023-05-23T10:51:00.007-07:00`，北京时间 05-24。只采用作者公开的良性编辑接口与 `Offline and online metrics`：50% 是离线目标 precision，52% 是该阈值下覆盖的评论，线上 40–50% 的分母则是**已预览**建议；调整 UI 时预览率约 20%→40%，不同于模型正确率改善。冲突由人工在 IDE 的合并视图处理，采用不等通过测试；生成、过滤、展示及人处置均付费。12 周生产率 A/B 当时是计划，不拿后续技术稿或商用范围填空。

### [A Framework for Fine-Grained Synchronization of Dependent GPU Kernels v1](https://arxiv.org/pdf/2305.13450v1)

New #33。§IV/Fig.3 分别保证 producer 先取得执行机会和 consumer 读到自己依赖的 tile，后者由全局内存的就绪标记实现；RowSync 合并信号换等待粒度，不是 fusion 或消灭中间写回。若等待中的 consumer 先占满 SM，producer 无法前进；要计启动顺序、等待流量与排布。§VI 作者用 V100 32GB/CUDA 11.2，5 次预热后平均 20 次；Fig.5c 报 MegatronLM GPT-3 配置下 1.05–1.19× 对 StreamSync，计 CUDA kernel 路径、不计 host/device 传输。不能读作单卡装 145B、在线请求 SLO，或等同单 kernel 的 Stream-K。Ch49 实际段只整合生产者前进与数据就绪分责、额外代价和回退，已过[独立 POST](../_sources/daily-20230525/CUSYNC_POST_INDEPENDENT.md)。

### [Small Language Models Improve Giants by Rewriting Their Outputs v1](https://arxiv.org/pdf/2305.13514v1)

New #66。§2–3 用少样本大模型制备多条候选，再训练较小的 LMCor 排名、拼合和改写。Table 1 同 CoNLL-14 的 PaLM-62B ICL 59.92、相似度 rerank 58.87、LMCor single/multiple 62.47/62.48 F0.5，oracle 63.88 依赖参考不可部署；该组增候选没有明显再获益。附 Table 7 的 E2E 任务去源输入是不同消融，不与语法纠错数值合并。大模型采样、corrector 监督与执行、独立原意检查仍有成本。

### [Not All Image Regions Matter: Masked Vector Quantization for Autoregressive Image Generation v1](https://arxiv.org/pdf/2305.13607v1)

New #112。§3 的 MQ-VAE 在量化前决定留哪些块，Stackformer 按位置信息生成变长组合，decoder 再复原密集网格。§4.3/Table 6–7 的 FFHQ 局部消融以 16² 特征及 4 张 RTX-3090 训练；更高保留/丢弃档位在重建与生成代理上不等价。Fig.6b 的采样速度单独在一张 RTX-1080 Ti 上比较，较大掩码牺牲部分生成收益。保对照的 mask ratio、恢复层、阶段训练费用；不是无损画面压缩或图像 token 一般最优。

### [Can Large Language Models Infer and Disagree Like Humans? v1](https://arxiv.org/pdf/2305.13788v1)

New #226。§3 的多次采样 MCR 估计输出类别频率，LPR 从标签概率回读，不等于同一数据权限或预算。§4/Tables 1–2 对 ChaosNLI、PK2019 的多数类别 accuracy 与人类分歧 JSD/DCE 分开；ChaosNLI-S 的准确率领先和 JSD/DCE 领先来自不同模型，受测 GPT-3.5-D3 在 PK2019 分歧指标也不领先。人群标注、模板、答案空间与访问 logprob 方式都须冻结，不把 LM 重复采样当人类人群或已校准的单例风险概率。

### [Flexible Grammar-Based Constrained Decoding for Language Models v1](https://arxiv.org/pdf/2305.13971v1)

New #333。§3–4 将 CFG 解析与每请求实体候选/关系词表合在生成空间，受限 beam 只扩合法 token；它消费候选集合，不创造缺失实体。Table 1 的同 LLaMA-33B、2-shot 在 SynthIE F1 9.1→32.1；Table 3 另示长度归一化影响短、空序列偏好，不等语义或事实因果正确。候选检索及构造 grammar、执行 mask、beam 与最终语义验证分账；Ch51 已讲输入状态、前缀可行与最终语义的界线。只取普通实体消歧/抽取。

### [Memory-Efficient Fine-Tuning of Compressed Large Language Models via sub-4-bit Integer Quantization v1](https://arxiv.org/pdf/2305.14152v1)

New #425。§3 Eq.2 将冻结整数矩阵与适配 scale 拆开，任务切换只替换后者，不是另加低秩更新或训练中更换整数。§4 Table 2 的 Wikitext2 LLaMA-7B 仅 3-bit 权重，PEQA、QAT、LoRA+OPTQ 困惑度 6.19/6.14/19.47；Table 3 的 65B 是另一个规模读数，而 16-bit LoRA 不同精度/协议，不能捧为低位宽全面胜出。量化制备、训练规模、反量化 kernel、适配热切与激活都计费，未由同表证明吞吐或切换时限。

### [clembench v1](https://arxiv.org/pdf/2305.13455v1)

New #36。v1 §§3–5/Fig.9/Table 1 把规则检查导致的中止与完成交互上的质量分开。传统 Wordle 中 GPT-4 自对局完成率 100%，已完成局质量分只有 4.56；普通 drawing 游戏中 GPT-4 自对局完成率 80.0%、质量 92.09，GPT-3.5 分别 97.5%、65.41。不能用已通过输出协议的人口替代所有尝试，或把缺不同游戏的混合角色配对拼成因果；另付 API、回合和评估器成本，不外推到真实环境。

### [Instruct-Align v1](https://arxiv.org/pdf/2305.13627v1)

New #127。v1 §§3–5/Table 4/Fig.2 用少量平行数据构造多粒度对齐，再用旧指令记录回放约束遗忘。同 BLOOMZ-560M 的平均准确率/weighted F1，零样本为 41.90/36.59，回放 1,000 条为 47.98/42.34，回放 10,000 条为 41.17/34.20。零回放在 NusaWrites 仍胜零样本，但会伤部分旧语种和多任务切片；回放代表性只是作者解释。平行数据、历史监督及训练预算另计，不声称更多回放或任意新语种一定受益。

### [MixAlign v1](https://arxiv.org/pdf/2305.13669v1)

New #157。v1 §§3–4/Figs.4–5/Table 1 将库内属性映射与检索分开，不足才问澄清。187 个样本的子核中，Text-Davinci-003 拿到精确 gold grounding 仍报幻觉 1.61% 和覆盖 95.71%，原文幻觉口径排除拒答；再引入无关证据可能增加错误。自动覆盖与来源外值是限定代理，用户模拟器看得到目标归属信息，不等真实用户澄清正确率。需另计交互、读入和检索，不把上下文可见当作已证回答。

### [CoAT v1](https://arxiv.org/pdf/2305.13775v1)

New #217。v1 §§3–5/Table 1 约束训练示例与目标的共享概念和非平凡性。随机、只保 informative 条件和完整 CoAT 三组固定 MT5-Large、两份 QA 数据和训练流程；RTE 三组 15.2/49.2/53.4，WSC 53.2/52.0/53.2，不是各题都从第二重过滤获益。表中每个任务×模型取最高分模板，跨 T0 等系统不配平训练与搜索。另付构造和筛选示例；不以两种 QA 数据推任意任务替代。

### [Label Words are Anchors v1](https://arxiv.org/pdf/2305.14160v1)

New #429。v1 §2.2/Table 1 在四项普通分类任务的前五层、后五层施加同类标签词路径屏蔽。GPT2-XL 前五层的标签一致率 44.03%、Word Loyalty 6.30，后五层 99.61%、99.52；GPT-J 前五层为 62.13%、53.77。Word Loyalty 是前五候选词集合的 Jaccard 相似度，以百分尺度列；两项均相对同模型未干预输出，不是任务准确率。§2.3 才另测目标位置对标签词的注意力分布与最终预测的关系，不能和前后层屏蔽合称全路径的因果中介。§3 的压缩对照另计，不推端到端提速。

### [Active Learning Principles for In-Context Learning v1](https://arxiv.org/pdf/2305.14264v1)

New #485。v1 §§4–6/Figs.3、5–7 在 15 个分类、9 个多选任务比较 GPT/OPT 每提示 16 个示例时的相似、覆盖、随机和不确定性。分类汇总里相似领先，高不确定策略落后随机；Fig.7 的 GPT-NeoX 20B 切片却从高不确定集合相对低不确定集合获益。逐题相似检索假定能取得池内所选标签，不保证与全局固定标注预算可比；随机标签多数切片退步但 RTE 例外，不免标签、检索和输入费用。

### [Sequence-Level Knowledge Distillation for Class-Incremental Spoken Language Understanding v1](https://arxiv.org/pdf/2305.13899v1)

Cross #576。[精确 v1](https://arxiv.org/abs/2305.13899v1) 唯一提交 `05-23T10:24:07Z`，按同期日程最早公告 `05-24T00:00Z`；[同 DOI](https://api.datacite.org/dois/10.48550/arXiv.2305.13899) 登记 `05-24T01:14:16Z`、`arxiv.content/findable`，两界同属北京 05-24，不作站外首发证明。v1 §§3–5/Table 1 固定 1% iCaRL 旧样本，SLURP-3 无 KD 与序列 KD 的平均意图准确率 71.49/76.12；逐 token 的实体 F1 61.88 略高于序列 61.50，平均 WER 28.82/28.56 是另一输出。回放、旧模型、蒸馏计算和增量数据都计费，不推无记忆旧类保持或通用音频性能。

### [Zemi v2](https://arxiv.org/pdf/2210.00185v2)

Replace #658。[v1](https://arxiv.org/pdf/2210.00185v1) 已有多任务半参数模型及噪声检索融合；v2 Table 3 新证 ZemiBase 七任务均值 50.9，去 tanh gate 为 49.9，取 30 个 augmentation 的配置为 49.8。后一行也冻结增广编码器，不能把差额单独归检索条数。训练融合、编码和在线检索均需计量，不改变一般检索系统验收。

### [WavSpA v3](https://arxiv.org/pdf/2210.01989v3)

Replace #662。[v2](https://arxiv.org/pdf/2210.01989v2) 已有小波式长序列设计。v3 Table 8 新区分参数开销和三种自适应实现：text 短段的 Ada/Ortho 推理相对读数 112.16%/119.38%，Lift 为 66.61%，同一类变换并不都快。§4.4 随机初始化的 BERT-base 在 LEGO 人工序列从 20 个位置的前 14 个外推到末六位置，是另一项三次运行的实验。不把文本计算单点、合成任务质量和模型服务墙时混成一个收益。

### [Chinese CLIP v3](https://arxiv.org/pdf/2211.01335v3)

Replace #680。[v2](https://arxiv.org/pdf/2211.01335v2) 已有中文图文对齐、ICinW 和否定限制。v3 A.6/Tables 13–14 新增图像/文本各路分别转换和计时，ViT-L/14@336 视觉路径 PyTorch 47.11、ONNX FP16 48.40、TensorRT 31.59 ms；ONNX 单独不保证更快。文本是另一模型分支，格式导出、质量复验、批量和真实服务另测。

### [Paella v2](https://arxiv.org/pdf/2211.07292v2)

Replace #686。[v1](https://arxiv.org/pdf/2211.07292v1) 已有离散 latent、去/加噪迭代和不同步数组。v2 §3.4/Alg.1/Fig.4 细分随机回置为初始噪声的做法，主对照标明开放语料 1B 配置、12 次采样、COCO 256² FID 11.07。旧 573M 的语料和对照一起变，不能由两表差值解释单个采样操作，也不把旧 A100 八步图当本版本实测。保质量、制备与采样费用分工。

### [QEBVerif v2](https://arxiv.org/pdf/2212.02781v2)

Replace #702。[v1](https://arxiv.org/pdf/2212.02781v1) 已有全精与量化输出差的验证框架。v2 Appendix E/Table 3 补较宽规格及更深的 MNIST 小模型；某些较大设置在固定预算内得不到证书。区分已证明、资源不足和经证违反，不能由未出证书推出通过或失败；不作通用 LLM 验证结论，只报告防御性资源与覆盖约束，不采用操作性细节。

### [Multi-View Knowledge Distillation from Crowd Annotations v2](https://arxiv.org/pdf/2212.09409v2)

Replace #707。[v1](https://arxiv.org/pdf/2212.09409v1) 已有多标注者蒸馏与 F1。v2 Fig.2 新增同种子的校准对数似然，Table 1 另报各聚合软标签相对 gold 的准确率。普通序列 POS/推断中最佳聚合不固定，分类精度和保留人群分歧不能共享一个验收量尺；标签制备、人群与切分另算，不采其它领域样例。

### [EfficientSpeech v1](https://arxiv.org/pdf/2305.13905v1)

Cross #577。[精确 v1](https://arxiv.org/abs/2305.13905v1) 的唯一提交为 `05-23T10:28:41Z`，同期日程最早 `05-24T00:00Z`；[精确 DOI](https://api.datacite.org/dois/10.48550/arxiv.2305.13905) 查到 `arxiv.content/findable`，`registered=2023-05-24T01:14:24.000Z`，两界同属北京 05-24。v1 §§3–4/Tables 3–5 同树莓派 4 BCM2711 1.5GHz、128 条测试记录上，浅层非自回归模型与 FastSpeech2 的 mel 速度（语音秒数/生成秒数，越大越快）104.3 对 5.2；接同款小 HiFiGAN 后波形读数仅 1.7 对 1.3。15 人比较中的 CMOS 为相对 FastSpeech2 的 −0.14，不以参数量代质量或在途延迟；不将这一路径外推到其它语音、声码器和设备。

### [Active Prompting with Chain-of-Thought v3](https://arxiv.org/pdf/2302.12246v3)

Replace #744。[v2](https://arxiv.org/pdf/2302.12246v2) 已有基于不确定性选需人工说明的示例及 code-/text-davinci-002 对照。v3 §4/Table 2 新增 text-davinci-003 同模型的 CoT 与 Active-Prompt (D)：GSM8K 61.7→65.6、Letter(4) 70.2→71.2，表 AVG 列 71.8→73.9；不是拿另一底座的 self-consistency 作同组。选样靠多次生成、人工标注，再按任务观测转移；这次证据不证明高不确定示例在固定标签或一般 ICL 中更优。

### [Document-Level Literary Translation v3](https://arxiv.org/pdf/2304.03245v3)

Replace #763。[v2](https://arxiv.org/pdf/2304.03245v2) 已有人类译者对段落/逐句条件的选择、置信标注和自动指标的统计检验。v3 App.E/Table 15 新增同一人评的自动指标一致率与 Kendall τ：COMET 全样本为 67.41%/.348，高置信子集 72.78%/.456；相邻正文的全样本却为 64.04%/.341，按表报告并保留冲突，不重构分母。只说明同一指标随选择人口变化，不证明人评可省，也不把已存在的翻译实验重计。

### [A Video Is Worth 4096 Tokens v2](https://arxiv.org/pdf/2305.09758v2)

Replace #804。[v1](https://arxiv.org/pdf/2305.09758v1) 已有视频转文字故事的主流程与零样本分类，v2 §4/Table 2 追加用生成故事和 gold 标签微调 RoBERTa 后读同一任务。只取普通主题分类：新微调行 top-1 71.3，对既有 GPT-3.5 故事加 FLAN-T5-XXL 零样本 60.5。变化含分类器、标签与训练，不能全归故事接口或和原直接视频路径比等预算；生成故事仍是前置成本，不采用其它用途或行为生成读数。

### [How to Prompt LLMs for Text-to-SQL v2](https://arxiv.org/pdf/2305.11853v2)

Replace #823。[v1](https://arxiv.org/pdf/2305.11853v1) 已有 schema、关系、样例内容、是否归一和多域比较；v2 §5/Tables 1–2 改了同一内容呈现行。零样本 Codex 的未归一/归一，v1 为执行准确率 75.2/75.1，v2 为 75.0/75.7；相应归一 token 827→831。ChatGPT 的同一行也从 73.7/73.4 改到 73.3/73.6。两版同一设置的方向翻转，不能沿用旧读数或从修正推广普适表示策略。不执行 SQL、不涉及权限绕过；这是作者良性 benchmark 的输出质量，不是线上访问正确性。

### [Can LLMs facilitate interpretation of pre-trained language models? v1](https://arxiv.org/pdf/2305.13386v1)

New #10。§4.1/Tables 1–2 固定隐状态聚类后，用模型给簇标名，三位标注者再核语义。Q1 在 269 个中有 244 个被多数判可接受；Q2 表列精确 181、不精确 60，75.1% 来自这 241 个评分，原文未解释另三个的差额。Q3 对既有 BCN 人工名，82 个偏模型、121 个相当、58 个偏旧名，8 个无多数。词云描述、簇有效性与神经元因果角色不同；另付语料聚类和人工复核。

### [Element-aware Summarization v1](https://arxiv.org/pdf/2305.13412v1)

New #25。§§2–3/Tables 2–3 对同批输出分别用原参考和四类信息重写的新闻专家参考。XSum 的 ROUGE-L，T5-Large 从 24.73 到 19.46，175B GPT-3 从 15.86 到 25.42；换的是参考，不是模型变好。特定实体、时间、事件和结果的重标增大标注成本并改变目标；保留源文事实和读者效用的独立评价，不能从新排序证明通用摘要模型胜负。

### [LLM-grounded Diffusion v1](https://arxiv.org/pdf/2305.13655v1)

New #144。§§3–6/Table 1/Fig.6 将预训练语言模型产生的对象框与冻结扩散消费者分开。作者对四类输入各取 100 个布局，其中目标计数 93%、空间关系 98%，测的是框，不是像素。图 6 的小样本对照让 MultiDiffusion 读同源布局转成的语义掩码，作者报告本方法四张中三张满足例示计数；此单例不填成完整排序。另付布局调用、外部掩码和去噪，消费者限输入与编辑条件。

### [LLM-Eval v1](https://arxiv.org/pdf/2305.13711v1)

New #184。§§3–4/Tables 2–4 的一次结构化调用收多个评分值，不表示各维独立或总体更准。无参考数据的 Table 3，FED 对话级 Spearman 在 0–5 量尺为 .714，0–100 为 .704；DSTC9 对话级却由 .165 到 .186。二者各自以特定人评为参照，不将量尺、维度和总体相关性混为一项可替代保证；调用数不等输入输出 token 或人工复核总费。

### [PaD v1](https://arxiv.org/pdf/2305.13888v1)

New #288。v1 §§3–4/Tables 1–3 对生成的算术训练输出先验可执行性和结果，再蒸馏给小模型。CodeT5-small 的普通微调/PaD 在 GSM8K 为 3.8/27.2，BBH 则为 3.2/1.3（原底座 12.0）；训练目的和数据不同，不把差额只归于过滤。Table 3 的 5.9K、45.9K 是另一个数据量对照。另付教师生成、静态与结果验证、学生训练和受控求值；正确终值不验证全部解释，不提供自动执行许可。

### [Robust Instruction Optimization v1](https://arxiv.org/pdf/2305.13954v1)

New #326。§§2–4/Tables 2、6 在选指令前可见目标训练文本但不读取其真值，以多条指令投票筛伪标签，再与有标签的来源样本混合。独立目标测试仍用留出的真实标签评分。SocialIQA→OpenbookQA 的 Top 1 目标准确率 71.2→78.7；目标训练标签可见的 80.1 是另列上界。不见目标文本的迁移未测；源组质量、伪标签偏差与搜索/调用成本单列。

### [ReFeed v1](https://arxiv.org/pdf/2305.14002v1)

New #350。§§3–4/Table 3 在初始解答之后取反馈并读回，再决定初答和修订答的使用。固定 Code-Davinci-002，HotpotQA F1 为全法 56.5，去多样生成 54.8，去修订前后集合 55.3；去项改变了用模型次数或候选集合，不能从此归因检索单机制。最后答案也可能撤回修订；检索、证据读入和不同轮生成开销均需分别验收。

### [Evaluating Factual Consistency of Summaries v1](https://arxiv.org/pdf/2305.14069v1)

New #385。§§2–4/Table 2 将整篇直接判别、解释式提示与逐句来源校验分开。SummEval 的 code-davinci-002 零样本 balanced accuracy，直接 61.3、解释 56.1、逐句 76.6；ChatGPT 逐句则零样本 83.3、两样本 80.0。XSum 为单句，没有逐句对照；GPT-4 在两类数据的提示协议也不相同。逐句次数、长源文本和人评基础均另计，不据独立句打分认证跨句一致性或外部真值。

### [Probing in Context v1](https://arxiv.org/pdf/2305.14171v1)

New #436。§§4–7/Figs.2–4 输入相同指令语境后，用冻结 Flan-T5 表示上训练的小头替代生成标签。三项分类、每项五种常规改写及五次抽样；MRPC 和 WNLI 等受测对照中，小头对提示改写的变动较小。Fig.4 是三任务平均，约 120 个有标签训练样本的读出可与该 ICL 设置相当；ICL 的最佳设置概述是平均 3 个推理示例。小头用标注、保 30% 验证早停，两路不是等标签或等训练预算，不能称零样本精度增量。

### [LoReTTa v1](https://arxiv.org/pdf/2305.14243v1)

New #473。只采用确版 v1 §§3–5/Table 1 的普通 MNIST 派生图像、语音、文字。让文本为桥，训练分别见文本-图像、文本-语音而不见图像-语音时，普通联合模型在未见图像-语音的 PPL 是 104.27，LoReTTa 5.04，同一表的已见文本-语音则 11.26/10.03。桥关系、对齐和训练构造有成本，困惑度不保证恢复对应原样或支持任意模态，未采用其它领域实验。[版史](https://arxiv.org/abs/2305.14243)的后续 v2 被撤回，不把它用于本 v1 结论。

### [Automatic Model Selection with Large Language Models for Reasoning v1](https://arxiv.org/pdf/2305.14333v1)

New #529。§§2–4/Tables 1、3 同底座先跑两种普通数学解法再读两路输出。GPT-4 贪心 GSM8K 是 CoT 94.6、程序辅助 94.0、选择后 95.6；SingleEQ 的强单路 98.8 对选择后 98.6。Table 3 所谓选择成功率只在恰有一路为真时统计，不是总体准确率。差异来自两条解法的可用分歧与选择错误；支付双生成、求值与附加评审，不把事后选择作为请求前低成本路由。

### [Diffusion Hyperfeatures v1](https://arxiv.org/pdf/2305.14334v1)

New #530。§§3–5/Table 1 在普通视觉对应上，用训练的聚合器读固定扩散底座的层和时步图。SPair-71k 的 PCK@0.1img，一步随意拼接 12 层为 52.12，聚合器一步 63.74、读 11 个采样时步 72.56；固定单层反而可胜直接拼接。CUB 是从 SPair 调好的参数迁移，另有形状/标注差异。真实图像需反演，训练匹配器及保存多图有成本，不从表示质量宣布高吞吐或新底座泛化。

### [Neural Functional Transformers v1](https://arxiv.org/pdf/2305.13546v1)

New #84。v1 §3/Theorem 3.1 只对同一隐藏层及相邻权重轴的同步置换建立等变，不是交换网络层。§5/Table 1 的 CIFAR-10 图像 INR 权重分类，同 INR2ARRAY 的 NFN→NFT 为 45.4→63.4；单列的已发表 NFN 为 46.6，正文把 NFT 写成 64.4，按表保冲突。代价含各数据集的重建训练和下游分类头，不是直接对像素或任意模型权重的对照。

### [Latent Positional Information without Positional Embeddings v1](https://arxiv.org/pdf/2305.13571v1)

New #96。v1 §§3–5/Lemma 3/Figs.4、6–7 在随机初始化并冻结、输入随机且不同及注意力近均匀条件下，因果前缀的输出方差随位置约按倒数下降，而非产生无噪声位置编码。OpenWebText2 预训练模型的 512 个位置、500 样本平均中低层近似保留、较高层偏离；长位置方差曲线也趋平。[Ch13 的 1/t](../../../../books/part-02-model/13-position-encoding.md#选择位置接口还要固定任务与训练史)是经固定起始标记读出的确定性均值，不是此随机方差。本文没隔离自然任务对该信号的因果依赖，不能改变显式位置接口选择或目标长度的实测要求；仅报告。

### [Prompting and Evaluating LLMs for Proactive Dialogues v1](https://arxiv.org/pdf/2305.13626v1)

New #126。v1 §4.1/Table 1 只取普通 Abg-CoQA 的「是否需要澄清」分类。同 gpt-3.5-turbo-0301、温度 0、零示例，从 Proactive 到 ProCoT，recall 50.7→87.8、precision 15.1→13.8、F1 22.0→23.8。问句词面、人评有用性是另外的口径，不能以分类召回代问句质量；新提示费用和用户实际需澄清的次数另验，不采用其它互动用途。

### [Optimizing Non-Autoregressive Transformers with Contrastive Learning v1](https://arxiv.org/pdf/2305.13667v1)

New #155。v1 §§3–4/Fig.2/Table 1 与附录：在 DAG 动态规划基础上仍有真实数据似然，对比约束取模型自己的候选，直接最大化奖励分布是另一行。WMT14 EN→DE，DAT 复跑 26.63 BLEU、约束后 27.40，单 A100 batch 1 相对同作者 AR 的速度倍率 13.9→10.2；不是等延迟改进。一轮 NAT 不等一个算子，不推新 GPU、并发或量化。

### [UNIMO-3 v1](https://arxiv.org/pdf/2305.13697v1)

New #173。v1 §§3–4/Tables 1、3–4 中融合层可选择不同深度的单模态表示，不只取对应一层。CIFAR-10/100 视觉线性读出均分，UNIMO-3 路径追加 VLP 后 94.42，已有图文预训练的原 CLIP-ViT-B-224/16 在追加 VLP 前为 94.69；BridgeTower 追加 VLP 后 94.34。跨模态 VQAv2 是另一项评价，不能代单模态回归。架构对照没有孤立门控，额外跨层读入与训练也非免费。

### [Knowledge of Knowledge v1](https://arxiv.org/pdf/2305.13712v1)

New #185。v1 §5/Tables 4–5 固定按类别取的 1,200 样本，GPT-4 在二分类从零样本到 Self-Ask，recall .542→.954、precision .819→.578、accuracy .711→.629；未知原因多分类是另一任务。未知标签和表达不确定性的代理并非模型的信念真值；附加分解调用和拒答代价另算。

### [Co-Prompt v1](https://arxiv.org/pdf/2305.13729v1)

New #194。v1 §§3–4/Tables 2–3 对 BM25 池的重排提示在不更新重排底座时离线优化。Table 3 固定 T0 重排器，GPT2-Base/Large/XL 作提示生成器的 MS MARCO nDCG@20 为 30.76/31.11/29.86，不随生成器规模单调。提示优化消费候选及查询文档关系，另付搜索费用与运行打分；不把离线提示选好当免样本、免重排或线上召回保证。

### [MosaiCLIP v1](https://arxiv.org/pdf/2305.13812v1)

New #242。v1 §§3–5/Tables 4–5 让同图对齐不同粒度的文本信号，另在文本解析图中构造难负项。固定 Swin-Tiny/CC-12M，NegCLIP→MosaiCLIP 的关系 82.4→84.3、属性 66.8→76.8，COCO/Flickr 顺序 56.6→51.8、62.8→59.3；同骨干的 YFCC-15M 则顺序微升 35.3→35.4、35.7→36.2。文本解析不是真实图像结构，合成正负例和训练都需付；不把全配方差额归单项或推广顺序变化方向。

### [Control-A-Video v1](https://arxiv.org/pdf/2305.13840v1)

New #255。v1 §§3–4/Table 1 在 20 个深度条件视频片段上，作者法与 Gen-1 的深度误差为 .091/.112，人评一致性 4.18/3.89，而人评文本对齐 4.18/4.25 不同向。首帧条件与残差噪声属于作者架构，不能从该外部比较隔离一项单因果。训练和深度提取成本、跨较长时间后的失败率另验；仅取聚合数据。

### [Compositional Text-to-Image via Attention Map Control v1](https://arxiv.org/pdf/2305.13921v1)

New #308。v1 §§3–4/Tables 1–2 的训练 BoxNet 不同于 #144 的冻结语言布局。相同种子下，从只控 cross-attention 到再控 self-attention，COCO 最弱对象 DINO .4456→.6028，两对象属性均正确的人评 .4141→.4331，二者不是同量尺；去 BoxNet 的 DINO 则为 .3791。结果只限受测颜色和对象，另付框训练、逐步读出、掩码与去噪。

### [Preserving Knowledge Invariance in OpenIE v1](https://arxiv.org/pdf/2305.13981v1)

New #338。v1 §§2–4/Tables 1–2 含 1,272 个同语义组、4,971 句；先逐句算 P/R/F1，再在每组取最低 F1 那一句的三项并跨组平均，不分别取最小。OpenIE6 的 F1 从 CaRB 55.22 到 ROBUST 35.78，人口与汇总同时变化，不是只改句法的净降。摘要的 23.43 为表内精度差；依表六系统最大 F1 差为 RnnOIE 的 20.37。不从抽取组的指标批准其它 RAG 路径。

### [Improved Convergence of Score-Based Diffusion Models via Prediction-Correction v1](https://arxiv.org/pdf/2305.14164v1)

New #431。v1 §§3–6/Theorem 4.1/Eqs.4.1–4.4，在估计器 Lipschitz 与目标 norm-subgaussian 条件下，有限时刻停止 OU 正向过程，再用近似 Langevin 得逆过程起点。W2 界仍分逆向早停、积分 score 误差及端点修正，含终点矩控项；固定正向时间的极限需其余条件收紧，修正时间也非免费。不从有限 T1 推整体有限墙钟、离散精度或生产部署。

### [SEEDS v1](https://arxiv.org/pdf/2305.14267v1)

New #486。v1 §§3–5/Table 1/Fig.1 把线性传播、依赖 score 的积分和随机积分方差分开。同连续预训底座的 CIFAR-10 条件 VP，SEEDS-3 最小 FID/NFE 2.08/129，对 EDM 无抖动 2.48/35；FFHQ-64 无条件则 3.40/150 对 3.39/79。低 NFE 区有别的相对走势，不合并不同最佳点、不由 NFE 推硬件时延或数值误差保证。

### [Weakly-Supervised Learning of Visual Relations v1](https://arxiv.org/pdf/2305.14281v1)

New #492。v1 §§2–4/Table 1 将已有标注的视觉关系转成文本视图，并另做遮盖后的关系分类。13M、按 COCO val TR@1 选点的 X-VLM→REX-VLM，VSR Dev 64.5→68.1、Test 62.5→62.5，Flickr30K TR@1 84.2→81.1；视觉关系标签只有部分样本有，并非零标注。图 3 单用语言化场景图也有反例。不能把新增监督、目标与底座混成单因素；细关系、粗召回和制备费用分别验。

### [Self-Critique Prompting v1](https://arxiv.org/pdf/2305.13733v1)

New #197。v1 §§4.2–5.4/Tables 6–7，只读普通错误前提问答。ChatGPT 零样本默认、单阶段、多阶段被判适当的比例 32.35/72.50/57.29；多阶段不是单调提升。评审可见给定证据，84.62% 是对一人标注的 170+170 子集，不是独立真值。本表无正常请求误拒分母；不采用诱导样例或外推真实防护。

### [SymGen v1](https://arxiv.org/pdf/2305.13917v1)

New #305。v1 §§2–3.5/Table 2 只取 TOP 树与 QDMR 图。MTOP T5-Large 用 10 条人工例与再加约 40,673 条合成数据，Exact Match 12.86/77.14；同 10 示例的 Codex 直接推理有无一致度为 72.50/65.00。学生数据制备与上线推理是费用迁移，不是等数据量的过滤单因素；多候选同意度不是独立验证或实际服务延迟。

### [CREATOR v1](https://arxiv.org/pdf/2305.14318v1)

New #514。v1 §§3–4/Tables 2、4，同 ChatGPT 的 MATH 不附 CoT 时，合并/拆分 57.2/59.7，附 CoT 时 54.0/55.7；Creation Challenge 无提示分支 64.5/63.8 反向。两阶段成本、重试和数据不同，不能据任务覆盖证明任意工具安全或实际运行权限；不使用实现例子。

### [ChatCoT v1](https://arxiv.org/pdf/2305.14323v1)

New #519。v1 §§3–4/Tables 2–4，ChatGPT 在 MATH 的普通 CoT 35.1、直接加工具 23.8、带检索 37.7、多轮为 39.0。HotpotQA distractor dev 的去反馈/有反馈为 53.8/59.1，另付检索和工具回合。多项同时变，不能把得分全归工具或当外部事实验收；不采用执行细节。

### [DirecT2V v1](https://arxiv.org/pdf/2305.14330v1)

New #526。v1 §§3.3–3.5/4.4/Figs.7–8 把帧级描述与参照帧状态选择拆开：文字已随帧变化时，固定首帧状态仍可使输出不随新条件变化；轮换参照帧与增加双向过滤是不同去项。仅使用作者对定性对照的描述，未查看媒体或复现；没有同条件长窗口质量和一致性的量化，不据此保证稳定性或延迟。

### [The CoT Collection v1](https://arxiv.org/pdf/2305.14045v1)

New #375。v1 §§3.1、4/Table 2，带答案任务先生成筛选 rationale，再续训同尺寸 FLAN-T5。BBH 27 项零样本，3B 的 CoT 34.06→38.40、直接答 37.14→36.18；11B 分别 38.57→41.01、40.99→42.50。原 checkpoint 对续训并非等 token 或等数据目标。已知答案、人工种子、生成与筛选及两种读法均花费，不能由理由文本证明模型真实推理。

### [COSP v1](https://arxiv.org/pdf/2305.14106v1)

New #407。v1 §§3、5/Table 2 在同一批其他未标测试问题上生成候选，按多数答案、熵、多样性与重复性选示例。固定 code-davinci-001、14 路（COSP 两轮 7+7），MultiArith 零样本自一致/Auto-CoT 自一致/COSP 为 50.3/78.5/80.7，GSM8K 相对零样本却 10.2→8.7。路径数匹配不等 token、墙时或可单请求消费；多个候选可一致地错。

### [Dr. ICL v1](https://arxiv.org/pdf/2305.14128v1)

New #416。v1 §§3.2、4–5/Fig.4/Table 2 从原带标库取例，和 #407 自产示例不同。Flan-PaLM 540B 的 one-shot NQ，随机/BM25/GTR 各 45.3/45.9/47.3；few-shot ANLI-r3 的 BM25 69.5 低于随机 70.1，GTR 70.6。另一 PaLM 对照另训 Demo-GTR，NQ one-shot 37.8→39.2、few-shot 均为 43.9。近同题和答案重合另查，索引、训练检索器与输入 token 另付，不作已因果识别的记忆能力。

### [Goat v1](https://arxiv.org/pdf/2305.14201v1)

New #447。v1 §§3.2、5/Figs.2–4 同一 6 位数除以 3 位数合成留出集，在约 100k 已见样本处，完整、去中间乘积、无中间监督的整串正确率读图约 94%、32%、近零；没有由图给精确 0。加法训练只到两个 16 位数，两个 21 位数的整串约 0、逐位约 2/3，分母不同。真实序列分布、分词与基座未做单因素控制，另计制备和输出过程，不推广到通用推理。

### [Skill-Based Few-Shot Selection v1](https://arxiv.org/pdf/2305.14210v1)

New #453。v1 §§3–4/Table 2 冻结 LLM 改写问题所需技能，由同一个 Sentence-BERT 取例。同 text-chat-davinci-002，Spider 原输入/技能改写基础版执行准确率 73.0/76.8；另一较弱底座上 Dr. Spider SQL 子集 consistency/distinctiveness 69.6/67.2。库可以预制，但测试题仍需改写；人工技能例、重复改写及后续四例输入都计费。未运行 SQL；实验执行准确率不等数据库权限或真实系统延迟。

## 5. 缺口与下一步

**本窗终态保留项（已确认的档案限制）：** Google Publications 的后邻原页存在但内嵌 JSON 当前 404、同期精确 CDX 空；DeepMind、FAIR、Qwen、DeepSeek、Moonshot、MiniMax、GLM 和 ERNIE 缺本窗可裁技术目录。MMS 现行作者下载与 arXiv v1 字节完全相同但不确定此前可下载时间，保留确版 arXiv 日期，不另造机构首公开。Anthropic Circuits 缺带时区的一方发布或能将首公开夹进本窗的同时期链接原件。缺档和暂停入口不用于正面证据、Books 或无遗漏断言；获取具真实 dateline 的官方目录、明确边界的原发布证据或用户恢复暂停后，按[机构停点](../_sources/daily-20230525/DISCOVERY.md#机构日期与下次恢复)定点重开。

## 6. 复核

复核者：本轮主协调（非报告与相应书段作者）

结论：通过

[整日独立回执](../_sources/daily-20230525/FINAL_INDEPENDENT.md)实核双原榜、两个 Cross 的日界、主题与版本停止、机构实际边界、代表性排除、80 项采用和两处书稿。双榜和 133/6/49 的标题补检不是全榜正文普查。[Russell 来源范围回执](../_sources/daily-20230525/DAY_SCOPE_INDEPENDENT_RUSSELL.md)补核所列来源端点和代表排除。

[首批独立准入](../_sources/daily-20230525/ADMISSION_INDEPENDENT.md)核真实原榜 538/59/250 边界、确版题摘、代表排除及 Google 原文，限住 MMS、Anthropic 等事件边界。Sophia 的[独立 PRE](../_sources/daily-20230525/SOPHIA_PRE_INDEPENDENT.md)和[实际 POST](../_sources/daily-20230525/SOPHIA_POST_INDEPENDENT.md)确认曲率估计与逐步测量的采用边界，书位释放。

[非作者分项读回](../_sources/daily-20230525/SECOND_REVIEW.md)覆盖已有 20 个候选家族，并读回 MM-SHAP 精确父子版同图；作者回对原 PDF 后改正 Snowball 逐错误题分母、ALMoST 同评测不同训练集、Perception Test 原版划分冲突、QLoRA 非三路配平的文献/复跑身份，不代整日复核。

Ch49 cuSync 的[独立 PRE](../_sources/daily-20230525/CUSYNC_PRE_INDEPENDENT.md)和[实际 POST](../_sources/daily-20230525/CUSYNC_POST_INDEPENDENT.md)已通过，核实相邻段、前进资格与数据块就绪分责、同 wave 的限定和两种回退；章位已释放。[第二批六项独立回执](../_sources/daily-20230525/SECOND_SIX_INDEPENDENT.md)已核 cuSync、LMCor、MQ-VAE、人群分歧、输入相关语法和 PEQA 的采用及书稿判断，同样不代整日验收。

[Cross 与前九 Replace 的非作者回执](../_sources/daily-20230525/TAIL_CROSS_REPLACE_INDEPENDENT.md)已核 #576 的日期和确版、六项修订采用与三项关闭。[Sagan 分项回执](../_sources/daily-20230525/THIRD_SEC_INDEPENDENT.md)核接任后第一组六项 New、#577 和四个余批修订采用，作者按回执拆开 #429 浅层/深层同类屏蔽与另项相关性，#127 改用精确平均值。[主协调排除回执](../_sources/daily-20230525/TAIL_EXCLUSIONS_INDEPENDENT.md)已核余四个 Replace 无须重计。这些回执不代其余 New 或整日。

[后批六项 New 回执](../_sources/daily-20230525/FOURTH_NEW_LAST6_INDEPENDENT.md)核 #350/#385/#436/#473/#529/#530 的确版、反侧和仅报告处置；#436 已补三任务平均与平均三个推理示例的不同协议。

[Sagan 前六项 New 回执](../_sources/daily-20230525/FOURTH_NEW_FIRST6_INDEPENDENT.md)核 #10/#25/#144/#184/#288/#326；#10 已拆 Q1 与 Q2 分母，#326 已区分可见目标文本、隐藏训练标签与独立测试真值。

[主协调核心四项](../_sources/daily-20230525/FIFTH_NEW_CORE_INDEPENDENT.md)、[Sagan 六项](../_sources/daily-20230525/FIFTH_NEW_SAGAN.md)、[Popper 四项及两个排除](../_sources/daily-20230525/FIFTH_NEW_POPPER.md)和[主协调最后五项](../_sources/daily-20230525/LAST_NEW_COORD_INDEPENDENT.md)按确版累计的范围不重叠，已同步到候选及排除；所有新增采用均仅报告，不启动 Books 写入。

[Beauvoir 最后六项回执](../_sources/daily-20230525/LAST_NEW_BEAUVOIR.md)核 #375/#407/#416/#447/#453 的采用条件与 #467 排除。五项已写回；UltraChat 只留角色漂移和数据资产线索，不进候选、正面证据或 Books。

#84 和 #338 因确版表文冲突，只对受影响的读数、比较对象和评价条件作深入审阅：#84 拆同框架对照和另一 NFN 基线，#338 复核精度/F1 与组内取样规则。不更改评分、不扩至其他章节或全文，也不启动 Books。

实际机器校验：`python3 -B scripts/validate_research.py --report papers/2023/05/25/README.md` 通过 V3；80 条候选及证据逐项相符、同属 2023-05-24。格式校验不代语义验收。
