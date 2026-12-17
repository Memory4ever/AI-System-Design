# Daily Research — 2023-08-01

**规范：** V3
**窗口：** 2023-07-31 ～ 2023-07-31
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-12T10:59:20+08:00

## 1. 结论

已恢复 arXiv 本窗公告原表，可区分首次公告、交叉分类和修订。此前的扩散和蒸馏勘误已分别补入 Ch24、Ch29，并通过独立写后复核；碳排放报告口径的修订保留在日报。本轮补入任务门控、训练集合出处审计及适配光探测噪声的训练—推理方案，共 22 个家族，均经本窗独立复核。未恢复的机构日档不按零命中计。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [官方 RSS](https://openai.com/news/rss.xml) 解析 1,459 个有日期的条目，最早 2015-12-11；将 07-25～08-04 转北京时间核对，邻近为 07-26 Frontier Model Forum 和 08-01 Confidence-Building Measures，本窗无 RSS 条目 | 已检查 | 结论仅限公开 RSS 档，不外推非 RSS 发布 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)和[News](https://www.anthropic.com/news)本窗精确 URL 的 CDX 查询均为空；[Alignment Science 档](https://alignment.anthropic.com/)七月两项正文都标 07-18，另核 [Claude 2](https://www.anthropic.com/news/claude-2) 07-11 | 受阻 | 有限栏目可核，但缺覆盖本窗的完整 Research 历史日档 |
| SRC-GOOGLE-AI | [Google Research 7 月博客档](https://research.google/blog/2023/07/)一页完整到 07-06，最近为 07-26；[DeepMind 博客第 10 页](https://deepmind.google/blog/page/10/)跨 7～8 月，RT-2 原件标 07-28；官方域题名/日期补检未得到具名本日正文 | 受阻 | 博客切片已处理，Google Research 和 DeepMind 论文目录的当日日级原件未确认 |
| SRC-META-AI | [Research 首页](https://ai.meta.com/research/)本窗精确 URL 的 CDX 查询为空；[出版目录第 25 页](https://ai.meta.com/results/?content_types%5B0%5D=publication&page=25)日期至 08-01，[第 26 页](https://ai.meta.com/results/?content_types%5B0%5D=publication&page=26)从 07-26 到 07-09，两页之间没看到 07-31 | 已检查 | 限目前可定位的出版目录切片，没恢复当期快照，不证明站外覆盖 |
| SRC-QWEN | [Qwen Blog](https://qwenlm.github.io/)现行入口、[作者 release 历史](https://github.com/QwenLM/Qwen#news-and-updates)最早开源 7B 制品是 08-03；当日[阿里云开发者问答](https://developer.aliyun.com/ask/525064)仅产品归属，不是新机制 | 受阻 | 发布日志只覆盖开源系列，需当期通义千问官方技术归档或具名原文 |
| SRC-DEEPSEEK | [官方站](https://www.deepseek.com/)无可查当期日档；[作者 Coder 制品](https://huggingface.co/api/models/deepseek-ai/deepseek-coder-6.7b-base)仓库创建于 10-23 UTC，不是 07-31 发布 | 受阻 | 已知仓不能代替 2023 年 7 月的早期公司发布记录 |
| SRC-MOONSHOT | [平台 Blog](https://platform.kimi.com/blog)可见列表属于后年，[公开项目仓](https://github.com/MoonshotAI)与 07-31 中英文题目检索未得到同期具名论著 | 受阻 | 需要能日期化的作者原稿或当期研究项目目录 |
| SRC-TENCENT-HUNYUAN | 按用户授权保持暂停，未访问 | 受阻 | 用户明确恢复后才复查，不作零命中 |
| SRC-ZAI | [官方研究入口](https://www.zhipuai.cn/zh/research)、[开发方发布记录](https://github.com/zai-org/ChatGLM2-6B#更新信息)和[原模型仓提交清单](https://huggingface.co/api/models/THUDM/chatglm2-6b-32k/commits/main)；官方公告日 07-31，制品上传的 Git 时间早于公告 | 受阻 | 32K 公告证据已核；该制品仓的上传首次可见性不用于本窗论证，机构同期研究全集未恢复 |
| SRC-BYTEDANCE-SEED | [2023 目录接口](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&count=5&page_token=10&order_desc=false)用 `x-tt-locale: US` 正反各取 0/5/10，均为同一组 11/11，末页无下一页；邻项为 06-13 PolyVoice、08-28 MagicEdit | 受阻 | 可见论文目录无本窗命中，当期技术博客归档缺口仍在 |
| SRC-BAIDU-ERNIE | [技术 Blog](https://ernie.baidu.com/blog/zh/)同期归档请求未取到；[千帆变更史](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj#2023%E5%B9%B47%E6%9C%88)对照 07-28 和 08-02 没有 07-31，另有不精确至日的 07 月记录；[ERNIE develop](https://github.com/PaddlePaddle/ERNIE/commits/develop/?since=2023-07-30&until=2023-08-01)实际空分组 | 受阻 | 月份产品记录、平台日志和空的分支切片不能替代文心历史研究目录 |
| SRC-XIAOMI-MIMO | [官方 MiMo 发布仓](https://github.com/XiaomiMiMo/MiMo)及[小米一季度披露](https://www1.hkexnews.hk/listedco/listconews/sehk/2025/0527/2025052700616.pdf#page=3)均将该产品线的公开发布放在 2025 年 | 不适用 | 不外推至 2023 年其他小米研究 |
| SRC-MINIMAX | [现行中文技术博客](https://www.minimaxi.com/blog)响应未见日期值，[英文 Research](https://www.minimax.io/blog)为较晚文章；限制 07-31 及模型/长上下文词的定点补检未找到具名作者技术原件 | 受阻 | 需可核日期的当年公开原件；不以现代首屏代替 2023 年档 |
| SRC-ARXIV | [窗内官方 CS 日公告镜像](https://web.archive.org/web/20230731010437id_/https://arxiv.org/list/cs/new) 01:04:37Z；当日榜 1～410（New 224、Cross 34、Replacement 152）。按[12 分类的主题补检原榜](../_sources/daily-20230801/DISCOVERY.md#终审后的定点查漏)，不逐项复审宽榜 | 受阻 | 原榜主题增量已处理；独立分榜未恢复，具体限制见 §5 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [f-Divergence Minimization for Sequence-Level Knowledge Distillation](https://arxiv.org/html/2307.15190v1#S7) | 2023-07-31 | 重要修订：[更早 ACL 正文](https://aclanthology.org/2023.acl-long.605/)已公开原方法；本窗只记 arXiv v1 的两条勘误，不重复评分 | 深入完成 | 整合：`TRAIN-SFT` [Ch29 蒸馏的目标与前缀](../../../../books/part-04-training-system/29-sft.md#distillation先定义目标与-prefix再比较-teacher) |
| [Open Problems and Fundamental Limitations of Reinforcement Learning from Human Feedback](https://arxiv.org/html/2307.15217v1) | 2023-07-31 | 分开反馈采集、代理奖励与策略优化三种失败，并说明联合反馈的分布偏移；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`TRAIN-RLHF` [Ch31 RLHF Pipeline](../../../../books/part-04-training-system/31-rlhf.md#rlhf-的完整-pipeline) |
| [Skeleton-of-Thought](https://arxiv.org/html/2307.15337v1) | 2023-07-31 | 对回答子段做并行而非取消每条自回归依赖；需共同验收输出质量与全链路延迟；3 + 2 + 2 = 7 | 深入完成 | 仅报告：早期应用编排对照有代表性；没有新 token 层机制或通用调度下的临界条件 |
| [Private-Library-Oriented Code Generation](https://arxiv.org/html/2307.15370v1) | 2023-07-31 | 用未知私有库的文档检索与执行测试拆分召回和生成；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`AGENT-RAG` [Ch76 检索与生成的证据路径](../../../../books/part-07-agent/76-rag.md#先沿一条证据走完检索与生成) |
| [Exploring Format Consistency for Instruction Tuning](https://arxiv.org/html/2307.15504v1) | 2023-07-31 | 将训练及测试侧指令格式分别操纵，以对照区分格式与任务泛化；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`TRAIN-SFT` [Ch29 同一目标的多模板对照](../../../../books/part-04-training-system/29-sft.md#同一目标的多模板梯度与反馈条件) |
| [Robust Distortion-free Watermarks for Language Models](https://arxiv.org/html/2307.15593v1) | 2023-07-31 | 把输出边缘分布保持与带密钥统计检出分开，定理与编辑鲁棒性证据并列；3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：`PLATFORM-SECURITY` [Ch72 检测单位和生成分布](../../../../books/part-06-ai-infrastructure/72-security.md#检测单位与生成分布必须对应) |
| [Scaling Data Generation in Vision-and-Language Navigation](https://arxiv.org/html/2307.15644v1) | 2023-07-31 | 对照仿真场景、渲染质量和生成指令，检验轨迹数据扩量的条件；2 + 2 + 2 = 6 | 标准完成 | 仅报告：保留 R2R 场景规模与渲染质量的反例，不把数据集局部混合结论固化为训练要求 |
| [ChatGLM2-6B-32K 官方公告](https://github.com/zai-org/ChatGLM2-6B#更新信息) | 2023-07-31 | 区分同系列基座所接收的长度、对话训练长度与长文本专门制品；2 + 2 + 1 = 5 | 标准完成 | 已有覆盖：`MODEL-LONG-CONTEXT` [Ch22 位置有效性](../../../../books/part-02-model/22-long-context.md#共同前提先验证目标距离上的位置有效性) |
| [Investigating the Learning Behaviour of In-context Learning](https://arxiv.org/pdf/2307.15411v1) | 2023-07-31 | 用同模型、同示例的标签扰动比较 ICL 和有监督适配；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`WORLDVIEW-LLM-INTELLIGENCE` [Ch8 ICL 的任务接口与标签交换](../../../../books/part-01-worldview/08-why-llms-show-intelligence.md#in-context-learning-改变了任务接口) |
| [MASE](https://arxiv.org/pdf/2307.15517v1) | 2023-07-31 | 将量化、计算图分区和多 FPGA 路径联合映射；2 + 2 + 2 = 6 | 标准完成 | 仅报告：原型说明联合设计可行，没有足够的全系统测量支持通用硬件选型变化 |
| [Minimally-Supervised Speech Synthesis](https://arxiv.org/pdf/2307.15484v1) | 2023-07-31 | 对比保留显式语义编码和把文本条件直接交给声学生成的两条路径；2 + 1 + 2 = 5 | 标准完成 | 仅报告：单语配置的局部架构对比未隔离语义编码本身的因果作用 |
| [Common Diffusion Noise Schedules and Sample Steps are Flawed v2](https://arxiv.org/pdf/2305.08891v2#page=8) | 2023-07-31 | 重要修订：补出零末端 SNR 时 DDPM 直接使用初始信号估计的更新，避免反向第一步除零；不重复评分 | 深入完成 | 整合：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24 DDPM](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#ddpm从可采样的加噪过程得到训练目标) |
| [Strong Calibration Tests](https://arxiv.org/html/2307.15247v1) | 2023-07-31 | 把失准子群发现与正式检验分开，并区分独立划分和 CV 的保证；2 + 1 + 2 = 5 | 标准完成 | 仅报告：固定二元风险预测器上的统计对照，不能替代 Ch66 按群体和任务做的部署验收 |
| [FeedbackLogs](https://arxiv.org/html/2307.15475v1) | 2023-07-31 | 把反馈、候选改动、决策和结果构成治理证据链；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`PLATFORM-FOUNDATIONS` [Ch57 三平面](../../../../books/part-06-ai-infrastructure/57-what-is-ai-platform.md#control-planedata-plane-与-evidence-plane) |
| [MemNet](https://arxiv.org/html/2307.15694v1) | 2023-07-31 | 固定槽位的显式历史与递归状态并存，将驻留限制与读出成本分开；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`MODEL-LONG-CONTEXT` [Ch22 压缩历史](../../../../books/part-02-model/22-long-context.md#将历史压入状态先定义读写再讨论容量) |
| [ETHER](https://arxiv.org/pdf/2307.15494v1) | 2023-07-31 | 在失败轨迹回标时以学习的近似谓词代替人工成功判定，并加视觉指称辅助任务；2 + 1 + 2 = 5 | 标准完成 | 仅报告：改造过的单次拾取仿真不足以改变 Ch26 真实条件下的轨迹对齐与验收要求 |
| [Prompt Guided Transformer v1](https://arxiv.org/html/2307.15362v1) | 2023-07-31 | 对照只在共享编码器、只在解码器或两端放入任务条件；2 + 1 + 2 = 5 | 标准完成 | 仅报告：受限密集视觉任务的适配位置消融，不能推导所有任务一次前向或共享模型普遍更省 |
| [CCLI v1](https://arxiv.org/html/2307.15460v1) | 2023-07-31 | 用文本概念从训练集全图嵌入建立视觉原型，再训练概念读出；2 + 1 + 2 = 5 | 标准完成 | 仅报告：全图特征上的读出对照不能改写 Ch23 的空间证据要求 |
| [Hugging Face 训练碳排放统计 v2](https://arxiv.org/html/2305.11164v2) | 2023-07-31 | 重要修订：改正摘要中披露比例下降的表述，并调整纳入样本的计数口径；不重复评分 | 深入完成 | 仅报告：Ch70 已分训练阶段、观测口径和未知项；不将模型卡调查转成部署排放估算 |
| [TaskExpert v1](https://arxiv.org/html/2307.15324v1) | 2023-07-31 | 按任务与位置融合共享专家输出，前层任务特征进入下一层混合；2 + 1 + 2 = 5 | 标准完成 | 仅报告：密集视觉有限消融不能单独归因整机成本、跨任务或异构部署差额 |
| [训练集合出处审计 v1](https://arxiv.org/html/2307.15067v1) | 2023-07-31 | 将受控训练集合的统计线索与普通输出标记、单记录成员及归属证明分开；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`PLATFORM-SECURITY` [Ch72 主动标记与可核验对照](../../../../books/part-06-ai-infrastructure/72-security.md#辅助模型与主动标记先付出可核验对照的成本) |
| [Quantum-noise-limited optical neural networks v1](https://arxiv.org/html/2307.15712v1) | 2023-07-31 | 将器件低信噪比纳入数字训练的激活模型，而不是部署时只截断精度；用实机推理区分低信噪比隐藏层和高信噪比输出的可行性；2 + 2 + 2 = 6 | 标准完成 | 仅报告：浅层光学原型验证受限机制，未给出目标模型和执行系统的选型边界 |

## 4. 证据与知识整合

### [f-Divergence Minimization for Sequence-Level Knowledge Distillation](https://arxiv.org/html/2307.15190v1#S7)

§2 的分解和 §3 表 2–3 中的比较已见于[更早的 ACL 正文](https://aclanthology.org/2023.acl-long.605.pdf#page=1)，不当成本窗首次公开。当窗 [arXiv v1 §7](https://arxiv.org/html/2307.15190v1#S7) 新增两条纠正：完整序列混合的条件概率由式 (12) 的前缀比求得，等价于以两模型生成该前缀的相对概率加权；原实验用逐步等权近似，不能拿它验证精确序列 JS。RKL、JS、TVD 对期望中的学生采样分布停止求导，也不能把局部梯度写作完整序列目标的梯度。Ch29 保留固定前缀目标作为合理方案，只新增序列混合反例和访问分布对梯度的作用。非作者已实读新增段落及前后文，独立写后通过；未复现实验或重跑原方法。

### [Open Problems and Fundamental Limitations of Reinforcement Learning from Human Feedback](https://arxiv.org/html/2307.15217v1)

v1 图 1 和 §3.1–3.4 分开采集信号的偏差、奖励模型在新策略分布上的误差，以及策略寻找奖励高估区域的压力。固定离线反馈易暴露于新 rollout 的分布偏移；随策略重采偏好有新标注成本，还可能积累被高估特征的样本。作者综合多个来源构造故障分类和治理建议，没有匹配预算的单一算法实验或普遍不可能定理。Ch31 已用完整流水线将偏好数据、代理奖励和策略优化分责，并单列人群异质性与奖励泛化；不重写为算法排行。

### [Skeleton-of-Thought](https://arxiv.org/html/2307.15337v1)

v1 §2–3 先生成纲要，再并行调用或批量续写各段；单段内依旧逐 token 自回归。API 以纲要调用加最慢扩展调用估时；开源模型部分用 A100 profile 模拟，另见附录 C.4 的实际批量对照，不能合并为同一协议。StableVicuna-13B 的短基线与较长扩写几乎消掉延迟收益；数学、代码等强跨段依赖问题质量也可能退步。共享 serving 时，额外 prompt、副序列和 KV 要计费，响应关键路径变短不等于同并发的 goodput 改善。Ch44 已区分并行各分支与原串行采样；本例是回答编排，没有核到应增加的通用算子或服务阈值。

### [Private-Library-Oriented Code Generation](https://arxiv.org/html/2307.15370v1)

v1 §4–5 分 APIFinder 检索 API 文档、APICoder 消费签名／示例；§7 表 2 比较无参考、oracle API、检索 API 和人选 API，按私有库 benchmark 执行测试。正确 API 提示与真实召回应分账，示例有用不代表更多召回一定更好；索引与额外输入都计费，实验不证明访问权限、库版本或生产副作用正确。Ch76 已拆开初检对象、准入证据与真正交给生成器的内容；工具授权仍是另一层。本例提供代码测试场景的对照，不重复入书。

### [Exploring Format Consistency for Instruction Tuning](https://arxiv.org/html/2307.15504v1)

v1 表 2 保持 Ni-v2 训练设定，对四种目标格式比较测试侧原始输入、规则重排和模型改写。表 3 另比较训练侧在 Ni-v2 加 CrossFit、FLAN 或 P3 的重写；P3 条件的模型改写不如规则对照，不能把测试侧改善搬成训练侧定律。API 改写增加费用并可能改任务定义或引入虚构限制。Ch29 已要求同一目标下按模板条件和未见任务分别验收，保留普通混合与原适配路线。

### [Robust Distortion-free Watermarks for Language Models](https://arxiv.org/html/2307.15593v1)

v1 §2 定义 1、引理 2.1 与两个采样构造区分了有限长度、逐步独立随机序列下的完整输出分布，与固定密钥或重复上下文的条件行为。§3.1–3.3 的 OPT-1.3B、LLaMA-7B、Alpaca-7B 数据在输出长度、模型随机性与编辑条件上不同；更低熵指令输出更难检出。§2.3.2 还为降成本共用随机排列，论文自己说明这不保某些检验分析所需的独立条件。密钥、对齐、误报校准与部署开销都须另验；统计检出非内容真实、授权或通用来源证明。Ch72 已用文字水印的固定密钥重复采样例把单步边缘、序列分布和误报分别验收，并保留低熵、短输出的限制。

### [Scaling Data Generation in Vision-and-Language Navigation](https://arxiv.org/html/2307.15644v1)

v1 §4.2–4.3 表 2–6：导航图决定可采轨迹，场景量、渲染修复和指令质量是分别变化的输入。R2R 表 4 的未见环境中，向已修渲染的 HM-E 加入未修的 Gib-E 未提高成功率；修复后合并有改善。表 6 区分预训与微调的投放，某些增广场景在两阶段的收益不相同。制作导航图、修复渲染、生成指令均是数据成本，结论限仿真和该模仿学习配置。Ch26 已用 R2R/HAMT 的配对扰动要求保留原轨迹及语言来源，并在未见场景上验收；本例细化的是原表的渲染和阶段条件，在日报留作限定案例，不新增普遍数据配比或实机场景结论。

### [ChatGLM2-6B-32K 官方公告](https://github.com/zai-org/ChatGLM2-6B#更新信息)

开发方记录 07-31 发布专门权重。[固定模型卡](https://huggingface.co/zai-org/chatglm2-6b-32k/raw/2990a098659f8d7662df92be9322e2dd6c6b3250/README.md)说明修改位置编码并在 32K 长度做对话训练，相对 ChatGLM2-6B 的 8K 对话训练条件发生改变；不能把本产品的 MQA 或 FlashAttention 看作当日首次新增，也不能由 32K 最大标称长度推出全窗稳定能力。固定卡提交时间为 07-31 02:34:25Z；07-30 15:06:16Z 的上传提交在北京窗外。Git 提交时间只用于定位快照，不能推导首次对外可见性；本窗记录的是公告事件本身。

### [Investigating the Learning Behaviour of In-context Learning](https://arxiv.org/pdf/2307.15411v1)

v1 §4 图 2～5 区分随机错标与类比例失衡；同一批示例用于 ICL 提示或监督更新，并用 GPT2-Large、GPT2-XL 与 GPT-J 在分类集上比较。全换错标签表现降低；部分中间噪声不单调，类别分布与模型大小也改变相对结论。ICL 不付本次参数更新费用，但每次请求要携带带标签示例，不能据此说 CPU/GPU 总成本一定低。Ch8 已用标签映射交换检查模型是否消费当前示例，并要求不要由行为直接归因于内部学习算法。

### [MASE](https://arxiv.org/pdf/2307.15517v1)

精确 v1 §III～V、图 6 与表 V 将算子精度、流式硬件块及多器件划分放在统一图表示中，软硬件共用验证样本对照结果。Alveo U250 结果包含 Vivado 综合后的面积和联合仿真的时钟周期，并非线上 serving；部分 OPT 项的硬件面积或结果缺报，机间传输与主机/服务端成本没有形成完整等质量对照。选配、综合、链路和精度回归均需计费。Ch49 已在计算图的布局、编译映射和资源约束处区分同一概念，MASE 的确切 FPGA 原型保留在日报。

### [Minimally-Supervised Speech Synthesis](https://arxiv.org/pdf/2307.15484v1)

v1 §2.1.2–2.1.3 与表 1～2 展示 Tetra 路径有中间语义编码、Tri 路径直接从文本条件生成时长等；结果按普通话协议报告韵律、字错率和主观相似度。前者多付中间表示的构造和学习成本；比较也改变了生成阶段与表示，不能把分项表现归因给单一的“删语义 token”。Ch24 已把语音的条件表示、局部采样和波形读出分开，现有证据不足以改成普遍删除中间语义编码的原则。

### [Common Diffusion Noise Schedules and Sample Steps are Flawed v2](https://arxiv.org/pdf/2305.08891v2#page=8)

该版本在当日 Replacement #354；独立初校比较了版本化作者 TeX，确认附录新增且不限于摘要。v2 附录 A 式 (17)–(20) 给出反向第一步的边界：前向 `alpha_T=0` 时，速度预测换算回噪声只会得到 `x_T`，再代噪声均值式是 `0/0`。相邻 DDPM 步若直接用由速度读出的 `x0_hat`，均值保留 `sqrt(alpha_bar_(T-1)) x0_hat`；随机项取决于反向过程选用的方差。该代数修正不保证旧 checkpoint 换配置后不掉质量，亦不外推跳步行为。§3.3 的实际采样起点也需和训练策略对齐。Ch24 普通 DDPM 公式之前无此端点特例；写入前后由 Dirac 核确版、符号、第一反向步范围和 score/CFG 衔接，实际写后通过。未复现实验或替换 scheduler。

### [Strong Calibration Tests](https://arxiv.org/html/2307.15247v1)

v1 §2 先在一组带结果样本上找疑似失准区域，再在独立样本用残差做检验，避免发现和验收共用偶然波动。单次划分在文中条件下有有限样本的 I 类错误控制；交叉拟合提高数据利用率，但其结果依赖收敛等条件，只给渐近控制。§3–4 限定固定二元风险预测器，未拒绝原假设不证明所有罕见子群已校准。这是 [Ch66 校准与放行](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#排序概率校准与放行阈值承担不同责任)的定点统计例，不将它扩成生成系统的通用放行检验。

### [FeedbackLogs](https://arxiv.org/html/2307.15475v1)

v1 §§3–4 将反馈来源、候选变化、是否实施及观察到的结果串为变更记录，区别于只保存请求事件或只登记新模型。代价是采样、记录和审阅责任都要配置。§4.3 的项目尚未全部结束；汽车例的角色与流程是假设，使用真实计算结果不证明整个生产闭环的收益。Ch57 的 evidence plane 已区分可追溯决策与运行时状态，本材料不另增治理 owner、生产证明或书稿变更。

### [MemNet](https://arxiv.org/html/2307.15694v1)

v1 §V Eq. (20) 的稠密读出仍遍历各显式槽，FIFO 控制保留的条目数；逐出条目不意味着递归状态、其他槽和未来输出均已清除其影响。§VI 的复制任务图显示早期条目也可遗失，语言对照限于 bAbI，表内结果包含多次运行取优。Ch22 已将历史容量、可寻址性和读写代价分开，本例不证明无损回读或线上净加速。

### [ETHER](https://arxiv.org/pdf/2307.15494v1)

v1 §§3.1–3.2 用学习的近似谓词为回放中的改写目标估计奖励，另用视觉指称辅助任务从原先失败的经验中构造目标。环境发出的真实行为反馈不被删除；近似谓词错误可能把噪声写入回放。§4 表 1 和附录 C 限于改造过的 BabyAI 单次拾取、200k 观测；需要同时核对 R2D2 及 HIGhER 对照，且部分仅替换谓词的分支没有稳定收益。只留实验对照，不给真实机器人、自然语言指令与物理动作之间的通用迁移背书。

### [Prompt Guided Transformer v1](https://arxiv.org/html/2307.15362v1)

v1 方法部分用受训任务提示词元参与共享编码器、解码器的注意力，不是通过人写指令变成任意新任务。Table III 仅编码器有条件时在受测设置中接近两端都有，只在解码器较弱，分项也不一致。共享参数减少的是重复驻留的可能支出；论文仍按任务执行前向，不能将之写成多个任务一次计算。对 Ch23 只作密集预测成本对照，不重写读出规则。

### [CCLI v1](https://arxiv.org/html/2307.15460v1)

v1 §§3.2–3.4 用冻结 CLIP 从训练样本的全图特征中按文本概念检索，形成可学习的视觉原型与分类读出。Table 5 去掉描述概念支路后，ImageNet 16-shot 的 66.53% 变为 63.35%；这隔离的是所测配置的支路贡献，不代表模型定位了概念出现的位置。制备概念、检索、聚合和训练均计成本；没有像素落点和解释忠实性证据，不与 Ch23 的密集空间证明混同。

### [Hugging Face 训练碳排放统计 v2](https://arxiv.org/html/2305.11164v2)

当批 Replacement #357。[v1 摘要](https://arxiv.org/pdf/2305.11164v1#page=1)所说的披露比例下降，在 v1 正文已没有足够斜率证据；v2 摘要改成未见进展，仍另报披露样本的排放中位数稍降。v2 §III-B 的 170,464 个条目是目录分母，1,417 条报告排放，约 1,293 条是 AutoTrain；约 50 条人工整理子集不能与总体分母互换。§IV-C.3 的微调对预训练差异经校正后未达文中显著阈值（p=0.29），不采用不自然的百分比措辞，不推出两种训练成本等同。缺字段、口径不统一、自报告和样本偏向不是零排放，无法拿这份统计替代同模型、同阶段的计量。[Ch70 的训练账本](../../../../books/part-06-ai-infrastructure/70-cost.md)已拆分共享基础训练、分支、功率测量及未知字段；保留这次修订作自报告口径反例，不改书或推出当前行业排放。

### [TaskExpert v1](https://arxiv.org/html/2307.15324v1)

原榜 New #87。§3.3 式 (3)–(4) 用局部上下文产生各任务、各位置的权重。本层共享专家产生视觉特征，前层任务状态作为额外输入，由每个任务独立的预测头读出。这不是只执行少量语言模型 FFN 的调度。§4.2 Table 1 在 ViT-Base 上依次比较普通多任务头、通用 MoE、上下文门控、跨层记忆；Fig. 8 的全连分支优于所测 top-1/2。另一份 ViT-S 结构比较 Table 3 中，边界检测仍落后于两个稀疏对照；§7.1 中扩大局部视野也不是全部指标单调改善。多级门控、跨层状态和各任务头都增加计算或驻留；这些对照不证明相同质量的整机收益。保留为 Ch23 任务条件读出的受限对照，不借到 Ch21 作为语言模型专家资源结论。

### [训练集合出处审计 v1](https://arxiv.org/html/2307.15067v1)

原榜 New #1。受限安全深入只采 §§3–5、Tables 1–2 的取证边界：对事前可核且受控标记的训练集合，StyleGAN2/CelebA 测试中生成物上的统计痕迹可作为有限查证线索。负参照本身不保证零匹配；较弱信号的判断会随统计口径变化。不能证明任意未标记记录的训练成员身份、单条来源或授权，也未验证现代文生图接口。Ch72 已分开训练使用证据、参照人口和正式血缘证明；没有改书或复现操作。

### [Quantum-noise-limited optical neural networks v1](https://arxiv.org/html/2307.15712v1)

原榜 Cross #258；v1 于 07-28 17:59:46 UTC（美东 13:59:46）提交，同期日程最早公告为美东 07-30 20:00。精确 DOI 的 [DataCite](https://api.datacite.org/dois/10.48550/arXiv.2307.15712) 为 `arxiv.content / findable`，登记上界 07-31 01:15:14 UTC，两界都落入北京 07-31。更早的 [Zenodo 数据页](https://zenodo.org/records/8188270)列数据与复现代码，不是同一正文（外部档案未重算为论文）。不以 Cross 或当地提交日单独定界。

v1 图 2e、Methods 把光探测的随机激活放进数字侧训练：前向模拟随机二值事件，反向通过均值函数传误差信号；在 Tesla V100 上训练，不是光学装置做反传。§III.2 与图 3c/d 区分数字输出层和两个层均用光学执行的装置；手写数字实验测了低信噪比隐藏层与较高信噪比输出层的组合，增加探测采样次数换可靠性与光学预算。更深结构和 CIFAR-10 是 §IV 的模拟，不是实机。文中的探测光能不包括完整电气、转换、延迟与训练成本，无同目标大模型负载的端到端对照；未下载原始大数据或复现实机。Ch49 已区分器件、数字训练与整机成本；本项留作噪声进入训练目标、光学推理另验的历史分支，不泛化到 LLM 部署。

## 5. 缺口与下一步

- **本窗终态保留项**：不用于正面证据、Books 或无遗漏断言；取得 07-31 官方分类分榜、同期邮件，或 [cs.CV recent `skip=344&show=25`](https://arxiv.org/list/cs.CV/recent?skip=344&show=25) 的同期回放后只重开对应分段。各机构在取得 §2 指明的同期目录、制品公开记录或具名原文后定点重开；Seed 只保留同期博客缺口。混元仅在用户另行授权后恢复。

## 6. 复核

复核者：Dalton、Avicenna（非作者）；扩散 Ch24 写后另由 Dirac 核对

结论：通过

Dalton 的独立终审覆盖旧稿候选、14 个来源的停止依据和日期／范围／修订分层样本；复用 Ch24、Ch29 写后结果及 #357 修订审阅，不重开未变化的判断。Avicenna 独立复核本轮新增 #1、#87、#258 及十二分类的主题停止范围；不把宽榜或分层抽检当作分榜全量恢复。

此次重验确认 #258 的 V100 数字噪声感知训练与光学实机推理已分开，支持 6 分、标准完成、仅报告；不采用整机能耗或大模型部署结论。同期日程与 DOI 登记将公告限定在北京 07-31 08:00–09:15:14，Zenodo 的 07-27 数据与复现代码不改变正文归属。#1 的同期原题已纠正；Seed 目录正反排序实读同一组 11/11，cs.CV 只恢复 08-04 首屏及 07-31 分页指针，目标回放仍为 404。外部限制按 §5 保留。V3 结构校验通过。
