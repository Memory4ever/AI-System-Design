# Daily Research — 2024-02-29

**规范：** V3
**窗口：** 2024-02-28 ～ 2024-02-28
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-04T12:07:00+08:00

## 1. 结论

同一长输入给多个候选打分时，可以保持候选隔离、复用共同历史的工作，但不能把推荐模型已修改的注意力当成标准 attention 的等价提速。另一条路线用分块位置映射扩展已有模型的可用距离，省的是重新训练，不自动省去全历史交互。低比特原生训练则改变模型资产本身，必须另验任务质量及实际 kernel。

已恢复当期 arXiv 官方 CS 原榜，754 条为宽表记录，不是候选数。按独立复核意见修正后保留 37 个家族，含一项工程纠错和两项重要修订。Books 两处写入分别限于近常量偏置的诊断对照和原生低位训练的产物边界，两处写后及本日最终投影均通过非作者独立复核；结论不外推到 §5 的保留范围。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [官方 RSS](https://openai.com/news/rss.xml)1,444 条，02-15 Sora 至 03-05 公告之间可见 feed 无本窗项；Research [窗前](https://web.archive.org/web/20240224095556id_/https://openai.com/research/)和[窗后](https://web.archive.org/web/20240229042639id_/https://openai.com/research/)、Blog [窗前](https://web.archive.org/web/20240226050408id_/https://openai.com/blog/)和[窗后](https://web.archive.org/web/20240229042813id_/https://openai.com/blog/)两对原页独立比对，各 21 条路径集合无差 | 已检查 | 只覆盖公开 RSS 和实取两对历史首屏 |
| SRC-ANTHROPIC | [02-29 News](https://web.archive.org/web/20240229121208id_/https://www.anthropic.com/news)64 个链接、[03-02 Research](https://web.archive.org/web/20240302122948id_/https://www.anthropic.com/research)33 个链接；近邻政策 02-16、Prompt Engineering 02-29、Claude 3 为 03-04 | 已检查 | 以实取两份精选列表为界，不外推未列项目 |
| SRC-GOOGLE-AI | Google Research 前后 02-27/03-04 Publications 首屏各 16 个相同链接、[二月 Blog](https://research.google/blog/2024/02/)尾端为 02-22；[DeepMind p5](https://deepmind.google/research/publications/page/5/)、[p6](https://deepmind.google/research/publications/page/6/)可见 02-29 与 02-27 相邻；核 [同家族原厂条目](https://deepmind.google/research/publications/49667/)为更早 02-22 | 已检查 | 两份 Google Research 快照仅首屏；DeepMind 选列的 dates 不证明所有项目都已发现 |
| SRC-META-AI | [02-23 Research](https://web.archive.org/web/20240223003648id_/https://ai.meta.com/research/)选列六个旧项目，工程月档 02-20 后无本主题；定点核作者 [HSTU v1](https://arxiv.org/html/2402.17152v1)、[Massive Activations v1](https://arxiv.org/html/2402.17762v1) | 受阻 | 仍缺本窗 FAIR 同期列表；具名原件不代表整源覆盖 |
| SRC-QWEN | [Blog RSS](https://qwenlm.github.io/blog/index.xml)44 项，02-04 和 03-28 夹住本窗；[Qwen2 默认分支](https://api.github.com/repos/QwenLM/Qwen2/commits?since=2024-02-27T16:00:00Z&until=2024-02-28T15:59:59Z)4 条逐一核为导航、文档链接、样例模型名和文字，旧 Qwen 同窗 0 | 已检查 | 结论限官方 Blog 可见段和两仓，非独立模型仓和镜像的发布时间 |
| SRC-DEEPSEEK | DeepSeek-LLM/MoE 默认分支同窗 0，DeepSeek-Coder 得 [02-28 Demo 修正](https://github.com/deepseek-ai/DeepSeek-Coder/commit/147170214bccecd5856bdeeb039f0eb460b28d1c)，已与当时的模型 tokenizer 工件对比；[官网 News 数据](https://www.deepseek.com/_next/static/chunks/app/%5Blocale%5D/news/page-e556bbdd0f87cbcc.js)可见 02-05 DeepSeekMath 与 03-11 DeepSeek-VL | 受阻 | 只支持具名示例纠错；缺独立完整的窗口内官方研究目录 |
| SRC-MOONSHOT | [官方站点仓](https://github.com/MoonshotAI/moonshotai.github.io)默认分支北京时间窗内 0；[Platform Blog](https://platform.kimi.com/blog)同期 CDX HTTP 200 exact URL 无结果 | 受阻 | 缺本窗的官方研究列表或具名发布原件 |
| SRC-TENCENT-HUNYUAN | 仍暂停，未访问，也未找替代入口 | 受阻 | 仅在明确恢复授权后核本窗 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)本窗前后的同期精确归档未找到；[ChatGLM3](https://github.com/THUDM/ChatGLM3)默认分支同窗 0 | 受阻 | 代码仓不能替机构研究目录，缺同期技术材料 |
| SRC-BYTEDANCE-SEED | [官方 2024 列表](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&page_token=0&count=20&order_desc=false&publish_year=2024)按升序与 `x-tt-locale: US` 独立重取，论文三页实返 18/17/12（声明 52），Blog 1/1 到尾（声明 31）；默认地区升序 Blog 0/2/0 到尾（声明 43）。可见论文近邻 MegaScale 02-23、SDXL-Lightning 03-02 | 受阻 | 缺 5 个英文论文对象与未返回 Blog 实体，不用跨地区分母或空返回冒充同期覆盖 |
| SRC-BAIDU-ERNIE | 2024 同窗前后 CDX 未得中文 Research；[PaddlePaddle/ERNIE](https://github.com/PaddlePaddle/ERNIE)默认分支同窗 0；arXiv 定点核含 Baidu 作者的 REAR | 受阻 | 缺机构同期 Blog 或具名正文；不拿仓提交或单一作者等同全源 |
| SRC-XIAOMI-MIMO | [小米季度报告](https://ir.mi.com/static-files/ad8fe815-6b9f-4ee5-bd3c-5a83c1c76f9a#page=3)将 MiMo 引入定在 2025 年 | 不适用 | 当时尚无此来源 |
| SRC-MINIMAX | 英文 Blog 前后两处同期 Wayback HTML 实返，不含发布条目；具体日期、页链接和限制见[来源记录](../_sources/daily-20240229/DISCOVERY.md#官方目录补查) | 受阻 | 无法从两个 HTML 确定同期材料列表，须同期目录或具名发布 |
| SRC-ARXIV | [02-28 官方 CS 原榜快照](https://web.archive.org/web/20240228031538id_/https://arxiv.org/list/cs/new)New 438 / Cross 55 / Replace 261，末至 #754；[检查账](../_sources/daily-20240229/DISCOVERY.md)区分完整题摘、确版及父子差分；具名 Cross #447 另核原类首次公告上下界 | 已检查 | 只筛登记主题和重要改动；不以 Capture 时间、Cross 收录或收稿时间直接替公开 |
| SRC-OPENREVIEW | 定点核 [DeepMind 既有家族](https://openreview.net/forum?id=5HCnKDeTws)与 [BESA 论坛家族](https://openreview.net/forum?id=gC6JTEU3jl)的早稿线索；浏览器验证或 403 止步，未重试 | 受阻 | 未验评审稿首公开和版本史；取得对应同期官方正文/日期才定点重开，正式会场稿不代早期证据 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [HSTU v1](https://arxiv.org/html/2402.17152v1) | 2024-02-28 | 对重复读同一变长行为历史的 ranking，把候选微批次和共同历史的共享工作分开；2 + 2 + 2 = 6 | 标准完成 | 仅报告：`INFER-KV-CACHE`，受任务特定 mask/bias 与 pointwise attention 约束，不替代 Ch45 标准 KV 路径。 |
| [Continual Pretraining v1](https://arxiv.org/html/2402.17400v1) | 2024-02-28 | 固定多个训练域时，域顺序与初始模型改变前后向迁移，末次状态不代表所有阶段；2 + 2 + 2 = 6 | 标准完成 | 仅报告：`TRAIN-PRETRAINING`，Ch28 中域混合与旧能力回归的相对评估不需改；排名只适用于所测任务。 |
| [Dual Chunk Attention v1](https://arxiv.org/html/2402.17463v1) | 2024-02-28 | 让块内、相邻块和远块共用已训练模型但采用不同的位置映射，不等价于原长距离 RoPE；3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：`MODEL-LONG-CONTEXT` [Ch22 位置有效性](../../../../books/part-02-model/22-long-context.md#共同前提先验证目标距离上的位置有效性)已解释近远位置精度、共同归一与完整 KV；所测三块实现留日报。 |
| [RAVEL v1](https://arxiv.org/html/2402.17700v1) | 2024-02-28 | 干预一个目标属性时同时检验其他属性是否保持，不能以可解码性替代选择性因果证据；2 + 2 + 2 = 6 | 标准完成 | 仅报告：`WORLDVIEW-REPRESENTATION`，Ch5 的可读不等于被使用仍成立，限定本评测对象和提示。 |
| [Massive Activations v1](https://arxiv.org/pdf/2402.17762v1) | 2024-02-28 | 逐点清零和均值替换的受控对照分开激活幅值的功能和当前 token 携带的信息；2 + 2 + 3 = 7 | 深入完成 | 整合：`MODEL-SELF-ATTENTION` [Ch14 Sink 与 Outlier](../../../../books/part-02-model/14-self-attention.md#sink-与-outlier-需要跨-token跨深度共同诊断)，补实验对照及适用边界。 |
| [BitNet b1.58 v1](https://arxiv.org/html/2402.17764v1) | 2024-02-28 | 在训练中约束层权重为三元，而非给已训练高精度模型直接做低比特转换；3 + 2 + 2 = 7 | 深入完成 | 整合：`INFER-TENSORRT-LLM` [Ch49 PTQ/QAT 与执行](../../../../books/part-05-inference-system/49-tensorrt-llm.md#ptq-与-qat-是产物形成方式不是两类推理-kernel)，区分原生训练、格式与实际消费，不暗示任何 TensorRT 版本支持。 |
| [ProSparse v2](https://arxiv.org/html/2402.13516v2#S4) | 2024-02-28 | 重要修订，不重复评分：修正下游准确率指标的解释，不改 v1 表中的值或稀疏执行路径 | 深入完成 | 仅报告：`MODEL-FFN`，Ch16 稀疏率、质量和实际执行费用分别验收，修订只改变阅读指标口径。 |
| [Reactive Synthesis v1](https://arxiv.org/html/2402.16905v1) | 2024-02-28 | 选择合法时序状态与生成自然语言分工，不用模型一段文字承担跨轮承诺；2 + 2 + 2 = 6 | 标准完成 | 仅报告：`AGENT-PLANNING` 的可执行状态机已分职责，本研究只验证有限游戏约束。 |
| [LDB v1](https://arxiv.org/html/2402.16906v1) | 2024-02-28 | 将普通程序调试的判断输入从生成的解释换为测试执行态；2 + 2 + 2 = 6 | 标准完成 | 仅报告：`PLATFORM-EVALUATION-SYSTEM` 已区分原产物、真实执行和判定器；任务效果不代表一般程序正确。 |
| [Auditory Representations v1](https://arxiv.org/html/2402.16998v1) | 2024-02-28 | 用未见类别和置换对照检验文本/音频表示的可线性对齐；2 + 1 + 3 = 6 | 标准完成 | 仅报告：`WORLDVIEW-REPRESENTATION` 的探针边界未变，不把可读当原模型具有听觉。 |
| [FaR v1](https://arxiv.org/html/2402.17124v1) | 2024-02-28 | 区分自报、生成概率与回答真假，并检验反思对置信量尺的影响；2 + 2 + 2 = 6 | 标准完成 | 仅报告：`PLATFORM-EVALUATION-SYSTEM` 仍需独立标签与可迁移校准，不将提示产生的事实作验证。 |
| [MathSensei v1](https://arxiv.org/html/2402.17231v1) | 2024-02-28 | 同任务拆比符号计算、脚本及外部查证和终答组合，检验接工具是否有互补；2 + 2 + 2 = 6 | 标准完成 | 仅报告：`AGENT-TOOL-CALLING` 支持工具分工，未证明更复杂路由总能抵消费用。 |
| [MELoRA v1](https://arxiv.org/html/2402.17263v1) | 2024-02-28 | 固定 trainable 参数数，可用块对角结构换较高总体 rank，但去掉跨块更新；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`TRAIN-LORA` [Ch30 rank 与参数预算](../../../../books/part-04-training-system/30-lora.md)的「容量是否足够与怎样花同一份预算」及其 block-diagonal 分支。 |
| [REAR v1](https://arxiv.org/html/2402.17497v1) | 2024-02-28 | 对不可信的 top-1 文档另做 relevance 学习及最终答案路由，不只让生成模型盲读；2 + 2 + 2 = 6 | 标准完成 | 仅报告：`AGENT-RAG` 原有检索质量、证据消费和真假治理分责不变。 |
| [Latte v1](https://arxiv.org/html/2402.17512v1) | 2024-02-28 | 把标准 attention 的可寻址历史换为固定 latent 递推状态，给正式成本和质量反侧；3 + 1 + 2 = 6 | 标准完成 | 已有覆盖：`MODEL-SELF-ATTENTION` [Ch14 递归状态](../../../../books/part-02-model/14-self-attention.md#将历史压入递归状态后写入规则成为核心约束)，具体小模型质量留报告。 |
| [QRData v1](https://arxiv.org/html/2402.17644v1) | 2024-02-28 | 将自然语言数量题、带数据题、统计与因果任务切片，检验代码工具能补哪一种失败；2 + 2 + 2 = 6 | 标准完成 | 仅报告：`PLATFORM-EVALUATION-SYSTEM` 现有任务/工具可见性和量尺保留不变。 |
| [Towards Optimal Learning v1](https://arxiv.org/html/2402.17759v1) | 2024-02-28 | 将动态重加权定义为训练轨迹优化，区分理论必要条件、实际调权开销和最终泛化；2 + 1 + 3 = 6 | 标准完成 | 仅报告：`TRAIN-PRETRAINING` 的数据配方和优化路径分责不变，定理不批准在线最优采样。 |
| [ShapeLLM v1](https://arxiv.org/html/2402.17766v1) | 2024-02-28 | 比较点云对齐和多视角图像输入时的空间语义表现，不用文字得分推真实动作可行性；2 + 2 + 2 = 6 | 标准完成 | 仅报告：`MULTIMODAL-EMBODIED-VLA` 已区分空间感知、坐标和执行契约；保留数据与输入条件。 |
| [LoCoMo v1](https://arxiv.org/html/2402.17753v1) | 2024-02-28 | 具体新增可复查的超长会话对照，区分检索命中与回答利用；2 + 2 + 2 = 6 | 标准完成 | 仅报告：`AGENT-MEMORY` 分别测召回与消费，不能用会话生成协议作在线记忆的真值。 |
| [DeepSeek-Coder demo 1471702](https://github.com/deepseek-ai/DeepSeek-Coder/commit/147170214bccecd5856bdeeb039f0eb460b28d1c) | 2024-02-28 | 显式生成提示修复生成起点，而非改 tokenizer 或模型权重；1 + 2 + 2 = 5 | 标准完成 | 仅报告：`INFER-REQUEST-LIFECYCLE` 的渲染和 tokenization 已说明请求表示属于模型输入合同。仅示例纠错。 |
| [PRoLoRA v1](https://arxiv.org/html/2402.16902v1) | 2024-02-28 | 用局部共享降低独立参数量，通过轮转和不共享分量减少重复方向；2 + 2 + 2 = 6 | 标准完成 | 仅报告：`TRAIN-LORA` 的结构约束与实参费用分账不变，不将结构化容量推为部署净速。 |
| [m2mKD v1](https://arxiv.org/html/2402.16918v1) | 2024-02-28 | 以共享训练环境对齐 dense 教师模块和稀疏学生模块，再装回端到端训练；2 + 2 + 2 = 6 | 标准完成 | 仅报告：`MODEL-MOE` 的路由和模块训练需共同核，不把视觉 MoE 教师训练支路当语言专家可独训。 |
| [LayerDiffusion v1](https://arxiv.org/html/2402.17113v1) | 2024-02-28 | 原生表示 alpha 与事后对 RGB 抠图是两个可验证的生成合同；2 + 2 + 2 = 6 | 标准完成 | 仅报告：`MULTIMODAL-GENERATIVE-PARADIGMS` 下具体输出格式支路，不改变共同表示/消费边界。 |
| [RIME v1](https://arxiv.org/html/2402.17257v1) | 2024-02-28 | 把带噪偏好先后交给动态样本处置与 reward 学习，检查冷启动错筛；2 + 2 + 2 = 6 | 标准完成 | 仅报告：`TRAIN-RLHF` 的受控偏好噪声证据，不以机器人回报直接推语言 RLHF。 |
| [Optimized Time Steps v1](https://arxiv.org/html/2402.17376v1) | 2024-02-28 | 相同 NFE 的采样用不同时间网格，误差与生成质量并不由 step 数单独决定；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24 采样网格](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#预测分布采样网格和随机状态是三种扩展)，保实际 solver 对照与反侧。 |
| [Architecture-aware Hyperparameters v1](https://arxiv.org/html/2402.17440v1) | 2024-02-28 | 拓扑和初始化共同决定可迁移学习率，并可能改变训练不足造成的架构排序；2 + 1 + 3 = 6 | 标准完成 | 仅报告：`TRAIN-PRETRAINING` 参数化与稳定更新本体不变，NAS 局部比较留日报。 |
| [Learning Rate Transfer v1](https://arxiv.org/html/2402.17457v1) | 2024-02-28 | 在参数化对照中分开迁移的早/中期稳定性、宽度最终收益与后期失配；2 + 2 + 3 = 7 | 深入完成 | 已有覆盖：`TRAIN-PRETRAINING` [Ch28 学习率外推](../../../../books/part-04-training-system/28-pretraining.md#换规模时学习率外推也需要适用域)及前文参数更新/非懒特征分工，额外实测轨迹留报告。 |
| [Retrieval is Accurate Generation v1](https://arxiv.org/html/2402.17532v1) | 2024-02-28 | 将语料片段直接加入可生成单位，与仅在 prompt 旁提供证据不同；2 + 2 + 2 = 6 | 标准完成 | 仅报告：`AGENT-RAG` 的实际生成与外部语料分责仍成立；该实验不批准任意直接复制。 |
| [InFusE v1](https://arxiv.org/html/2402.17630v1) | 2024-02-28 | 对摘要按更小的断言和可变前提粒度评估，显露固定大小会损失证据；2 + 2 + 2 = 6 | 标准完成 | 仅报告：`PLATFORM-EVALUATION-SYSTEM` 已独立维护证据选择、判定与人审分工。 |
| [NextLevelBERT v1](https://arxiv.org/html/2402.17682v1) | 2024-02-28 | 用 chunk embedding 而非 token 做 masked 训练，比较长文档表示压缩与细节损失；2 + 2 + 2 = 6 | 标准完成 | 仅报告：`MODEL-LONG-CONTEXT` 的可用性/容量分责不变，不能等同自回归后端。 |
| [Case-Based or Rule-Based v1](https://arxiv.org/html/2402.17709v1) | 2024-02-28 | 受控修改例题支持与训练轨迹，分开回答长度泛化及是否真正使用规则；2 + 2 + 2 = 6 | 标准完成 | 仅报告：`WORLDVIEW-REPRESENTATION`，不能用有限行为说明黑盒旗舰的内部加法算法。 |
| [Diffusion Meets DAgger v1](https://arxiv.org/html/2402.17768v1) | 2024-02-28 | 以模拟的偏离示范状态补行为克隆，为数据的空间覆盖与采集开销提供物理对照；2 + 2 + 2 = 6 | 标准完成 | 仅报告：`MULTIMODAL-EMBODIED-VLA` 仍区分合成标签、动作约束和真实执行。 |
| [Diffusion Phase Transition v1](https://arxiv.org/html/2402.16991v1) | 2024-02-28 | 在分层随机模型中解释类别读出比局部属性更突然消失的条件；2 + 1 + 3 = 6 | 标准完成 | 仅报告：`MULTIMODAL-GENERATIVE-PARADIGMS` 的扩散过程与数据结构须联合判断，不设通用相变时刻。 |
| [Preference Ranking Optimization v2](https://arxiv.org/html/2306.17492v2) | 2024-02-28 | 重要修订，不重复评分：主表新增 DPO 对照，在部分数据组改变旧的强弱印象 | 深入完成 | 仅报告：`TRAIN-DPO` 的配对监督、排名和独立人评仍分别对照，窄化原实验主张。 |
| [DSEval v1](https://arxiv.org/html/2402.17168v1) | 2024-02-28 | 把完成结果、会话状态和禁止修改的数据约束分开评分；2 + 2 + 2 = 6 | 标准完成 | 仅报告：`PLATFORM-EVALUATION-SYSTEM`，对照范围限作者的离线分析任务，不作权限/完整性保证。 |
| [Interactive MHSA v1](https://arxiv.org/html/2402.17507v1) | 2024-02-28 | 分解注意力与增加跨头交互分别改变成本和准确率，给出可拆的对照；2 + 1 + 2 = 5 | 标准完成 | 仅报告：`MODEL-MULTI-HEAD-ATTENTION`，受测视觉架构边界，不迁入标准 decoder Attention。 |
| [Diffusion Latent Aligners v1](https://arxiv.org/html/2402.17723v1) | 2024-02-28 | 在冻结的音/视频模型的去噪过程中加跨模态约束，分验音质和视频质量；2 + 2 + 2 = 6 | 标准完成 | 仅报告：`MULTIMODAL-GENERATIVE-PARADIGMS`，第三方对齐约束的受测反侧，不改现有采样机制。 |

## 4. 证据与知识整合

### [HSTU v1](https://arxiv.org/html/2402.17152v1)

[§3.4](https://arxiv.org/html/2402.17152v1#S3.SS4)针对共享同一历史的 ranking，改变 mask 和相对 bias 使同一微批中的候选不直接互看；所声明的算子级比较要求候选微批宽度相对历史长度小。[Figure 5](https://arxiv.org/html/2402.17152v1#S4)的 FlashAttention2-based 基线同时换掉架构与聚合规则，不是 HSTU 兼容同一语义的 A/B。序列长度、候选数和立体 mask 是成本变量，推荐 NDCG 不转化为文本质量或通用 HBM 带宽收益。

### [Continual Pretraining v1](https://arxiv.org/html/2402.17400v1)

[§4 与 Figure 4](https://arxiv.org/html/2402.17400v1#S4)在所测领域序列分开检验后向遗忘与前向迁移；旧域重新测 PPL，不能用新域训练 loss 推知。不同 GPT-2 尺度在域子集下并非同一遗忘方向，文章也分开预训练路径和策略；结果依赖领域顺序、数据/更新预算和评估分布，不是 checkpoint 本身存放了可独立读出的知识模块。

### [Dual Chunk Attention v1](https://arxiv.org/html/2402.17463v1)

[§3–4 / Table 1](https://arxiv.org/html/2402.17463v1#S4.T1)里，块内沿用相对位置，邻块与远块另外映射到已训练的位置范围。Llama2-7B Chunk 在 PG19 的 32k/64k PPL 为 7.89/15.87，同表带 YaRN 的 NTK 对照为 11.74/41.57；同一方案继续扩长仍退化。192k 的 passkey 是特定已有长上下文模型与 24k chunk，不等任意文档任务成功；分块组合的 kernel 路径不代表删除了全历史读取或无额外 KV 成本。

### [RAVEL v1](https://arxiv.org/html/2402.17700v1)

[§3–4/Table 2](https://arxiv.org/html/2402.17700v1#S4)用事实属性替换作 Cause，同时以不应改变的属性作 Isolation；单项可被读取或可被改变都不足以做选择性声明。多任务分布对齐方法有额外监督，DAS 对照的训练支持不同，不将榜差全归于单一坐标。限定实体、关联属性、候选层与题模版，不推一个神经元存一条可通用改写的知识。

### [Massive Activations v1](https://arxiv.org/pdf/2402.17762v1)

确版 §§2–3/Tables 2–3：异常幅值集中在少数维度，在受测 LLaMA2 的有限模型/位置中，清零干预使任务集合平均准确率从约 69–72% 降到约 37%，替换为跨受测样本的估计均值却近原结果。结论是这组选中激活在所测范围内可呈近常量的偏置作用，不是所有离群、sink 或模型的通用因果解释。置换前先固定干预层/位置、参照均值人口和不被干预的读数；必须独立回归长上下文及其他任务。

### [BitNet b1.58 v1](https://arxiv.org/html/2402.17764v1)

确版 §§2–3/Tables 1–2：以三元权重训练那些 BitLinear 层，激活仍通过 8-bit 量化，不是整网每项表示都 1.58 bit（例如 embedding 保留高精度）。同样 100B RedPajama tokens 的实验，3B 对照 PPL 10.04/9.91；在 FasterTransformer + Ladder 2-bit 的受测执行路径中，作者报单输出 token 5.07/1.87 ms，不能脱离其物理路径和 workload 推广。700M/1.3B 的平均质量仍有反退；3B 七任务平均虽由 49.7 至 50.2 也不全升。位数是符号容量的算术来源，不等 kernel 的物理打包比；计时、内存和估算的能量分开。

### [ProSparse v2](https://arxiv.org/html/2402.13516v2#S4)

[v1 §4](https://arxiv.org/html/2402.13516v1#S4)将常识任务组、BoolQ 和 AGI-Eval 的测量写成 PPL；v2 纠正为 accuracy 并增加 AGI-Eval 细节。T1 的指标数值、T2 的 PowerInfer/稀疏算子时间、T3 的分域稀疏度不因此改变。重要性在评估量尺而非新的模型成绩；核读源码、模型和运行环境前，不把激活研究报告的百分比当性能结果。

### [Reactive Synthesis v1](https://arxiv.org/html/2402.16905v1)

§§5–8 给外层选择动作的时序约束，生成器在该接口上实现措辞；小规模受测游戏与纯 LLM 提示比较的是被建模约束的满足，不是现实状态的正确识别。状态谓词、可执行动作及环境假设有缺失时，控制器不能修复语义。编制和维护规格、核对底层函数、真实流程回归都收费；教育和会话示例不等具备同样量化比较。

### [LDB v1](https://arxiv.org/html/2402.16906v1)

§2 用可见测试实际执行取得中间状态并按基本块定位普通代码失败；Table 1 的 CodeLlama-34B 三个 Pass@1 表项中，相对无调试的改善为 6.1–9.8 个百分点，针对已给的训练外测试协议，并非所有基线或工作负载达到相同改善。§3.5 还检查是否需要运行时信息，更多迭代和实际 trace 有执行/模型开销；普通测试成功不认证一切路径，不用于安全漏洞复现。

### [Auditory Representations v1](https://arxiv.org/html/2402.16998v1)

§§3.2/3.4 与 Figure 3：冻结两侧的预训练表示，用 70 个声源类别拟合对比线性探针、在 30 个留出类上测，候选池是 144 类且五次切分；文本 embedding 置换提供几何对照。它证实受测关系可被读出，而声波实际由独立声音编码器读取。类名、数据与编码器换了都需新对照；训练探针和目标音频核对不能省略。

### [FaR v1](https://arxiv.org/html/2402.17124v1)

§2.3/Tables 1–3 分开各种置信抽取、ECE 与 MacroCE。最终设置的 ECE 22.8、MacroCE 47.0，对照 standard 30.3、54.6；只生成所谓 facts 的某些变体反而增大 MacroCE。所报聚合来自 token probability 与 P(True) 两种抽取，不能使自报值等价或自动代替真实性。应计额外生成、人核/外证成本及标签分布变更后的回归。

### [MathSensei v1](https://arxiv.org/html/2402.17231v1)

§§3–5/T4 将检索、Wolfram Alpha 数学求值、执行 Python 与终答整合分开。MATH 上不同组合在代数、几何等列的结果并不同向；有一组程序节点还另换 CodeLlama 消费者，不能用该组与单一基线直接归功工具。工具可以精确执行被正确表述的计算，但从题意到公式、失败后恢复以及跨工具与调用成本仍需独立衡量。

### [MELoRA v1](https://arxiv.org/html/2402.17263v1)

§3.3 投影维度被切成对角块，各块单独做低秩更新，整矩阵 rank 为各块实际 rank 之和；比单一因子在相同参数数下可能更高，却不能任意跨块混合。T2 的 RoBERTa-base 同 295k trainable 参数均值为 87.52/86.79，五个随机种子，存在单任务反侧；较少参数和不同 rank 都不直接推在线性能。训练时块划分、投影模块和实际更新结构应共同保存，不当作多个独立线上 adapter 的共享中间矩阵。

### [REAR v1](https://arxiv.org/html/2402.17497v1)

§§4–5/T3 将 rank-head 信号和噪声适应、答案路由组成一条路径。在 NQ top-1 的 irrelevant 文档子集中，所报 REAR-7B、Self-RAG-7B 分别 20.09/6.23，相关文档子集两者接近；对比不能把增益只分给一个部件。训练数据构造、模型额外打分和路由仍计费；相关不等可信，检索失败时应另报而非给终答补假证据。

### [Latte v1](https://arxiv.org/html/2402.17512v1)

§2.5 在固定数量 latent 下，将每步读写维持为与历史长度无关的递推；这换掉原注意力的全历史读取语义，不是 exact kernel。Table 3 同小模型的 OpenWebText PPL 25.53→27.60、Enwik8 2.45→2.66；Table 2 是另一个非因果分类对照，不能拼成因果运行性能。应并验 latent 容量、长依赖质量与序列并行/递推实现成本。

### [QRData v1](https://arxiv.org/html/2402.17644v1)

§§2–5/T2 分统计题、因果题，以及真实/合成数据；代码执行者提升所测 GPT-4 总准确率 57.4→57.9，但非合成与模拟、统计和因果切片趋势不统一。数据题还需维护提示里的证据可见性、处理预算和识别假设；计算正确不能替代定义好估计量，也不证明实际因果。

### [Towards Optimal Learning v1](https://arxiv.org/html/2402.17759v1)

§3/Eq.4 的目标是固定训练时域内最小化欲达分布损失的积分，用归一化样本权重控制轨迹；其连续梯度流结论是最优策略的必要条件，并非可以在任意训练里廉价求得的充分条件。§4 的线性分类、小 Transformer 对照需要另做权重求解和数据可见性准备；相应时钟下较快也不能推出墙钟总训练、部署泛化或大模型普适收益。

### [ShapeLLM v1](https://arxiv.org/html/2402.17766v1)

§§2.2–2.3/T3 与 §5.2 的点云接口使用跨视图监督以及任务指令；3D MM-Vet 比较时单张、多视图和点云不是同一输入量。测试在所定义的采样几何和分项协议衡量接地/交互回答，不等绝对世界坐标、可到达轨迹或机器人动作通过。不同输入获取、对齐训练、实际环境校准与硬件验证需独立计入。

### [LoCoMo v1](https://arxiv.org/html/2402.17753v1)

取本窗原榜出现的完整正文中的结果，不重计作者仓更早的数据/网站准备。§§3–4/6.1 对话基于人物和事件图再经人工修正；同 GPT-3.5-turbo-16k 下 T3 的 summary 从 top 5 到 10，平均 recall 75.1→90.7，平均回答 F1 32.5→31.5。召回与回答不必同增，合成/人校对话、检索粒度及闭源版本限制外推。具体记忆存储政策不从这个评价结果推出。

### [DeepSeek-Coder demo 1471702](https://github.com/deepseek-ai/DeepSeek-Coder/commit/147170214bccecd5856bdeeb039f0eb460b28d1c)

这一固定差分在 demo 调用处补 `add_generation_prompt=True`。同期已发布的 [33B](https://huggingface.co/deepseek-ai/deepseek-coder-33b-instruct/blob/ea15d17db84d1fc94ac5cba8e6fa97764c9549d3/tokenizer_config.json)和 [6.7B](https://huggingface.co/deepseek-ai/deepseek-coder-6.7b-instruct/blob/cbb77d7448ea3168d884758817e7f895e3828d1c/tokenizer_config.json)模板均默认不加该后缀，仅在该选项为真时追加 assistant 起始文字。证实是渲染契约的示例修复；未运行模型、未证输出质量、未变更权重和所有 serving 客户端。用相同 tokenizer revision 做请求级输入回归才可推广。

### [PRoLoRA v1](https://arxiv.org/html/2402.16902v1)

§3.1 在同层广播共享部分因子，用轮转和部分不共享坐标改变可表达的更新；原 rank 数、独立可训练量和完整乘法仍不同。§4/Table 2 同 LLaMA2-7B、约 5M 参数，普通 rank-2 平均 34.98，对提案按任务在 rank 4/8 间选配的 36.03；近 20M 设定有 GSM 分项反退，回归与打包实际成本不能省略。

### [m2mKD v1](https://arxiv.org/html/2402.16918v1)

§3.2/§5 将选中的教师块与学生块分别接进同一 meta model 的上下文，用拼接投影接口做蒸馏，之后重组学生做端到端优化。受测 V-MoE 只用 top-2 gate，没有额外负载均衡；Table 4 的 NAC few-shot 中 2/8-shot 均值存在反退。旧学生方案仍在各任务可取；教师、拼接及最终整体训练都是额外成本。

### [LayerDiffusion v1](https://arxiv.org/html/2402.17113v1)

§3.1–3.3 在原 latent 中用 offset 表示透明度并训练可消费的输出头，之后可为前/后景层分别设任务。§4.7 表 1 的生成再抠图对照与素材对照是不同人群比较；作者原生结果对前者偏好 97.1%，对商业素材另一组为 45.3%。人评、采集 Alpha 标注以及纹理/不透明像素的质量回归不能被省掉；不证明所有模型零代价兼容。

### [RIME v1](https://arxiv.org/html/2402.17257v1)

§4.1–4.2 与 §5.2–5.3 用动态置信区间处置有噪偏好，并借较稳定的 reward warm start 降低早期噪声循环；Hopper 的五名非专家是小样本，约 40% 分歧以手工奖励的比较结果为标签，不是客观判断人类偏好错了四成。保在线反馈、重新估计、误筛和目标变化的成本；不能直接把它当 GPT 对齐配方。

### [Optimized Time Steps v1](https://arxiv.org/html/2402.17376v1)

§§4–6 对给定 solver 和 NFE 优化离散时间点，目标是受限积分误差 proxy，不重新训练 denoiser。ImageNet 64×64 Table 4 的 DPM-Solver++ uniform-t 优化在 5 NFE 时 20.62→13.98，但该 15 NFE 结果仍差于未优化 uniform-λ（3.76 对 3.23）。网格优化、校准分布和实际迭代开销另计；不能把固定 NFE 的某格 FID 推成统一墙钟上界。

### [Architecture-aware Hyperparameters v1](https://arxiv.org/html/2402.17440v1)

§§3.2–3.4 按网络拓扑控制前向规模、再校准各处可承受的更新；§4.1/4.2 的 CIFAR-10 MLP/CNN 与最大步长网格相关系数 0.838/0.856，不把有限网格当真实全局极值或正好会达到的训练率。§4.3 排序变化有初值、训练律一并变化，不能归单因；模型族、初值工作点和调参费均需复核。

### [Learning Rate Transfer v1](https://arxiv.org/html/2402.17457v1)

§3.1–3.2 与附 E 检查 width/depth 的曲率轨迹而不只观察首步；受测 μP 有较长阶段的顶部 Hessian 特征值近似重合，而 loss 曲线仍可分开，NTP 的越宽动力学不同。附 E.1 的交叉熵后期下落时刻随宽度改变，优选步长也略变。§4 的二层线性例是解释不是对 LLM/Adam 的定理；附 E.3 的 GPT-2/WikiText 与视觉对照不可当完整规模外推；测曲率、配额和目标训练时间须分开核。

### [Retrieval is Accurate Generation v1](https://arxiv.org/html/2402.17532v1)

§§3/5/Table 1 用训练侧语料和切分建立词组候选，在单 token 与可复制词组之间选择。OpenBookQA 36.27，对同模型拿掉词组后的 23.73、普通基线 23.47；TruthfulQA 的增量大小不同。这检验了生成单元替换，不能把语料可取得当来源真实，索引建立、训练 oracle 与实际请求延迟另计。

### [InFusE v1](https://arxiv.org/html/2402.17630v1)

§§3/5 与 Fig.3 改变摘要子句和检索前提的粒度，完整文档作为 premise 会引入与待核断言无关的噪声；所测 coreference、幻添实体等错误类结果不同。因此要先区分拆句、省略背景与 NLI 判错。检索、拆写、逐断言判定仍付费，有限样本的 ROC-AUC 不等为真实发布验证所有事实。

### [NextLevelBERT v1](https://arxiv.org/html/2402.17682v1)

§2.2 先对 chunk 编码，再让上级模型预测被遮蔽的整个 chunk 向量，不从向量还原原 token。§4 的 BookSum 检索与 QuALITY 答题效果不同，表 4 随机初始化分支的 QuALITY 24.71 近随机；BookSum MRR 37.60、HR@10 59.57 只读作下降；另训 encoder、相似度量尺和问答读出 all-in 仍要计。文章验证的是有限文档表示，不能从新 embedding 假设任意细节可恢复。

### [Case-Based or Rule-Based v1](https://arxiv.org/html/2402.17709v1)

§4–5 干预例题的支持关系并比较直接回答、scratchpad 与规则监督；100 条训练样本的受测 GPT-3.5-turbo，1–5 位加法训练后在 12 位测试超过 95%，只对该规则格式、任务与数据结论成立。把同一规则写进监督会改变可见信息与计算预算；不能从输出合规则的轨迹推所有层学到唯一的十进制电路，也不能用来宣称新题规模和其他算术都泛化。

### [Diffusion Meets DAgger v1](https://arxiv.org/html/2402.17768v1)

§§III–IV 用图像生成补训练示范未经历的偏离观测与标签，仍需真实硬件闭环对照。Franka Research 3 的指定非抓取推动实验，8 条专家示范设定从普通行为克隆 20% 到作者提案 80%；两组用 8 条示范训练任务策略，但该数据稀缺设置另用 play data 训练生成器，不是 8 条视频的全成本比较；每方法 10 次，不能外推跨任务成功率或安全保证。合成图、标签与运动边界依赖相机/机器人配置，制备和实机复核都收费。

### [Diffusion Phase Transition v1](https://arxiv.org/html/2402.16991v1)

§§2/4–5 在分层随机生成模型的可解去噪下区分根节点和较低层的重建，ImageNet 与 ConvNeXt/ResNet 读数提供数值类比。Fig.2 顶层类别读出在相关噪声区段急降，较低层相似性改变更平滑，不能解释任意模型的真实类别转换或精确指定采样时刻。Cross #447 以日程和 DOI 的联合约束定本窗，见发现账。

### [Preference Ranking Optimization v2](https://arxiv.org/html/2306.17492v2)

对 [v1 主表](https://arxiv.org/html/2306.17492v1#S4.T2)与 v2 Table 1，DPO 是新增比较，同样的 Alpaca 候选三排名组中 DPO 平均 reward 59.27 对 PRO 58.72，而 ChatGPT 候选三排名组是 64.10 对 67.97，顺序反转。度量为所选 reward model，不外推为人类偏好稳定胜出；准备候选、优化与判断都计费。不重报原有排名损失。

### [DSEval v1](https://arxiv.org/html/2402.17168v1)

[§§3、6.1–6.2 与 Table 2](https://arxiv.org/html/2402.17168v1#S6)区分分析产物是否正确、原始输入是否保持和结果的呈现是否合规。默认每题恢复参考状态；另一设定保留前题错误，Chapyter 与 Jupyter-AI 的通过率更易受影响。忽略原数据改动或呈现错误分别算更宽松的通过率，不能当默认协议的结果。只取固定数据集及 GPT-3.5 v1106、温度 0 下的普通离线对照，不核实际权限隔离、自动执行实现或线上可复现性。

### [Interactive MHSA v1](https://arxiv.org/html/2402.17507v1)

[§3.2、§4.3 Table 8](https://arxiv.org/html/2402.17507v1#S4.T8)先分解视觉 Attention 再对各头的中间结果建立交互，以减轻直接在完整头间关系上交换的开销。ViT-Tiny/ImageNet-1K 表中保留分解而加跨头交互，Top-1 71.4→74.2%，运行时间 19→23 ms（同报 3.3 GFLOPs）；固定交互加分解，76→23 ms、Top-1 仍为 74.2%。两行是不同干预，计时不当通用 GPU 性能，视觉结果既不证明与标准 MHSA 等价，也不推出因果文本生成或服务收益。

### [Diffusion Latent Aligners v1](https://arxiv.org/html/2402.17723v1)

[§3.2、§§4.1–4.2 与 Table 1](https://arxiv.org/html/2402.17723v1#S4)用共享的视听表征在推理去噪期间引导现成生成器，不是重新联合训练音视频主干。Landscape 的同一 MM-Diffusion 基线加对齐支路后，FAD 7.752→6.463（音频读数改善），FVD 1141.009→1174.856（视频读数反退，均越低越好）；另设 open-domain 的对齐代理有不同分母。不由某项改善视为更好的真实同步，也不省额外解码、表征前向和反传费用。


## 5. 缺口与下一步

- **验收交接：** [当日来源与分批证据](../_sources/daily-20240229/DISCOVERY.md)保存实际筛选、首公开和具名版本差；[独立回执](../_sources/daily-20240229/INDEPENDENT.md)保存分批校准、冻结稿纠偏及两处实际 Books 写后复核依据。作者修正已逐项对照本报告最终投影，复核结果见 §6；下列事项仅在取得指定新证据后重开。
- **本窗终态保留项：** Meta FAIR、DeepSeek、Moonshot、Z.ai、Seed、Baidu 与 MiniMax 仅在相应日期的实际官方目录、缺失实体或能绑定日期的具名技术文件可得时重开；不用于正面证据、Books 或无遗漏断言。既有成功取得的具名文件可局部使用，不代表整源恢复。混元仅待明确恢复授权，OpenReview 仅待正常访问且有对应的版本证据，不绕过。
- **BESA 早稿保留：** [v1](https://arxiv.org/html/2402.16880v1)仍是原榜 02-28 公告；较早[综述首版](https://arxiv.org/html/2402.09748v1)已指向同一论坛稿，[ICLR 正式正文](https://proceedings.iclr.cc/paper_files/paper/2024/file/21e315d40ac1db66c80c78e86a447ca1-Paper-Conference.pdf)核得同家族，但不能替早稿定日。当前无证据支持本窗新技术主张，不入正面候选与 Books；仅在获得带可验证公开时间的论坛旧正文并可核实与 v1 的差额，或取得可定时的公开修订说明后重开。
- **窗外及不同事件：** LoCoMo 的早网站/数据链接不作为本窗数据发布依据；只计可复查的当窗论文实验，不再计 ACL 后版。Tower 和 DeepMind 的较早同家族已查清主体，不移动既有候选。若获得同一技术正文或实质版本的更早同期见证，按合同只重开该项，不扩大任务日期。

## 6. 复核

复核者：本对话，非 02-29 日报及本次两处 Books 写入的作者。

结论：通过

复核仅限北京时间 2024-02-28 的日报窗口和列明的来源范围。

- 原榜独立复算 New 438、Cross 55、Replace 261，至 #754；核来源入口及实际停止点、Cross #447 的联合日期、#427 的论文实验归属、具名重要修订和安全/范围排除，并分层抽检普通排除。不把宽榜或官方目录回放当全量无遗漏证明。
- 核最终 §3 与 §4 各 37 项、链接逐项同序，36 项对应原榜、1 项为固定 DeepSeek-Coder 提交。复用身份和命题未变的确版对照，定点核 #145/#315/#414 窄纳、#22 的隔离、#405 窗前同家族、R685 不再作为重要修订，以及 #33/#393/#437 和来源口径的实写修正。R573、R716 的重要修订限于已核差额。详细覆盖见[独立回执](../_sources/daily-20240229/INDEPENDENT.md)。
- 按源标记核两处实际正文、前后相邻段及对应插入 hunk：Ch14 的近常量偏置对照、Ch49 的三元训练与部署成本分账，写后均通过；DCA 在 Ch22 已有覆盖。未运行历史实现或复现实验。§5 各保留项不用于正面证据、Books 或完整性判断。
- 机器检查：`python3 scripts/validate_research.py --report papers/2024/02/29/README.md`（V3）通过；独立语义复核与机器检查分别记录。
