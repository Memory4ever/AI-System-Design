# Daily Research — 2024-11-07

**规范：** V3
**窗口：** 2024-11-06 ～ 2024-11-06
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-02T17:51:58+08:00

## 1. 结论

本窗的设计差异主要在于**哪些中间状态可以复用，何时必须重算**。DroidSpeak 不把同一段文本误作两份 checkpoint 的等价状态：接收模型借用部分 KV，在边界拿到中间激活之后重做必要层；层选错时可退回近似基座模型的质量。TokenSelect 保留历史状态，复用的是上一次选出的索引，低阈值在难 KV 检索任务上反退。两者分别减少重算和读取，不是同一种缓存，也都不能用局部加速率代替端到端 SLO。

负面结果同样改变验收：事实核验不宜默认把原输入拆得越细越好；同一 instruct checkpoint 加上对话模板即可降低来源文本回取；事实拒答的有限样本保证必须说清错答分母和全拒退化。Photon 较早技术报告已经披露 7B；本窗只保留系统架构与弱链路/聚合对照的增量。本窗原有 31 个家族，后据 NeurIPS 原始公开记录补入三项：S²FT 让选中的结构支集可用稠密算子训练，Neuro-Symbolic Data Generation 把题目变化的求解有效性与语言改写分开，SRDS 用额外并行求解缩短去噪的串行路径。Books 共 2 项整合、4 项已有覆盖；未闭日期的线索不计入候选。

## 2. 来源覆盖

主题式扫描限本窗与研究来源定义的主线；[查询、原榜分段、排除和定点恢复依据](../_sources/daily-20241107/DISCOVERY.md)。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/) 与 `openai.com/index` 的 11-04～11-07 窄窗主题搜索；论坛讨论不作机构发布 | 受阻 | 官网现行目录未回到该日期；无确认的本窗研究发布，不据此宣称无遗漏 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research) 与 [Claude 1/Instant 退役记录](https://platform.claude.com/docs/en/about-claude/model-deprecations)；11-06 是已于 09-04 公告的停用生效日，不是新模型/研究材料发布 | 受阻 | 旧 Research 日批目录不可见，只确认具名退役事实 |
| SRC-GOOGLE-AI | [DeepMind](https://deepmind.google/research/) / [Google Research](https://research.google/pubs/)，按 11-04～11-07 模型训练、推理、多模态限制检索 | 受阻 | 旧发布批未复原；按授权跳过单个暂停家族，不查替代入口 |
| SRC-META-AI | [FAIR Research](https://ai.meta.com/research/) 与 Meta 官方 Blog 11-04～11-07 主题窗 | 受阻 | 当前索引以最新项目为主，未取到完整 2024-11-06 旧发布批 |
| SRC-QWEN | [官方历史 Blog 档页](https://qwenlm.github.io/page/5/)；Qwen2.5-Coder 11-12、1M Turbo 11-15、QwQ 11-28 均窗外；在榜上的第三方 Qwen 基座实验不算 Qwen 原发布 | 已检查 | 无；结论限该日官方模型技术入口 |
| SRC-DEEPSEEK | [官方发布记录](https://api-docs.deepseek.com/updates/) / [V2.5 技术页](https://api-docs.deepseek.com/news/news0905/)，11-04～11-07 首发定点搜索；现见 09-05 V2.5、后续记录不作本窗发布 | 受阻 | API changelog 与模型原发布不完全等价，未取到完整旧研究目录 |
| SRC-MOONSHOT | [Kimi Platform Blog](https://platform.kimi.com/blog) / [MoonshotAI](https://github.com/MoonshotAI)，限 11 月 6 日附近长上下文、模型和 Agent 机制 | 受阻 | 现行平台目录未展示旧日批；未确认本窗研究报告 |
| SRC-TENCENT-HUNYUAN | 用户暂停整源；未访问官方、代码及相关不可分材料 | 受阻 | 用户限定，不作覆盖，授权恢复后仅补本日 |
| SRC-ZAI | [官方 Research](https://www.zhipuai.cn/zh/research) 首查，11-04～11-07 回查 GLM / Agent 与官方项目 | 受阻 | 当前目录不提供旧日批；检索结果非同日原件 |
| SRC-BYTEDANCE-SEED | [官方论文目录](https://seed.bytedance.com/en/public_papers) 后按日期定位；[ByteDance Research SuperClass](https://arxiv.org/abs/2411.03313v1) 在当日原榜，通过 arXiv 同一家族计 | 已检查 | 当前目录不是完整历史清册；正式日期未闭的线索另列 |
| SRC-BAIDU-ERNIE | [文心技术入口](https://ernie.baidu.com/blog/zh/) 与 [PaddlePaddle/ERNIE](https://github.com/PaddlePaddle/ERNIE) 的 11-04～11-07 模型、训练、系统主题定点 | 受阻 | 现行站回首页、主要仓目录面向后续 ERNIE 4.5，旧窗记录未恢复 |
| SRC-XIAOMI-MIMO | [MiMo 项目原仓](https://github.com/XiaomiMiMo/MiMo) 的首代公开模型与报告在 2025 年；不外推到其它小米产品 | 不适用 | 注册的 MiMo 研究系列尚未公开 |
| SRC-MINIMAX | [英文官方 Blog](https://www.minimax.io/blog)、[中文官方 Blog](https://www.minimaxi.com/blog)、[官方 GitHub](https://github.com/MiniMax-AI)，检索 11-04～11-07 模型/生成/系统 | 受阻 | 未恢复 2024 旧 Blog 日批；不以目前的模型目录零命中证明空窗 |
| SRC-ARXIV | [11-06 原发布榜](https://web.archive.org/web/20241106025624id_/https://arxiv.org/list/cs/new)，实读分段完整，按主题挑出目标题摘；新稿/交叉去重，替换只看实际修正信号 | 已检查 | 较早公开归属/正文必要证据不闭的具名材料隔离在 §5 |
| SRC-OPENREVIEW | 只对有限 NeurIPS/ICLR 同核心公开日信号做定点查；[补获三条具名记录](../_sources/daily-20241107/DISCOVERY.md#日级去重补获三项-neurips-同核心原稿)及独立技术原文，不扫描投稿或暂停家族 | 受阻 | 其余先前未恢复的具名记录仍按 §5 限定，不能以定点恢复填成全部覆盖 |

其它按需源没有本窗内的触发依据；MLSys 2025 Photon 正式录用晚于本窗，不据此启动会议扫描。每周源不扫描。

## 3. 候选与判断

日期列是可核的本窗公开事件，不是 arXiv 提交日期。`v1` 指当天榜对应的作者稿；后续版本仅作状态提示。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Decomposition Dilemmas](https://arxiv.org/html/2411.02400v1) | 2024-11-06 | 分解收益可因输入粒度和 verifier 改变而反转；3 + 1 + 3 = 7 | 深入完成 | 仅报告 |
| [SLED](https://arxiv.org/html/2411.02433v1) | 2024-11-06 | 从多层 logits 演化近似下一词候选修正，替代单层对比；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [TypeScore](https://arxiv.org/abs/2411.02437v1) | 2024-11-06 | 拆分图像字形内容保真与风格遵从，对照人评与视觉模型的抽取偏差；2 + 1 + 2 = 5 | 标准完成 | 仅报告：受控文字渲染对照，不代替通用指令遵从 |
| [TODO](https://arxiv.org/html/2411.02442v1) | 2024-11-06 | 相同评分不必强行排序，可显式训练 ternary tie；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [MUN: Learning World Models for Unconstrained Goal Navigation](https://arxiv.org/html/2411.02446v1) | 2024-11-06 | 通过采新可执行轨迹修补 replay 跨子目标不可达的分布缺口；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [REC](https://arxiv.org/html/2411.02448v1) | 2024-11-06 | 人工分开评分、解释与引用监督，暴露不能由高评分代替的可核引用差异；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [Graph-based Confidence Calibration](https://arxiv.org/html/2411.02454v1) | 2024-11-06 | 用多响应关系而非单个一致率去监督校准正确性；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [Code-Switching Curriculum Learning](https://arxiv.org/html/2411.02460v1) | 2024-11-06 | 以混语粒度的课程控制从高资源到低资源的继续预训迁移；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [Sparse Activation Control](https://arxiv.org/html/2411.02461v1) | 2024-11-06 | 单向干预易相互覆盖；按任务选取注意力头、对比干预效果与共享成分；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [Fantastic LLMs for Preference Data Annotation](https://arxiv.org/html/2411.02481v1) | 2024-11-06 | 偏好标注把强弱 checkpoint 的 log-density 差当评分器，而不要求它们互为同轮 DPO 策略和参照；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Continual LLaVA](https://arxiv.org/html/2411.02564v1) | 2024-11-06 | 冻结基座时拆分流式新任务增量与旧嵌入贡献，不重放旧样本；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [MM-Embed](https://arxiv.org/html/2411.02571v1) | 2024-11-06 | 面对候选模态偏置，按模态挑难负例并验混合检索和文本回归；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [FactTest](https://arxiv.org/html/2411.02603v1) | 2024-11-06 | 在错答校准分布上控制误接纳；样本不足可退成全拒；2 + 2 + 3 = 7 | 深入完成 | 仅报告 |
| [On the Loss of Context-awareness in General Instruction Fine-tuning](https://arxiv.org/html/2411.02688v1) | 2024-11-06 | 同一 instruct checkpoint 加/去模板即改变上下文回取，不能笼统归为擦除预训能力；3 + 1 + 3 = 7 | 深入完成 | 仅报告 |
| [MUB](https://arxiv.org/html/2411.02708v1) | 2024-11-06 | 配对无/有误导信息的多模态输出转移，替代只报总体 accuracy；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [V-DPO](https://arxiv.org/html/2411.02712v1) | 2024-11-06 | preference loss 消费视觉条件和视觉零输入对比，检验模型依赖语言先验的失效；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [DeepContext](https://arxiv.org/html/2411.02797v1) | 2024-11-06 | 连通 Python/framework/native/GPU 的执行调用路径用于归因，而非仅汇总最慢 kernel；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Conditional Vendi Score](https://arxiv.org/html/2411.02817v1) | 2024-11-06 | 在评价里拆开 prompt 间变化与同 prompt 样本多样性；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [DroidSpeak](https://arxiv.org/html/2411.02820v1) | 2024-11-06 | 同基座变体只在跨到需重算的接收层时取边界 E，其余部分读旧 KV；2 + 2 + 3 = 7 | 深入完成 | 整合 `INFER-KV-CACHE` [Ch45](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#跨-adapter-复用要分开语义近似与物理共享) |
| [LAST](https://arxiv.org/html/2411.02824v1) | 2024-11-06 | 层间可比的状态能量/传递增益评分决定删哪些 SSM 状态；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [CE-CoLLM](https://arxiv.org/html/2411.02829v1) | 2024-11-06 | 把边缘 early exit 与云端上下文续算、传输压缩分别计费；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Mixtures of In-Context Learners](https://arxiv.org/html/2411.02830v1) | 2024-11-06 | 以短示例组独立调用同一 LM、验证集拟合概率混合，替代将全部示例拼进一个 prompt；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [TokenSelect](https://arxiv.org/html/2411.02886v1) | 2024-11-06 | 查询相似时复用 token 索引而不是 KV 值，按任务核 selector stale penalty；2 + 2 + 3 = 7 | 深入完成 | 已有覆盖 `MODEL-LONG-CONTEXT` [Ch22](../../../../books/part-02-model/22-long-context.md#选择器的成本如何摊薄刷新复用与地址状态) |
| [Photon](https://arxiv.org/html/2411.02908v1) | 2024-11-06 | 新独立系统报告把本地训练轮、聚合拓扑和估算弱链路成本放进同一目标 perplexity 对照；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖 `TRAIN-DISTRIBUTED-TRAINING` [Ch36](../../../../books/part-04-training-system/36-distributed-training.md#teacher-与-student-何时需要不同的并行-plan) |
| [Dyn-VQA / OmniSearch](https://arxiv.org/html/2411.02937v1) | 2024-11-06 | 固定检索流程在动态、多模态、多跳问题上暴露召回限制，分问检索费用也需对照；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [HtmlRAG](https://arxiv.org/html/2411.02959v1) | 2024-11-06 | 把 HTML 保留与模型输入预算联合控制，而非扁平切块后再补标题；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖 `AGENT-RAG` [Ch76](../../../../books/part-07-agent/76-rag.md) |
| [Growing a Tail](https://arxiv.org/pdf/2411.02989v1) | 2024-11-06 | 在开放同题分别比较温度、视角提示和组合模型相对人回应的尾部，不能由一个自动平均分推出覆盖；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [On Improved Conditioning Mechanisms and Pre-training Strategies for Diffusion Models](https://arxiv.org/html/2411.03177v1) | 2024-11-06 | 重做同配方对照，把条件设计、迁移预算与生成成本作为独立轴；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [DiffLM](https://arxiv.org/html/2411.03250v1) | 2024-11-06 | 把结构化样本分布拟合、潜变量采样与 LLM 生成读入口分开；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [SMoA](https://arxiv.org/html/2411.03284v1) | 2024-11-06 | 控制跨 Agent 的参考响应 fan-in 与提前停止，减少密集反复分享；2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [SuperClass](https://arxiv.org/html/2411.03313v1) | 2024-11-06 | 以图文配对文本经 tokenizer 产生多标签分类监督，去掉文本编码器和对比批依赖；2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [S²FT: Efficient, Scalable and Generalizable LLM Fine-tuning by Structured Sparsity](https://openreview.net/pdf/763f00c00a16031639982f402b7a01b159cb473e.pdf) | 2024-11-06 | 耦合头/通道成对重排，使稀疏挑选的可训练坐标变为稠密子矩阵；2 + 3 + 2 = 7 | 深入完成 | 整合：`TRAIN-LORA` [Ch30](../../../../books/part-04-training-system/30-lora.md#adaptation-support-与-support-内变换应分开) |
| [Neuro-Symbolic Data Generation for Math Reasoning](https://proceedings.neurips.cc/paper_files/paper/2024/file/29d319f7c1513c9ecd81d3a6e9632a6e-Paper-Conference.pdf) | 2024-11-06 | 在符号空间改变问题并检查可解，再将合法问题与标签翻回语言；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`TRAIN-DATA` [Ch27 的编译式任务生成](../../../../books/part-04-training-system/27-data.md#synthetic-data从先生成再打分到-specification-compilation) |
| [Self-Refining Diffusion Samplers (SRDS)](https://proceedings.neurips.cc/paper_files/paper/2024/file/09d320a5b92d74bbde3d0c4f52e680a9-Paper-Conference.pdf) | 2024-11-06 | 保留细解目标，改变去噪时间轴的依赖，将部分串行计算换成多设备粗／细迭代；2 + 2 + 2 = 6 | 标准完成 | 仅报告：特定求解器、收敛判据和执行资源下的取舍 |

## 4. 证据与知识整合

arXiv 首发项使用精确 v1，NeurIPS 补入项使用作者原件或同核心正式会议正文，并将公开元数据和技术版本分别判断。未执行代码或复现实验。标准审阅只读方法、决定取舍的对照和限制；对离线性能无运行配置/并发/SLO 的不作部署估算。

### [Decomposition Dilemmas](https://arxiv.org/html/2411.02400v1)

§3 的 pipeline 用同一类证据核验原输入，或先分为子声明、核验再聚合。§4 Tab. 2–3：WICE 的 claim 粒度上，部分分解帮助 AlignScore，却全都伤害 MiniCheck；FELM 的 response 粒度上，MiniCheck 有收益而 GPT-4o-mini F1 反降。§5 的原例区分丢关键细节/逻辑关系、指代含混和重复，§6 通过不同复杂度调整复查收益转负。二者不支持“强 evaluator 一定不用分解”：强弱是所测 baseline 的相对能力，任务、人标与拆分粒度也在变。仅报告这个核验反证；[AGENT-PLANNING](../../../../books/part-07-agent/79-planning.md) 的上位取舍仍是保原任务语义、用相同终态验收决定是否分解，不把事实核验流水线推广为所有规划。

### [SLED](https://arxiv.org/html/2411.02433v1)

§2.2–2.4 在最后层高 logit 候选上，比较早→末层变化与候选梯度方向，聚合早层信号后只修正候选而非输出一个独立概率真值。§3.1–3.5 的 TruthfulQA/FACTOR 包含 greedy 与 DoLa；开放题用 GPT-3 evaluator 区分真实和有信息，另有 StrategyQA/GSM8K 小而非普遍收益。必须付多层投影、候选比较及参数校准；没有外部证据注入，对末层未进 top-k 的事实也无修复权限。仅报告一种改动采样分布的替代，不将特定评价优势当真值保证或生产低延迟。

### [TypeScore](https://arxiv.org/abs/2411.02437v1)

同作者 PDF 的[原件第一页](https://jiataogu.me/papers/sampaio2024typescore.pdf#page=1)带 `2411.02437v1` 水印。[第 2 页 Figure 1](https://jiataogu.me/papers/sampaio2024typescore.pdf#page=2)把 VLM 从图中抽出的实际字串与目标引文比对，人评分别标文字保真、风格与整体偏好；[第 8 页 Table 2 及长度/抽取对照](https://jiataogu.me/papers/sampaio2024typescore.pdf#page=8)在 118 个书写提示、590 对图片上显示该分数比 CLIPScore 更贴近这组人评。抽取器影响读出和得分（可能自行更正图中文字）；换 LLaVA-NEXT 的有限对照与所测长度无显著相关都不能签发任意文本、字体或语言的可靠性。风格不是该打分器直接读出的量。只采用文字渲染专项诊断，不推广到非文字图像指令或写书；不声称已取得全部图册。

### [TODO](https://arxiv.org/html/2411.02442v1)

§4 Eq. 12–17 在显式顺序与 tie 上使用不同似然，不把同分回应硬拆成正负；tie 的标签来自 UltraFeedback 多维合并后的**等分**。§5–6 用 Mistral-7B 与 Llama 3-8B 的 SFT 基座和 20K 标注对扫不同 tie 比例，验同分外的非 tie 测试、RewardBench 与 MT-Bench；不能据此说某个 tie 比例可迁移，自动评分等分也不是原人群确实无偏好。仅报告特定 ternary likelihood 与自动等分条件，未替换基本的 DPO 二元契约。

### [MUN: Learning World Models for Unconstrained Goal Navigation](https://arxiv.org/html/2411.02446v1)

§3.1–3.2 改的是**实际收集的动作条件数据**：从 replay 提候选里程点并顺序尝试到达，产生反向/跨原轨迹的可执行经历，非将历史 `(s,a,s′)` 对调当物理真值；DAD 从动作变化挑里程点。§4.2–4.6 比 GC-Dreamer、MEGA/PEG 和取消 DAD、增加目标数，Fig. 7 的配对诊断以 15 个人工里程点和 225 个初始–目标组合测闭环成功，仍是模拟器、手工可达初始状态与特定观察/动作空间。与 [CE²](https://arxiv.org/abs/2411.01396v1) 官方提示有文本重叠，但 CE² 的主机制是用当前 policy 的可达性 cluster 找探索边界，不是重补 world model 的过渡覆盖；此处不合并证据、不审相邻日期。只报告提出与执行两层身份，不能外推任意状态可达或真实机器人安全。

### [REC](https://arxiv.org/html/2411.02448v1)

§3.3–5.2 用结构化产物训练 rating/explanation/citation，字符串匹配做合成数据过滤；ALCE/ExpertQA 的 QA 引用与 ABCD 的 50 份 held-out 摘要不是一项评价，后者对解释/评分分别由标注员评，引用使用两位标注员交集。§Limitations 缺非 LLM 式引用 baseline 且额外生成有延迟，精确片段出现不等于支持整个判断。仅报告分口对照，不由模型排名改写 evaluator 的证据授权。

### [Graph-based Confidence Calibration](https://arxiv.org/html/2411.02454v1)

§3.1 的图节点是同题多份响应，边表语义一致性，辅助监督来自与标注答案的匹配；§4.1–4.4 比多种简单一致性/置信基线、给同域和迁移评价，表明一致性可作有用特征，而不是答对的替代判据。多模型采样、边打分和 GNN 训练增加成本，同一错误被模型重复时图可高度相连仍然错；只留指定 QA 分布和监督下的校准器证据，不当事实 gate。

### [Code-Switching Curriculum Learning](https://arxiv.org/html/2411.02460v1)

§2.2 先以单 token 再整句替换，最后用目标语言单语数据作继续训练；§3.1–3.2、§4.1–4.4 对比单语 continuation 和移除阶段/顺序，韩国语主实验之外补日语、印尼语和其它 backbone。局部收益说明在低资源目标语的供料边界可试课程，额外翻译/造混语料、分词长度与各阶段训练另计；跨语句法与风险方向没有独立控制。仅报告该具体课程序列，不把其群体安全和语言普适当结论。

### [Sparse Activation Control](https://arxiv.org/html/2411.02461v1)

§3–4 将任务相关性定位与激活表示分开；Llama2-13B-Chat 上的随机 heads 与只按 probe 分类排序对照说明效果不由“选择同数量头”解释，三个切片共享的头比例也不相同。§5 的范围限给定事实性、偏向与过度拒答测试，定位/推理成本并未消失；未证明这些概念在其它基座真正正交，更不支持绕过保护或签发可靠性。仅报告防御诊断和对照，不采干预操作或安全授权。

### [Fantastic LLMs for Preference Data Annotation](https://arxiv.org/html/2411.02481v1)

§3.1–3.2 将同回应在两 checkpoint 上的 log-density 差作弱标注分数，可再按具体 criterion 和示例定制；§4.1–4.3 对比同轮 DPO/ref 与跨成对组合，RewardBench 较好并不等价于成对间的外部人偏好；SimPO 下游另以 Llama-3-8B-Instruct 在作者造出的 on-policy 数据验证。双模型评分、选对和生成训练费用全部保留；弱模型选错会改变标签本身。仅报告偏好生产者选择的证据，不把所测 checkpoint 差距当通用择优公式。

### [Continual LLaVA](https://arxiv.org/html/2411.02564v1)

§3.2–3.3 冻结 LVLM，当前指令从低秩池选任务增量，同时用可学权重汇聚所选历次向量作为上下文增量；§4.1–4.3 用 COAST 按 domain/capability/dataset 流分别测末性能与忘却，并拆开两路。无旧样本 rehearsal 不等于无旧状态或任意新任务可识别；池容量、任务序和合成增量都影响。仅报告特定流式适配分支与所测任务人口，不作为生产多租户或永久无遗忘结论。

### [MM-Embed](https://arxiv.org/html/2411.02571v1)

§4.1 在 universal retrieval 对比学习中用错误模态近邻作难负例，随后文字继续训练和可选 MLLM 重排分别处理 text 回归及复杂图文 query。§5.1–5.3 报 M-BEIR 和 MTEB，CLIP 先验强的跨模态切片并非靠更大 MLLM 即获胜；最终结果同时依赖训练任务、采样和 reranker。还需计两阶段样本、候选召回上限、索引更新与重排序延迟。仅报告模态偏置这一实测边界，不把套件结果当通用 RAG 检索保证。

### [FactTest](https://arxiv.org/html/2411.02603v1)

§2.1–2.2 的概率是 `P(放行 | 实际错误)`，不是 `P(错误 | 放行)`；从独立、同口径错答校准样本的顺序统计量选门槛，以至少 `1−δ` 的校准重复概率将前者控制在 `α`。有效负例不足时，门槛设为 `+∞`、全拒，不保证覆盖；§2.3 的 power 还要额外条件，§3 目标错答分布的拒绝重采样要求比值与支持，估计漂移并不自动继承。§4 的 QA/选择题逐模型实验及 §6 的 offline/score 限制不支持实时逐题正确、所有分布或临床安全。仅报告这一正式担保的边界；本窗不从论文门槛直接移植线上答复策略。

### [On the Loss of Context-awareness in General Instruction Fine-tuning](https://arxiv.org/html/2411.02688v1)

§3.1 Fig. 2 对四个 Llama/Mistral 的 base/instruct 与**同一 instruct 权重有/无模板**；400 个针测覆盖位置与长度，去模板的 instruct 表现接近甚至超 base。§3.2 的注意力差只能解释部分效应；§5 Tab. 2–3 的用户侧注意力干预、上下文标签与 SQuAD/QuAC/DROP、NIH、MT-Bench 使用不同读取口径，QLoRA 训练最长 4K，不能把 needles 和带答案词命中当普遍复杂阅读。仅报告：回归表把 checkpoint、chat template、输入角色和证据位置当独立轴；不把移除角色标记当生产修复，或宣称 SFT 一般无损。

### [MUB](https://arxiv.org/html/2411.02708v1)

§2.1、§3.1–3.4 先查无误导条件再测有误导条件，记录对→错、错→对而非把相同准确率理解为行为不变。不同模型、明确/隐含输入与重复调用会改变转移比例；该构造输入特定，不等真实对话的发生率或全量多模态鲁棒性。仅报告配对转移这项评价证据；不留误导生成或攻击复现操作。

### [V-DPO](https://arxiv.org/html/2411.02712v1)

§4.1–4.2 在训练时显式引入有图/无图的偏好反差，通过响应对和图像对区分文本先验与视觉响应。§5.3 Tab. 5 将动态零视觉分布换成冻结初始 SFT 分布作对照，增加归一化 guidance 可降低生成式 CHAIR，却可能让判别任务反退；合成对含造样偏差，未控制确需语言先验的任务。仅报告特定损失与对照，不推广为视觉 grounding 真值或通用对齐方案。

### [DeepContext](https://arxiv.org/html/2411.02797v1)

§4 用跨层调用路径把 Python、框架、native 和 GPU 指标串连。§5 同硬件/框架做 profiling overhead 的 100 迭代对照（PyTorch eager/JAX JIT，NVIDIA/AMD 两平台），§6.4 的快照能看到 CPU data loading 与等待，而非按最占时 GPU kernel 判诊断。不同 profiler 启用事件集合及额外开销影响比较；作者案例的调参不是通用加速，不用领域数据或 benchmark 结论作外推。仅报告受限跨栈归因工具证据。

### [Conditional Vendi Score](https://arxiv.org/html/2411.02817v1)

§4–5 以输出和 prompt 的核矩阵熵构造 `H(X|T)` 与 `I(X;T)`，按条件和输入贡献拆分无条件 diversity；§6 用受控生成及选定 prompt/核验重复，同一汇总高分可以只是 prompt 变化。值会随编码器、核和 prompt 重复数而变；多样性高不等提示遵从或样本质量。仅报告条件化计量作诊断，不用它替代固定评价人群和真实效用。

### [DroidSpeak](https://arxiv.org/html/2411.02820v1)

§5.1 Fig. 7 的全旧 KV 基线令 Llama-3-8B-Instruct 的质量掉回近 base；§5.4–5.5 Fig. 13–14 区分层内原 KV 与跨到下一重算段所需的输入激活 `E`。离线按 checkpoint pair 试复用层；线上发送需要的旧 KV/边界 E，再用接收方原权重重算其它层。§6.1–6.2/Tab. 2 比四组 base→相应微调变体以及 QA、摘要、推理任务，两台 A100 GPU 节点经 200 Gbps InfiniBand，首 token 等待含跨节点载入，不同数据使用 F1/ROUGE/accuracy；所报峰值 2.78× 属该 TTFT 口径，不含全 Agent 工作流、真实排队或尾 SLO（并发、精度未从该基准确立通用取值）。§7 Fig. 16–18 看出模型 pair 的可复用层数不同，逐 token 自适应仍为未来工作。

已落入 [INFER-KV-CACHE · 跨 Adapter 复用](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#跨-adapter-复用要分开语义近似与物理共享)，在显式近似与 ForkKV 物理共享之间增加“KV 不能恢复边界层输入，改为联合传输和接收方续算”的分支。日作者不是写书者，已对照实际新增两段、两侧内容与 v1 §5–7 做写后复核；保留同基座配对限定、各项费用与独立 Prefill 退路。

### [LAST](https://arxiv.org/html/2411.02824v1)

§3.1–3.2 以每个状态的 `H∞` 增益和层间能量归一使分数可比较，在受限的 SSM 结构里跨层挑裁剪状态。§5–6 LRA、语音和像素序列按层配置分别比较；多输入/输出 SSM 一部分状态可省，但耗费 scoring 与可能的再训练，且模型结构/损失允许这种控制理论处理才成立。不要把有限 S4/S5 类型的结果转授 Mamba、任意状态空间或已测推理 SLO；仅报告具体评分路径。

### [CE-CoLLM](https://arxiv.org/html/2411.02829v1)

§4 把 edge 的早退、cloud context manager/复用与半精度状态传输分开。§5.1 Tab. 2 在 Alpaca/XSum 各 100 个样本分别比单 edge、云全执行和天真分区，短窗大约 13–43 输入 tokens、长窗 200–500；§5.4 移除早退、传输压缩或 context manager 的反退说明不能只归功于量化。门槛改变了实际访问云的比例，ROUGE-L 相对云输出只是相似度，非准确/安全标签；实际链路传输、设备驻留及真实 tail SLO 另外算。仅报告组合条件下的局部系统实测，不宣布通用净省费。

### [Mixtures of In-Context Learners](https://arxiv.org/html/2411.02830v1)

§2 每个短 demo 子集各自运行同一 LM，在额外标注集上拟合分布组合权重。§3–4 的 30 demos 和不同分组比较，五个分类集改善，SST2 大致持平、RTE 反退；§5 只有 TweetEval 子集上的小样本/预算曲线。多个前向、权重数据、并行资源和 ensembling latency 都付费；不等任意生成任务可加权 logits，或总成本随输入缩短必然下降。仅报告短提示多执行替代及反例。

### [TokenSelect](https://arxiv.org/html/2411.02886v1)

§5.1–5.3 估计非连续 token 的 QK 重要性，按头 soft voting 聚合，向量相似超过门槛才复用上次 token **索引**；实际 attention 读所选原 K/V，并用当前 Q 运算。Prefill 取 chunk query 均值，Decode 按 Alg. 1 反应式看缓存；两者不证明全历史 KV 所需容量恒定。§6.1–6.5 在 Qwen2-7B-Instruct、Llama-3-8B-Instruct、Yi-1.5-6B-Chat 与 InfiniteBench/LongBench 评质量前沿，Fig. 6 放松门槛令难 R.KV 显著退化；Fig. 7 的 1M KV attention 内核峰值 23.84× 相对 FlashInfer，不是 Fig. 8 的请求端到端对 InfLLM 2.28×，也不推到含排队、精度/并发组合与 model serving SLO。已有覆盖 [MODEL-LONG-CONTEXT · 选择器的成本如何摊薄](../../../../books/part-02-model/22-long-context.md#选择器的成本如何摊薄刷新复用与地址状态) 区分刷新频率、候选共享时间轴和真正 KV retention；Time-shifted AsyncTLS 是不同执行变体，不冒充 TokenSelect 同一算法。

### [Photon](https://arxiv.org/html/2411.02908v1)

[前置公开技报 2405.10853v3](https://arxiv.org/html/2405.10853v3) 已在 2024-10 的版本披露 7B 和本地更新，各版本可见于[原 history](https://arxiv.org/abs/2405.10853)；最早 v1 §4 的实测规模较小，不把 v3 结果倒填 5 月。这里的 11 月**系统报告**增量是 §3/4 多级弱互连参与者与聚合器/状态职责，及 §5.2 Tab. 2、§5.4 Fig. 6 的实践/模型化对照：固定模型与目标 perplexity，成本受本地步、客户端规模、PS/AllReduce/Ring 拓扑和带宽约束；10 Gbps 的 wall-time 比较以固定瓶颈、相同 mini-batch throughput 的假设计算，绝非所有大小跨公网实测。不能把效果唯一归于通信或推广 dropouts/异质与隐私保证。已有覆盖 [TRAIN-DISTRIBUTED-TRAINING](../../../../books/part-04-training-system/36-distributed-training.md)：现文在并行核算处区分 local steps 改变优化路径与通信频率、须比较到目标质量的总成本；不再添一份 7B 记录。

### [Dyn-VQA / OmniSearch](https://arxiv.org/html/2411.02937v1)

§3–6 约 1.5K 个分领域题目中显式区分时变、多模态与多跳；对同类任务比较固定两跳和动态分问/检索。§5.3 更换子问题 solver 即改变结果；§6 不同模型的正确题集合只有局部重叠，词重叠召回及 2024-07-01 截点不能认证未来真值、网页可达或同费 Agent 机制。仅报告固定检索的失效样本，保留时间戳、来源、分项 baseline 与工具调用费用。

### [HtmlRAG](https://arxiv.org/html/2411.02959v1)

§3.2–3.4 先清理 DOM，用块 embedding 粗剪，再让小生成模型在更细 block tree 的 tag path 上评分；不把原网页平铺为纯文本证据。§4.3–4.6 的六 QA 数据集对照固定 4K、Llama-3.1 8B/70B，并比 BGE/其它文本切块及转换；剪枝模型的自动标签依赖答案文本在段落出现、自己有训练负担，结构保留与模型、剪枝策略联合变化。已有覆盖 [AGENT-RAG](../../../../books/part-07-agent/76-rag.md)「证据单元选择身份/当前展示视图」段落的 HTML 层级、path/version、预算和回退；不从更多标签或 HTML 形式本身批准完整证据、跨来源时效或 prompt 安全。

### [Growing a Tail](https://arxiv.org/pdf/2411.02989v1)

v1 主文 Tab. 2 比较城市、19 世纪人物和电视剧等有多种合理答案的题、不同设置下的回答分布；表内基线、温度、视角平均与组合干预分开，并区分支持温度参数的 API 与 UI 模型。补材的错误比例对照意味着提高尾部重复覆盖不是相同正确率下无代价扩张；采样数、组合多模型与人口/题目本身也改变观察，报告不外推文化代表性。仅报告控制条件下模型回复尾部与人回应有差别、提高温度不是唯一选项。[同文 SSRN](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=5017241) 的 05-30 是写成日，12-06 才是该页的 posted 日期，不前移 arXiv 归属。

### [On Improved Conditioning Mechanisms and Pre-training Strategies for Diffusion Models](https://arxiv.org/html/2411.03177v1)

§2–3.1 将文本/类别语义与 crop、flip 和画面尺寸分别条件化，同一设置重跑 UNet/DiT 变体；ImageNet/CC12M 的 FID、CLIP 对齐与指定采样协议不是同指标。§3.3 Tab. 2 的 size schedule、随机尺寸和横翻对照显示元数据分布本身会改变采样，Tab. 4 的数据/分辨率迁移比较到目标质量的迭代、并需计前置训练；原对照含跑散，也不是完整复刻外部训练预算。只留特定 LDM 训练窗口的控制边界，未认为更少下游步数等净节省或可以无损合并语义和采样条件。OpenReview 可读附件是同核已录用版，未见能前移该 arXiv 事件的具体公开时间。

### [DiffLM](https://arxiv.org/html/2411.03250v1)

§3 将真实结构化样本编码为 VAE latent，以 diffusion 学分布，再通过软提示向 LLM 解码器注入；§4–5 的表格/代码/tool 数据与注入/训练权重消融，分列分布量和下游任务分，不把所测某些 MLE 得分高于原样本当分布一致或隐私。合成查询、模型训练及过滤都有成本，未独立重建数据。仅报告当前资料下相对于只提示 LLM 造数的替代，而非通用数据引擎或 tool execution evidence。

### [SMoA](https://arxiv.org/html/2411.03284v1)

§3–5 把响应筛选、判停、角色差异分开，MoA 的 dense fan-in 是基线；Just-Eval/MMAU 对照与 Tab. 4–5 在相同部分模型上改变选择数/关停，预算优势依赖题目和 evaluator。评分 selector/判停仍费调用，可能截去少数正确参考；不把回复聚合当可靠授权或对外动作。仅报告局部调度/预算实验，不改 Agent 任务委派合同。

### [SuperClass](https://arxiv.org/html/2411.03313v1)

§3 把图配文的 subword 集合设为 K-hot 类标签，视觉 encoder 单独分类并对常见标签重权；不学习 CLIP 式双向检索的文本 encoder。§4 用标准 DataComp 子集约 1.3B 对、不同规模和批设置，与 CLIP 比冻结视觉 linear probe、10-shot、接入视觉语言任务；16K/90K 批对照不等线上吞吐，§5 指明会忽视词序与对象关系。仅报告视觉表示目标的受限替代，不能替双塔/开放检索或宣称同样细粒度对齐。

### [S²FT: Efficient, Scalable and Generalizable LLM Fine-tuning by Structured Sparsity](https://openreview.net/pdf/763f00c00a16031639982f402b7a01b159cb473e.pdf)

NeurIPS 投稿原记录 `lEUle8S4xQ` 的 `odate` 为北京 11-06，作者、方法及实验与后来的 [arXiv v1](https://arxiv.org/html/2412.06289v1) 同家族，不以 12 月重新上载计首发。原稿 §3.1–3.3、Fig. 1/3 的要点是耦合矩阵的**配对**置换不改变基座函数，所选可训练部分连续，局部激活可用于权重梯度，未选坐标不更新。§5.4 与 §6.1–6.2：固定可训练预算的分模块对照不是等服务成本，主 GQA 类模型有只改下投影的限制；单层适配器运行实验不是完整多租户 serving。现有 [Ch30](../../../../books/part-04-training-system/30-lora.md#adaptation-support-与-support-内变换应分开) 解释如何选更新方向，补入成对重排、稠密子块的部分反传与索引/兼容边界，不取旧论文摘要里未绑定工作点的倍率。只重开这一新命中，不重审原有 31 家族。

### [Neuro-Symbolic Data Generation for Math Reasoning](https://proceedings.neurips.cc/paper_files/paper/2024/file/29d319f7c1513c9ecd81d3a6e9632a6e-Paper-Conference.pdf)

[公开投稿记录](https://api2.openreview.net/notes/search?term=Neuro-Symbolic%20Data%20Generation%20for%20Math%20Reasoning&content=title&limit=6) `CIcMZGLyZW` 的 `odate` 是北京 11-06。原 note 附件直取受验证页限制；正式会议作者稿 §2–4/Fig.1、§6 与公开摘要、后续 [arXiv v1](https://arxiv.org/html/2412.04857v1) 的作者、符号变形和受限投影采样同核。先把部分参数随机扰动，由求解器补其余量，只保可解实例后再转述；原符号约束可验不等转述语义必然等价、数据覆盖真实难题或自然语言生成无误。GSM8K/MATH 的 LLaMA/Mistral 学生对照仅验证指定生成与训练人口；不由题量或解题分数宣称普遍替代有人工分布的任务。已有 [Ch27](../../../../books/part-04-training-system/27-data.md#synthetic-data从先生成再打分到-specification-compilation) 将可满足约束的采样、语言化与独立状态/下游验收分开，本稿作为该接口的具名对照，不重复写书。

### [Self-Refining Diffusion Samplers (SRDS)](https://proceedings.neurips.cc/paper_files/paper/2024/file/09d320a5b92d74bbde3d0c4f52e680a9-Paper-Conference.pdf)

[公开投稿](https://openreview.net/forum?id=XHWkHFWi3k)的 `odate=1730873954402` 是北京 11-06，直接原附件 403；用完整公开题摘及同作者正式卷 §3.1–3.4、§4/Table 1–3 核技术命题，不冒认恢复了旧 PDF 的逐字内容。用粗解提供时间区间端点；每轮按上一轮端点并行算细解，再按顺序更新端点，让后续区间在下一轮消费更精确的初值。命题 1 的目标是给定 fine solver 的串行离散轨迹，不是提前停止仍逐样本相等。像素 FID 与 1,000 条 COCO caption 的 Stable Diffusion v2 比较各有工作点（后者用四张 A100、非流水），不把减少有效串行步数当总推理费用下降。额外显存、并行求值和细解尚未收敛时的回退都要结算；受限实例不改写 Ch24 的通用生成执行合同，不在[后到的 arXiv v1](https://arxiv.org/html/2412.08292v1) 重新评分。

## 5. 缺口与下一步

以下为本窗终态保留项，不用于正面证据、Books 或无遗漏断言；只按具名材料或入口定点重开：

- **历史机构日批**：§2 中标「受阻」的各机构，官方现在可见的目录切片、精确日期/域名搜索未恢复 2024-11-06 当日技术发布批。可接受替代为官方 date-index/站点存档，或能独立定位该日的具名原文与发布日期；仅重开相应来源行，不以搜索无命中判零。用户暂停的腾讯混元整源、Google/OpenReview 单个家族和 AI for Science 不主动重开。

定点去重已完成：低维 single-index ICL、视觉 token 对模型规模、TripletCLIP 均有更早同核心公开证据，见[当日发现记录](../_sources/daily-20241107/DISCOVERY.md)。只有新增可独立验证的机制、结果或早件边界改变时重开，不把当前载体较晚当首发。

窗外已识别：[PVDR ECCV 原文](https://www.ecva.net/papers/eccv_2024/papers_ECCV/html/10552_ECCV_2024_paper.php)早于 11 月 arXiv，不再按新事件收。Photon 的前置族亦不在本窗，本次只保留新系统报告差量。

## 6. 复核

复核者：主任务独立日级终审（与 `day20241107` 分离）；`day20241107` 写后复核 Ch45，并独立回读 TypeScore；`day20241211`、`day20241210`、`day20241213` 分别独立复核 S²FT（含 Ch30 写后）、Neuro-Symbolic Data Generation 与 SRDS 增量。

结论：通过

核 31 个家族的具体命题、审阅深度、Books 决定与本窗公告；按来源/类型抽检 IdeaBench、通用 drift、财务 SFT、小域替换与显式撤回。不把主题关联变成入选，也未逐条处理其它宽榜条目或全部修订。定点恢复三个窗外同核心身份和 TypeScore 的作者方法、人评、长度/抽取对照，改正抽取误差是读出与评分而非分母变化。Photon 仅采系统报告增量，早版 7B 不计新首次；DroidSpeak 实验与书稿保层边界激活、同基座质量反例、回退和传输成本。历史目录仍按 §5 限定。

补入后共 34 家族。增量复核独立核对三份 NeurIPS 首公开记录：S²FT 核配对重排、局部梯度与书稿；Neuro-Symbolic 核正式作者稿、转述与约束保证边界及 Ch27 的既有承载；SRDS 核原附件限制、并行细解／有序纠偏和受限条件（正式稿 §3.6、Table 1–3）。未重跑其余 31 家族。

机器校验：`python3 scripts/validate_research.py --report papers/2024/11/07/README.md` 通过 V3 格式/一致性；`git diff --check` 与两份未跟踪文本的 no-index 空白检查无错误。机器结果不代替原件与处置的独立判断。
