# Daily Research — 2023-05-24

**规范：** V3
**窗口：** 2023-05-23 ～ 2023-05-23
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-25T13:40:42+08:00

## 1. 结论

本窗有界来源、58 个确版家族与实际 Books 均通过独立整日复核：42 个 New、2 个经精确 DOI 登记与名义日程归窗的 Cross、14 项重要修订。GQA 折中不是无损转换；RWKV 本窗只留生成资源实测；检索多一轮不等同质量或费用优势。三处实际 Books 段已过独立 POST：Ch28 的 Dropout 与 METRO、Ch23 的视觉 GVT。机构历史缺档与暂停入口按 §5 隔离。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [官方 News RSS](https://openai.com/news/rss.xml)现有 1492 项按原时区过滤本窗，零条；相邻原发布见[侧车](../_sources/daily-20230524/DISCOVERY.md#等待首批校准时已执行的工作) | 已检查 | 仅该 feed 切片，不推机构作品无遗漏 |
| SRC-ANTHROPIC | [05-27 Research 后邻真回放](https://web.archive.org/web/20230527043826id_/https://www.anthropic.com/research)，本窗精确 CDX 无捕获，后邻可见标签为 05-04 和 05-24 | 受阻 | 缺本窗可裁官方目录；不从邻档反推当天零发布 |
| SRC-GOOGLE-AI | [Google 当窗 Atom](https://blog.research.google/feeds/posts/default?published-min=2023-05-22T16%3A00%3A00Z&published-max=2023-05-23T16%3A00%3A00Z&max-results=50)为零 entry；按两域实际查 DeepMind Research/Blog/Publications 和 Google Publications 同窗 CDX | 受阻 | 未恢复可裁的当窗研究目录，不以 Atom 零替代 |
| SRC-META-AI | [Newsroom 日期查询](https://about.fb.com/wp-json/wp/v2/posts?after=2023-05-22T00:00:00&before=2023-05-24T23:59:59&per_page=100&_fields=link,date,date_gmt,title)三条；窗内 MMS 一条，GMT `2023-05-22T16:15:45Z`。读 [FAIR 作者技术页](https://ai.meta.com/research/publications/scaling-speech-technology-to-1000-languages/)、[博客](https://ai.meta.com/blog/multilingual-model-speech-recognition/)和[上游 PR](https://github.com/facebookresearch/fairseq/pull/5110)；[窗内 FAIR 目录回放](https://web.archive.org/web/20230522184227id_/https://research.facebook.com/publications/)含窗后条目，不可裁日 | 受阻 | 当窗新闻、较早合并 artifact、后一日 arXiv 各自成立；不把 FAQ/文档指针改动当新机制。缺可为同篇 FAIR 正文裁日的原件 |
| SRC-QWEN | [官方入口](https://qwenlm.github.io/)和阿里云新闻室的 [精确查档](../_sources/daily-20230524/DISCOVERY.md#旧-rwkv-附件及机构停点复核)未得捕获 | 受阻 | 缺本窗技术发布页，不断言零 |
| SRC-DEEPSEEK | [官方 Research](https://www.deepseek.com/)与 DeepSeek-LLM 公共仓入口精确查档未得捕获 | 受阻 | 无本窗可裁历史目录 |
| SRC-MOONSHOT | [技术博客](https://platform.kimi.com/blog)、旧平台博客及 GitHub org 精确查档未得捕获 | 受阻 | 需同期目录或带日期一方原文 |
| SRC-TENCENT-HUNYUAN | 用户要求暂停，不访问 | 受阻 | 仅待用户解除暂停 |
| SRC-ZAI | [ChatGLM-6B 官方日期页](https://github.com/zai-org/ChatGLM-6B/commits/main?since=2023-05-22&until=2023-05-24)，两个窗内提交属于同一社区 InferLLM README 链接导入，已读[合并差分](https://github.com/zai-org/ChatGLM-6B/commit/0de717ba9a1be6691ae89739b26ed056907815b2) | 受阻 | 单仓没有新的模型/运行时机制；不替代同期机构发布档案 |
| SRC-BYTEDANCE-SEED | [2023 年档 API](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&page_token=0&count=20&order_desc=true)论文/博客按 US/CN 四切片 11/0/0/0、均无下一页，`PublishDate` 北京 05-23 零 | 已检查 | 仅现行年档切片 |
| SRC-BAIDU-ERNIE | [ERNIE 当窗分支日期 HTML](https://github.com/PaddlePaddle/ERNIE/commits/develop/?since=2023-05-22&until=2023-05-24)实际 `commitGroups=[]` | 受阻 | 仅单仓分支，缺当窗机构日级技术档案 |
| SRC-XIAOMI-MIMO | [官方 MiMo](https://mimo.xiaomi.com/)可见 MiMo 模型线从 2025 开始 | 不适用 | 仅指 MiMo 来源，不扩写为整个小米无相关研发 |
| SRC-MINIMAX | 官方 Blog 当日查询覆盖 `minimax.io/blog`、`minimaxi.com/blog`、`minimax.chat/`，精确 CDX 未得捕获 | 受阻 | 缺本窗官方技术档案 |
| SRC-ARXIV | 两份真实公告均为 Tuesday, 23 May，New 750/Cross 100/Replace 400，有序 1250 ID 同一；按实际主线主题裁定，3 个具名 Cross 及全部具名 Replace 已关闭。另用 1442 个辅助注册实体补查；见[实际停止范围](../_sources/daily-20230524/DISCOVERY.md#作者收口与独立终审入口) | 已检查 | 仅上述主题和具名版本差额；不声称整分类逐篇或全学科无遗漏 |

## 3. 候选与判断

首两批 25 个 New 经独立准入，第三批 17 个 New 已定点确版审阅；另两项为可归窗的 Cross v1。14 项重要修订均只采本窗父子版间的限定差额。以下 58 个家族已与证据小节一一核验。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [LaMP: When Large Language Models Meet Personalization v2](https://arxiv.org/pdf/2304.11406v2) | 2023-05-23 | 重要修订：拆按用户切分和按时间切分，防止个性化历史评价含未来记录；不重复评分 | 深入完成 | 仅报告：具体时间分割协议的受限证据，不额外改变已有数据身份约束 |
| [Diffusion Policy: Visuomotor Policy Learning via Action Diffusion v3](https://arxiv.org/pdf/2303.04137v3) | 2023-05-23 | 重要修订：公开性能汇总的逐任务变体选择及示教不足、推理耗时的边界；不重复评分 | 深入完成 | 仅报告：澄清特定结果的可复现口径，不当作控制机制改版 |
| [SeqDiffuSeq: Text Diffusion with Encoder-Decoder Transformers v5](https://arxiv.org/pdf/2212.10325v5) | 2023-05-23 | 重要修订：新增可对照的盲评和局限说明，不把自动分当人类语言质量；不重复评分 | 深入完成 | 仅报告：两个标注者的局部判断不泛化为完整部署质量 |
| [On the Importance of Noise Scheduling for Diffusion Models v4](https://arxiv.org/pdf/2301.10972v4) | 2023-05-23 | 重要修订：两档输入分辨率的序列尺寸纠错影响复现与算量核算；不重复评分 | 深入完成 | 仅报告：确切配置勘误，不改噪声调度原论证 |
| [UDAPDR: Unsupervised Domain Adaptation via LLM Prompting and Distillation of Rerankers v2](https://arxiv.org/pdf/2303.00807v2) | 2023-05-23 | 重要修订：以 BEIR 新的未标注域对照扩大可检验范围；不重复评分 | 深入完成 | 仅报告：受测合成监督与目标域有效性不等价于通用迁移或同成本检索 |
| [MemoryBank: Enhancing Large Language Models with Long-Term Memory v3](https://arxiv.org/pdf/2305.10250v3) | 2023-05-23 | 重要修订：LoRA rank 从 128 更正为 16，影响可复现参数身份；不重复评分 | 深入完成 | 仅报告：适配训练配置更正，不等新记忆算法或确认重跑 |
| [Black-box language model explanation by context length probing v2](https://arxiv.org/pdf/2212.14815v2) | 2023-05-23 | 重要修订：新增 stride 探针协议及粒度、计算开销分析，块级近似不同于逐 token 测量；不重复评分 | 深入完成 | 仅报告：有限模型和长度配置下的协议，不改变已有 context 身份或因果判断边界 |
| [Plan-and-Solve Prompting v2](https://arxiv.org/pdf/2305.04091v2) | 2023-05-23 | 重要修订：新查响应中是否明确出现计划，和旧准确率/错误分型分开；不重复评分 | 深入完成 | 仅报告：存在可见计划不等执行了该计划或有可检验的动作状态 |
| [GQA: Training Generalized Multi-Query Transformer Models from Multi-Head Checkpoints v1](https://arxiv.org/pdf/2305.13245v1) | 2023-05-23 | 从 MHA 平均聚合组内 K/V 投影并继续训练，以 KV 组数改变表示质量与解码带宽的折中；3+3+3=9 | 深入完成 | 已有覆盖：`MODEL-MULTI-HEAD-ATTENTION` [Ch15 分组及继续训练](../../../../books/part-02-model/15-multi-head-attention.md#mhamqagqa-为什么出现) |
| [RWKV: Reinventing RNNs for the Transformer Era v1](https://arxiv.org/pdf/2305.13048v1) | 2023-05-23 | 只保确版实测生成资源差额，旧权重、架构、长程曲线及已公开 benchmark 行不重计；2+2+2=6 | 深入完成 | 仅报告：`MODEL-LONG-CONTEXT` [Ch22 历史容量](../../../../books/part-02-model/22-long-context.md#历史容量读取竞争与任务利用)已有固定状态/回读极限；局部作者配置不能通用化 |
| [To Repeat or Not To Repeat v1](https://arxiv.org/pdf/2305.13230v1) | 2023-05-23 | 分开唯一数据体量、重复、训练长度，并比较何时引入 dropout 与目标模型规模；3+2+3=8 | 深入完成 | 整合：`TRAIN-PRETRAINING` [Ch28 · Dropout Schedule 也是 Training State](../../../../books/part-04-training-system/28-pretraining.md#dropout-schedule-也是-training-state)，独立 POST 通过 |
| [Integer or Floating Point? v1](https://arxiv.org/pdf/2305.12356v1) | 2023-05-23 | 同位宽逐层选择 INT/FP，固定按统一格式的质量假设不总成立；2+2+2=6 | 标准完成 | 仅报告：未证混合表示线上低开销，也非任何推理引擎产品能力 |
| [Response Length Perception and Sequence Scheduling v1](https://arxiv.org/pdf/2305.13144v1) | 2023-05-23 | 在预知离线请求组的前提下估输出长度、按组微批并回收漏估；2+2+2=6 | 标准完成 | 仅报告：离线静态批的局部吞吐与生产并发、排队和尾延迟区别 |
| [HighLight v1](https://arxiv.org/pdf/2305.12718v1) | 2023-05-23 | 两层受限结构化稀疏，以元数据及多级跳过换过渡稀疏率的效率；2+2+2=6 | 标准完成 | 仅报告：架构建模/逻辑综合结果，不写成 TensorRT-LLM 或商品 GPU 的执行支持 |
| [Making Language Models Better Tool Learners with Execution Feedback v1](https://arxiv.org/pdf/2305.13068v1) | 2023-05-23 | 在调用格式模仿后用普通计算器执行反馈作排序监督；2+2+2=6 | 标准完成 | 仅报告：只证受测算术训练对照，调用倾向和权限不同 |
| [Prompt-based methods may underestimate large language models' linguistic generalizations v1](https://arxiv.org/pdf/2305.13264v1) | 2023-05-23 | 同一语言题的直接概率测量和元语言提示不是同一读口；3+2+2=7 | 深入完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66 固定完整候选事件](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#从标签或数字读出概率时先固定完整候选事件) |
| [What Makes for Good Visual Tokenizers for Large Language Models? v1](https://arxiv.org/pdf/2305.12223v1) | 2023-05-23 | 分测语义与细粒度感知，比较联合更新/冻结和先无掩码 patch 蒸馏再冻结；3+2+2=7 | 深入完成 | 整合：`MULTIMODAL-REPRESENTATION` [Ch23 · 表示生产者的目标与来源](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#表示生产者的目标与来源)，独立 POST 通过 |
| [FIT: Far-reaching Interleaved Transformers v1](https://arxiv.org/pdf/2305.12689v1) | 2023-05-23 | 局部 token 与全局 latent 分开计算，跨组更新同时需守因果边界；2+2+2=6 | 标准完成 | 仅报告：分组局部实验和复杂度推导，未证长文本质量、解码性能或成本 |
| [Model-Generated Pretraining Signals Improves Zero-Shot Generalization of Text-to-Text Transformers v1](https://arxiv.org/pdf/2305.12567v1) | 2023-05-23 | 对生成式去噪将序列对齐与监督位置分开，以辅助模型替换构造训练任务；3+2+2=7 | 深入完成 | 整合：`TRAIN-PRETRAINING` [Ch28 目标扩展与训练计算路径](../../../../books/part-04-training-system/28-pretraining.md#目标扩展与训练计算路径)，独立 POST 已通过 |
| [Lifting the Curse of Capacity Gap in Distilling Language Models v1](https://arxiv.org/pdf/2305.12129v1) | 2023-05-23 | 以稀疏专家分离学生总参数与活跃计算，重新检查教师容量差额；2+2+2=6 | 标准完成 | 仅报告：小 encoder 的受限蒸馏对照，既有 Ch21 不需因同理论 FLOPs 新加产品容量承诺 |
| [Infor-Coef: Information Bottleneck-based Dynamic Token Downsampling for Compact and Efficient Language Model v1](https://arxiv.org/pdf/2305.12458v1) | 2023-05-23 | 对同静态剪枝骨干选择额外动态 token 预算，分开有效 compute 和 padding；2+2+2=6 | 标准完成 | 仅报告：GLUE 开发集与算量估算，缺同条件的墙钟/服务证据 |
| [Farewell to Aimless Large-scale Pretraining: Influential Subset Selection for Language Model v1](https://arxiv.org/pdf/2305.12816v1) | 2023-05-23 | 用有标签的目标任务梯度近似候选训练条目贡献，显式换取任务专用数据；2+2+2=6 | 标准完成 | 已有覆盖：`TRAIN-DATA` [Ch27 目标条件梯度选择和独立验证](../../../../books/part-04-training-system/27-data.md#data-mixture-可以随模型状态更新但-proposal-不能冒充最优配方)；若比率只省主训练，不把选择费用或泛化从账上移除 |
| [Rethinking Semi-supervised Learning with Language Models v1](https://arxiv.org/pdf/2305.13002v1) | 2023-05-23 | 同未标注池以任务自适应预训练或伪标签自训，分标签量及任务检测反向收益；2+2+2=6 | 标准完成 | 仅报告：这组相对平衡的文本分类人口的资源选择对照，未验证生成或普遍最优 |
| [Iterative Forward Tuning Boosts In-context Learning in Language Models v1](https://arxiv.org/pdf/2305.13016v1) | 2023-05-23 | 反复前向把可学习的变化留在示例 K/V 而非权重，让同一冻结模型在多个问题复用派生状态；3+2+2=7 | 深入完成 | 已有覆盖：`AGENT-CONTEXT` [Ch75 Soft 表示与 Reader](../../../../books/part-07-agent/75-context.md#soft-表示把计算前移也绑定-reader)已分开离线制备、各层 K/V 到指定 reader、真实摊销及普通 cache 复用限制；本窗最佳步不是生产规则 |
| [Measuring Inductive Biases of In-Context Learning with Underspecified Demonstrations v1](https://arxiv.org/pdf/2305.13299v1) | 2023-05-23 | 以训练样例无法区分的两个特征规则构造歧义外测试；2+2+2=6 | 标准完成 | 仅报告：有限分类材料的行为诊断，不定义通用归纳过程 |
| [Adaptive Chameleon or Stubborn Sloth: Unraveling the Behavior of Large Language Models in Knowledge Conflicts v1](https://arxiv.org/pdf/2305.13300v1) | 2023-05-23 | 在受控矛盾证据下分别检查模型保留旧答案、采纳新答案与不确定，改变证据顺序会改比例；2+2+2=6 | 标准完成 | 仅报告：受控选择题不提供真实性裁定、自然发生率或生产权限机制 |
| [Chain of Knowledge: A Framework for Grounding Large Language Models with Structured Knowledge Bases v1](https://arxiv.org/pdf/2305.13269v1) | 2023-05-23 | 将结构化查询生成与知识回读分开，取消对比监督能定点测查询生成；2+2+2=6 | 标准完成 | 仅报告：有限查询及核验指标；不能把工具返回或语法正确当具事实支持的最终答案 |
| [Can We Edit Factual Knowledge by In-Context Learning? v1](https://arxiv.org/pdf/2305.12740v1) | 2023-05-23 | 不更新底座，把可撤回的事实变更放进示例，同时检查邻域保留而不只测改中目标；2+2+2=6 | 标准完成 | 仅报告：具名局部提示与数据协议，不改变持久知识资产身份或发布判据 |
| [LOGIC-LM: Empowering Large Language Models with Symbolic Solvers for Faithful Logical Reasoning v1](https://arxiv.org/pdf/2305.12295v1) | 2023-05-23 | 分拆自然语言到形式表示、普通符号求解及错误反馈，比较什么时候换表示有效；2+2+2=6 | 标准完成 | 仅报告：良性题库结果，语法验证不等原题语义或权限已验证 |
| [Evaluating and Enhancing Structural Understanding Capabilities of Large Language Models on Tables via Input Designs v1](https://arxiv.org/pdf/2305.13062v1) | 2023-05-23 | 用同表的序列化和边界提示扰动分测地址访问、尺寸、合并格，不把总分当读取能力；2+2+2=6 | 标准完成 | 仅报告：具体模型与表任务格式对照，不作 HTML 优先的通用策略 |
| [Are Large Language Models Good Evaluators for Abstractive Summarization? v1](https://arxiv.org/pdf/2305.13091v1) | 2023-05-23 | 全局相关可能掩盖同生成器或高质量区间的判别失败，逐维分开比较直接打分与配对排序；2+2+2=6 | 标准完成 | 仅报告：有限数据、人评及输入口径，不替换独立验收量尺 |
| [Explaining How Transformers Use Context to Build Predictions v1](https://arxiv.org/pdf/2305.12535v1) | 2023-05-23 | 针对目标与备择词的 logit 差把内部读出拆到层及输入，配输入删除和人工语言证据；2+2+2=6 | 标准完成 | 仅报告：标注对齐与内部反事实不同，不用相关对齐指认证据必要 |
| [Is Synthetic Data From Diffusion Models Ready for Knowledge Distillation? v1](https://arxiv.org/pdf/2305.12954v1) | 2023-05-23 | 分测合成图的代理质量、教师容量和学生在真数据上的反向结果，改变数据预算选法；2+2+2=6 | 标准完成 | 仅报告：这些教师/学生/扩散配置的图像分类范围，不推出一般的低保真或弱教师规则 |
| [OPT-R: Exploring the Role of Explanations in Finetuning and Prompting for Reasoning Skills of Large Language Models v1](https://arxiv.org/pdf/2305.12001v1) | 2023-05-23 | 交叉测解释监督和推理时解释，两条路径增益不叠加；2+1+2=5 | 标准完成 | 仅报告：OPT、分类对照、候选评分选择所限 |
| [Diffusion Co-Policy for Synergistic Human-Robot Collaborative Tasks v1](https://arxiv.org/pdf/2305.12171v1) | 2023-05-23 | 将搭档过去动作作为协作策略条件，分自主模拟配对与有人参与；2+1+2=5 | 标准完成 | 仅报告：抬桌小样本，不作通用协作或安全结论 |
| [GraVAC: Adaptive Compression for Communication-Efficient Distributed DL Training v1](https://arxiv.org/pdf/2305.12201v1) | 2023-05-23 | 由压缩信息量和实测速率共同选压缩档，并保低档/稠密回退；2+2+2=6 | 标准完成 | 仅报告：旧 V100 的 DDP 模型/链路不代现代大模型 |
| [Autoregressive Modeling with Lookahead Attention v1](https://arxiv.org/pdf/2305.12272v1) | 2023-05-23 | 下一 token 的读出访问假设续写，加入低信息 rollout 检查额外计算；2+2+2=6 | 标准完成 | 仅报告：小语言任务，不推无损加速或信息贡献 |
| [InstructVid2Vid: Controllable Video Editing with Natural Language Instructions v1](https://arxiv.org/pdf/2305.12328v1) | 2023-05-23 | 合成编辑监督外另约束相邻帧差；2+1+2=5 | 标准完成 | 仅报告：相邻帧代理、分段数据与生成训练成本 |
| [PiVe: Prompting with Iterative Verification Improving Graph-based Generative Capability of LLMs v1](https://arxiv.org/pdf/2305.12392v1) | 2023-05-23 | 分离重复调用生成器与小验证器离线补三元组；2+2+2=6 | 标准完成 | 仅报告：图任务与漏边对照，不等完整外验 |
| [Pruning Pre-trained Language Models with Principled Importance and Self-regularization v1](https://arxiv.org/pdf/2305.12394v1) | 2023-05-23 | 分开迭代剪权重要性、随稀疏递进自正则与实际稀疏执行；2+2+2=6 | 标准完成 | 仅报告：非结构化稀疏的 CPU 路径，不泛化到稠密 GPU |
| [Augmenting Autotelic Agents with Large Language Models v1](https://arxiv.org/pdf/2305.12487v1) | 2023-05-23 | 分开自提探索目标、行为成功和事后重标成功；2+2+2=6 | 标准完成 | 仅报告：文本沙盒 oracle 事后诊断，不是在线执行证明 |
| [Automated Few-shot Classification with Instruction-Finetuned Language Models v1](https://arxiv.org/pdf/2305.12576v1) | 2023-05-23 | 将人工逐任务模板换为通用模板检索和带标注的读出口筛选；2+1+2=5 | 标准完成 | 仅报告：人力和机器训练不是同一预算 |
| [Keeping Up with the Language Models: Robustness-Bias Interplay in NLI Data and Models v1](https://arxiv.org/pdf/2305.12620v1) | 2023-05-23 | 配对拆方向性失误及对照双方皆错，不让差分抵消掩盖脆弱性；2+2+2=6 | 标准完成 | 仅报告：限定构造的 NLI 诊断人口，不推自然频次 |
| [In-Context Learning of Large Language Models Explained as Kernel Regression v1](https://arxiv.org/pdf/2305.12766v1) | 2023-05-23 | 从受限预训练假设推读出，再对照部分头的权重重建；2+1+2=5 | 标准完成 | 仅报告：解释假说、非实际全模型因果等式 |
| [Meta-in-context learning in large language models v1](https://arxiv.org/pdf/2305.12907v1) | 2023-05-23 | 用上下文内先前任务改变后续任务的先验与学习轨迹；2+1+2=5 | 标准完成 | 仅报告：模型、上下文人口和低维任务的边界 |
| [ControlVideo: Training-free Controllable Text-to-Video Generation v1](https://arxiv.org/pdf/2305.13077v1) | 2023-05-23 | 不微调 ControlNet，改变跨帧读写和平滑/关键帧采样；2+2+2=6 | 标准完成 | 仅报告：所测受控生成，增加推理支出 |
| [Policy Representation via Diffusion Probability Model for Reinforcement Learning v1](https://arxiv.org/pdf/2305.13122v1) | 2023-05-23 | 分开在线 RL 的动作改进与多模态策略拟合，比较反向步数；2+1+2=5 | 标准完成 | 仅报告：模拟控制收益，不代表闭环部署或通用收敛 |
| [Is Fine-tuning Needed? Pre-trained Language Models Are Near Perfect for Out-of-Domain Detection v1](https://arxiv.org/pdf/2305.13282v1) | 2023-05-23 | 用同域异类反例区别表征的域边界与标签边界；2+2+2=6 | 标准完成 | 仅报告：KNN 与 ID 训练参考集下的选择，不当通用上线阈值 |
| [How do languages influence each other? Studying cross-lingual data sharing during LLM fine-tuning v1](https://arxiv.org/pdf/2305.13286v1) | 2023-05-23 | 样本归因排序要过删训练样本的重训，并拆平行与非平行数据；2+1+2=5 | 标准完成 | 仅报告：信心变化不是通用语料比例或语言因果 |
| [VideoLLM: Modeling Video Sequence with Large Language Models v1](https://arxiv.org/pdf/2305.13292v1) | 2023-05-23 | 同一视频序列架构下冻结和逐种 PEFT 方向不同；2+1+2=5 | 标准完成 | 仅报告：OAD 同基线一项，不能跨视频任务指定 PEFT |
| [ViT-TTS: Visual Text-to-Speech with Scalable Diffusion Transformer v1](https://arxiv.org/pdf/2305.12708v1) | 2023-05-23 | 分开视觉条件与去噪骨干，核相近规模无预训声学对照；2+2+2=6 | 标准完成 | 仅报告：普通合成场景、有限 MOS，不接媒体或通用质量 |
| [GSURE-Based Diffusion Model Training with Corrupted Data v1](https://arxiv.org/pdf/2305.13128v1) | 2023-05-23 | 已知退化、测量随机覆盖允许在投影风险上学习；2+2+2=6 | 标准完成 | 仅报告：普通 32² 图像与所测条件，不称任意坏数据可修 |
| [CombLM: Adapting Black-Box Language Models through Small Fine-Tuned Models v2](https://arxiv.org/pdf/2205.12213v2) | 2023-05-23 | 重要修订：小 LM 的目标域更新和大 LM 的概率级组合分开；不重复评分 | 深入完成 | 仅报告：需兼容词表和 token 概率，非文本 API 可用性证明 |
| [Self-supervised Meta-Prompt Learning with Meta-Gradient Regularization for Few-shot Generalization v3](https://arxiv.org/pdf/2303.12314v3) | 2023-05-23 | 重要修订：新增消融反侧和资源披露，不重复评分 | 深入完成 | 仅报告：任务立场反向，不把课程外推至其它模板 |
| [Inspecting and Editing Knowledge Representations in Language Models v2](https://arxiv.org/pdf/2304.00740v2) | 2023-05-23 | 重要修订：编辑效用分先验与上下文 shortcut 并改诊断表；不重复评分 | 深入完成 | 仅报告：限普通防护回归，不证明内部机制可识别 |
| [RRHF: Rank Responses to Align Language Models with Human Feedback without tears v2](https://arxiv.org/pdf/2304.05302v2) | 2023-05-23 | 重要修订：加入固定/在线候选及 best-of-n 分开的观察；不重复评分 | 深入完成 | 仅报告：奖励、计算和候选质量未统一配平 |
| [Search-in-the-Chain: Towards Accurate, Credible and Traceable Large Language Models for Knowledge-intensive Tasks v4](https://arxiv.org/pdf/2304.14732v4) | 2023-05-23 | 重要修订：新增任务和检索验证、补齐两个分支的消融；不重复评分 | 深入完成 | 仅报告：任务分母与额外检索/生成预算不合并 |
| [Knowledge Refinement via Interaction Between Search Engines and Large Language Models v2](https://arxiv.org/pdf/2305.07402v2) | 2023-05-23 | 重要修订：新 BEIR 评价暴露多轮迭代的跨任务反侧；不重复评分 | 深入完成 | 仅报告：研究原比较非等调用，不推常规服务 SLO |

## 4. 证据与知识整合

### [LaMP: When Large Language Models Meet Personalization v2](https://arxiv.org/pdf/2304.11406v2)

Replace #1147。[v1](https://arxiv.org/pdf/2304.11406v1)只以一套主分割呈现对照，v2 §§3–5、表 1–3、附录 A 拆按用户及按时间。时间分割按先前 profile、后续训练/验证/测试构造，举例中按历史出版年划组；两种划分下分别比较有无个性化与检索器。时间可见性和未见用户不是同一种泛化，指标来自任务特定快照，不证明生产用户授权、保密或已有 profile 可随意跨时间复用。

### [Diffusion Policy: Visuomotor Policy Learning via Action Diffusion v3](https://arxiv.org/pdf/2303.04137v3)

Replace #1099。仅采用普通桌面/模拟的评价讨论。父版 [v2](https://arxiv.org/pdf/2303.04137v2)已有动作扩散与图 12 的观测窗口消融；v3 的 §VIII 新增示教覆盖、推理耗时与高频条件的限制，附录 G 明确平均增幅先从每个任务的各组变体取最佳再汇总。此算法不等部署前锁定一个变体后仍可获同一跨任务收益；更不支持不同观测、硬件和控制周期下普遍提速。

### [SeqDiffuSeq: Text Diffusion with Encoder-Decoder Transformers v5](https://arxiv.org/pdf/2212.10325v5)

Replace #1034。[v4](https://arxiv.org/pdf/2212.10325v4)已有 Table 3 的 QQP、V100、batch 50 推理对照。v5 新增附录 I、图 9，在标注者不知道生成系统的条件下以两个熟悉英语的标注者对比文本结果，同时补任务数据与限制说明。已有加速和新增主观对照不能合成为任何任务的同质量加速；标注人口、序列长度、diffusion steps 与 batching 不能省。

### [On the Importance of Noise Scheduling for Diffusion Models v4](https://arxiv.org/pdf/2301.10972v4)

Replace #1050，原 [v3](https://arxiv.org/pdf/2301.10972v3) 表 1 的 64/128 方图输入分别写成 `256×512`、`1024×512` tokens；v4 更正为 `64×512`、`256×512`，与固定 8×8 patch 的 8×8、16×16 网格一致。256 及更大行和噪声调度未变。保留原版差异，只修正该配置在复现及序列处理量估计上的依据，不由表格更新推断算子优化、FID 或时延重新测量。

### [UDAPDR: Unsupervised Domain Adaptation via LLM Prompting and Distillation of Rerankers v2](https://arxiv.org/pdf/2303.00807v2)

Replace #1092。[v1](https://arxiv.org/pdf/2303.00807v1)已有在 LoTTE 通过合成查询和蒸馏重排器改善迁移的机制与墙钟比较；v2 表 6 加 BEIR nDCG@10，作者该配置为五个 reranker、各自 20K 不同合成查询。对照有直接引用的 Promptagator/GPL，不是全部等算力重跑。§4.4 的单请求墙钟是 LoTTE Lifestyle 的查询编码至末段召回；不能拿它替代 BEIR 延迟、下游答案质量或离线合成训练成本。

### [MemoryBank: Enhancing Large Language Models with Long-Term Memory v3](https://arxiv.org/pdf/2305.10250v3)

Replace #1219：逐词比较 [v2](https://arxiv.org/pdf/2305.10250v2) 和 v3 后，受关注配置是 PDF p.5 的开源底座训练 LoRA rank 128→16；三轮、A100 及记忆读写结构没有随之变。保留 exact-rank 更正和适用范围，不以文本差额证明新模型已跑过、质量变幅或遗忘机制增强，对其他底座也无 rank 规定。

### [Black-box language model explanation by context length probing v2](https://arxiv.org/pdf/2212.14815v2)

Replace #1038。[v1](https://arxiv.org/pdf/2212.14815v1)已有按截断不同历史长度重算黑盒输出的探针。v2 §3.3 和附录 A.1 给出相邻上下文加入的 KL 差值和步长 `k>1` 的计算折中：整体样本仍扫到各长度，但一个目标 token 只比较每隔 k 个历史 token，因此重要度退到块级。附录复用原图说明协议，不是另跑的探针实验；前向量和粒度分开付费，差值由后续上下文条件定义，不能解释为单 token 独立因果。

### [Plan-and-Solve Prompting v2](https://arxiv.org/pdf/2305.04091v2)

Replace #1173。[v1](https://arxiv.org/pdf/2305.04091v1)已有 PS 方法、GSM8K 的错误分型样本和主要得分表；v2 §4 另抽 100 个结果观察是否含明确计划，报告 90 个含计划。它是对输出结构的独立检查，不是 90 个正确、不证明模型执行或依据该计划，更不证明更少调用或同预算优于其他提示。仅采用良性算术题的作者标注与实际局限。

### [GQA: Training Generalized Multi-Query Transformer Models from Multi-Head Checkpoints v1](https://arxiv.org/pdf/2305.13245v1)

New #707。§2–3 只在 T5.1.1 解码器自注意与交叉注意改 K/V，不改 encoder；组内聚合旧 K/V 后再以原设定训练。表 1 的 T5-XXL 开发集均分 MHA 47.2、用原步数 5% 额外训练的 MQA 46.5、GQA-8 47.1；不是所有列都优于 MHA。Fig. 4 的平均/只取首头/随机初始化是 T5-Large→MQA 的受限消融。计时为 8 TPUv4、每芯片最多 32 的能放下的 batch、各配置独自优化并行度、greedy decode，Fig. 6 的输入/输出为 2048/512；表 1 与 Fig. 3 的单位标注相异，不引用绝对时延。此证据支持分组与继续训练折中，不把 5% 步数当通用成本或作为无损 runtime 改写，Ch15 已含该逻辑。

### [RWKV: Reinventing RNNs for the Transformer Era v1](https://arxiv.org/pdf/2305.13048v1)

New #602 是确版论文公告。固定的较早作者仓已公开同权重两种计算形式、14B 和 Pile 较长位置的 loss 趋势；[旧 benchmark 图](https://github.com/BlinkDL/RWKV-LM/blob/a8a6809b52a14151e2489d1229687aa813a4ada9/RWKV-eval2.png)恢复后与附录 H 表 3/4 对读，7.4B、14.2B 及插值的 GPT-level 对应行已存在，不能重计为新收益；真对手 11.8B Pythia、20.6B GPT-NeoX 还与 14.2B 不同规模。仅采 §6 和附录 I 的生成资源比较：AMD EPYC 30 核/200 GiB、A100 80GB、FP32，Fig. 10 测不含权重的内存，Fig. 11 测时间，不给量化、同生产并发或 SLO 承诺。§9 的长文本细节受固定状态限制是解释边界；Ch22 已承载固定状态容量与访问取舍。复读附录及旧图是归属纠偏，不以局部实测批准新书稿或无损历史回读。

### [To Repeat or Not To Repeat v1](https://arxiv.org/pdf/2305.13230v1)

New #699。T5.1.1/C4 的 §2–3 分开唯一 token、轮次、总算量和模型容量，固定轮次与固定总算量不是同一实验。[同版 HTML §4](https://arxiv.org/html/2305.13230v1#S4)图 10（确版 PDF 图 8）的 Large 低数据配置中，训练初期不启用 dropout、在预定步开启，早期验证进度更快，最终表现与从头开启相近；HTML 图 11（PDF 图 9）的 XL 固定 0.1 仍显示后期退步，不是检验 XL 延迟开启；附录 C 最大测试约 3B，64 专家 Base MoE 不能精确预测 XL dense。Ch28 只写固定步晚开对照和外推限制，未写 MoE 代理、通用率或触发器；实际段已通过独立 POST。

### [Integer or Floating Point? v1](https://arxiv.org/pdf/2305.12356v1)

New #230。Algorithm 1 按位宽逐层试候选格式，再以校准误差选表示。§5 分报 per-channel 权重、per-tensor 激活的 W4A16 与 W8A8；W4A16 表 2 中 MoFQ4 对 FP4 的 WikiText-2 困惑度随模型局部改善，LLaMA-33B 的 LAMBADA 从 0.858 降到 0.845，不能把局部代理当全指标最优。表 3 是量化构建耗时，RTN 的 FP4/MoFQ 和需权重更新的 INT4 GPTQ 刻意用了不同构建算法；不等同低位格式的服务 kernel 延迟。无相同硬件、长度、batch 和并发下的上线性能证据。

### [Response Length Perception and Sequence Scheduling v1](https://arxiv.org/pdf/2305.13144v1)

New #658。§4–5 先扫一组请求估最大解码长度，按桶组批；漏估超限的请求移到末端重算，不能当有效状态可免费复用。表 4 的 Vicuna-7B、A100 80GB、温度 0.5、组 256、vanilla batch 16 的离线 Alt 是 10,000 Alpaca 提示上 1.22→2.27 请求/秒；其另一个真实收集数据表 6 是独立分母。预测 prefill/额外 token、错误重算和等请求凑组有代价；正文 VBS 通式与实验给出的短请求逆长度批量方向不一致，采用定性及报告设置，不补一条通用公式。未报生产到达、同质量完整回归与尾延迟。

### [HighLight v1](https://arxiv.org/pdf/2305.12718v1)

New #428。§§4、6–7 中上层与下层各选各自 N:M 图样；具体硬件支持是表 3 的受限两级，非任意 HSS。元数据/变长 fetch 与 PE 跳过可压低对不对齐稀疏率的浪费，但数据搬运和控制仍有费用。范围是 1024² 合成矩阵和在相同剪枝协议下的 ResNet50、DeiT-small、Transformer-Big；Sparseloop-Accelergy 性能/能量建模和 65nm 逻辑综合不是流片或 LLM kernel 实测。Fig. 15 的准确损失–EDP 对照不跨硬件、精度和调度协议外推。

### [Making Language Models Better Tool Learners with Execution Feedback v1](https://arxiv.org/pdf/2305.13068v1)

New #617。§3–4 的 Alpaca-7B LoRA 先模仿普通算术计算器的调用格式，再在离线候选中按执行结果排序；两阶段使用同一适配器，但批设置和训练投入不同。表 1 的 ASDiv/SVAMP 留出集上，TRICE-I 为 69.2/31.4，TRICE-All 70.6/35.9；Fig. 3 两受训分支调用率 98.5%→92.0%，未训练的 76.4% 是用答错作为工具需求 proxy，不与实际调用率强行作一条序列。是否申请与是否被授权、有无副作用或服务耗时是另外的判断，本稿只采用良性任务。

### [Prompt-based methods may underestimate large language models' linguistic generalizations v1](https://arxiv.org/pdf/2305.13264v1)

New #718。§§3–5、图 2 对同模型英文题将原句续接/句子似然与问模型如何判语言的元语言模板分开；末词、词比较、句法分别读，在许多设置直接较好，也有 Flan-T5 小模型和个别元语言读口例外。结果受输入模板、候选 tokenization 以及是否能获得完整 logprob 控制；英语、有限模板、零样本和当时 API 不支持一般化到少样本聊天模型或全部语言。Ch66 已分开标签/分布/自由回答及截断候选支持。

### [What Makes for Good Visual Tokenizers for Large Language Models? v1](https://arxiv.org/pdf/2305.12223v1)

New #167。表 1–3 的同一个 CLIP ViT-B，在固定语言模型的约 5M 图文指令流程中，联合更新时 VQA 52.2→47.7、计数 42.5→45.5，任务分项反向。§3.2 的 GVT 是另一个分支：先以 EVA-CLIP ViT-L 的逐 patch 特征作不遮挡蒸馏，训练阶段不同；后续冻结视觉 encoder 和 Vicuna-7B，仅训练 Perceiver Resampler。表 6 增 32→64 latent queries 时 VQA 55.5→54.0、计数 45.2→47.0，更多视觉 token 不保证各项同向。Ch23 只写受控冻结对照和另一个分支的区别，未把异预训数据、体量和配方作监督单因果；实际段已通过独立 POST。

### [FIT: Far-reaching Interleaved Transformers v1](https://arxiv.org/pdf/2305.12689v1)

New #408。§3 的组内 token 与组间 latent 交替；FIT-AR 先写本组 latent，读前一组 latent 并使用因果 mask，不把未来 token 漏回当前。附录 B 固定每组 latent 数时局部项为 `c1 L n`、全局项为 `c2 (L/n)^2`（`L` 为长度、`n` 为组宽）；固定组宽仍有二次项，从这两项取 `n` 随 `L^(1/3)` 才得到长度复杂度 `O(L^(4/3))`，末式把变量印作 `n`。表 5/6 的图像试验中增 latent 有少量质量改善但上升成本，也受局部/全局交替影响；不将建模 FLOPs 或 TPUv3 训练 steps/s 外推长文本推理 SLO。

### [Model-Generated Pretraining Signals Improves Zero-Shot Generalization of Text-to-Text Transformers v1](https://arxiv.org/pdf/2305.12567v1)

New #338。§4.1/Table 1 和 App.A.9：辅助 MLM 把随机遮蔽位置换成候选词，候选可能等于原词，编码器的同一可见序列并不能告诉 decoder 哪些位置当初被选中。直接借 T5 的「只输出被遮蔽位置」会为相同输入给出不同长度或对齐的正确目标；作者改以全序列作 teacher forcing 目标、只在原遮蔽位置计重建损失，编码器 RTD 则标原词和噪声词是否相同，不恢复原遮蔽标记。Table 4 在 base 预训练消融、同 T0++ Train 微调管线下，METRO-T0++ 为 57.97、全部位置计损失为 53.97、改在 decoder 检测为 49.20；普通 T0 同列 53.20。§6.3/Fig. 4 是另一个 base++ 预训练停点与实测预训练墙钟比较，不是 Table 4 的 base 配置或含微调的总墙钟；App.A.6 的辅助 Transformer 约为主模型 encoder 的三分之一层数。已在 Ch28 补监督位置与 RTD 分责，不改其他段，[独立 POST](../_sources/daily-20230524/METRO_POST_INDEPENDENT.md)通过。

### [Lifting the Curse of Capacity Gap in Distilling Language Models v1](https://arxiv.org/pdf/2305.12129v1)

New #118。§3–4 中用稀疏路由在相同 active 算量增加可用的专家参数，保留稠密小学生，比较 BERTbase/large 教师与不同学生尺度；Fig.4 在 0.04 GFLOP 极端档，两位教师差异不再可辨。Table 5 中同为 0.68 GFLOPs 的 MiniLM/MiniMoE 分别 17.2M/28.3M 参数，本表吞吐 485.3/433.1，方向为增加容量但速度较低；表头 `tokens/ms` 与 §4.5 prose 的 `tokens per micro second` 不一致，只用同表方向，不采用绝对吞吐或硬件迁移。蒸馏用 8 张 A100、下游微调用 1 张，不将训练硬件写成吞吐实测矩阵。路由、驻留、教师前向和适配成本不能由 active FLOPs 抵扣。

### [Infor-Coef: Information Bottleneck-based Dynamic Token Downsampling for Compact and Efficient Language Model v1](https://arxiv.org/pdf/2305.12458v1)

New #284。§§3–4，先按静态掩码和蒸馏剪 BERT-base 权重，再用信息瓶颈损失在推断路径学习分层保留 token；同 40% 权重、同一 GLUE 读数方案，Table 2 的批内 padding 与固定序列 padding 分别为 4.2×/5.0× 算量倍率。与 CoFi-s60 同权重占比相比，MRPC 90.5 持平，SST-2 93.0→91.2；Table 3 拿掉范数项节省变小但部分指标回升。FLOPs 按真实序列或 padding 的基准必须明确，未取得相应实测墙钟、并发、shape 与 tail latency，不能把剪掉 padding、索引搬运与真正的执行收益合并。

### [Farewell to Aimless Large-scale Pretraining: Influential Subset Selection for Language Model v1](https://arxiv.org/pdf/2305.12816v1)

New #486。§§3.1–3.3 先 BM25 定候选，再用上一层训练目标与有标签下游任务的最后一层梯度近似子集影响，按 mini-batch 匹配；未知目标、没有标签或绝对少样本时不能照搬。Table 5 的 AGNews 开发集在同选 20% 时 ISS/TLM 94.40/94.16，60% 时 94.08/94.07，不能从局部最好档推出选越少越好。Table 7 的估计开销另计；摘要的主训练 FLOPs 不是从标注、BM25、梯度到所有能力回归的总费用。Ch27 现文已明确目标条件梯度选择、差异化预算和独立 test，不需重复写相同验收边界。

### [Rethinking Semi-supervised Learning with Language Models v1](https://arxiv.org/pdf/2305.13002v1)

New #580。§§2–4 在同任务无标签池与 RoBERTa-base 起点下，任务自适应 MLM 继续预训练再微调，与一组基于伪标签的自训路径分别比较。Table 2 的五随机种子测试 Macro-F1：SST-2 仅 40 标签时 TAPT 82.6、ADAMATCH 42.6；IMDb 仅 20 标签则 86.9 对 94.4，方向反转。伪标阈值、数据增强、无标注池和训练费用是各方案的一部分，不称同池就等训练 token 或算力；§Limitations 只采用相对平衡的文本分类，不推生成、类失衡、跨域或通用最优。

### [Iterative Forward Tuning Boosts In-context Learning in Language Models v1](https://arxiv.org/pdf/2305.13016v1)

New #585。§3.1–3.2 把示例运行后各层 K/V 作为可变状态，重复前向时累积差量，而查询把派生的固定状态与当前 K/V 一起读取；普通 ICL 只是沿前缀读取，纯缓存会复用原值，不会改它们。原 v1 §4.1 每类一个示例，单 A100/INT8；Table 2 OPT-1.3B COPA 73→76，BLOOM-7.1B 83→83。§4.2 报每个任务最多 15 步中的最佳结果，不等在独立 held-out 选择一次步数后稳定胜；不能仅凭同次查询少传文本认定服务净加速。预计算和筛步、状态保存、位置/模型配对与实际注意力读取均计费；重新编码或保原示例是回退。

### [Measuring Inductive Biases of In-Context Learning with Underspecified Demonstrations v1](https://arxiv.org/pdf/2305.13299v1)

New #739。§2.1 与 §4 用标签平衡的演示让两种规则都能解，反在测试里让两个特征给出不同预测；普通情感分类的关系与长度等表面线索因此可分辨。§5/Table 2 中向 h2 推时直接指令使 Davinci −2.4 点、TD002 +24.2 点，改用带消歧示例两者 +18.6/+21.1 点；向 h1 的汇总排除了原先已强偏 h1 的情感数据，不能将两列作镜像因果。模板、演示选择及与目标任务无关的词项都计费；只验这些模型与二元规则的行为归因，不宣称恢复内部学习算法。

### [Adaptive Chameleon or Stubborn Sloth: Unraveling the Behavior of Large Language Models in Knowledge Conflicts v1](https://arxiv.org/pdf/2305.13300v1)

New #740。只取良性 QA 的评价协议及 §3.6、§4.1/4.2、Table 5 汇总，不采用诱导证据构造策略。可在已验证原闭卷答案的子样本把选旧答案、新答案和不确定分别计数，同一表示的信息顺序也须固定。ChatGPT 的 POPQA 混合证据按旧在先/反例在先换位，新选答案比 52.9%→59.7%，另有不确定；该响应与事实真实性无必然对应，更不能套作生产错误率。外部查证、来源等级、矛盾处理和允许拒答须独立设计。

### [Chain of Knowledge: A Framework for Grounding Large Language Models with Structured Knowledge Bases v1](https://arxiv.org/pdf/2305.13269v1)

New #720。只取授权知识源的普通检索：§§3.1–3.2 的实体链接与结构化查询生成先于回读，查询质量和最终事实核验是两级。§4.3/Table 2 同阶段相对只给正确查询，在 triplet 评估 26.1%→54.1%，SPARQL 37.0%→41.2%；负例训练增加生成与监督数据，不是纯同 token 训练。§6.1/Table 3 只在一小部分 FEVER 上用共同 GPT-3 分支 55.0→58.0，同表其它行包含不同模型和人口，不拼总榜。回读、实体映射及外部证据完整性另验，不把输出合法查询当事实正确或权限。

### [Can We Edit Factual Knowledge by In-Context Learning? v1](https://arxiv.org/pdf/2305.12740v1)

New #446。§4.2/§5 与 Table 2/3 比较同 GPT-J 的单句新事实提示与 32 个有检索/保留用途的示例：目标分近同（99.7→100），邻域分 37.9→77.0；去掉 retain 示例虽目标仍 100，邻域只 11.5。邻域是 CounterFact 构造人口和两候选概率比较，不测所有旧知识。额外检索/编码器参数及示例上下文仍有费用，底座不改并不能说服务没有持久状态；只要不供这份派生提示便不是同一次上下文编辑，论文没证明模型知识资产持久替换。

### [LOGIC-LM: Empowering Large Language Models with Symbolic Solvers for Faithful Logical Reasoning v1](https://arxiv.org/pdf/2305.12295v1)

New #201。§§3.1/3.3–3.5 将形式表示、求解与结果解释分开；外部普通求解器失败的反馈只能帮助消除一部分不可执行表示，不证成功求解的形式与原题语义相同。Table 3 同 GPT-4 在 ProofWriter 深度 5 的均衡 600 题上，CoT→Logic-LM 为 68.11→79.33；PrOntoQA 98.79→93.60，存在反向。Fig.3 的 FOLIO 重试针对执行错误率，不量所有错误翻译；模型调用、求解、独立语义检验均计费，不推到实际代理权限或一般安全。

### [Evaluating and Enhancing Structural Understanding Capabilities of Large Language Models on Tables via Input Designs v1](https://arxiv.org/pdf/2305.13062v1)

New #611。§§2/3/5 分开表界、逐格查询、行列读取和合并格；Table 1 同 HTML 条件移除 partition mark，cell lookup 44.00→59.00，但 merged cell 76.67→70.33。比较同字符排布或位置才能解释分项；不能由总体均分宣布一种序列化普适。有无示例、表格尺寸、问题顺序、额外 tokens 和精确输出格式均会影响测量；作者对顺序影响的正文解释与表的归一条件容易混读，此处仅采用删分隔的明确配对，不把弱单元格读取变成整个工作流最优格式。

### [Are Large Language Models Good Evaluators for Abstractive Summarization? v1](https://arxiv.org/pdf/2305.13091v1)

New #633。§5/Table 6 的 1,200 篇合并人口里，ChatGPT-RTS 与人评 consistency 的 Spearman 是 0.313；拆到每个模型 100 篇，Table 7 的 M12/M22 分别是 −0.010/−0.111（两个有限估计，不断言可靠负相关）。Table 9 的分组相关是系统平均质量与组内相关之间的第二层统计；Table 10 的近邻系统配对异于逐篇评审，consistency 与 relevance 的 81.8%/54.5% 是 11 个系统对上的偏好一致率。评分、配对、维度说明与人评均有开销；不能用少量组或单总体相关代目标人群的放行点。

### [Explaining How Transformers Use Context to Build Predictions v1](https://arxiv.org/pdf/2305.12535v1)

New #323。§§2.3–2.5 将选定目标与备择词的 logit 差沿残差与注意力分项追溯；§4 的删词另做前向，会改变可访问语境，回应的是不同问题。GPT-2 Small App.C/Table 7 的 SVA-1，ALTI-Logit/删词的标注证据 MRR 为 .641/.389，但 NPI 项为 .417/.663，指标不是所有任务的优越性。解释目标/备择、分词、上下文和评价词位必须绑定；层级记录、对照前向与语言标注都计费。只验所测对齐，不把标注词命中当全模型真实因果。

### [Is Synthetic Data From Diffusion Models Ready for Knowledge Distillation? v1](https://arxiv.org/pdf/2305.12954v1)

New #553。§§4.1/4.3–4.5 用 200K 类条件合成图和 100 epoch 训练 ResNet18 学生，在 ImageNet 真验证集读 top-1。Table 5/6 的相同 100 步下，guidance 2→4 使 ImageReward −.292→−.016，但学生 57.22→54.78；Table 8 换 ResNet18→ResNet34 教师，教师分 69.75→73.31、学生反从 57.22 到 54.17。Table 9 只固定样本曝光的近似预算，没固定合成费；代理分不等人类保真，各指标和教师设置不能独因果。无 ViT 等大模型证据，合成、蒸馏与独立真数据核验各计费。

### [OPT-R: Exploring the Role of Explanations in Finetuning and Prompting for Reasoning Skills of Large Language Models v1](https://arxiv.org/pdf/2305.12001v1)

New #60。§3/Fig.4 与 §4/Table 2–4 分开 OPT、只用答案的 OPT-R、带解释 OPT-RE，再交叉无/有示例解释；数值类为 44.8/65.2/64.7，类比 49.0/62.9/60.8，优势不专属于解释监督，另有原 OPT 更好的技能。§3.2 对每个任务取四个评分规则的峰值，不能视作固定上线读出；解释标注、训练及示例 token 另计。这是解释在哪个环节有用的局部消融，不证明模型产生忠实理由。

### [Diffusion Co-Policy for Synergistic Human-Robot Collaborative Tasks v1](https://arxiv.org/pdf/2305.12171v1)

New #141。方法将人类搭档最近的动作和环境观察作为后续协同动作序列的条件。Table I 为留出的普通抬桌地图及未见地图构型各 84 个，列最好种子和三种子均值；Table II 有人试验另分方向、参与者和运行时间。CoDP-H 在受测设置改善成功率，不能合并这些分母或由个案交接推出安全性。学习搭档条件需双人示范，采样/规划等待和物理约束仍在。

### [GraVAC: Adaptive Compression for Communication-Efficient Distributed DL Training v1](https://arxiv.org/pdf/2305.12201v1)

New #154。§III 用压缩前后的梯度信息代理和每种压缩率的吞吐选择档位，不满足阈值退低档直至稠密梯度。§IV 8 台 VM/32×V100 16GB、PyTorch 1.10.1；Table II 对 Top-k 10× 的训练时间基线，ResNet101 为 4.32×、准确率 80.2% 对 80.14%，VGG16 仅 1.95× 而静态 RedSync 1000× 有 3.6×、准确率各为 90.48% 和 90.3%。不能把节省浮点通信量当延时；搜索档位、压解、收敛和带宽共同计费。

### [Autoregressive Modeling with Lookahead Attention v1](https://arxiv.org/pdf/2305.12272v1)

New #193。§2 用 proposal 抛出多个暂定后缀，再让当前 next-token 读出访问其嵌入；这不是消费真实未来。§4.2–4.3 与 Fig.3–5 拆填字、形态变化及 proposal 温度扰动，部分设置并不依赖高信息的续写；加两层普通块也不是配平额外前向。额外 rollout 采样、嵌入与读出都计费，不替代原分布验证或构成解码加速。

### [InstructVid2Vid: Controllable Video Editing with Natural Language Instructions v1](https://arxiv.org/pdf/2305.12328v1)

New #216。§§3、4.1/4.2 将带指令的合成编辑监督与相邻帧差目标结合，输入采样为 8 帧 512²；50 步 DDIM 是生成时采样器。§4.5/Table 2 同文消融的帧差 38.91→30.67、光流代理 12.86→9.49；较平滑不自动等真实运动或指令遵守。长片段切六秒再划分不等跨来源持出，视频标注/合成、训练和多步采样分开付费。

### [PiVe: Prompting with Iterative Verification Improving Graph-based Generative Capability of LLMs v1](https://arxiv.org/pdf/2305.12392v1)

New #244。§§3–4 训练小模型找缺失图三元组，可回送生成器重提示或离线追加。KELM Table 3 的 Single Verifier 第四轮，迭代提示/离线为 T-F1 20.17/18.55、G-F1 6.61/6.17、GED 11.95/12.18，但 G-BS 86.83/86.94 反向。Table 4 六示例改变初始条件，不算等调用预算。验证器训练、循环调用与多余边检查各有成本；覆盖漏边不证明全部事实或原意。

### [Pruning Pre-trained Language Models with Principled Importance and Self-regularization v1](https://arxiv.org/pdf/2305.12394v1)

New #246。§3 用受约束重要性近似排权，迭代剪枝用上次稀疏 checkpoint 自正则。BERTbase 80% 稀疏的 Table 6，RTE 经验风险、固定蒸馏、自正则为 70.9/70.3/72.7。Table 7 是不同的执行对照，RTE 0%→80% 同两行同时报 0.110→0.041 秒、340→38 MB 和准确率 69.3→69.0，绑定 Xeon E5-2640、batch 1、DeepSparse/CSR。两表不能合并；稀疏掩码、存储索引和执行后端决定真实收益。

### [Augmenting Autotelic Agents with Large Language Models v1](https://arxiv.org/pdf/2305.12487v1)

New #299。§4/Fig.2 的普通文本环境将提目标、尝试、观察后重标拆开。Fig.3 以 69 个手编目标和 reward 函数独立读回；无新增交互时换 oracle 重标会提高读数，说明学到行为与为行为选对目标标签并不等价。oracle 不是线上策略，外部 LM、环境交互、重标及独立任务验收都计费。

### [Automated Few-shot Classification with Instruction-Finetuned Language Models v1](https://arxiv.org/pdf/2305.12576v1)

New #341。§§3–5 用共享模板检索，在任务训练样本内选可区分的答案词；不是无模板/无标注。Table 1 同 T0-3B、每类 32 样本、五次运行，AuT-Few/T-Few 汇总 66.3±2.5/64.2±2.4（Amazon-CF 是 MCC）。Table 2 相对 T-Few 的估算训练 FLOPs 约七倍，按 FLOPs/token 与处理 token 数计，不是本表实测墙钟。机器预算换人工作业，不是无代价自动化。

### [Keeping Up with the Language Models: Robustness-Bias Interplay in NLI Data and Models v1](https://arxiv.org/pdf/2305.12620v1)

New #364。只核普通 NLI 诊断统计，不采用有害样例。§§3–4/Table 5–7 对成对假设拆正反向错误及两边同错；若仅看方向差，两个高错误率仍能抵消。AlBERT 在构造的 BBNLI-next Table 7 汇总误判 29.78，分别有 pro 7.45、anti 7.28、group-insensitive 15.04（四舍五入）。新难集经模型过滤及人工验证，不能由抽样人口推出自然频次或通用公平性。

### [In-Context Learning of Large Language Models Explained as Kernel Regression v1](https://arxiv.org/pdf/2305.12766v1)

New #461。§4 的渐近式依赖 HMM 和预训练分布假设；§5/Fig.3 用 GPT-J 某头最大注意力做标签加权重建，最佳受选头对原模型和真标签分别为 89.2%、86.4%。Fig.4 的预测相似相关本身不高，挑头回读不是干预；§7 保示例顺序/错标签未解释及单 token 分类边界。这里只把它用作可检查的解释候选，不替真实推理路径。

### [Meta-in-context learning in large language models v1](https://arxiv.org/pdf/2305.12907v1)

New #527。§3.1/Fig.2 将多个人工一维负斜率任务依次放在同一提示中，比较同一模型在先后任务的上下文先验和已知分布的 Bayesian 读出，不更新模型参数。§3.3/Fig.4 的 42×50 次是从 60 个真实回归数据集剔除不足五特征后作五特征提示模拟，测 RMSE 与输出范围，不是重做负斜率构造；该设置补测 GPT-4 略弱 GPT-3。任务次序和累积 token 成本保留，不外推长期记忆。

### [ControlVideo: Training-free Controllable Text-to-Video Generation v1](https://arxiv.org/pdf/2305.13077v1)

New #623。§3–4 在固定 ControlNet 扩到跨帧 attention、帧插值平滑与关键帧分段采样。Table 1 的 125 个 motion-prompt 对测一致性；Table 3 比第一帧/稀疏因果/全帧，还单独做 smoother 消融。作者 §4.4 承认全交互增加时间，局部一致性代理和偏好不是端到端长视频无闪烁，推理、格点条件和显存仍付费。

### [Policy Representation via Diffusion Probability Model for Reinforcement Learning v1](https://arxiv.org/pdf/2305.13122v1)

New #650。只核普通 MuJoCo 控制。§§5、7.3/Fig.9 在同一动作改进路径上用 diffusion 或 VAE/MLP 拟合动作分布；Table 1 的 20/50/100 步不是任务无关的单调收益：HalfCheetah 平均 return 的 100 步 10,472.31 对 20 步 9,343.69，Walker2d 则为 4,409.18 对 4,467.20，均带所报波动。多步时间与样本代价分别付，不把理论条件改写为部署保证。

### [Is Fine-tuning Needed? Pre-trained Language Models Are Near Perfect for Out-of-Domain Detection v1](https://arxiv.org/pdf/2305.13282v1)

New #726。§4/Table 2 用 ID 样本建 KNN 或 Mahalanobis 参考；20NewsGroups→SST-2 的 KNN FPR95 预训练表征 0、CE 微调 .155，NewsCategory 的同域异类则预训练 .845、CE .465。任务协议和距离读出须绑定；不调参数仍需参考样本，不能拿跨域零误报替目标域工作点或 ID 分类准确率。

### [How do languages influence each other? Studying cross-lingual data sharing during LLM fine-tuning v1](https://arxiv.org/pdf/2305.13286v1)

New #729。§§3–4 以归一化训练梯度归因减少范数捷径，PAWS-X 通过删样重训对照，Fig.1 画高正向、App. Fig.7 画高负向移除；XNLI 前 100 个高负分样本移除未带来对称置信度升幅见 §4 Results，不是这两幅图。Table 4 拆 XNLI/PAWS-X 平行翻译份额，非平行 MARC 上同语言影响更强但仍有跨语贡献。归因与重训都付费，不给训练语言份额的因果配方。

### [VideoLLM: Modeling Video Sequence with Large Language Models v1](https://arxiv.org/pdf/2305.13292v1)

New #734。§4 将视觉表征映射到因果解码器可读序列，配任务头。§5/Table 3 同 GPT-2 的 OAD 下，基础读出 Action Top-5 Recall 20.1，四档 LoRA 为 19.5–19.8、prefix r=4 为 21.4；可训练参数数另报，非等参数。Fig.4 另列不同底座对各任务的相反排序。保序列接入、读出和适配位置的受限反例，不推全视频任务的通用 PEFT 选择。

### [ViT-TTS: Visual Text-to-Speech with Scalable Diffusion Transformer v1](https://arxiv.org/pdf/2305.12708v1)

Cross #819。[单 DOI](https://api.datacite.org/dois/10.48550/arXiv.2305.12708)登记与精确日程合定北京 05-23，非 Cross 标签定首发。§§3–4/Table 1 在普通合成未见声学环境中，同为无预训练的约 41.36M Transformer-B 与 42.3M WaveNet 的 MOS 为 3.90±.07 和 3.78±.12。区间不代显著性检验，115.12M 大档不是同规模；视听数据、去噪 backbone 与声码器成本另计，不推普适语音质量或更低时延。只审论文文字、表格，不取得或播放样例。

### [GSURE-Based Diffusion Model Training with Corrupted Data v1](https://arxiv.org/pdf/2305.13128v1)

Cross #841。[单 DOI](https://api.datacite.org/dois/10.48550/arXiv.2305.13128)和精确日程合定北京 05-23。§§3–4.1/Eqs.9–11、Table 1 的普通 32² 灰阶图在已知线性测量、加性高斯噪声、随机投影覆盖充分的条件用投影风险估计学习，不向去噪训练提供干净真值。模拟轻度损坏、10k 生成样本，10 DDIM 步对 oracle 的 FID 为 18.77/21.99，100 步为 8.82/6.84（低分佳）；更严重退化有额外损失。可靠可识别性和估计成本是条件，不是任意真实脏数据的修复法。

### [CombLM: Adapting Black-Box Language Models through Small Fine-Tuned Models v2](https://arxiv.org/pdf/2205.12213v2)

Replace #919。[v1](https://arxiv.org/pdf/2205.12213v1)是翻译模型混合用于释义，不能替代 v2 域适配对照。v2 §3/Table 1 的 Enron PPL：域内微调 OPT-1.3B 为 3.30、OPT-30B 为 5.53、固定平均反退到 3.47、按熵的标量组合为 3.24；其它域训练量另记。大模型仍须开放相容 token 概率，小模型的训练、读出组合和不可用的 oracle 分开。不推文本输出 API、同权重对齐或 RAG。

### [Self-supervised Meta-Prompt Learning with Meta-Gradient Regularization for Few-shot Generalization v3](https://arxiv.org/pdf/2303.12314v3)

Replace #1122。[v2](https://arxiv.org/pdf/2303.12314v2)的机制与主结果不重计。v3 App. A.4/Tables 6–7 的课程消融有反向结果：去课程后 QNLI 62.6 对完整 61.7，SST-2 则 86.8 对 87.3；修订另披露约 140 GPU h 与多种子。只保该任务协议及成本限制，不称新增模块逐项必要。

### [Inspecting and Editing Knowledge Representations in Language Models v2](https://arxiv.org/pdf/2304.00740v2)

Replace #1133。[v1](https://arxiv.org/pdf/2304.00740v1)三条件表换为 v2 §6/Table 5 的普通 CounterFact 先验/上下文并用 shortcut 比较。在先验 φ 为 shortcut .43、REMEDI .26；上下文为 .21/.24。随机模型的先验 F1=.54 但 φ=.09，不可互换量尺或把单表当内部机制定位。只收防御性诊断差额，不列诱导样例或细节。

### [RRHF: Rank Responses to Align Language Models with Human Feedback without tears v2](https://arxiv.org/pdf/2304.05302v2)

Replace #1138。[v1](https://arxiv.org/pdf/2304.05302v1)已有排序损失和混合候选，v2 §§4–5/Table 8 才增加固定/在线候选和一次生成/best-of-n 的对照；新增 −.86 reward/PPL 19.76 的行有 KL、参考模型及候选预算。生成、更新与推理采样成本未配平，不放大为免在线运行时或偏好/事实保证。

### [Search-in-the-Chain: Towards Accurate, Credible and Traceable Large Language Models for Knowledge-intensive Tasks v4](https://arxiv.org/pdf/2304.14732v4)

Replace #1154。[v3](https://arxiv.org/pdf/2304.14732v3)已有四个多跳任务、链式查询和检索纠正/补齐，不重计原 HotpotQA 的 56.91 及检索正反观察。v4 §§4.1–4.2/Table 1 新增槽填充、FEVER 和 ELI5，分别拿走验证和补齐。gpt-3.5-turbo/ColBERTv2 下，完整/无验证/无补齐的 HotpotQA 为 56.91/46.11/53.05，zsRE 的 cover-EM 为 57.29/43.58/45.78，ELI5 的 ROUGE-L 是另一分母和量尺。分支需要不同调用，Bing 个案也不是等预算对照；有限诊断差额不保证检索来源可靠。

### [Knowledge Refinement via Interaction Between Search Engines and Large Language Models v2](https://arxiv.org/pdf/2305.07402v2)

Replace #1194。[v1](https://arxiv.org/pdf/2305.07402v1)已有 TREC DL’19/20 和轮次数/策略对照；v2 §§5.3–5.4/Table 2 新增六个 BEIR 低资源任务。TREC-NEWS 上 InteR/HyDE 的 nDCG@10 百分制为 52.8/44.0，ArguAna 反向为 40.9/46.6；ArguAna 用一轮而常规两轮，并消费多条生成示例和候选。只采用跨任务反侧，不用零样本代零调用、用排序分代问答事实，或声称同费率和真实延迟。

## 5. 缺口与下一步

- **本窗终态保留项：** Anthropic、Google Publications/DeepMind、FAIR 同期研究目录与 MMS 论文正文首公开、Qwen、DeepSeek、Moonshot、MiniMax 的同期原档，以及智谱/百度的机构级档案，不用于正面证据、Books 或无遗漏断言。取得同期具日期的一方目录或技术正文后按[实际端点和 MMS 版本分工](../_sources/daily-20230524/DISCOVERY.md#meta-和其他来源待恢复)定点重开；Hunyuan 只待用户解除暂停。

## 6. 复核

复核者：本轮主协调（非日报作者）。[独立整日复核](../_sources/daily-20230524/FINAL_INDEPENDENT.md)核两份公告和来源停止范围、58 个候选及证据一一对应、具名重要版差和分层排除、三处实际 Books 与外部保留边界。

结论：通过

[首批准入回执](../_sources/daily-20230524/ADMISSION_INDEPENDENT.md)由主协调独立完成，范围为两份实际原榜、十项精确题摘、RWKV 旧固定 README 及代表排除；[第二批准入](../_sources/daily-20230524/SECOND_ADMISSION_INDEPENDENT.md)覆盖后 15 项。[非作者分项证据复核](../_sources/daily-20230524/SECOND_REVIEW.md)和两处书稿独立证据合计覆盖首两批 25 个 New、八项重要修订及指定排除；实际读回 METRO base/base++、FIT 变元、stride 测量协议的三处纠正及 MMS 归属。

两项 Books 的 [独立 PRE](../_sources/daily-20230524/BOOKS_PRE_INDEPENDENT.md)和[独立 POST](../_sources/daily-20230524/BOOKS_POST_INDEPENDENT.md)均已通过，非书稿作者核了 Ch28 的 Large/XL 条件、Ch23 的同编码器对照和另一路蒸馏，以及两处唯一标记与相邻论证；两个写入点均释放。

第三处 Ch28 METRO 的 [PRE](../_sources/daily-20230524/METRO_PRE_INDEPENDENT.md) 和[实际 POST](../_sources/daily-20230524/METRO_POST_INDEPENDENT.md)由主协调完成，核到实际同词碰撞、等长 decoder 目标、原遮蔽归约与 encoder RTD 的语义差异及相邻段，写权已释放；不代整日。

[第三组独立复核](../_sources/daily-20230524/THIRD_INDEPENDENT.md)覆盖 17 个 New、#119 排除、RWKV 旧图及机构停点；整日复核已读回原表/协议六处更正。主协调[读回三 Cross、首九对 Replace](../_sources/daily-20230524/TAIL_CROSS_REPLACE_INDEPENDENT.md)，后一份[九对实际原件](../_sources/daily-20230524/TAIL_LAST9_REPLACE_INDEPENDENT.md)也已非作者独核。#1146 IDQL 是已深入核过的图注纠错：同一 batch 消融图 v1 Fig.8 错标在线微调，v2 Fig.6 改对；在线曲线在 v1 已有，非新增实验，保过程记录不重复入表。

校验：`python3 scripts/validate_research.py --report papers/2023/05/24/README.md` 通过 V3 结构与一致性；语义依据为上述非作者回执。
