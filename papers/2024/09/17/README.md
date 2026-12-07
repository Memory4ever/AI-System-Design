# Daily Research — 2024-09-17

**规范：** V3
**窗口：** 2024-09-16 ～ 2024-09-16
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-02T19:20:49+08:00

## 1. 结论

终点奖励下的路径正则需要声明归一化层次。Adjoint Matching 分清每个起点的条件配分与全局终点倾斜，Ch24 已补训练噪声能否维持所选分布的条件。HCoT 和 VLTP 分别在语言推理与图像分割改变中间表示的消费成本，两项报告均保留额外模型与受测工作负载。

恢复 arXiv 09-16 原榜 314 New、70 Cross、227 Replacement。筛选后实际审阅 21 个家族，其中 6 项重要修订，报告已通过独立复核。日源缺口与窗外日期在 §5。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/)现行精选；[API 日志](https://developers.openai.com/api/docs/changelog)与 [o1 原公告](https://openai.com/index/introducing-openai-o1-preview/)定位 09-12 已公开，其后本日无独立版本条。 | 受阻 | 旧 09-16 日级 Research 目录缺。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)、[News](https://www.anthropic.com/news)，沿 09-15～17 新闻目录馆藏定点定位。Workspaces 原公告属 09-10 标记，Contextual Retrieval 09-19。 | 受阻 | 当前精选不提供 09-16 全量发布字段，无目标日可界定新闻或 Research 旧目录覆盖。 |
| SRC-GOOGLE-AI | [DeepMind Publications p4](https://deepmind.google/research/publications/page/4/) 2024 可见段、[Google Research 2024](https://research.google/pubs/?category=2024)、[Gemini API](https://ai.google.dev/gemini-api/docs/changelog) 09-13 Compare→09-17 Colab，以及 [Vertex](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/release-notes) 同期版本。 | 受阻 | 深度研究旧档缺日级字段。Colab 属 09-17 标签，早期工具模式尚不支持。已停止的 OpenReview 身份未触发。 |
| SRC-META-AI | [FAIR](https://ai.meta.com/research/)当前，AI 博客 p9 及 [当月工程页](https://engineering.fb.com/2024/09/)。逐件核 [Bento](https://engineering.fb.com/2024/09/17/data-infrastructure/inside-bento-jupyter-notebooks-at-meta/)与前一条数据中心工程日期。 | 受阻 | Bento 原时刻为北京时间 09-18；工程事件不能填 FAIR 日级目录。 |
| SRC-QWEN | [博客 p6](https://qwenlm.github.io/page/6/)原页 Qwen2-VL 08-29→Qwen2.5 09-19。 | 已检查 | 本页夹窗无当期条目。 |
| SRC-DEEPSEEK | [Research](https://www.deepseek.com/)、[API 更新](https://api-docs.deepseek.com/updates/)和 [V2.5 仓库历史](https://huggingface.co/api/models/deepseek-ai/DeepSeek-V2.5/commits/main)按模型身份去重。 | 已检查 | 09-05 发布与历史 tokenizer 分支未得新 09-16 事件。 |
| SRC-MOONSHOT | [Blog](https://platform.kimi.com/blog)、[组织](https://github.com/MoonshotAI)和 [平台历史](https://platform.moonshot.cn/docs/changelog)查 2024-09 段。 | 受阻 | 月级联网搜索原公告日缺，已验证停点保持。 |
| SRC-TENCENT-HUNYUAN | 按用户对全源和同身份停止处理。 | 受阻 | 未发请求，需明确恢复。 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)、[News 页 3](https://www.zhipuai.cn/zh/news?page=3)、[版本说明](https://docs.z.ai/release-notes/new-released)及公开组织。 | 受阻 | 当期新闻可见，缺 2024-09-16 研究目录与新技术对象原日。 |
| SRC-BYTEDANCE-SEED | [Research](https://seed.bytedance.com/en/research)、[论文目录](https://seed.bytedance.com/en/public_papers)日窗切片，2024 文章接口论文、博客各查 0/20/40；[Seed-Music](https://seed.bytedance.com/en/seed-music)定点验归属。 | 受阻 | 目录回包不可靠。公开正文 exact v1 的公告另属 09-17，本榜未出现，09-13 目录标签不能充当本日早证。 |
| SRC-BAIDU-ERNIE | [博客](https://ernie.baidu.com/blog/zh/)、[GitHub Releases](https://github.com/PaddlePaddle/ERNIE/releases)和 [sitemap](https://ernie.baidu.com/sitemap-0.xml)。 | 受阻 | 可读入口没有可独立恢复的当期全日原始条目。 |
| SRC-XIAOMI-MIMO | [项目](https://mimo.xiaomi.com/)和 [官方组织](https://github.com/XiaomiMiMo/MiMo)定点确认 2025 公开。 | 不适用 | 无。 |
| SRC-MINIMAX | [中文博客](https://www.minimaxi.com/blog)、[英文博客](https://www.minimax.io/blog)、[Agent 技术博客](https://agent.minimax.io/docs/techblog)与中英文新闻第 9–10 页。 | 受阻 | 距离当前旧日的目录切片不足以重建一方历史索引。 |
| SRC-ARXIV | [09-16 原榜](https://web.archive.org/web/20240916025200id_/https://arxiv.org/list/cs/new)及 DataCite 当日窗口去重。按登记主题转 exact 论文或版本前后。 | 已检查 | 仅及约定范围。 |
| SRC-OPENREVIEW | 本日关键证据以一方出版原件、版本和原榜支持。 | 未触发 | 既停身份仍停。 |
| 表外：[Microsoft](https://techcommunity.microsoft.com/blog/microsoft-copilot-blog/announcing-copilot-pages-for-multiplayer-collaboration/4242701) | 由当日具名线索核官方产品与管理人员两份文章。 | 已检查 | 产品公告 `postTime` 为 09-16 08:00 PDT，落本窗。存续和共享属于文件层，未见新的 Agent 执行机制或性能对照。 |

[来源与当日停点](../_sources/daily-20240917/SOURCE_NOTES.md) · [原榜条目和版本处置](../_sources/daily-20240917/PAPER_NOTES.md)

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Adjoint Matching：区分初始条件路径归一和全局终点倾斜](https://arxiv.org/html/2409.08861v1) | 2024-09-16 | 分开固定初态下的路径优化、训练噪声条件和部署求解器。 3 + 2 + 2 = 7 | 深入完成 | 整合 `MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#终点偏好人口控制与逐步反馈对应不同目标) |
| [WikiAtomic：在同向证据中比较输入原子句和先验读出](https://arxiv.org/html/2409.08435v1) | 2024-09-16 | 固定问题和原子句，改变上下文长短并保留无上下文基线作为来源代理。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [HCoT：用显式训练序列监督隐藏推理槽](https://arxiv.org/html/2409.08561v1) | 2024-09-16 | 先用辅助模型训练思路压缩表示，再用回答模型沿实际槽位置消费。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [AIPO：让逐轮新参考的成对差进入偏好 margin](https://arxiv.org/html/2409.08845v1) | 2024-09-16 | 针对同一周期自产偏好样本，用冻结参考两侧的似然差调整优化门槛。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [CPL：把少数关键规划决策做成步骤级偏好](https://arxiv.org/html/2409.08642v1) | 2024-09-16 | 让搜索和验证为同一父状态下可比的候选规划步骤提供训练对照。 2 + 2 + 1 = 5 | 标准完成 | 仅报告 |
| [VLTP：用语言条件决定分割 token 的保留与回填](https://arxiv.org/html/2409.08464v1) | 2024-09-16 | 使同一图像按当前任务选择空间 token，再在后继 mask 解码恢复网格接口。 2 + 2 + 1 = 5 | 标准完成 | 仅报告 |
| [xTED：为已采轨迹做目标域分布适配](https://arxiv.org/html/2409.08687v1) | 2024-09-16 | 将既有轨迹有限加噪后交目标域学习的去噪器，分别保起点与核连续一致性。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [CLOVER：用视觉子目标误差重新规划或推进](https://arxiv.org/html/2409.09016v1) | 2024-09-16 | 把视频规划给出的子目标和实际观察配对，按进展选择继续执行或重规划。 2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [弱模型偏好：把标注者规模、置信和独立质量分开](https://arxiv.org/html/2409.08813v1) | 2024-09-16 | 将弱模型标注池与人工子集和不匹配样本对照，比较弱评和学生输出。 2 + 2 + 1 = 5 | 标准完成 | 仅报告 |
| [LA-RAG：按识别候选分歧检索声学 token](https://arxiv.org/html/2409.08597v1) | 2024-09-16 | 使用可对齐的语音词元而非仅文本作检索键，再比较 N-best 条件。 2 + 2 + 1 = 5 | 标准完成 | 仅报告 |
| [MT-LLM：把多说话人的指令目标与语音编码分开](https://arxiv.org/html/2409.08596v1) | 2024-09-16 | 把识别所有人、指定声源或语言对应的转录条件共用同一输入管线，验各任务冲突。 2 + 2 + 1 = 5 | 标准完成 | 仅报告 |
| [直接语音翻译的稀有词检索与示范](https://arxiv.org/html/2409.09009v1) | 2024-09-16 | 分别对照语音检索、文字检索、示范和额外数据的收益与开销。 2 + 2 + 1 = 5 | 标准完成 | 仅报告 |
| [密集奖励下的目标条件值函数约束](https://arxiv.org/html/2409.08724v1) | 2024-09-16 | 条件分开有界稠密奖励中可保的三角结构与实际网络近似。 2 + 2 + 1 = 5 | 标准完成 | 仅报告 |
| [Patch-Level Training v2：同一架构修改在两类 perplexity 上方向相反](https://arxiv.org/html/2407.12665v2) | 2024-09-16 | 新表把 patch 阶段局部目标与回 token 阶段指标分开，改善其中之一不保证整体受益。 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [Scores as Actions：把连续生成的 score 与动作价值分开](https://arxiv.org/html/2409.08400v1) | 2024-09-16 | 分别在有扩散噪声路径和确定性 sampler 定义中解释参考差的作用。 2 + 2 + 1 = 5 | 标准完成 | 仅报告 |
| [Diffusion Flow Matching 的两类误差分别进入终点 KL](https://arxiv.org/html/2409.08311v1) | 2024-09-16 | 在 Brownian bridge / 投影漂移配置下，显式保留学习误差与时间离散化。 2 + 2 + 1 = 5 | 标准完成 | 仅报告 |
| [CodeJudge-Eval v2：区分普通示例和带推理过程的判题示例](https://arxiv.org/html/2408.10718v2) | 2024-09-16 | 同一代码判题框架增加按难度拆分的一样例有／无解释对照。 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [MoDeGPT v3：更正 Type-I 压缩使用的矩阵与谱界](https://arxiv.org/html/2408.09632v3) | 2024-09-16 | 列选择的 leverage score 与重建误差界现在按同一版修正的谱对象计算。 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [ARC 推理分析 v2：把人工规则说明和已知测试输出拆开](https://arxiv.org/html/2403.11793v2) | 2024-09-16 | 增加受控的组合规则实验，单独量化知道输出与有人工说明会改变多少题目。 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [ResShift v2：增加去模糊对照，并具体拆恢复损失](https://arxiv.org/html/2403.07319v2) | 2024-09-16 | 分别比较重建损失、结构与随机种子，另对 GoPro 去模糊验证。 重要修订，不重复评分 | 深入完成 | 仅报告 |
| [DELTA v2：按不同模型和同一符号验证区分任务规划](https://arxiv.org/html/2404.03275v2) | 2024-09-16 | 补相同家庭场景中模型换代与符号约束下的规划对照。 重要修订，不重复评分 | 深入完成 | 仅报告 |

## 4. 证据与知识整合

### [Adjoint Matching：区分初始条件路径归一和全局终点倾斜](https://arxiv.org/html/2409.08861v1)

§§4.2–4.3 Eqs.21–25 对每个初态需各自除以条件配分，依赖初态时终点 tilt 一般不同。Prop.1 在指定过程族证明起终独立的条件，Theorem 1 为可重换部署噪声给出更具体的 σ²=2η_t 训练构造。§5.2 将冻结轨迹的回归与原伴随梯度分开。§7 受限 Flow/U-Net、Fig.2 低维示例、Table 2/8 近墙钟；App G Table 6 常数噪声多样性可更好，有限步、有限训练和 CFG 不承继理想终点保证。Ch24 已有 lean-adjoint 回归，现补回归所服务的目标归一条件。

### [WikiAtomic：在同向证据中比较输入原子句和先验读出](https://arxiv.org/html/2409.08435v1)

§§3–4 以 Wikipedia 原子句构成输入，比较不同原子句数量并校核抽取，比较输出原子句和所给内容／无文基线。§§5.1–5.5 将事实相容、位置、题型和模型设置分开，重叠是受限评价代理，不能识别神经模型内部来源或将未复述的信息一概归给参数。合成题、抽取与对照判断需要单独核，作者统计范围不能移作不同任务中的常数比例。

### [HCoT：用显式训练序列监督隐藏推理槽](https://arxiv.org/html/2409.08561v1)

§§3.1–3.4 Eqs.1–3 用 [CoT] 表示及对比目标拟合成由辅助模型产生的平均隐藏状态代理，主模型 SFT 交替消费内容和压缩状态，保辅助路径。§4 Tables 1–2 分任务、底座和对照单卡时间。已有显式 CoT 成本和正确率不能只按输出短乘算，双模型驻留、教师合成、不固定前向路径及可能丢失细节的反侧各自付费。仅受测数学、QA 等，不能把能解码成连贯步骤当因果忠实。

### [AIPO：让逐轮新参考的成对差进入偏好 margin](https://arxiv.org/html/2409.08845v1)

§4 Algorithm 1 每轮用上一阶段模型采候选与提供参考，当前训练不反传参考。Eq.6 把已定的 s_ref 放大为 (1+α)s_ref，改变 margin 而非按 token 数扣固定费用。Fig.2 与 §§4.2–4.3 Tables 2–3 同时观察长度控制和评分，另 App F 讨论参考似然与长度的相关，不足将长度和语义偏好全辨识。奖励排序、自采与能力回归各验证，不推广到任意蒸馏或自动愿意多写的用户。

### [CPL：把少数关键规划决策做成步骤级偏好](https://arxiv.org/html/2409.08642v1)

§§3.1–3.3 以有验证答案的良性推理样本收集搜索树，按 sibling 节点和后续价值组织 step preference，策略与价值分别迭代更新。§4 Tables 2–5 区分 SFT、Step-APO、迭代轮次及数学／多项选择。树搜、价值标注和评测提示差分别计费，作者群体的任务达分不能证明跨开放环境的规划正确或自动外部执行。

### [VLTP：用语言条件决定分割 token 的保留与回填](https://arxiv.org/html/2409.08464v1)

§§4.2–4.4 用任务相关表示作为 prune decoder 条件，选择与回填是两步，回填不恢复已跳过的计算。§5 Tables 1、4、5、7–8 在 RIO/COCO-Tasks 位置、率和微调条件中比较，过早删点有准确率反侧。RTX A6000 各组件时间与 FLOPs 分列，不从单组件缩减推出通用图文端到端加速。

### [xTED：为已采轨迹做目标域分布适配](https://arxiv.org/html/2409.08687v1)

§§4.1–4.2 将状态、动作、回报等前后轴分开读，按固定起始 transition 的轨迹编辑，再将输出送离线政策。§§5.3–5.6 与 App C.6 Table 12 区分模拟／普通台架、目标数据量和约束；固定初段有益，固定末段可反退。编辑得到的动作序列仍须实际系统验证，不能将得分换成跨设备确定动力学、现场安全或无源采集成本。

### [CLOVER：用视觉子目标误差重新规划或推进](https://arxiv.org/html/2409.09016v1)

§§3.1–3.3 Fig.3、Algorithm 1 将视频扩散计划、状态表示/距离与动作控制分责；距离读当前观察和预期子目标。§§4.2–4.4 Fig.8 的同规划器/策略开闭环比较和普通台架另计，距离阈值和视觉编码更换有敏感性。不能把相似度当绝对距离、把生成深度当传感器真值，或把有限目标实验写成实物部署安全保证。

### [弱模型偏好：把标注者规模、置信和独立质量分开](https://arxiv.org/html/2409.08813v1)

§§3.1–4.3 用人工一小部分先训练标注者，再在未标注部分提偏好，学生 DPO 与人工组比较；Figs.2–4、Table 1 及 App Table 11 区分人机一致子集和随机噪声。偏好奖励和 GPT-4 相对评审都只是弱代理，摘要和对话不能覆盖其他标签。规模小也不意味着不需要校验训练人口、标签来源或部署质量。

### [LA-RAG：按识别候选分歧检索声学 token](https://arxiv.org/html/2409.08597v1)

§II–III 以 CTC/AED 对齐建语音 token 索引，比对 N-best 分歧后保需要查询的部分，训练适配器消费语音和检索文字。§IV–V Tables I–II/Fig.2 比按训练集构索引、随机取样与无 pruning，CER 的得失随方言/索引规模。录音相似不证明语义正确，成本包括语音对齐、召回及额外输入，不从 CER 外推出通用小语种 ASR。

### [MT-LLM：把多说话人的指令目标与语音编码分开](https://arxiv.org/html/2409.08596v1)

§§II–IV 从模拟双/三人混合语音构任务，WavLM／Whisper 特征共同给语言模型。T1–IV 逐次分单/多说话人、双语/单语和 encoder/训练消融，原文未覆盖噪音、多样设备及真实交谈声源参数。按声源条件改善局部 WER 也不能当说话人身份鉴定或开放多通道可靠。

### [直接语音翻译的稀有词检索与示范](https://arxiv.org/html/2409.09009v1)

§§3–5 Tables 3–4 构稀有词池与训练删除对照，再比较同拍语音示例、文本转写示例和训练包含词的结果。§5.1、5.5 独立核未见说话人和包含示例时的时延；召回命中不是最终忠实翻译。按词目标与总体指标分开，结果只及作者任务、语言和池，不移作生产跨语种节省。

### [密集奖励下的目标条件值函数约束](https://arxiv.org/html/2409.08724v1)

§3.1–3.2 分目标是不是完整状态动作空间、如何投影以及最优/给定政策的值函数。§5 Fig.2 在基准中比较同类 quasimetric 模型的稀疏和稠密目标，五次重复而非普遍证明。奖励形状、适用 MDP 和任务代理需保留，这些典型良性环境不能代替任意真实控制安全或部署证明。

### [Patch-Level Training v2：同一架构修改在两类 perplexity 上方向相反](https://arxiv.org/html/2407.12665v2)

R515，[v1](https://arxiv.org/html/2407.12665v1) 已有分组平均、少步长后回 token 训练及前四表。v2 §3.7 Table 5 在 370M、90B tokens、同 patch 比例下研究输入/输出 linear mapping；两边都加令 patch PPL 159.17→86.50，token PPL 11.46→12.33。PPL 定义和阶段绑定，不能从改善代替总体能力、相同 FLOPs 或现成大规模调度。

### [Scores as Actions：把连续生成的 score 与动作价值分开](https://arxiv.org/html/2409.08400v1)

§3.1 Theorems 1–2 在相容随机过程和绝对连续条件下，用累计 score 差讨论路径正则及连续策略梯度。§3.2 Theorem 3 的 ODE 上界改用 H¹，实践为计算换成 L²，只是代理并另假设完美先验 score 与适当初态。已有分析不能把随机过程的路径 KL 等式直接用于无噪 ODE，不外推实际奖励调优质量。与 Adjoint Matching 的初态配分和冻结轨迹回归是不同命题。

### [Diffusion Flow Matching 的两类误差分别进入终点 KL](https://arxiv.org/html/2409.08311v1)

Cross #325 的 §3.1 Theorems 2–3 以固定耦合、有限矩、正则密度和给定离散点 drift 拟合误差为前提，用 KL 上界分模型与离散路径误差；较弱条件另有离端点的截断与其误差。该分析没有证明固定大网络、固定细分次数或普遍生成质量，也与 Adjoint Matching 奖励条件归一不同。核同日注册与本公告 Cross 位置，不当独立第二份分类文章。

### [CodeJudge-Eval v2：区分普通示例和带推理过程的判题示例](https://arxiv.org/html/2408.10718v2)

R542，[v1](https://arxiv.org/html/2408.10718v1) 已有按单元测试得到的良性 APPS 判题标签、三种难度及 Accuracy/Macro F1。v2 §4.3 Fig.6 与 App Table 7 将普通 1-shot 与带解释 1-shot 的比较单列。类别不均、未按格式回答、提示与模型变化均影响读数，命中既有测试不证明代码总体正确或安全。只采用良性评估协议。

### [MoDeGPT v3：更正 Type-I 压缩使用的矩阵与谱界](https://arxiv.org/html/2408.09632v3)

R538，[v2](https://arxiv.org/html/2408.09632v2) 到 v3 的 §3.2 / Algorithm 1 / 相邻定理，列采样和最优投影把原 Cσ^(1/2) 更正为 Cσ，误差界加入逆矩阵谱范数及平方尾谱。仅限该模块重建、给定统计矩阵和足够的谱条件，病态统计矩阵可放大界，不当通用层压缩质量或新端到端量化结果。不同版的公式与证明不能混用。

### [ARC 推理分析 v2：把人工规则说明和已知测试输出拆开](https://arxiv.org/html/2403.11793v2)

R450，[v1](https://arxiv.org/html/2403.11793v1) 有 CoT/LtM/ToT 及 DSL 组合分析。v2 §§3.2.2–3.2.4 Tables 3–4 拆两种附加信息，给测试输出本身就改变任务；更新的人类与模型结果、重复与样本筛选仍按原配置。这里只采用对照可见输入的实验，不把已见输出分支当未见 ARC 正常正确率或可靠内部步骤。

### [ResShift v2：增加去模糊对照，并具体拆恢复损失](https://arxiv.org/html/2403.07319v2)

R445，[v1](https://arxiv.org/html/2403.07319v1) 已有 4 步的感知损失加速、Swin 局部注意和主要超分/修复。v2 新 Tables I–IV 供注意力类型、L1/L2、感知损失与种子口径，附录 D 的 Table XIII 测固定 GoPro 配置，与既有超分任务分开。单超分和去模糊测试不能推所有噪声、高清几何或通用训练/推理速度。

### [DELTA v2：按不同模型和同一符号验证区分任务规划](https://arxiv.org/html/2404.03275v2)

R466，[v1](https://arxiv.org/html/2404.03275v1) 已把场景图、子目标分解、形式化规划和验证分环。v2 §IV Tables II–III 分场景与有无分解，改用 GPT-4o 为主行，并增加 GPT-4-turbo 与 Llama-3.1-70B；GPT-4-turbo 已在 v1 作为主对照，不从两版配置差异直接归因。只采用良性家庭模拟的计划验证率与时间，符号规则、场景动作可达和真实机器人能力各有独立验证。

## 5. 缺口与下一步

**本窗终态保留项。** 下列缺口不用于正面证据、Books 或无遗漏断言。收到对应原件或明确授权时按 §2 定点重开。

- OpenAI Research、Anthropic、Google、FAIR、智谱、Seed、ERNIE、MiniMax 的旧日级目录缺口见 §2 和来源说明。若得到本窗具名原始工件或有界历史日期页，只恢复受影响来源和相关候选。
- Kimi 的联网搜索旧 changelog 仅月级，仍缺可定位到自然日的同期技术原件。已有站点验证停点保持，具体公告或同期作者接口取得时单项恢复。
- 腾讯混元全源用户明确停止，登记入口与同身份均未请求。以前遇验证或用户停止的 OpenReview 身份保持停查。

**窗外归属。** Meta 的 [Bento](https://engineering.fb.com/2024/09/17/data-infrastructure/inside-bento-jupyter-notebooks-at-meta/) 原字段 2024-09-17T17:53:56Z 即北京时间 09-18 01:53:56，按该天另核 Notebook 运行时实质差额。Seed-Music 的原稿属于 09-17 公告日，避免复算 09-13 作者目录信号。Gemini AI Studio 09-17 日志的 Colab 事件另核日期和导出兼容。Anthropic Contextual Retrieval 的材料交实际公开日复算。

## 6. 复核

复核者：Codex 主会话（非作者）。

结论：通过

复核当期 314／70／227 原榜、752 个登记的日期角色与 14 个日源实际停点。15 个首次正文、6 个重要修订逐项核定，确认按初态的条件归一、隐槽额外模型、语言剪枝与回填、声学召回、随机条件误差，以及 Patch PPL 反向、MoDeGPT 谱对象、ARC 两类附加信息等边界。ResShift、CodeJudge、DELTA 由相邻精确版本定差，不从协议新增推通用净加速或正确性。

排除抽核来源的 Microsoft 原具名换路、Bento 窗外、原题 #68 与扩展 SGFormer、R554 三张不变 H100 表，以及 R563 DemoStart 同核。当时的 Copilot Pages 作者公告补出精确 09-16，标题交付仅具持久页面、协作及组织文件治理，未给新的模型、代理执行或可比效果。已停止和缺历史原件的来源停在 §5。其余明确排除不声称逐项复查。

Ch24 实际比较写前与写后全文，只有 signed-flow 和 lean-adjoint 间的一段及空行；上下 FOCUS 交接和唯一来源标记一致。独立对照了 §§4.2–4.3 Eqs.21–25 的训练噪声与终点条件。Git index 对象仍为 `253632229bdf4856c88ab1f7a4a1d5e14f3795c6`。最终 V3、相对锚点、工作树和 index 空白检查通过。
