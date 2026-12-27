# Daily Research — 2023-06-20

**规范：** V3  
**窗口：** 2023-06-19 ～ 2023-06-19  
**状态：** 完成  
**Books：** 纳入本次  
**检查时间：** 2026-12-22T11:31:00+08:00

## 1. 结论

恢复了北京时间 06-19 的 arXiv CS 官方榜，492 为原榜条目数（含交叉和替换）；19 个候选家族均已审阅和独立复核。LOMO 将全局范数或 FP16 溢出检查与实际更新拆为两趟反传，现只整合到 [Ch36 梯度物化](../../../../books/part-04-training-system/36-distributed-training.md#gradient-不必在-backward-与-optimizer-之间完整物化)，原 Ch39 插入已移除，[实际写后](../_sources/daily-20230620/FIRST_EVIDENCE_REVIEW.md#188-实际写后通过)通过；另 18 项为已有覆盖或仅报告。不能确认 MODeL 新版实验是否在本窗公开，隔离为外部保留项。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [官方 RSS](https://openai.com/news/rss.xml) 解析 2023-06 的日期条目；相邻相关 API 版在 [06-13](https://openai.com/index/function-calling-and-other-api-updates/)，下个 RSS 日期 06-28；本窗无条目 | 已检查 | RSS 不等同于历史独立 Research 目录快照 |
| SRC-ANTHROPIC | 实读 [06-18 Research 归档](https://web.archive.org/web/20230618082011id_/https://www.anthropic.com/research)，首条为 05-24；后续请求仍跳该档。另取 News 可见 06-13、07-11 端点 | 受阻 | 有界检查已做；缺可裁 06-19 的 Research 目录或具名原件 |
| SRC-GOOGLE-AI | [Google 六月 Blog](https://www.research.google/blog/2023/06/)第一页已越过当日，CVPR 具名稿有早本。[DeepMind 06-09](https://web.archive.org/web/20230609152531id_/https://www.deepmind.com/research/publications)及 [06-28 Publications](https://web.archive.org/web/20230628063015id_/https://www.deepmind.com/research/publications)首页 25 题均为 05-29 或更早。[RoboCat](https://deepmind.google/blog/robocat-a-self-improving-robotic-agent/)明确 06-20 | 受阻 | 无可切出 Google/DeepMind 06-19 新收录原件的分组页；实见空档不是无发布证明 |
| SRC-META-AI | [当月博客页](https://ai.meta.com/blog/?page=6) 核 [Voicebox 06-16](https://ai.meta.com/blog/voicebox-generative-ai-model-speech/) 和 06-29 的相邻发布；[研究页 MODeL](https://ai.meta.com/research/publications/model-memory-optimizations-for-deep-learning/) 标 06-19，已比对 2022 年旧稿 | 受阻 | 需给新版特有实验定位早本或北京时间可界定的公开页；博客不替代论文目录切片 |
| SRC-QWEN | [通义千问官方 04-11 邀测/公布](https://www.alibabacloud.com/en/press-room/alibaba-cloud-unveils-new-ai-model-to-support?_p_lc=1) 与 [Qwen 官方开源发布日期表](https://qwenlm.github.io/blog/qwen/)（Qwen-7B 08-03）分开；现行 Blog 同期入口未恢复 | 受阻 | 不把无开源版当成产品不存在；仅核当窗通义模型技术公告/版次 |
| SRC-DEEPSEEK | [官方 Research](https://www.deepseek.com/)当窗历史切片未恢复；[现存 GitHub 仓库升序](https://api.github.com/orgs/deepseek-ai/repos?type=public&sort=created&direction=asc&per_page=3)的最早可见 DeepSeek-Coder 仓建于 2023-10-20，仅为现存仓元数据 | 受阻 | 缺 2023-06-19 可读的官方原研究入口、日期有界的公告或同期代称原件；不能从现存仓创建日推出当时不存在或无命中 |
| SRC-MOONSHOT | [官方组织升序](https://api.github.com/orgs/MoonshotAI/repos?type=public&sort=created&direction=asc&per_page=3) 显示 03-28 已有组织壳和网页仓；当窗截止前网页仓主线无提交，组织说明最后返回 03-28 维护记录；[平台博客](https://platform.kimi.com/blog) 未恢复到同期 | 受阻 | 不把仓壳当发布。需可读的当窗 Moonshot 机构技术公告原件或站点铺设边界 |
| SRC-TENCENT-HUNYUAN | 本次按用户指令保持暂停，未访问 | 受阻 | 本轮授权不含此源；未检查，不恢复 |
| SRC-ZAI | Research 当代入口未恢复到同期；[ChatGLM-6B](https://github.com/zai-org/ChatGLM-6B) 和 [ChatGLM2-6B](https://github.com/zai-org/ChatGLM2-6B) 现存默认分支按 UTC 等价窗查询均空；第二代不是 06-19 发布 | 受阻 | 查同窗官方目录/公告，空开发切片不代替公众站点 |
| SRC-BYTEDANCE-SEED | [英文论文 2023 年筛](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&query=&page_token=0&count=20&order_desc=true&publish_year=2023&research_area_id=&work_team_id=)实回 11 条、无下一页，夹界 06-12/08-27 UTC；偏移 11、中英文博客及中文论文同年筛为空。具名 CVPR 前身题目有 [1 月原稿](https://arxiv.org/abs/2301.11116v1) | 受阻 | 现代目录非同期；缺 06-19 早期团队目录、旧接口差异条目或同日原件 |
| SRC-BAIDU-ERNIE | [官方 ERNIE](https://github.com/PaddlePaddle/ERNIE) 默认与 develop 当窗提交列表为空；[百度披露](https://ir.baidu.com/static-files/57040d53-594b-43af-b885-8362db120c05#page=6)把 3.5 发布写为 May 2023（仅月）。PaddleNLP 四提交定点有三笔 public develop push；实际 PEFT/LLaMA 变更是既有结构的兼容和样例基准，不是 ERNIE 发布 | 受阻 | 当窗 ERNIE 具体公告或旧站点边界未定；精确开发证据见[补查](../_sources/daily-20230620/DISCOVERY.md#cvpr-与机构补查同版的公开边界) |
| SRC-XIAOMI-MIMO | [MiMo 正式仓](https://github.com/XiaomiMiMo/MiMo) 及[组织仓首项元数据](https://api.github.com/orgs/XiaomiMiMo/repos?type=public&sort=created&direction=asc&per_page=3) 以 2025 项目起点为界 | 不适用 | 只对 MiMo 来源，不外推给整个小米 |
| SRC-MINIMAX | [官方披露](https://www.hkexnews.hk/listedco/listconews/sehk/2025/1231/2025123100026_c.pdf#page=212)载 2022 abab1 与 2023-06 Talkie 月级里程碑；当前 Blog/仓与产品 FAQ 无 06-19 技术正文 | 受阻 | 仅核当窗核心模型、系统技术说明；产品月份、晚版 App 或现代技术博客均不是日级证据 |
| SRC-ARXIV | [2023-06-19 当窗榜](https://web.archive.org/web/20230619150453id_/https://arxiv.org/list/cs/new) 1–492（#295 起交叉、#334 起替换），首/末窗内回放正文一致；按 12 分类主题投影、有界标题补检及[末批替换比对](../_sources/daily-20230620/DISCOVERY.md#主题补检止点与末批复核)收束，作者锁定 19 家族 | 已检查 | 仅限约定主题、具名补查与所列榜源；不是整榜逐项题摘或无遗漏证明 |
| SRC-OPENREVIEW | 因 MODeL 同家族正式版触发，[会议记录](https://openreview.net/forum?id=9v29agPZkj) 浏览器及两个 API 均进验证；可读 [PMLR 正式版](https://proceedings.mlr.press/v202/steiner23a.html)不定 Meta 叶页首公开，见[回放止点](../_sources/daily-20230620/DISCOVERY.md#机构回放止点) | 受阻 | 仅接受可定日的同实验公开版，不扩其它 ICML 论文 |
| 表外：[CVPR 2023](https://cvpr.thecvf.com/Conferences/2023/workshop-list) | Vancouver 06-19 09:00 PDT 基础模型/具身 workshop 已为 06-20 北京；[06-18 PDT 生成 workshop 当窗尾段](../_sources/daily-20230620/DISCOVERY.md#cvpr-与机构补查同版的公开边界)三份原 PDF 与 06-12 公开仓树同 SHA-256，另三名早本；均不从现场展示重算首次公开 | 已检查 | 有界主题补检，不是全部会场或整届论文 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Understanding Parameter Sharing in Transformers v1](https://arxiv.org/pdf/2306.09380v1) | 2023-06-19 | #14：分开共享造成的计算增长与收敛收益；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`MODEL-TRANSFORMER-LAYER` [Ch17 共享权重后的尺度与状态](../../../../books/part-02-model/17-transformer-layer.md#共享权重后的尺度与状态) |
| [Recurrent Memory Decision Transformer v1](https://arxiv.org/pdf/2306.09459v1) | 2023-06-19 | #39：拆分分段递推状态与有效历史增长，比较更多状态槽与更多段；2 + 1 + 2 = 5 | 标准完成 | 仅报告：特定离线仿真策略的条件验证，不写成更大 VLA 的记忆选型 |
| [Block-State Transformer v1](https://arxiv.org/pdf/2306.09539v1) | 2023-06-19 | #78：在单层让块内 Attention 读取可并行构造的 SSM 历史；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MODEL-LONG-CONTEXT` [Ch22 Hybrid 与迁移](../../../../books/part-02-model/22-long-context.md#hybrid-与迁移明确两类状态怎样共同承担历史) |
| [Emergent Asymmetry of Precision and Recall v1](https://arxiv.org/pdf/2306.09618v1) | 2023-06-19 | #116：高维估计偏置会倒置生成保真和覆盖解释；2 + 1 + 3 = 6 | 标准完成 | 仅报告：特定 k-NN 估计器的评价负控，不改通用指标规则 |
| [CLIPSonic v1](https://arxiv.org/pdf/2306.09635v1) | 2023-06-19 | #123：用视觉建立音频生成条件，用独立 prior 缓解文本/视觉表征不匹配；2 + 2 + 2 = 6 | 标准完成 | 仅报告：特定生成器和自然声响数据的共享空间诊断 |
| [ReactGenie v1](https://arxiv.org/pdf/2306.09649v1) | 2023-06-19 | #129：只收论文对对象状态 DSL 的能力支持和失败分母，不算 5 月组件首发；2 + 1 + 2 = 5 | 标准完成 | 仅报告：小样本交互与 parser 边界，不新增通用工具权限规则 |
| [Semi-Offline Reinforcement Learning for Optimized Text Generation v1](https://arxiv.org/pdf/2306.09712v1) | 2023-06-19 | #157：用固定参考与局部 token 探索折中 rollout 成本和训练支持；2 + 2 + 2 = 6 | 标准完成 | 仅报告：原设定依赖并行填空和参考轨迹，不替常规后训练 rollout |
| [Parameter-efficient is not sufficient v1](https://arxiv.org/pdf/2306.09729v1) | 2023-06-19 | #164：独立 adapter 反传路径不必跨冻结主干，区别参数少与激活少；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`TRAIN-LORA` [Ch30](../../../../books/part-04-training-system/30-lora.md) 冻结主干前向与窄旁路对照 |
| [Full Parameter Fine-tuning for Large Language Models with Limited Resources v1](https://arxiv.org/pdf/2306.09782v1) | 2023-06-19 | #188：反传中更新并释放梯度，改写训练状态驻留与全局预检的边界；3 + 2 + 2 = 7 | 深入完成 | 整合：`TRAIN-DISTRIBUTED-TRAINING` [Ch36 梯度物化](../../../../books/part-04-training-system/36-distributed-training.md#gradient-不必在-backward-与-optimizer-之间完整物化)，实际 POST 通过 |
| [Unlocking the Potential of User Feedback v1](https://arxiv.org/pdf/2306.09821v1) | 2023-06-19 | #203：分开模拟满意度作为学习信号、模拟器的宏指标和外部人评；2 + 1 + 2 = 5 | 标准完成 | 仅报告：小规模任务对话结果，不以模型代理替代真实满意度 |
| [Are Large Language Models Really Good Logical Reasoners? v1](https://arxiv.org/pdf/2306.09841v1) | 2023-06-19 | #212：把答案正确与理由正确、完整分开估计并检查复杂度切片；2 + 1 + 2 = 5 | 标准完成 | 仅报告：限定旧 API 与普通题的覆盖，不认证真实机制或能力排序 |
| [Energy-Based Cross Attention for Bayesian Context Update v1](https://arxiv.org/pdf/2306.09869v1) | 2023-06-19 | #226：采样过程中跨注意力层间更新条件文本表示、每步重置；2 + 2 + 2 = 6 | 标准完成 | 仅报告：选定 Stable Diffusion 层级控制分支，机制和成本不外推 |
| [Demystifying GPT Self-Repair for Code Generation v1](https://arxiv.org/pdf/2306.09896v1) | 2023-06-19 | #237：对齐生成 token 预算、分开反馈者和修复者，以普通程序题定位自改收益；2 + 1 + 3 = 6 | 标准完成 | 已有覆盖：`AGENT-REFLECTION` [Ch80](../../../../books/part-07-agent/80-reflection.md) 的同预算反馈负控与 executor 匹配 |
| [Generative Relevance Modeling v1](https://arxiv.org/pdf/2306.09938v1) | 2023-06-19 | #257：用真实库近邻的 rerank 分数给合成扩展加权；2 + 2 + 2 = 6 | 标准完成 | 仅报告：早期 query expansion 实证，不改 RAG 证据身份或线上预算原则 |
| [Investigating Prompting Techniques for Zero- and Few-Shot Visual Question Answering v1](https://arxiv.org/pdf/2306.09996v1) | 2023-06-19 | #282：固定 BLIP2 分开 text-only ICL、caption 与 rationale 协议并给负结果；2 + 1 + 2 = 5 | 标准完成 | 仅报告：局部提示反证，不改跨模型能力选择 |
| [Robot Learning with Sensorimotor Pre-training v1](https://arxiv.org/pdf/2306.10007v1) | 2023-06-19 | #288：比较时序/模态联合遮盖与单轴遮盖对普通积木操作适配的影响；2 + 2 + 2 = 6 | 标准完成 | 仅报告：固定机器人/示例覆盖的受限设计验证 |
| [MagicBrush v1](https://arxiv.org/pdf/2306.10012v1) | 2023-06-19 | #291：只收论文的编辑输入协议、累积错误和指标分歧，不重收更早数据发布；2 + 1 + 2 = 5 | 标准完成 | 仅报告：人工筛选合成目标的编辑评价实例，不另写评价规范 |
| [Just One Byte (per gradient) v1](https://arxiv.org/pdf/2306.10015v1) | 2023-06-19 | #294：共享扰动方向把分布式适配消息换成投影标量；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`TRAIN-DISTRIBUTED-TRAINING` [Ch36 降低同步频率](../../../../books/part-04-training-system/36-distributed-training.md#降低同步频率先定义局部更新再定义聚合) |
| [Trained Transformers Learn Linear Models In-Context v1](https://arxiv.org/pdf/2306.09927v1) | 2023-06-19 | #330（交叉）：区分分布内最优训练、提示内回归与协变量变化下的失效；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`WORLDVIEW-LLM-INTELLIGENCE` [Ch8 任务分布与先验](../../../../books/part-01-worldview/08-why-llms-show-intelligence.md#任务分布与先验决定程序适用在哪里) |

目前 19 个家族。表中公开日为[本窗官方榜](../_sources/daily-20230620/DISCOVERY.md#src-arxiv官方榜恢复)的精确 v1 论文事件，不是 06-15/16 提交日；#129/#291 的早期工程/数据版本另见[独立日期锚](../_sources/daily-20230620/DISCOVERY.md#后续具名初筛与替换版本)。全部证据已复核，见 §6。

## 4. 证据与知识整合

### [Understanding Parameter Sharing in Transformers v1](https://arxiv.org/pdf/2306.09380v1)

§3/Table 1 区分层、并行分支、权重矩阵三种共享：相同参数总量仍可增加算量；以深度倒数表示的并行性与实际多分支库执行效率也不同。§4/Table 5 在 WMT14 En–De 比较 63M 原版 27.56 BLEU、联合调整超参后 28.62、跨层共享 28.27；共享上直接套该超参先爆 loss，加 L2 才到 28.69。联合改变 LR、warmup、有效 batch 和训练步数，不识别单一因果；Table 2 FLOPs 用源/目标各 30 tokens、32K 词表的单样本，时间是 En–De 归一到单 V100 的 GPU-hours，不能把约半单样本 FLOPs 当约半总训练费。Table 7 更高共享次数亦有反退。Ch17 实际已有共享轮数、独立深度、梯度稳定及展开成本分账；本例不另写翻译配方。

### [Block-State Transformer v1](https://arxiv.org/pdf/2306.09539v1)

§3/Figs.1–2：先以 FFT 卷积构造因果 SSM 位置输出，再让本块跨注意力读压缩上下文。SH/MH 读本块状态时需遮蔽未来位置；MF 从前一块末位置取不同滤波器输出。这样替换 BRecT 串行的跨块状态构造，不等于局部块可以读完整历史。§4/Table 1 的约 200M 组 SH:S4 对 BRecT，PG19 PPL 11.57 vs 11.55（两组所列 ±1.1），arXiv 2.51 vs 2.36；不是全任务质量提高，TPUv4 训练预算不同，只有约 200M PG19 给三 seed 误差。Fig.3 由 4K 训练到 65K 评价时结构化 S4 和非结构化 MF 分支不等价；Fig.4 的 SH 6–11×、MH 3–4× 是 JAX GPU 单层 forward、窗 128、状态 16、16 heads、SSM 输入宽 512 的局部对照，GPU 型号/并发/SLO Not Disclosed，不是 decode 或整模保证；§5 还报告 TPU FFT 瓶颈。Ch22 已承载压缩历史进局部 Attention、同层级联和融合读出、长短场景及全部开销，BST 只补历史例证。

### [Full Parameter Fine-tuning for Large Language Models with Limited Resources v1](https://arxiv.org/pdf/2306.09782v1)

§3.2/Alg.1 把无动量 SGD 的参数更新放进反传，梯度可用后更新即释放；原实现声称最多保留一份参数张量的梯度，非零梯度内存、非不做反传，参数共享需另设 hook（脚注 2）。§3.3：逐值裁剪可改方向；若要全局 norm 或 FP16 溢出时整步跳过，先反传做检查、不写参数，再反传做更新，两类检查可同趟完成；不能把跨微批累积或跨 rank 归约所需的梯度误当作已经可消费。§4.1/Table 1：7B、512 tokens、batch 8 且 AC 开启时 102.20/51.99/14.58 GB（AdamW/SGD/LOMO）；LOMO 梯度栏 0.24 GB，不能把 optimizer states、激活重算或报告摘要的不同分母归因于梯度立即释放。§4.2/Table 2：ZeRO-3/PCIe 的 8×24 GB RTX 3090 上 65B、长度 1024、batch 1，峰值 19.18 GB/卡、4.93 token/s/卡；7B LOMO 用 1 卡、另两例用 8 卡，per-GPU 倍率不是同拓扑因果。§4.3/Table 3 固定 sampled SuperGLUE 六项、单随机种子下择优，7B MultiRC 和 13B MultiRC 仍低于 LoRA，不能签质量等价或生产可用。

**Books 整合生效。** [Ch36 梯度物化小节](../../../../books/part-04-training-system/36-distributed-training.md#gradient-不必在-backward-与-optimizer-之间完整物化)原有即时消费、hook 粒度、累积和全局裁剪边界不变。Ch39 原插入的正文和注记已定点移除。按[修订 PRE](../_sources/daily-20230620/FIRST_EVIDENCE_REVIEW.md#188-ch36-修订写前通过)写入唯一段落：第一趟聚合检查而不写参数、检查通过后再反传并消费梯度，支付额外反传和相应激活开销。原 hook 与此前 DeAR 保留，无额外注记；[非作者实际 POST](../_sources/daily-20230620/FIRST_EVIDENCE_REVIEW.md#188-实际写后通过)确认新段及两侧通过，已释放本段窄写 ownership。

### [Just One Byte (per gradient) v1](https://arxiv.org/pdf/2306.10015v1)

§2/Fig.1/Alg.1：各端对正负扰动分别前向，种子按参与机、迭代和例子身份构建；广播投影标量，以同顺序重建各端方向并在迭代末再次同步。§3/Figs.2–3 仅四端、OPT-6.7B/SST2，forward-only 16,000 个投影估计，普通训练约少 2.5 倍估计步，两套估计步不等相同前向数或端到端耗时；持出 accuracy 按累积模式比较。单 byte 是压过的投影值，不含身份、等待、全互发及浮点恢复；Fig.2 的普通全梯度通信量从单机推算，非真实四端总网量实测。未测等预算 LoRA 训练，也不主张隐私。Ch36 已有同步零阶归约与去中心化重建两分支，明确区分 seed/标量与整网成本、应用顺序和更新边界；不另重复写早期原型。

### [Trained Transformers Learn Linear Models In-Context v1](https://arxiv.org/pdf/2306.09927v1)

§§3–4 的单层线性注意力，在无噪声线性训练标签、Gaussian 特征、特定平衡小尺度初始化和总体 loss 梯度流下收敛到全局最优（Thm.4.1），不是有限数据/SGD 或任意注意力的保证。Thm.4.2 在测试示例同类协变量且提示足够长时才与最佳线性预测器竞争。§4.2 的等比缩放反例保留真实关系不变，训练时协方差尺度却不能抵消新示例的样本协方差，故近似 OLS 的同分布表现不等实际运行 OLS。§4.3/Thm.4.5 更换为独立正对角协方差族后仍可达其总体最优，但固定学到的总体归一化不保证逐任务恢复，增加示例也不能自动补这个差额。Ch8 已分开已学结构/当下输入与独立 shift 评估，并另说明解析参照与优化选中机制不是一回事，保本文为受限可反证的例子，不另加定理段。

### [Emergent Asymmetry of Precision and Recall v1](https://arxiv.org/pdf/2306.09618v1)

§§3–4/Figs.1–3 用内外等距的参考/候选支持分离几何偏置，传统 k-NN 球估计的 precision 与 recall 向相反方向饱和；两项分别与其补侧定义取最小值，降低该不对称。§5/Figs.4–6 进一步在 ImageNet VGG16 的 CelebA/CIFAR10 表征调尺度与原图调对比度，后者仍有不对称，因输入变换不保证表征等距。额外估两类支持并依赖 embedding、样本和 K；不等人评，不能替换所有生成指标。保作 Ch66 对 scorer 敏感性的具体反证，不写数学通用结论。

### [ReactGenie v1](https://arxiv.org/pdf/2306.09649v1)

§3/Fig.4 让语音经 parser 生成 DSL、触摸和 UI 贡献可引用的对象状态，仅解释开发者标注的方法/属性，不生成任意 JavaScript。5 月 registry 已有同家族 parser/interpreter，论文增量在 §4.2.3 的失败分母：172 个目标命令仅 101 个得到 demo 支持，正确 91/101；余组既有近似替代也有引用不存在的方法；§4.3 的 16 人只能支持三个演示的局部交互比较。新增工作依赖对象 schema、标注及 parser，超出支持的当前状态并不能靠一段可解析 DSL 弥补。不另写 Ch78 工具权限。

### [Semi-Offline Reinforcement Learning for Optimized Text Generation v1](https://arxiv.org/pdf/2306.09712v1)

§3 用固定文本填未遮盖位置，只在被遮位置采样，mask 作为状态观察，探索空间和并行化随之受约束。§4/Tables 1、3–4：SQuAD 8K 的优化时间 14.7 min、BRIO 18.8、AVG 121.0，但 SAMSum 8K 的 8.9 vs BRIO 9.3 差小，XSum R-L 40.52 仍低于 BRIO 40.60。比较限定 BART-large/T5-large/Pegasus-large 和 BLEU/ROUGE 等对应任务，不把理论 FP 口径当完整墙钟；App.E 长连续 mask 有重复与连贯性不足。固定轨迹生成和适配亦计费，本例不是开放域 LLM 的等效 rollout。

### [Energy-Based Cross Attention for Bayesian Context Update v1](https://arxiv.org/pdf/2306.09869v1)

§3/Algs.1–3：现一步用前一 cross-attention 层的能量梯度结果更新条件，再交下一层；下一去噪步从 CLIP 条件重置，不在时间步间滚动。Appendix D Table 1 与 E Figs.8–9 分开语义和结构：一个编辑切片的 CLIP-Acc 81.1% 高于 pix2pix-zero 71.2%，结构距离 0.052 却差于 0.028；部分基线取自文献，各任务超参不同。复用 Q/K/attention 不证明额外算术无代价、单层更新也非最优收敛；无可比端到端时延，不以论文示例替代 Ch24 一般采样合同。

### [Demystifying GPT Self-Repair for Code Generation v1](https://arxiv.org/pdf/2306.09896v1)

§3.2 的 pass@t 以含候选代码、修复和反馈的期望采样输出 token 标横轴，不含所有输入、测试运行和人为成本；冻结大树 bootstrap 有偏。基于 300 个普通 Python APPS 题，Figs.3–5 同预算 GPT-3.5 自改不超独立采样，GPT-4 部分配置才改善；换强反馈者对原生成者只小幅改变该比较。Table 1 的 52.60% 人反馈 vs 33.30% GPT-4 反馈源自 20 个偏易题的失败片段及特定执行测试，不是人机端到端总成本结论。Ch80 已把同预算无有效反馈、执行反馈是否可行动及消费者匹配写入论证。

### [Generative Relevance Modeling v1](https://arxiv.org/pdf/2306.09938v1)

§§3–5/Figs.1–2/Table 1：GPT-3.5 每题多子题生成 50 份扩展文书，先按 BM25 到真实库找近邻，再以 MonoT5 等把真实文书相关度回传给伪文书。Robust04 descriptions，GRM-T5 MAP/R@1k 0.342/0.805 对 GRF 0.318/0.776；CODEC R@1k 则 GRM-T5 0.848 不及 Uniform 0.850；gold 为不可部署的 oracle，部分题 oracle 也不召回。是两语料、三切片的 first-stage ranking，生成与 rerank 均付费，未测端到端答复真实性和费用。只保检索对照实例。

### [Investigating Prompting Techniques for Zero- and Few-Shot Visual Question Answering v1](https://arxiv.org/pdf/2306.09996v1)

§4/Tables 2–6：text-only 5-shot 可拖累标准 VQA，却与 caption 搭配时有受限收益；输入信息和提示格式不是一个处理。AOKVQA 上 BLIP2 FLAN-T5XL 标准 48.61，先给 rationale 再答 39.23，加五个 rationale 示例 43.75；两阶段将 rationale 放前可回到 46.48，40 采样投票仍未超过标准。只对相应 BLIP2、所测数据和格式成立；未隔离计算、解释真实性或其它 VLM。

### [Robot Learning with Sensorimotor Pre-training v1](https://arxiv.org/pdf/2306.10007v1)

§3/Figs.2–3：分别编码视觉 latents、关节和动作，用共享时间坐标，遮盖位才计重建损失；适配改为在末动作 mask 上读出后续输出。§6/Figs.5、7–8 的同视觉编码器、同 sensorimotor 架构比 scratch；单模态或整时刻遮盖弱于随机 token 遮盖，积木 stacking 受益较大，单一 picking 的冻结线性读出仅 43.75%。使用 Franka 台面示教、每个设置 16 轮真实试验，训练预算各自调参；不外推新本体、新场地或安全保证，不另写 Ch26。

### [MagicBrush v1](https://arxiv.org/pdf/2306.10012v1)

§3/Figs.2–3 的人工描述、mask、迭代筛选与 DALL-E 2 生成合成目标共同构成监督；10,388 次编辑，最多三轮，约每 turn 1 美元含标注和生成，不是人工逐像素制作。§4/Tables 2–5 区分单轮用真中间图和多轮使用自身输出、有无 mask，以及逐像素/CLIP 与人评；Table 4 编辑一致性胜出数 51 vs 未适配 33，但不把低 L1 或某个 CLIP 指标直接解释为更忠实。每任务抽 100 例、五位评者分配评估；App.B 缺全局风格编辑。只采论文详评，不重收更早项目/数据事件。

### [Recurrent Memory Decision Transformer v1](https://arxiv.org/pdf/2306.09459v1)

§4/Figs.2–4 同时沿段传递可读/可写的 memory tokens 和 Transformer-XL 旧 hidden，不能把结果归为纯固定容量 token 记忆。§5/Table 1 比普通 DT/DT-XL，在 Pong 平均 17.1 vs 16.5/16.6，波动不能省略；Table 2 D4RL Medium-Expert Walker2d 为 84.7 vs 108.1（DT），并非统一收益。§6/Figs.5–6 在固定 Atari 评估（每三次运行各 10 条轨迹）区分增段与只放大段长，后者无同等改进；增加记忆槽在四项中三项不改善。仍支付段内 Attention、读写和缓存，只作条件案例。

### [CLIPSonic v1](https://arxiv.org/pdf/2306.09635v1)

§2/Fig.2：训练以无文本视频的 CLIP 图像向量控制 mel diffusion、BigVGAN 解码；推理直接换 CLIP 文本虽可运行，但输入分布不匹配，预训练 prior 先把文本映向图像条件可缩差。§4/Tables 1–3 在 guidance 1.5 时 MUSIC FAD 由 19.30 降至 13.51，CLAP 却 0.284→0.254，主观相关性约 3.87→3.91 有重叠；图像条件、文本音频配对的基线不能并为等输入对照。prior 和 vocoder 自有数据/推理成本，不证明没有配对需求的普遍质量或实时。

### [Parameter-efficient is not sufficient v1](https://arxiv.org/pdf/2306.09729v1)

§3/Figs.2–4：原 Swin 主干前向提供各层特征，独立适配路径负责反传，继承降采样、FPN 前 norm 等仍有适配代价。§4/Table 2 Swin-L Pascal VOC，E3VA 4819 MB vs LoRA 10127 MB，但 box AP 86.5 vs 87.5；ADE20K 基础 E3VA 49.64 vs full 52.10 mIoU。Table 4 中 1080Ti 可行点是 Swin-L Cascade Mask R-CNN、每卡 batch 1，batch 2 不可。Ch30 现已用 QST 描述同一“主干只前向、窄旁路反传”选择和质量反退；保视觉旧例，不另写。

### [Unlocking the Potential of User Feedback v1](https://arxiv.org/pdf/2306.09821v1)

§3/Fig.2 先监督训练普通任务型对话模型，再以 LLM 模拟的满意度优化回复。Table 1 的 MultiWoZ few-shot ChatGPT 模拟评分准确 78.1、宏 F1 21.1，监督 BERT 85.4/27.1，评分中档约占九成；模型只看回复的条件也不等使用者真实体验。Table 2 的 UGRO/no-feedback MultiWoZ BLEU 34.3/19.2，§4.5 人评为每系统 50 个已生成回复、五名评者、且不含此无反馈臂，不能把人评分差当单独反馈因果。反馈提示和训练成本保留，不扩到实际用户满意度。

### [Are Large Language Models Really Good Logical Reasoners? v1](https://arxiv.org/pdf/2306.09841v1)

§§4–5/Tables 2–3 把答对、理由正确及完整分门处理；例如旧 ChatGPT 零样本 EntailmentBank 联合通过 25.88，比只看答案低 57.94 个百分点。Fig.6 的 hop 组取自不同任务/数据，不能解释成单因子长度效应；所谓中性合成题只减少预训练熟悉度的线索，没有证明无泄漏或模型内部真的遵守其解释。保作 Ch66 评估口径的局部证据，避免把三款旧 API 的分数当稳定排行。

## 5. 缺口与下一步

- **本窗终态保留项，不支持正面证据、候选、Books 或无遗漏断言。** §2 的同期机构页限制已按[作者记录](../_sources/daily-20230620/DISCOVERY.md#机构回放止点)与[实取归档/分页止点](../_sources/daily-20230620/EVIDENCE_READBACK.md#机构原目录及分页止点)隔离。已有 RSS、仓库元数据、旧快照或相邻目录只支持所见范围。只有取得可定到 06-19 北京窗的原目录切片或具名作者原件才定点重开对应行；腾讯只有用户解除暂停才重开。
- **MODeL / OpenReview：** Meta 标签与出版社原件不足以界定新版实验首公开；旧 OLLA 已有核心机制，不收首发、当日性能或 Books。仅取得能同时定位同实验和北京时间日期的作者/ICML 原件、可公开 OpenReview 版本，或证明具体实验已更早公开的同版原件，再定点重开。

窗外线索（不扩窗）：[vLLM 公开发布博客](https://vllm-project.github.io/2023/06/20/vllm.html)标 06-20；[PyPI 0.1.0 精确包](https://pypi.org/pypi/vllm/0.1.0/json)首包 2023-06-20 06:21:43.967463 UTC，后续归入 [06-21 Daily](../21/README.md)，不回填本窗。

## 6. 复核

复核者：本轮主协调（非日报作者）
结论：通过

[首批准入](../_sources/daily-20230620/CALIBRATION.md)、[首五证据与 Ch36 实际 POST](../_sources/daily-20230620/FIRST_EVIDENCE_REVIEW.md#188-实际写后通过)以及[后十四项与来源复核](../_sources/daily-20230620/EVIDENCE_READBACK.md)覆盖 19 个候选、五项精确换版差异、分层排除样本与公告/机构停止范围。Ch39 撤回与 Ch36 单 owner 已核；未把整榜当逐项队列，也未以历史目录缺口证明没有发布。
