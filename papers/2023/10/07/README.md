# Daily Research — 2023-10-07

**规范：** V3
**窗口：** 2023-10-06 ～ 2023-10-06
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-19T17:43:46+08:00

## 1. 结论

26 个唯一候选完成必要正文审阅，其中 7 个是当窗有实际差额的既有家族修订。LightSeq 的 checkpoint 保存边界可以免一次跨卡 attention 前向重放，但不免内核反传重算；这一边界已落 Ch37 并通过实际写后复核。Ring Attention v2 的带宽更正改变跨节点遮蔽通信的理论门槛。FreshLLMs 和教育问答对照把片段次序、来源忠实与答案偏好分开；DSPy 用终局指标制备模块示例，不认证中间步骤；MathCoder 则把环境实际返回的观察与模型的预测目标分开验。定点复查还补入拒答门的人口迁移反例与预训练视觉特征辅助合成数据的受限对照，均不扩大到通用部署或 Books 更新。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [News RSS](https://openai.com/news/rss.xml) 1,481 个日期项，按 UTC 窗无命中；[10-10 Research 回放](https://web.archive.org/web/20231010091610id_/https://openai.com/research)解码后读到具名历史卡片 | 受阻 | RSS 和历史首屏不证研究载荷齐全；仅以可定本窗的索引载荷或具名官方技术件重开 |
| SRC-ANTHROPIC | [现 Research](https://www.anthropic.com/research)与[十月最接近档](https://web.archive.org/web/20231001014752id_/https://www.anthropic.com/research)均实际读到，旧档在窗前；10-05 解剖稀疏特征属邻日 | 受阻 | 缺 10-06 同期研究或公告切片，不将窗前档推到当天 |
| SRC-GOOGLE-AI | 十月 Blog [第 1 页](https://research.google/blog/2023/10/)到 10-09，[第 2 页](https://research.google/blog/2023/10/?page=2)为 10-04/02；[DeepMind 论文 p9](https://deepmind.google/research/publications/page/9/)跨 10-07/05；[Google Pubs 近档](https://web.archive.org/web/20231001193915id_/http://research.google/pubs/)只落旧主题目录 | 受阻 | Blog 与 DeepMind 跨窗页已查，缺本窗 Google Pubs 题录；FreshLLMs 原稿按同族仅列一次 |
| SRC-META-AI | [FAIR 10-04 原档](https://web.archive.org/web/20231004124638id_/https://ai.meta.com/research/)实读，有研究主题与旧项目；[Llama Impact Grants 条款](https://ai.meta.com/static-resource/llama-impact-terms-and-conditions#page=1)确认 10-06 征集起点但纸面更新于 10-16 | 受阻 | 征集非技术增量；缺本窗 FAIR 题录/技术件，不用邻档代替 |
| SRC-QWEN | [旧 Blog 末页](https://qwenlm.github.io/blog/page/9/)从 2022 跳 2024；[旧仓](https://github.com/QwenLM/Qwen)具名发布 09-25 和 10-17，[同窗默认分支 API](https://api.github.com/repos/QwenLM/Qwen/commits?since=2023-10-05T16:00:00Z&until=2023-10-06T16:00:00Z&per_page=100)为空 | 已检查 | 限旧 Blog、具名发布与旧仓默认分支；不是其他仓或全部分支为空 |
| SRC-DEEPSEEK | [官网 11-07 回放](https://web.archive.org/web/20231107151928id_/https://www.deepseek.com/)实得 Coder 页面，[官方仓创建](https://api.github.com/repos/deepseek-ai/DeepSeek-Coder)为 10-20 06:38:01Z | 受阻 | Coder 两个来源均窗后，缺本窗官方档/具名技术件；不以仓创建判其他发布为空 |
| SRC-MOONSHOT | [Platform Blog](https://platform.kimi.com/blog)实取现代入口、最近回放 2026-03-30；[组织](https://api.github.com/orgs/MoonshotAI)于 2023-03-28 创建 | 受阻 | 组织存在不证明发布；仅以同期官方博客、早期产品技术材料的可定日原件重开 |
| SRC-TENCENT-HUNYUAN | 用户暂停，未访问 | 受阻 | 仅在用户恢复后重新打开；不记零命中 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)实取现页，无回放；[ChatGLM2 主分支限窗](https://api.github.com/repos/THUDM/ChatGLM2-6B/commits?since=2023-10-05T16:00:00Z&until=2023-10-06T16:00:00Z&per_page=100)为空 | 受阻 | 已查具名仓分支，缺仅与本窗有关的同期 Research 或早期 GLM 官方材料 |
| SRC-BYTEDANCE-SEED | [论文目录](https://seed.bytedance.com/en/public_papers)实取现页，最近档 2025-08-17，[组织仓](https://api.github.com/orgs/ByteDance-Seed)于 2025-03 创建 | 受阻 | 目录与组织时钟不证团队在 2023 本窗有无论文；仅以同期题录/明确团队归属的原件重开 |
| SRC-BAIDU-ERNIE | [博客](https://ernie.baidu.com/blog/zh/)实取现页，最近档 2025-06-30，[ERNIE 默认分支限窗](https://api.github.com/repos/PaddlePaddle/ERNIE/commits?since=2023-10-05T16:00:00Z&until=2023-10-06T16:00:00Z&per_page=100)为空 | 受阻 | 仅重开可定日的同期博客、ERNIE 技术公告或官方仓具名发布 |
| SRC-XIAOMI-MIMO | [MiMo 项目](https://github.com/XiaomiMiMo/MiMo)是后来的推理模型发布，[原仓创建](https://api.github.com/repos/XiaomiMiMo/MiMo)为 2025-04-26 | 不适用 | 仅限正式 MiMo 研究源，不外推小米其他历史研究 |
| SRC-MINIMAX | [Blog](https://www.minimax.io/blog)取现目录，最近档 2026-06-01，[官方 GitHub 组织](https://api.github.com/orgs/MiniMax-AI)于 2025-01 创建 | 受阻 | 仅以 MiniMax 本窗早期官方目录或具名技术原始发布重开 |
| SRC-ARXIV | [当日 cs/new 原榜、归属和主题筛选](../_sources/daily-20231007/DISCOVERY.md#arxiv-发现与日期)覆盖 New 1–309、Cross 310–352、Replacement 353–580，三段均标 10-06 公告；主线主题筛选、Cross 题目补看、重要修订确版对照 | 已检查 | 580 是原榜条目数，不是入选数；只主张约定的有界主题范围，不主张学科全召回 |
| SRC-OPENREVIEW | [具名题名及公开日期复核](../_sources/daily-20231007/DISCOVERY.md#同族与版本) | 已检查 | 仅查已触发家族；论坛公开日不用于回填本窗 arXiv 正文 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [LightSeq v1](https://arxiv.org/html/2310.03294v1) | 2023-10-06 | 重新划分保存的 attention 状态与跨 rank 重放边界；3 + 2 + 2 = 7 | 深入完成 | 整合：`TRAIN-TENSOR-PARALLEL` [Ch37](../../../../books/part-04-training-system/37-tensor-parallel.md#sequence-parallel-与-context-parallel-的边界)，独立写后通过 |
| [FreshLLMs v1](https://arxiv.org/html/2310.03214v1) | 2023-10-06 | 动态问答同时控制判分协议、检索片段格式和交付次序；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`AGENT-RAG` [Ch76](../../../../books/part-07-agent/76-rag.md#packing-提交的是有预算的实际证据而非完整排名) |
| [DSPy v1](https://arxiv.org/pdf/2310.03714v1) | 2023-10-06 | 用任务级指标筛轨迹，然后制成各模块示例并在验证集选程序；3 + 2 + 2 = 7 | 深入完成 | 仅报告：可复用思路与 Ch74/81 实际正文比对后，有限对照不足以认证模块语义或引入跨所有工作流的自动优化规则 |
| [EcoAssistant v1](https://arxiv.org/html/2310.03046v1) | 2023-10-06 | 把复用任务示例与按成功条件升级模型分开对照；2 + 2 + 2 = 6 | 标准完成 | 仅报告：外部 API 成功由 GPT-4 代理评分，量出的美元也不等全部运行费用 |
| [Memoria v1](https://arxiv.org/html/2310.03052v1) | 2023-10-06 | 用可共同读取后更新的关联内存与寿命保存模型中间表示；2 + 1 + 2 = 5 | 标准完成 | 仅报告：同段预算的 PPL 对照不是同 KV 字节、精确回读或服务收益 |
| [EfficientDM v1](https://arxiv.org/html/2310.03270v1) | 2023-10-06 | 不取原训练样本，以全精度教师蒸馏可合并低秩更新并按扩散步量化；2 + 2 + 2 = 6 | 标准完成 | 仅报告：不从质量和离线量化 GPU 小时推线上 kernel、驻留或请求延迟 |
| [Tik-to-Tok v1](https://arxiv.org/html/2310.03477v1) | 2023-10-06 | 在迁移词表时以跨语词典映射初始化 embedding，与只复用共享词元分开；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`MODEL-TOKENIZER` [Ch11](../../../../books/part-02-model/11-tokenizer.md#vocabulary-adaptation-是-tokenizer-与-checkpoint-的联合迁移) |
| [MoT Cascades v1](https://arxiv.org/pdf/2310.03094v1) | 2023-10-06 | 以不同求解表示的错误相关性区分答复置信与是否升级；2 + 2 + 2 = 6 | 标准完成 | 仅报告：不从有限任务一致性和旧 token 价推其他任务的升级阈值 |
| [Groundedness and Human Preference v1](https://arxiv.org/html/2310.03184v1) | 2023-10-06 | 同一教育问答把来源忠实、检索相关与人类偏好拆开；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`AGENT-RAG` [Ch76](../../../../books/part-07-agent/76-rag.md#先拆开证据交付实际消费与评价人口) |
| [Denoising Diffusion Step-aware Models v1](https://arxiv.org/html/2310.03337v1) | 2023-10-06 | 固定模型大小的调用次数，只换小模型覆盖的步区间来验相同算量的轨迹差异；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#先定位真正承载语义的生成窗口再讨论动态调度) |
| [Ring Attention v2](https://arxiv.org/pdf/2310.01889v2) | 2023-10-06 | 重要修订：更正跨节点带宽和理论块长/容量门槛；不重复评分，首发见 [10-05](../05/README.md) | 深入完成 | 已有覆盖：`MODEL-LONG-CONTEXT` [Ch22](../../../../books/part-02-model/22-long-context.md#把序列计算分布到多设备)，正文没有旧表数字 |
| [Demystifying CXL Memory v4](https://arxiv.org/pdf/2303.15375v4) | 2023-10-06 | 重要修订：新增 Caption 观测反馈与异构内存配比验证；不重复评分，[前版](https://arxiv.org/pdf/2303.15375v3) | 深入完成 | 仅报告：主机 DDR/CXL 页放置尚不是 GPU KV 层或请求 SLA 的实测 |
| [SqueezeLLM v2](https://arxiv.org/pdf/2306.07629v2) | 2023-10-06 | 重要修订：新增多底模和有效平均位数分组验证；不重复评分，[初版](https://arxiv.org/pdf/2306.07629v1) | 深入完成 | 已有覆盖：`INFER-TENSORRT-LLM` [Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md#量化发布必须按语言与任务切片) |
| [Abstractors v3](https://arxiv.org/pdf/2304.00195v3) | 2023-10-06 | 重要修订：把允许非对称的 CoRelNet 实际加入受控对照；不重复评分，[前版](https://arxiv.org/pdf/2304.00195v2) | 深入完成 | 仅报告：不能由合成次序与新对照批准对真实语言任务或任意 Transformer 的普遍优势 |
| [Adapt-Retrieve-Revise v1](https://arxiv.org/html/2310.03328v1) | 2023-10-06 | 让域适配草答作检索键，独立验 revisor 能否消费结果；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`AGENT-RAG` [Ch76](../../../../books/part-07-agent/76-rag.md#文档结构查询改写与答案核验必须分层消融) |
| [DecoderLens v1](https://arxiv.org/html/2310.03686v1) | 2023-10-06 | 用冻结原 decoder 直接读取中间 encoder 层并区分格式与内容；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`WORLDVIEW-REPRESENTATION` [Ch5](../../../../books/part-01-worldview/05-what-neural-networks-learn.md#从可读出到机制证据应逐级变强) |
| [MathCoder v1](https://arxiv.org/html/2310.03731v1) | 2023-10-06 | 工具输出既可作为可见条件又不必成为 SFT 预测目标，另验执行本身；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`TRAIN-SFT` [Ch29](../../../../books/part-04-training-system/29-sft.md#监督位置与反向计算路径也要分开) |
| [CrossGET v2](https://arxiv.org/pdf/2305.17455v2) | 2023-10-06 | 重要修订：增加 BLIP2 的视觉 token 合并对语言 decoder 生成端的对照；不重复评分，[初版](https://arxiv.org/pdf/2305.17455v1) | 深入完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION` [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#选择原-token合并内容与学习查询) |
| [SelfCheck v3](https://arxiv.org/pdf/2308.00436v3) | 2023-10-06 | 重要修订：增加同候选池下分离生成器与检查器的比较及反退；不重复评分，[前版](https://arxiv.org/pdf/2308.00436v2) | 深入完成 | 仅报告：数学题工具式评分不认证任意工作流的 verifier 独立性或费用 |
| [Teaching Large Language Models to Self-Debug v2](https://arxiv.org/pdf/2304.05128v2) | 2023-10-06 | 重要修订：新加无单测执行时不同反馈形式的对照；不重复评分，[初版](https://arxiv.org/pdf/2304.05128v1) | 深入完成 | 仅报告：窄公共良性代码题反例限制自查，不能替代独立测试 |
| [Knowledge-Critical Subnetworks v1](https://arxiv.org/html/2310.03084v1) | 2023-10-06 | 同稀疏度的随机消融与知识/语言保持拆开测；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`WORLDVIEW-REPRESENTATION` [Ch5](../../../../books/part-01-worldview/05-what-neural-networks-learn.md#从可读出到机制证据应逐级变强) |
| [Federated Fine-Tuning on the Very Edge v1](https://arxiv.org/html/2310.03150v1) | 2023-10-06 | 用本地工作量归一的计算/通信比解释设备瓶颈随网络更换；2 + 1 + 2 = 5 | 标准完成 | 仅报告：实训小场和链路预算估算不证明大规模收敛或隐私保证 |
| [On the Performance of Multimodal Language Models v1](https://arxiv.org/html/2310.03211v1) | 2023-10-06 | 固定底座时区分 vision head 有无与是否训练，避免将跨家族榜单当消融；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION` [Ch23](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#选择原-token合并内容与学习查询) |
| [ITIT v1](https://arxiv.org/html/2310.03734v1) | 2023-10-06 | 固定成对数据和架构比较额外非配对样本、半环和完整图文训练；2 + 2 + 2 = 6 | 标准完成 | 仅报告：循环目标及特定低质配对来源不能推出没有真配对数据仍可保持对齐 |
| [Risk-Adjusted Confidence / DwD v1](https://arxiv.org/html/2310.03283v1) | 2023-10-06 | 区分题目该不该答与模型强制作答会不会答错，用不同真值和持出风险构造检验同一拒答门；2 + 2 + 2 = 6 | 标准完成 | 仅报告：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#从测量分数到回答或拒答需要显式效用合同)已有覆盖率、强制作答反事实和拒答成本；本稿保留合成选择题实证，不把 DwD 门槛或 RRR 写成通用规则。 |
| [Can pre-trained models assist in dataset distillation? (CCLoM) v1](https://arxiv.org/html/2310.03295v1) | 2023-10-06 | 在源头分类标签不能直接复用时，以现成 CLIP 图像特征和目标类监督合成像素，给出相同每类合成样本数的 DM 对照；2 + 1 + 2 = 5 | 标准完成 | 仅报告：`TRAIN-DATA` [Ch27](../../../../books/part-04-training-system/27-data.md#synthetic-data从先生成再打分到-specification-compilation)已有区分模型先验、类别真值与下游验收；此处只支持冻结图像塔引导两个小分类数据集，不改基础模型训练路线。 |

## 4. 证据与知识整合

### [LightSeq v1](https://arxiv.org/html/2310.03294v1)

§§3.2–3.3、§4 Tables 1–3 及附录 A。rank 持有自己的 token 片，在跨 rank K/V 到达时以 online softmax 合并 attention；外层 checkpoint 若保存 attention 输出和逐 query log-sum-exp，可免重跑整次 attention forward，但 backward 仍须重建 softmax 权重和取得远端 K/V。不是接着缓存全注意力矩阵，也不是所有训练通信都被删除。Table 3 的 8 A100 单节点、batch 1，32K token/GPU 的运行计时 76.38→58.46 秒，2K 反而 1.29→1.36 秒；Table 1 的跨节点 MHA 4K 只有 0.77×、32K 为 1.38×，单位不能换成全局序列长度。分析中的 4.7× 对应特定被比较的 activation 保存策略，不是实测运行倍率。

独立写前按 [v1 §3.3/Fig. 4](https://arxiv.org/html/2310.03294v1#S3.SS3)、[§4.3/Table 3](https://arxiv.org/html/2310.03294v1#S4.SS3)及 Ch37 实际邻段确认有一处窄差额。Pascal 按 owner 范围写入一段。主对话非写入者复读 [Ch37 实稿](../../../../books/part-04-training-system/37-tensor-parallel.md#sequence-parallel-与-context-parallel-的边界)的 `SF-2023-ARXIV-2310-03294`，及前面 LSS 的全局参数归约、后面的因果分片负载对照：仅避免外层完整前向及其通信，不省注意力反传的重建与远端 K/V，保 2K/GPU 反退、32K/GPU 局部收益和原保存策略回退。三个机制分别承担不同职责，未改 Ch22 或上传倍率。独立实际写后通过，不代整日复核。

### [FreshLLMs v1](https://arxiv.org/html/2310.03214v1)

§§3–4：标注对比 strict（要按当前事实回答）与 relaxed，后者不能回填作严格正确率。§4 排列对照在原设置中将较高排名/较新的片段放靠后，排序较随机至多高 2.2 个百分点；同段对照只交付 snippets 比额外格式少不到 1 个百分点，strict 条件拿掉 answer box 约低 1.4 个百分点、拿掉全部非自然搜索部分约低 3.2 个百分点。数值是原评测任务和形成时点，不是任意搜索接口的固定收益；选中的片段不能代替来源权威或下一时点复核。Ch76 Packing 已把 freshness、authority、位置和引用映射分账，且用同集合的条件次序对照；不为某个排序方向增加默认规则。

### [DSPy v1](https://arxiv.org/pdf/2310.03714v1)

§4、§6 Table 1、附录 E。把参数化语言模块接成程序；教师执行后，由任务指标筛选整条执行，再把通过的执行拆为模块相应输入输出示例。搜索型优化器还要单独按验证集选择示例配置，不能把验证分数当 holdout。GSM8K 的 GPT-3.5 CoT 基线测试 72.4，bootstrap 72.9；ensemble 81.6 额外执行多个程序，不能用它替单程序同预算。Llama2-13B 的基本 bootstrap×2 36.5 高于该组 ensemble 的 34.6。任务分正确不能证明理由、模块调用或依据正确；每条轨迹制备、验收、搜索及在线调用另计。Ch74「自动 Prompt 优化还要区分设计信号与采样噪声」是提示配置及任务 gate；Ch81「Workflow 可见性也会改变 Serving 优化空间」不应把离线示例优化叫做 runtime 编译等价或调用正确性。窄任务对照仅报告，不改这两个 owner 的通用规则。

### [EcoAssistant v1](https://arxiv.org/html/2310.03046v1)

§§3–4、Table 2：同一 GPT-3.5 的 Places 结果加入 SolDemo 后，GPT-4 代理给出的完成率 39.33→77.33，表中美元成本 0.47→0.49；Weather 上本地 Llama-2-13B-chat 6.33→6.00，表中本地费用标零不能理解为计算免费。代理读全日志、默认三种随机种子；也有执行本身/判断成功的依赖，日志输出不是独立真值。仅用于良性问答的成本和验收方法；不给一般工具执行、外部副作用或无授权自动操作背书。

### [Memoria v1](https://arxiv.org/html/2310.03052v1)

§§3–4、Table 1/2 与 Figure 5。模型将内部表示写成分层记忆，关联和寿命随取用更新，经 cross-attention 交给后续层；自回归实验使用先前时间步的工作状态，分类实验不等同自回归时间边界。按 Table 1 的 12 层、768 维 GPT-2 风格模型、150-token segment，Wikitext-103 的 Transformer-XL 24.543 对 Memoria 23.471；PG-19 的 infinity-former 29.154 对 29.149，Enwik8 与 Compressive Transformer 都是 1.16。较老记忆被读取不等原文可恢复，内存长度也不等同驻留字节。Ch22 已区分模型内部压缩状态与细粒度回读，不移植模拟人类记忆的命名；不路由为 Ch77 Agent 记忆。

### [EfficientDM v1](https://arxiv.org/html/2310.03270v1)

§§4–5、Tables 1–2。无需取原训练样本不等没有教师或校准计算：保全精度去噪教师，学生走模拟量化；训练低秩更新并在部署前合并，其 per-time step size 不是运行中自动改变位宽。v1 CIFAR-10、DDIM 100 步、W4A8，Q-Diffusion 的 FID/GPU 小时 4.93/0.95，EfficientDM 3.80/0.97；TDQ 用原数据，代价不能直接归一为相同数据条件；更好的 FID 不是运行时或对所有指标的承诺。[版本历史](https://arxiv.org/abs/2310.03270v1)明确撤回的是 v2，v1 并未撤回，v3/v4 后续可读。Ch49 已区分量化表示和可执行路径；Ch24 的扩散步依赖不能替代部署 kernel 验收，故仅报告。

### [Tik-to-Tok v1](https://arxiv.org/html/2310.03477v1)

§§3–4、Tables 2–3：改变词表时，已共享的词元可对齐，新词元可由双语词典/邻近词向量给起点；随机、新旧共享、词典、词典加 fastText 分开。荷兰语向弗里斯兰语转移，零 epoch 的 MLM loss 分别为 9.11、7.34、6.56、5.50，固定为两 epoch 后为 7.06、5.02、4.23、3.79；有限语言对且是 masked LM，不推出自然生成或低资源语种普遍相同。Table 3 转换后的模型在多个任务上仍输给 RobBERT，缺 LM head 的分支亦不能作正常 PPL 对照。Ch11 已把新旧词元/embedding 对齐、head 与同一 tokenizer/checkpoint 的迁移验收一并处理。

### [MoT Cascades v1](https://arxiv.org/pdf/2310.03094v1)

§3.2–3.4、Fig. 4、App. A 成本边界和 App. B Table 2。弱模型的多个结果都一致，若共享错误类型则仍可能错；文本和算术程序两种表示在 Navigate 的受测错例上更能拉开弱模型答对/答错组的一致度，不能作为独立真值。GSM8K 的 MoT-1D-Verify 在原表准确率 0.947、相对 token 成本 0.401，CoT-2D-Verify 为 0.926、0.322；它不是每个工作点既便宜又更准。费用是作者报价与调用构成，不是 GPU 时延，全部采样、算术执行、校验和升级分支都须计费。EcoAssistant 的外部任务完成条件与这里的弱模型置信路由不同，不合成效果。

### [Groundedness and Human Preference v1](https://arxiv.org/html/2310.03184v1)

§§4–6、Figs. 2–5 与 Table 2。51 条教育问题，9 位教育者/设计者给了 144 组偏好排序。较强 guidance 提高对给定材料的感知忠实，但弱 guidance 更受偏好；强和无 guidance 的偏好差未检出，忠实度的 Krippendorff alpha 仅 0.35。检索相关程度与忠实程度相关不等人类偏好更高，材料本身也可能无关或不够，未证准确性提升。Ch76 已分别记录交付、实际采用与评价人口，不用学生用户偏好或开放域泛化重述这一小样本对照。

### [Denoising Diffusion Step-aware Models v1](https://arxiv.org/html/2310.03337v1)

§3.1–3.2 Table 1 与 §5.3 Table 3。CIFAR-10 固定 750 步大模型和 250 步小模型，四种分配均 9.20 GFLOPs，作者步序区间 A 的 FID 10.61，C 是 3.30；12.1 GFLOPs 大模型为 3.71。等算量迁移时段已足以改变质量，不能把 timestep 数字直接移植到反向顺序、噪声尺度或新的 sampler。搜索所得 Table 3 与随机时段并非完全同算量（6.20 对 5.64），不按该表宣称等预算；也未把同时驻留或切换多种网络的耗时算成吞吐改进。Ch24 所述分窗口干预先确定哪个生成区段承载质量，本对照不另立通用默认。

### [Ring Attention v2](https://arxiv.org/pdf/2310.01889v2)

§3 Table 2、同节理想条件与 §5 版本对照。Table 2 的 A100 InfiniBand 行把 100 GB/s 栏修为 12.5 GB/s，表中最小块约从 3.1k 改 24.8k，按该模型每设备容量需从 18.7k 改 149.6k；这是 `c >= F/B` 与 `s = 6c` 的解析表，不是实际通信总能隐藏或测得的容量上限。§5 两版均分开讲评测配置和质量。Ch22 正文强调取决于真实链路和重叠，且没有 100 GB/s 的旧数字；10-05 首发的日期和 v1 针对版本判断不动。

### [Demystifying CXL Memory v4](https://arxiv.org/pdf/2303.15375v4)

对照 v3 的固定页布局和模型型读路径与 v4 §§5–6、Table 4、Fig. 10/13。v4 引入 Caption：由 CPU 计数器推测内存子系统工作点，用 mempolicy 调整 OS **新分配**页的 DDR/CXL 比例，不是搬迁所有旧页，不把“容量变大”当作时延变小。计数器模型只用 DLRM 拟合；Fig. 13 的混合 Redis/DLRM 是各自归一化吞吐的几何均值，较更好静态策略高约 4%；Redis 单独跑还比全 DDR 低 8.6%，DLRM 单独跑比 50/50 低 4%。只支持真实主机异构层按负载看反馈，Ch45 的 KV tier 对象、GPU DMA 和生成质量不是本实验的消费者；不能从分析删下 CXL 开销或引入默认迁移策略。

### [SqueezeLLM v2](https://arxiv.org/pdf/2306.07629v2)

v1 §5 已经有稠密非均匀 + 稀疏异常值、LLaMA/Vicuna 和 A6000 分析；不把它们重报。v2 §5.2、App. A Tables A.5–A.7 补 LLaMA2/OPT 和 Vicuna v1.3，对照须报实际平均 bit，不能把分组尺度/稀疏索引和元数据都当零。A.7 的 7B Vicuna v1.3，AWQ g128 3.25 bit / MMLU 37.4%，纯稠密 SqueezeLLM 3.02 bit / 35.1%；在不完全同占用的比较里均衡了不同成本，不证明单向胜出。Ch49 已分底模任务切片和部署 kernel 验证，不把更多 PPL 表固化为选型规则。

### [Abstractors v3](https://arxiv.org/pdf/2304.00195v3)

v2 §4.1 Figure 2a/脚注已提出给 CoRelNet 两套投影就允许非对称，且普通 Transformer 可在简单任务上略胜；v3 §4.1 Figure 4a 把非对称 CoRelNet 实际加进对照，在 32 个随机对象、按对象对而非全新对象切分的次序任务中，它与 Abstractor 都能学习，标准对称 CoRelNet 不行。这次修订限制了应归因的范围：一项收益来自关系本身允许非对称，不足以唯一归因于整体 Abstractor。高阶组合性能、全新对象、语言任务以及实现成本均不由该对照证明。

### [Adapt-Retrieve-Revise v1](https://arxiv.org/html/2310.03328v1)

§§2–4、Table 1/2、Figs. 4–5：域适配的 7B 先给草答以检索来源，修订模型消费草答与来源。Table 1 在四个受限的历史法律数据任务上，7B 直答平均 65.3，草答检索后仍由 7B 修订也是 65.3，换 GPT-4 修订才报 80.7；不能将全差归到 query。Table 2 的相似案例 P@10 只 41.95→42.08，不同草答来源也会让三项召回流程反退。样本每任务 250，前三项主要是法条标题 recall，不是法律适用正确率。Ch76 已要求查询变换、证据采用和答案核验分层；保原问题检索作回退，不据这项实验提供专业判断。

### [DecoderLens v1](https://arxiv.org/html/2310.03686v1)

§§3–5 式定义与 Figs. 2–4：保留原 decoder 与 encoder 末端归一化，改成读取中间层，不对中间层另外训练输出头。国家首都任务的三种 FLAN-T5 在大写提示下某些中间层强于末层，但小写提示下末层均最好。命题逻辑实验中纯格式正确可在输入噪声时出现；有效格式在有限空间中仍可能错义，2.6% 的验证样本有第 5 层对而第 6 层错。只解释指定 consumer 下可读性和替换输出，不证明自然路径怎样实施推理、可安全提前退出或全部层比较同域。Ch5 已有读出与方法干预的证据阶梯。

### [MathCoder v1](https://arxiv.org/html/2310.03731v1)

§2.2、§3.3 Table 5：外部算术结果在 SFT 序列里可见而可不计预测损失；测试由工具提供结果，是另一个实验条件。CodeLlama-34B、80k 数据，按 Table 5 #1/#2 的定义与数字，同一训练设定用模型猜结果 35.1、用真实执行 69.1 平均准确率；正文把 #1/#2 的方向写反，不跟随该句。实际执行固定后，训练 loss 不含结果时平均 70.2，但 MATH 从 45.9 降到 45.2。五任务不是执行安全验证，真实执行也不保证程序解的是对的问题；预算须含调用、隔离和验证。Ch29 已区分可见上下文、监督对象与梯度路由；Ch75/81 的工具权限不由 MathCoder 的纯数学评测重新定义。

### [CrossGET v2](https://arxiv.org/pdf/2305.17455v2)

对照 v1 BLIP/CLIP 与 v2 §4.6、Table 6、附 C.12。新对照把视觉 token 合并放入带 Q-Former 的 BLIP2，tuning 支路只适配视觉与桥接模块，语言模型冻结。OPT6.7B COCO Caption 中，基线 CIDEr 144.5、generation throughput 16.2；适配 CrossGET 143.1/21.6、ToMe 141.7/21.5。CrossGET 并非所有性能轴都强于 ToMe：适配后 generation GFLOPs 1583.2 对 1510.0，forward throughput 91.0 对 92.6；无 tuning 的表格未报对应吞吐。图像压缩后还有 Q-Former 消费瓶颈，不能从 forward 的约 92% 提升直接取代全生成实测约 33% 或部署 SLO。Ch23 已分合并载荷、学习查询与具体消费者，保持原高细节 token 路径可回退。

### [SelfCheck v3](https://arxiv.org/pdf/2308.00436v3)

v2 的 GPT-3.5 自查和对多数票不重报；v3 §§4–5、Table 1/Fig. 2 新增两条候选时独立选生成器与检查器。在 GPT-4 候选固定的 GSM8K 切片，多数票 87.1%，GPT-4 自查 86.9%，换 GPT-3.5 查为 88.1%；不是检查器越大必然越好。GPT-4 结果用任务子样本，MATH 本身也是受限子集；都错时重排序不能创造正确解，只在有可分歧候选且判断可用时有价值。步骤检查器仍可共享错误，不允许只靠这把尺做跨应用真实性验收。Ch80 的修订提议与独立验收分开，本证据只报告数学切片和额外评价费用。

### [Teaching Large Language Models to Self-Debug v2](https://arxiv.org/pdf/2304.05128v2)

v1 已有解释式自查、Spider 与排序基线，勿重收。v2 §5.2.2 Table 3 把 TransCoder 与 MBPP 的**修复过程**拿掉真实单测执行，再比较只给简单反馈、解释或模拟 trace；最终 benchmark 仍有自己的测试，不等没有独立结果。MBPP 的 Codex 基线 61.4，Simple 57.6，解释 64.4，trace 66.2；TransCoder 的 GPT-3.5 受测列全为 89.1。只采良性代码质量的有无外验对照，不采任何攻击性用法。模型生成模拟 trace 是线索，不是测试通过；Ch80/81 继续保真实测试、修订回归和副作用界限。

### [Knowledge-Critical Subnetworks v1](https://arxiv.org/html/2310.03084v1)

§§4–6、Table 1：在 GPT-2 上学权重 mask，区分目标关系 suppression、控制关系和通用语言 PPL。同 mask 稀疏度的随机基线能防止把“任意删权重导致模型坏了”误解为表征定位；WordNet 平均目标 ΔPPL 590.9 对随机 24.3，控制关系 -0.2 对 14.6，三 seed 且目标分项差很大。只支持按该模板测量的局部干预，不认证所有释义、知识的唯一路径、彻底遗忘或无旁路恢复。符合 Ch5 已有读出、干预、必要性不能互代的边界。

### [Federated Fine-Tuning on the Very Edge v1](https://arxiv.org/html/2310.03150v1)

§§3–5、Figs. 2–3 与 Table 1。Jetson AGX Orin 上 FLAN-T5-small 在约 batch 8 后能效很难继续涨，硬件对照及 optimizer step 时间支持定位线索，不证明某个 kernel 是唯一原因。Table 1 把计算归一到 100k tokens；Small 的所列 LTE 一轮通信 218s、Orin 计算 14s；对照 10 Gbit 对称链路通信 0.2s 的预算是另一条件。不能把归一估算当测得的真实整轮、有掉线的规模训练，或联邦这一名义本身当成隐私保证。

### [On the Performance of Multimodal Language Models v1](https://arxiv.org/html/2310.03211v1)

§3.2 Table 2 与 §3.3.1 Table 3。跨家族对照同时换 vision encoder、冻结方式、任务数据，且部分 BLIP-2 列直接转引，不能单独归因给 Q-Former。固定视觉骨干与语言训练、同 LLaVA-80K 子集的对照中，无/冻结/可训 Q-Former 的 LLaVA VQA overall 为 78.5/77.6/80.2，NoCaps CIDEr 为 61.25/71.99/75.45；冻结分支不是在所有指标无增益，GPT-4 相对评分与 CIDEr 也不可混。Ch23 学习查询小节保留格式、交互和实际消费者，不改为所有项目默认训练视觉头。

### [ITIT v1](https://arxiv.org/html/2310.03734v1)

§§3–4.4、Fig. 5、Tables 1–2。已有的高质量 3M 对齐样本保住双向接口；补更多图像与文本时，完整循环将梯度用于两个方向，相对半循环的伪对生成是独立变量。Table 2 的 500k step 小模型在半循环双向的 FID/CIDEr 14.5/30.5，完整双向 14.3/31.1；换成低质 WebLI 真配对的试验 FID 14.2、CIDEr 20.7。固定训练步不等同算力，文字回译对也不保证图像仍保全部语义或数据治理。Ch24 的双向条件比较仍应单独验证各任务，不从该有限操纵推任何模态的无配对默认。

### [Risk-Adjusted Confidence / DwD v1](https://arxiv.org/html/2310.03283v1)

Definitions 1–2、Fig. 1、Tables 1–2。`decision risk` 以题目是否可答为真值，分开拒掉原题与答了合成歧义题；`composite risk` 只用有唯一标准答案的原题，用固定 argmax 得到即使被拒时也可判分的强制作答结果，分别量“答对的题实际放行”和“答错的题实际拦住”。DwD 在平衡的原题与人工构造歧义样本上，用长度、置信度分散及嵌入相似度训练随机森林。Table 1 的 HellaSwag：WQ 训练的同构造/持出构造准确率 0.940/0.750；NQ 训练为 1.000/0.500。这里的 OOD 只换人工构造方式，不是现场流量或自然歧义迁移。Table 2 同一 WQ 门在 HellaSwag 配 RoBERTa 时，放行答对/拦住答错为 0.959/0.684；配 GPT-3.5-turbo 时虽仍放行 0.954 的答对项，却只拦住 0.054 的答错项。RRR 的分母是被拒项本可答对的比例，表中随机门也小于 1；不能当成相对强制全答的错误降低、更不能单独定上线门槛。Ch66 的四格与覆盖率、独立真值和业务代价仍是实际验收接口；原稿不证置信度校准、自然请求迁移或净调用成本。

### [Can pre-trained models assist in dataset distillation? (CCLoM) v1](https://arxiv.org/html/2310.03295v1)

§§3.2、4、5.3，Eq. 5 对照 Eqs. 6–8 与 Tables 2–3。CLoM 用同标签空间的预训练分类头直接算交叉熵；CCLoM 则不读这个头，只用既有特征提取器比较目标域的真实图与合成图，以目标域标签建正负对，附加在 DM 上优化合成图，而非重训 CLIP。Table 3 的 224×224 ImageNette（IPC=1）中，普通 DM 的下游分类准确率 28.3±1.5，加 CLIP ResNet-50 图像塔的 CCLoM 后 31.2±0.7，用 ImageNet ResNet-18 的同类分支为 30.0±0.9；在 IPC=10 时，CLIP 的 49.0 反低于 ResNet-18 的 49.5。说明在所测设置中能借到不依赖源头分类标签的特征监督，不证明 CLIP 普遍更优或无需验证域差。高分辨率只试 DM：作者指出 DC/DSA 的匹配损失要留计算图；图像塔前向、优化合成图和重训 ConvNet-6 仍计费。真实图与目标类别标签仍参与，不是图文语料压缩、重训基础模型或同质量净省。

## 5. 缺口与下一步

- **本窗终态保留项：** §2 机构目录缺口和用户暂停来源不用于正面证据、Books 或无遗漏保证。只在取得对应来源本窗同期目录、可归窗的具名一手技术件，或用户解除暂停后定点重开。[实际 arXiv 筛选记录](../_sources/daily-20231007/DISCOVERY.md)不是全学科覆盖声明。
- **本窗终态保留项：** AlignProp 为原榜 New #305。[现行 arXiv](https://arxiv.org/abs/2310.03739)标撤回；原 v1 仍能读取，但与作者所指后继材料不能绑定同一旧表。它不用于正面证据、Books 或无遗漏保证。仅在取得带同一可比对照的正式作者版本，或作者明确交代撤回所涵盖的结果后，定点重开本条数字与措辞。

## 6. 复核

复核者：主会话独立复核（非日报及 Ch37 实稿作者 Pascal）

结论：通过

独立复算原榜三个区段 `309/43/228` 与日期，核验 26 项候选的确版主张、边界与 Books 处置，其中七条按当窗版本差额而非重报旧机制。以原表限定 MathCoder 指标而不复述表文冲突的宣称；Ring Attention 的更正只落理论遮蔽门槛。读了 Ch37 的 LightSeq 新段和前后论证，实稿区分外层前向重放、反传块重算、远端 K/V 与额外保存成本。新增 #113 复得 Table 1 的持出构造反例与 Table 2 的低错答拦截率，Ch66 现有四格及代价没有缺口；#120 复得 Table 3 的同 IPC 数值与 CLIP 在 IPC=10 低于 ResNet-18 的反侧，不扩成通用图文蒸馏，Ch27 现稿无需增写。分层复查 New #74/#271 及 Replacement #451/#539/#547/#550，另核具名撤回状态和相同配置是否存在。机构检查按切片及可定点重开边界处理，未逐篇复读整榜，也没有把目录缺失当成零命中。
