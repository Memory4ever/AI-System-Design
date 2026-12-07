# Daily Research — 2024-08-09

**规范：** V3
**窗口：** 2024-08-08 ～ 2024-08-08
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-03T04:05:00+08:00

## 1. 结论

今天最实用的两条边界是：**GPU 上看见空档，不代表别的计算可以合法填进去**。Optimus 先给 encoder 与 LLM 各自规划并行布局，再逐微批确认中间激活何时必须可用、梯度何时才可消费。**把测试转换到另一种模态或粒度，不会继承原评分的含义**。GPT‑4o System Card 将转写内容和直接音频观察分开；视频 RAG、代码补全、RULER 也分别暴露了“找到正确视频但没找到正确帧”“代码通过了不够强的测试”“模型支持该 token 长度但处理不了该负载”的差异。

本窗恢复的 arXiv CS 原榜显示 261 New / 38 Cross / 217 Replacement，属于未做主题过滤的展示量。报告保留 22 个唯一材料家族（含 3 项重要修订），其中 17 项标准审阅、5 项深入审阅。PackMamba 的样本边界和语音 card 的评价分账已有 Books 论证，未修改书稿。外部日档及提前发布线索仍有缺口，见 §5；未复现实验。

## 2. 来源覆盖

原榜、检索停止层及版本取舍见[本日来源记录](../_sources/daily-20240809/DISCOVERY.md)。本日按已到期每日入口和实际触发的具名原件检查，不扫描每周组。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/)定位 [RSS](https://openai.com/news/rss.xml) 08-06～08-13 的有关条目；本窗命中 GPT‑4o System Card。 | 已检查 | 同窗董事/商业条目不属于主线；未用后发 arXiv 版替代官网原事件。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)、[News](https://www.anthropic.com/news)及[七月 Circuits 更新](https://www.anthropic.com/research/circuits-updates-july-2024)按窗口检查模型、解释性与可靠性。 | 受阻 | 可见 07-31 更新在窗外，未复原本窗 Research 日档。 |
| SRC-GOOGLE-AI | [Google Research 八月目录](https://research.google/blog/2024/08/)到最早 08-09 的 HALVA；[DeepMind Research](https://deepmind.google/research/)定点核 [机器人乒乓球](https://deepmind.google/research/publications/107741/)，官网索引标 08-07 且正文链接仍是 arXiv；与 08-08 官榜同族。 | 已检查 | 索引日无时区，不作早于 arXiv 的独立正文证据。 |
| SRC-META-AI | [FAIR Publications p13](https://ai.meta.com/results/?content_types%5B0%5D=publication&page=13)晚于 08-08 的本段至 08-08 具名条目，[p14](https://ai.meta.com/results/?content_types%5B0%5D=publication&page=14)用 07-29 段夹边界。 | 已检查 | 当日可见密码分析基准不属于模型系统机制，未读攻击流程或实例。 |
| SRC-QWEN | [Qwen 原 RSS](https://qwenlm.github.io/blog/index.xml)至 08-08 Math / 08-09 Audio 的相邻条目，核 [Math 原文](https://qwenlm.github.io/blog/qwen2-math/)。 | 已检查 | 08-09 Audio 留真实归属；不把 09 月 Math 技术报告补作 08-08 披露。 |
| SRC-DEEPSEEK | [更新日志](https://api-docs.deepseek.com/updates/#date-2024-08-02)与[作者仓](https://github.com/deepseek-ai)按目标日限制模型、推理及架构；08-02 缓存在窗外。 | 已检查 | 可见发布范围未见本窗相关新正文。 |
| SRC-MOONSHOT | [Kimi Changelog](https://platform.kimi.com/blog/posts/changelog)查 07-31 至 08-28 段，[作者仓](https://github.com/MoonshotAI)按目标日、长上下文及 Agent 定点查。 | 已检查 | 可见平台范围未见本窗变化，不等同于完整内部或历史研究目录。 |
| SRC-TENCENT-HUNYUAN | 用户暂停该入口及不可分割材料。 | 受阻 | 只有用户明确恢复才定点重开。 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)及具名 [GLM-4](https://github.com/zai-org/GLM-4)、[CogVideo 版本记录](https://github.com/zai-org/CogVideo/blob/main/README.md)限目标日。 | 受阻 | CogVideoX 2B / 3D Causal VAE 08-06 在窗外；无法恢复本窗历史 Research 目录。 |
| SRC-BYTEDANCE-SEED | [论文](https://seed.bytedance.com/en/public_papers)与[研究](https://seed.bytedance.com/en/research)按 2024 年中英游标检查；联合作者的 Optimus 已由当日 arXiv 原榜恢复。 | 受阻 | 英语论文返回 47/52、中文无子项，博客未完整复原当窗；这不影响已恢复的独立原稿。 |
| SRC-BAIDU-ERNIE | [技术博客](https://ernie.baidu.com/blog/zh/)、[千帆历史日志](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj)八月段及[作者仓](https://github.com/PaddlePaddle/ERNIE)，定点核同族 [NACL 原仓](https://github.com/PaddlePaddle/Research/tree/master/NLP/ACL2024-NACL)。 | 受阻 | 找到窗外 NACL artifact/作者稿线索；服务发布日志不能补历史研究日档。 |
| SRC-XIAOMI-MIMO | [MiMo 首个项目](https://github.com/XiaomiMiMo/MiMo)在 2025 年。 | 不适用 | 当窗尚无此来源。 |
| SRC-MINIMAX | [英文](https://www.minimax.io/blog)、[中文](https://www.minimaxi.com/blog)与[作者仓](https://github.com/MiniMax-AI)按目标日及语言、多模态、长上下文与训练推理查。 | 受阻 | 未恢复当日技术列表。 |
| SRC-ARXIV | [官方 CS new 原榜重放](https://web.archive.org/web/20240808013120id_/https://arxiv.org/list/cs/new)，只在 CL/LG/AI/CV/RO/DC/AR/PL/OS/PF/IR/MA 主题切片查全文题摘，并查看相邻标题与显著修订。 | 已检查 | 采用公告日不使用提交日；有较早正文疑点者隔离，不估计长尾召回。 |
| 表外：[ISLPED](https://www.islped.org/2024/files/2024_ISLPED_Program_Booklet.pdf) | 定点看 HeTraX 的具名海报、会议时段和 [ACM DOI](https://doi.org/10.1145/3665314.3670814)；不把议程等同首公开全文。 | 受阻 | 需原会前稿或有日期的可访问正文。 |
| 表外：[ACL Anthology](https://aclanthology.org/2024.acl-long.428/) | 定点核 NACL 正式会议、作者[早期仓库快照](https://github.com/PaddlePaddle/Research/blob/13aabd2bf49f691ad207d203a22ea8396c7892e4/NLP/ACL2024-NACL/README.md)及同会 [MoExtend](https://aclanthology.org/2024.acl-srw.53/) 归属，不扫描会议论文池。 | 已检查 | NACL 早期正文可访问性的恢复条件见 §5；会议时段不充当首公开日。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [GPT‑4o System Card](https://openai.com/index/gpt-4o-system-card/) | 2024-08-08 | 原生语音评测拆开输入变换、语义评分与原声观察，部署读数不能视为单个模型的能力；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#音频任务要从原声到代理逐层保存测量资格) 的原声、代理转写和独立判分 |
| [Introducing Qwen2-Math](https://qwenlm.github.io/blog/qwen2-math/) | 2024-08-08 | 原公告给出基座、数学继续训练及前/后训练分开排查已知测试重叠的比较口径；2 + 1 + 2 = 5 | 标准完成 | 仅报告：披露的检测覆盖与实际训练配方有限 |
| [An Empirical Comparison of Video Frame Sampling Methods for Multi-Modal RAG Retrieval](https://arxiv.org/html/2408.03340v1) | 2024-08-08 | 同一检索器下比较帧选择对视频级命中和帧级命中的影响；2 + 1 + 2 = 5 | 标准完成 | 仅报告：MSR-VTT 的索引和人工标签局部对照 |
| [miniCTX](https://arxiv.org/html/2408.03350v1) | 2024-08-08 | 用新增定义/定理依赖检验长上下文真在用的证据，并对照只读证明状态；2 + 1 + 2 = 5 | 标准完成 | 仅报告：Lean 环境、截断与搜索预算边界 |
| [On the Generalization of Preference Learning with DPO](https://arxiv.org/html/2408.03459v1) | 2024-08-08 | 在有限训练时间而非收敛终点证明特定分布上的隐式 reward 排序泛化；2 + 1 + 3 = 6 | 标准完成 | 仅报告：冻结表示与簇分离假设，不改通用 DPO 合同 |
| [Optimus](https://arxiv.org/html/2408.03505v1) | 2024-08-08 | 独立并行布局把可调度的 encoder 工作放进 LLM 本有的空档，仍保逐微批正反向依赖；2 + 2 + 2 = 6 | 标准完成 | 仅报告：特定布局和内存/互连约束；不外推固定吞吐 |
| [MoExtend](https://arxiv.org/html/2408.03511v1) | 2024-08-08 | 保留原专家权重，通过定层添专家、扩 router 和权重校准承担新模态；2 + 2 + 2 = 6 | 标准完成 | 仅报告：路由会变化，不能从冻结推出旧行为严格保留 |
| [RepoMasterEval](https://arxiv.org/html/2408.03519v1) | 2024-08-08 | 以良性代码变异检验正常测试能否排错，覆盖率不能替代区分力；2 + 1 + 2 = 5 | 标准完成 | 仅报告：固定仓和模拟缺陷下的测试适足性 |
| [In2Core](https://arxiv.org/html/2408.03560v1) | 2024-08-08 | 用参考模型近似测样本对目标损失的影响而非只按语义相似删选；2 + 1 + 2 = 5 | 标准完成 | 仅报告：选择与同分布代理评价的依赖，不能保证泛化 |
| [MPC-Minimized Secure LLM Inference](https://arxiv.org/html/2408.03561v1) | 2024-08-08 | 将私有模型改动与公开底座拆开，在训练期改变隐私推理需支付的算子范围；2 + 2 + 2 = 6 | 标准完成 | 仅报告：公开底座、半诚实模型和受测任务限制 |
| [AcTracer](https://arxiv.org/html/2408.03573v1) | 2024-08-08 | 面向固定题库总体估计按代表性与方差分配标签预算，而非给所选子集直接打平均分；2 + 1 + 2 = 5 | 标准完成 | 仅报告：需要可取的内部/输出特征，且不适合替代真实性判断 |
| [Optimus-1](https://arxiv.org/html/2408.03615v1) | 2024-08-08 | 任务前置依赖与带观测的经验分别存读，且失败案例另作恢复对照；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Minecraft 受限闭环，不代表开放世界可靠性 |
| [Is Child-Directed Speech Effective Training Data for Language Models?](https://arxiv.org/html/2408.03617v1) | 2024-08-08 | 在同语料分别改全局年龄排序和局部对话顺序，区分课程设计与局部训练信号；2 + 1 + 2 = 5 | 标准完成 | 仅报告：小规模英语 GPT-2 与有限测试 |
| [FISTAPruner](https://arxiv.org/html/2408.03728v1) | 2024-08-08 | 权重稀疏化用校准输出重建与累积输入误差检查，不把同稀疏率当同质量；2 + 1 + 2 = 5 | 标准完成 | 仅报告：离线剪枝质量/搜索，不是部署净加速 |
| [QSLAW](https://arxiv.org/html/2408.03735v1) | 2024-08-08 | 低比特视觉指令微调同时验证组尺度更新和文本/视觉训练分布；2 + 1 + 2 = 5 | 标准完成 | 仅报告：适配消融，不给低比特推理速度或新分布保证 |
| [PackMamba](https://arxiv.org/html/2408.03865v1) | 2024-08-08 | 顺序 packing 要同时隔离卷积边界与 scan carry，而非只压 padding；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`MODEL-LONG-CONTEXT` [Ch22](../../../../books/part-02-model/22-long-context.md#hybrid-与迁移明确两类状态怎样共同承担历史) 分开卷积、递归与注意力边界 |
| [Achieving Human Level Competitive Robot Table Tennis](https://arxiv.org/html/2408.03906v1) | 2024-08-08 | 现场闭环区分每球选策略与实时动作跟踪，以未见对手检验技能选择和感知边界；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受控器材、规则和单项任务，不作通用 VLA 证明 |
| [CodexGraph](https://arxiv.org/html/2408.03910v1) | 2024-08-08 | 将仓库符号关系作为显式索引接口，与文本相似检索分开跨文件取证；2 + 1 + 2 = 5 | 标准完成 | 仅报告：Python 良性仓库任务，索引不等完整真实调用图 |
| [How Well Can Vision Language Models See Image Details?](https://arxiv.org/html/2408.03940v1) | 2024-08-08 | 用坐标到 RGB 任务拆开语义可描述与视觉细节可恢复，并比较是否调整编码器；2 + 1 + 2 = 5 | 标准完成 | 仅报告：所测视觉编码器与下游任务的诊断，不是普遍的图像能力瓶颈 |
| [RULER v3](https://arxiv.org/html/2404.06654v3) | 2024-08-08 | 重要修订：沿用既有评价合同，新测模型改变长上下文选型的实证边界；不重复评分 | 深入完成 | 仅报告：新增模型的合成任务对照，不授权生产阈值 |
| [Filtered Corpus Training (FiCT) v2](https://arxiv.org/html/2405.15750v2) | 2024-08-08 | 重要修订：新增目标句困惑度反证，不能把 held-out 语料拟合、目标句概率和最小对的排序正确性视为同一判定；不重复评分 | 深入完成 | 仅报告：受控英语句法与小模型，不外推一般语法学习 |
| [Nemotron-4 340B Technical Report v2](https://arxiv.org/html/2406.11704v2) | 2024-08-08 | 重要修订：补充独立风险测试维度与具体的披露边界；不重复评分 | 深入完成 | 仅报告：有条件的历史评估披露，不作安全合规声明 |

## 4. 证据与知识整合

### [GPT‑4o System Card](https://openai.com/index/gpt-4o-system-card/)

08-08 官网版 Evaluation methodology 与 Observed safety challenges：可以借 TTS 让文本评测进入语音通道，但输入公式、代码及符号不一定保真；误答不能只归因于被测模型。回答内容多数按文本评分，输出声音本身的限制需另读音频；模型后训练与部署输出监测也不是同一个条件。观察与验证只限卡中所述模式、合成声和有限试用范围，并非所有语言/声音的同等表现或未来端点保证。Ch66 中“语音还可能听起来流畅”和“评分器要求源文字”两段已分别要求留原声、转写来源和独立判分，不加平行规则。

### [Introducing Qwen2-Math](https://qwenlm.github.io/blog/qwen2-math/)

只看 08-08 原公告 Base Models、Instruct Models 和 Decontamination：以公开 Qwen2 基座为起点做数学继续训练，分阶段标明训练语料与已知比赛/基准的去重范围，以精确与近重合过滤处理可查污染。作者比较基座与指令模型，原发布仍限英语，检索到的基准重合不等全语义去重；数据比例、每步收益及配方归因不由公告的总体表支持。不是把后发技术报告里的细节提前写入，也不能用成绩为无污染签字。

### [An Empirical Comparison of Video Frame Sampling Methods for Multi-Modal RAG Retrieval](https://arxiv.org/html/2408.03340v1)

§3–5/Table 1/Figs. 11–18 与 23–24：共享 CLIP 512 维编码和 FAISS，在 MSR-VTT 比较间隔、变化量、特征等采样策略，视频命中允许本视频其他帧，帧级命中更严格。少帧可保某些类别 recall，错过目标帧时后端 rerank 无法补；类别、阈值、帧数和索引大小一起变化，不存在普遍最优器，不证问答、长视频或在线时延。

### [miniCTX](https://arxiv.org/html/2408.03350v1)

§4–5/Tables 2–3/Fig. 3：同 DeepSeek-Coder-1.3B 配置比较只给 proof state 与加入文件上下文训练，Lean 检查证明，按文件内定义和定理依赖分组，在多类依赖上 file-tuning 更好。联合训练集合更大，默认文件片段截到 1024 tokens，自动 tactic 还能从目标中取名称/类型；不是只改变输入的一次严格因果对照，也不证支持完整仓上下文。附录禁用自动化后退化，保搜索和工具支持边界。

### [On the Generalization of Preference Learning with DPO](https://arxiv.org/html/2408.03459v1)

§3.1–4.3/Theorems 4.1–4.2 与 §5/Figs. 1–2：固定基座表示、分析末层 reward margin 和近似梯度流，给成对高斯簇、弱簇干扰、低簇内方差与样本条件下的有限时刻训练判别和同分布泛化界。§5 的 LLaMA-2‑7B 与 Persona 实验改变概念簇数、观察平均 margin 动态，只是趋势实证，不把全模型优化、分布外偏好、真实 reward 或在线行为写入定理。

### [Optimus](https://arxiv.org/html/2408.03505v1)

§3–4/Figs. 5–7、10–12 分开 encoder 与 LLM 的 DP/PP/TP，让两类状态共驻，再用 profiling 找可容纳的 kernel；前向必须在 LLM 消费 activation 前完成，反向必须等待相应 gradient。§5.1–5.2/Table 5、App. D 的 Hopper 80GB、NVLink/RDMA、ViT‑22B/GPT‑175B、3072 GPU（以原表为准，文字写作 3172）、固定 batch 1536 对照，Megatron-LM/其 balanced 基线分别为 5.91/5.87 s，Optimus 4.87 s。作者所报约 21.3%/20.5% 对应整步速率比减一，不能写成耗时降幅；按表复算后者是约 17.6%/17.0%。计时先热身 10 步，再取 300 步；增复制、激活驻留、P2P 和调度搜索要另核。Ch38 已讲全局微批依赖和显存代价；这里只保留局部布局/填充结果。

### [MoExtend](https://arxiv.org/html/2408.03511v1)

§2/Fig. 2、§3–4/Tables 2–5：先对齐视觉投影，再按层决定是否添专家，同时补 router 列及输出权重校准。旧专家权重冻结，softmax 分母和 top-k 候选却已变；文本分项有增有损，不能说旧模型等价。Mixtral/CLIP 的有限视觉与旧文本评测、短步数初始化与校准消融支持局部方案；未证新模态通用、推理成本不变或零遗忘。

### [RepoMasterEval](https://arxiv.org/html/2408.03519v1)

§3.3–3.5、§5.1/Fig. 3/Table 6、§6：对正常仓库补全题，先看原测试能否识别模拟的普通代码错误，再增强薄弱测试；Python 的覆盖率仅略增，TypeScript 不变，而变异检出上升，两组中模型通过率都降。执行验收比覆盖率更有信息，但所选仓、代表性缺陷与人写测试不等规范完整性；企业观察也不是端到端质量证明。

### [In2Core](https://arxiv.org/html/2408.03560v1)

§3–4/Figs. 1、3、5/Table 1：以参考模型的目标验证集梯度和候选梯度近似影响，减少计算所需层；50k UltraChat 训练子集按不同次序规则取样，在 250 条同源验证/评价集上比较困惑度。该 250 条同时决定影响筛选，不是独立 holdout；另有 Gemma-2B 的 MMLU 分项，有些科目差异明显。计算逐项梯度及参考训练也有成本，不从单条影响的相关推断组删除因果、跨域能力或 SFT 省一半墙钟。

### [MPC-Minimized Secure LLM Inference](https://arxiv.org/html/2408.03561v1)

§3/§5、§6 Figs. 4–5 与附录 H：假设模型结构和开源底座公开，私有输入与服务端专有微调状态受保护；固定底座的一部分可放到其信任边界内计算，低秩适配和减少私有注意力头让需保护的计算不同。作者用小型开源模型在 2PC/3PC/2PC-Dealer 比较墙钟/通信及质量，绑定 16 Gbps / 0.1 ms LAN，部分 CPU、仅 dealer 配置用 V100；不同后端瓶颈不能混合报价，不能据半诚实结果承诺恶意攻击者、安全部署或任意规模质量。

### [AcTracer](https://arxiv.org/html/2408.03573v1)

§3.1、§4–5 Tables 1–2 与限制：利用模型内部表示与输出不确定性分层，按分层规模和抽样调度估计完整题库的任务分数；比较标注预算 5%–50% 下相对误差曲线面积，不是“抽样分数提高”。需要预读模型特征和有定义的目标标签；估方差样本很少时控制器也可退步，TruthfulQA 上优势弱，不是可直接替代外部真值或不可见内部状态的黑箱算法。

### [Optimus-1](https://arxiv.org/html/2408.03615v1)

§2/Fig. 3 与 §3 Tables 1–3：结构化目标前置关系给规划器带约束，历史片段中图像和任务摘要供反思器参考；经验中是否含成功/失败与规划/反思消融分别检查。同一游戏、特定底层动作控制器和 18 个消融任务支持这两类状态的互补，不证明跨环境记忆语义、外部事实真值或生产自主可靠性。

### [Is Child-Directed Speech Effective Training Data for Language Models?](https://arxiv.org/html/2408.03617v1)

§3、§4 Tables 1–4：GPT-2 在 29M 词级 CHILDES、TinyDialogues 和 BabyLM 对照中，年龄桶顺序与随机/反序差异小，打乱局部话轮更可能降低 Zorro 句法及部分 WS 语义读数；TinyDialogues 的 WS 不一同下降。语料种类、年龄桶组成和合成过程不同，不能把小模型的两项结果变成儿童学习的因果解释或大模型课程规则。

### [FISTAPruner](https://arxiv.org/html/2408.03728v1)

§3–4/Table 2/Fig. 4 与 §5：用校准激活重建目标和 ℓ1 正则，FISTA 解连续近似，随后按目标结构落 mask；局部修正同时考虑上一算子剪枝后实际输入。支持作者 50% 和 2:4 对照中的质量取舍，但 error correction 消融只选 OPT‑125M/Wanda 起点，128 样本、迭代和超参搜索都计费。非结构稀疏不自动成为 kernel 路径，未报告可直接复用的在线延迟、完整吞吐/SLO。

### [QSLAW](https://arxiv.org/html/2408.03735v1)

§3.3、§4.1–4.3/Tables 1、3–4：优化已量化权重的组尺度，训练先混入文字与视觉数据来控制只拟合视觉指令的回退；LaVIN‑7B 的消融中只在任务集更新尺度反而弱，混合和 warmup 改变结果。ScienceQA 在这里仅是通用视觉指令对照，不把领域知识当项目机制；LLaVA 等有限配置、GPT‑4 判分及量化初始化限制归因。训练耗时、显存与服务端 kernel 速度分开。

### [PackMamba](https://arxiv.org/html/2408.03865v1)

§3.1–3.5：针对“拼接并屏蔽无效位置就可视为各样本独立执行”的错误直觉做定点深审。逐位置算子不需要特别处理；卷积会跨边界读，需要在前向和反向限制 taps，SSM 的并行扫描还须阻断旧样本 carry。§4/Figs. 5–6 用 8×A100 DP、57–2048 tokens（均值 646）样本与 BF16/FP32 比较：3.06×/2.62× 是 BF16 对逐序列训练的 1.4B/2.8B 吞吐，kernel 消融改以 padding 为对照；无跨整个 pack 的样本续接，不证 bitwise 一致、收敛或生产隔离。Ch22 的 Hybrid 边界已分别约束 Attention、carry 与卷积历史，且显式逐文档重置为现存回退，不再另写一份规则。

### [Achieving Human Level Competitive Robot Table Tennis](https://arxiv.org/html/2408.03906v1)

§II 的技能描述、每次来球触发高层选择与持续低层闭环共存；§III/Fig. 9/Table IV、§V 分开受控比赛与接人类发球。29 场对未见参与者胜 13 场，高级对手全输，另小样本人类发球规则的对照较弱；旋转估计和反应延迟是真实失败边界。机器人的专用装置与比赛修改不支持通用动作质量或安全承诺。

### [CodexGraph](https://arxiv.org/html/2408.03910v1)

§3–5/Fig. 2/Tables 1–3 与 §7：把仓库定义、成员及引用等提成有类型的图，查询按结构读回原代码段，而 BM25 按文本匹配；Python CrossCodeEval Lite、EvoCodeBench 和普通修复任务比较有受测差异，文本检索在部分分项仍强。图并不完备（原文说明函数调用边不足），查询、索引新鲜度及上下文成本另计，不能由可查询图推断全域代码正确或授权式执行。

### [How Well Can Vision Language Models See Image Details?](https://arxiv.org/html/2408.03940v1)

§3.1–3.3、§4.1–4.3/Tables 2–5：固定视觉 encoder 时连接层/LLM 的训练可读大致轮廓，加入 encoder 适配则在 Conceptual Captions 坐标问答显著减少 RGB 重建误差；指代定位/分割与两个游戏为受限下游对照。像素细节恢复、语义理解、游戏得分并非相同评价目标，也不能把更可读的特征归因于所有 encoder 或证明保留全部原始像素。

### [RULER v3](https://arxiv.org/html/2404.06654v3)

对比 [v2](https://arxiv.org/html/2404.06654v2) §4/Table 3：13 项任务、4K–128K、线性增/减权重及 Llama2‑7B 的 4K 阈值已存在。v3 同表从 10 个对齐模型扩至 17 个，新增 Gemini‑1.5‑Pro 在 128K（测量上界）仍得 94.4%，此前领头的 GPT‑4 为 81.2%，低于阈值；新加入的 Qwen2‑72B 在短长度权重下列第 4、长长度权重下列第 9，实际改变比较对象和可考虑的工作点。不能外推 Gemini 的 1M 宣传长度，也不能用合成任务、召回式判分或代理权重替代生产分布及 SLO。

### [Filtered Corpus Training (FiCT) v2](https://arxiv.org/html/2405.15750v2)

相比 [v1](https://arxiv.org/html/2405.15750v1)，v2 §5.1/Fig. 3 新增 BLiMP 正/反最小对两侧句子的困惑度；未过滤训练模型跨全套基准聚合，过滤组只聚合各自过滤目标。约 67–68M 的 Transformer 与 LSTM 用英语 Wikipedia、15 个过滤版本和全语料、五种子训练：Transformer 在留出的 Wikipedia 语料困惑度较低，BLiMP 目标句上却是 LSTM 较低；两者都不等同于 §5.2 整对语法选择，针对过滤目标的两模型准确率差不显著。新增反侧不证明任意句法能力或无泄漏，行数对齐不等 token 数严格相同。

### [Nemotron-4 340B Technical Report v2](https://arxiv.org/html/2406.11704v2)

对比 [v1](https://arxiv.org/html/2406.11704v1)：v2 §6.2–6.3 增补人评长度分项及风险评估披露，将内容评价、系统性安全筛查和人工检查并列，且承认仍有未覆盖行为。含原有模型、训练与主结果但那些不计为本窗新机制。仅采用测试范围与剩余风险的发布说明，未引用操作样例，不据局部测试对安全、适用环境或部署批准作保证。

## 5. 缺口与下一步

本窗终态保留项，不用于正面证据、Books 或无遗漏断言；仅按下列条件定点重开：

- 当天来源历史目录：[Anthropic](https://www.anthropic.com/research)、[Z.ai](https://www.zhipuai.cn/zh/research)、[ByteDance Seed](https://seed.bytedance.com/en/research)、[Baidu ERNIE](https://ernie.baidu.com/blog/zh/)、[MiniMax](https://www.minimax.io/blog) 的入口只恢复了 §2 所列夹口或部分分页；获得各自原始日档、含当窗条目的存档页或可检查的历史分页时，只重开该行和相应材料。
- [HeTraX `2408.03397`](https://arxiv.org/abs/2408.03397)：同题同作者在 [ISLPED 2024 海报列表](https://www.islped.org/2024/files/2024_ISLPED_Program_Booklet.pdf#page=9)，安排于 Newport Beach 08-06 下午（北京时间 08-07）。[ACM DOI 原登记](https://api.crossref.org/works/10.1145/3665314.3670814)分列 `published-print=08-05` 和 `published-online=09-09`；议程/登记不证可访问的早期正文。需带日期的 proceedings 正文、作者预先公开稿或可定年的官方存档；只重开这一家族的首公开与机制审阅。
- 用户暂停的 `SRC-TENCENT-HUNYUAN` 及不可分割材料仅在明确恢复时定点重开。未以替代入口恢复暂停对象。

窗外线索，不扩张本窗：[Qwen2-Audio](https://qwenlm.github.io/blog/qwen2-audio/)为 08-09 北京日；[NACL 07-31 北京日代码/同核心说明](https://github.com/PaddlePaddle/Research/commit/e29497ecb9e84a70c6874b109de37b8c00040712)，[08-05 同族历史 README](https://github.com/PaddlePaddle/Research/blob/13aabd2bf49f691ad207d203a22ea8396c7892e4/NLP/ACL2024-NACL/README.md)已指向[作者正文](https://chenyilong.cn/assets/nacl.pdf)，现可达的此稿与 arXiv v1 §§5–6 的机制和主表一致，不能把 arXiv 当首发或新结论。仅在取得历史 PDF 的可访问快照或可确认新结果的版本差时定点重开对应归属。

## 6. 复核

复核者：`root`（非日报作者，独立首批准入与写后复核）
结论：通过

复核实际来源、三段终点、主题切片及全部 22 个候选的版本、证据边界与 Books 处置，定点复查 Qwen2-Math/GPT‑4o 官网日期、HeTraX/NACL 早稿线索、RULER/FiCT/Nemotron 修订及 Optimus Table 5。分层抽检排除中的通用编译、局部训练改动与领域任务等，不作范围外逐篇审阅声明。RULER 旧版已有权重，已改为只记新增对照；Optimus 耗时与速率分开，FiCT 新增诊断不替最小对判定。对照 Ch22/Ch66 现有具体论证，无需改书；章内容和本日以外档案未写。§5 外部保留项不可用于正面结论。

V3 `validate_research.py --report` 通过；`git diff --check` 与本日两份新增文件的空白检查无问题。格式校验不替代语义复核。
