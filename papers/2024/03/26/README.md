# Daily Research — 2024-03-26

**规范：** V3
**窗口：** 2024-03-25 ～ 2024-03-25
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-03T09:44:00+08:00

## 1. 结论

最值得保留的是三条不能由均值或外观代替的判断：同一检索 query 在相关性条件改变后必须看应去留的文档是否分别响应；历史记录可见不代表模型学会探索；视觉 token 数量下降不等于信息无损或实测服务延迟下降。FollowIR 的配对评估已整合入 Ch76，其他两条分别回指 Ch79 与 Ch23 的既有论证。来源信号可帮助模型区分内容角色，不是权限来源。

本日为历史补跑，以本窗原始公告和项目版本独立筛选；arXiv 公榜的 397 新稿、42 交叉、237 替换是全 CS 原始行数，不是主题命中或候选数。入选 38 个独立家族（含 5 个重要修订），作者审阅 29 个标准、9 个深入；1 个整合、3 个已有覆盖、其余仅报告。逐家族处置在 §3–4；机构历史目录、授权排除等限制见 §5，不推断全网无遗漏。

## 2. 来源覆盖

本窗为 UTC `2024-03-24T16:00:00Z` 至 `2024-03-25T16:00:00Z`（不含右端），[发现和筛选依据](../_sources/daily-20240326/DISCOVERY.md)记录榜单、主题、分组与停止边界。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | 官方 RSS 的 2024 年 3 月条目与 [Sora first impressions](https://openai.com/index/sora-first-impressions/)。 | 已检查 | 本日创作样例已再编辑，非机制或受控评价新增。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)、[News alignment](https://www.anthropic.com/news?subjects=alignment) 和近邻 Claude 家族。 | 已检查 | 可见近窗原件及精确日期补检未识别本窗增量；不代表完整历史镜像。 |
| SRC-GOOGLE-AI | [Google Research 三月日期存档](https://research.google/blog/2024/03/)和 [DeepMind Blog 历史页](https://deepmind.google/blog/?page=9)内 March 分组。 | 已检查 | 没有可定位的本日相关首公开，现存目录不替代所有作者渠道。 |
| SRC-META-AI | [Meta 官方 Blog 历史第 8 页](https://ai.meta.com/blog/?page=8)与官方 Research 精确日期检索，锚定 SceneScript/OpenEQA。 | 已检查 | 两条近邻各有独立日期，不回填本日；不是所有 FAIR 论文的完整历史。 |
| SRC-QWEN | [Blog 第 8 页](https://qwenlm.github.io/blog/page/8/)从四月到二月分组及 [Qwen1.5-MoE](https://qwenlm.github.io/blog/qwen-moe/)。 | 已检查 | 博客有 03-28 技术公开，未识别本日事件；不代替另版仓权重首公开。 |
| SRC-DEEPSEEK | [DeepSeek-VL 作者发布](https://github.com/deepseek-ai/DeepSeek-VL#2-release)、[DeepSeekMath](https://github.com/deepseek-ai/DeepSeek-Math)与作者域近窗。 | 已检查 | 只覆盖可识别的家族和现存记录。 |
| SRC-MOONSHOT | [Kimi Platform Blog](https://platform.kimi.com/blog)、[MoonshotAI](https://github.com/MoonshotAI)分辨长文本旧发布与本日转述。 | 受阻 | 当前 Blog 的可见历史未覆盖本日，没有取得本日旧目录或技术原件；§5。 |
| SRC-TENCENT-HUNYUAN | 用户暂停；本日不访问、不替查。 | 受阻 | 本窗授权排除。 |
| SRC-ZAI | [官方 Research](https://www.zhipuai.cn/zh/research)、[发布说明](https://docs.z.ai/release-notes/new-released)与 [GLM-4 技术稿](https://arxiv.org/html/2406.12793v1)家族。 | 受阻 | 现目录不构成 2024-03-25 档案；§5。 |
| SRC-BYTEDANCE-SEED | [Research](https://seed.bytedance.com/en/research)、[Public papers](https://seed.bytedance.com/en/public_papers)、[官方仓](https://github.com/ByteDance-Seed)；公开返回实际论文 47/52、博客 2/31，到达返回终点。 | 受阻 | 已返回记录未见本日；分母不闭合，不能把未返回集合判为空；§5。 |
| SRC-BAIDU-ERNIE | [技术 Blog](https://ernie.baidu.com/blog/zh/)与[作者仓](https://github.com/PaddlePaddle/ERNIE)的本窗可辨记录。 | 受阻 | 现目录和新模型版本不提供本日历史切片；§5。 |
| SRC-XIAOMI-MIMO | [MiMo 官方组织](https://github.com/XiaomiMiMo)与 [MiMo 首代报告](https://arxiv.org/abs/2505.07608)。 | 不适用 | MiMo 的该来源与报告属于后来的发布。 |
| SRC-MINIMAX | [英文](https://www.minimax.io/blog)、[中文](https://www.minimaxi.com/blog)和 [Agent Tech Blog](https://agent.minimax.io/docs/techblog)及具名家族近窗查询。 | 受阻 | 现存文章目录不覆盖本日；§5。 |
| SRC-ARXIV | [历史 arXiv CS 公榜](https://web.archive.org/web/20240326000324id_/https://arxiv.org/list/cs/new)的 3 个完整分组，对已选主线做标题和必要题摘补查；[登记正/负控](../_sources/daily-20240326/DISCOVERY.md#arxiv-公开日期和主题边界)。 | 已检查 | 不能把宽榜当主题全集或精确公开时钟；具名外部缺口见 §5。 |
| SRC-LLAMA-CPP | 本窗实际有端侧 kernel、接口与可靠性变更；[官方历史分支首页](https://github.com/ggml-org/llama.cpp/commits/master/?since=2024-03-24&until=2024-03-26)有 8 个窗内提交，需区分分支合入与原问题公开。 | 已检查 | 官方 API 403，以官方 HTML、精确 PR/变更复核，安全项只保留防御边界。 |
| 表外：[Stability AI](https://stability.ai/news-updates/introducing-stable-code-instruct-3b) | 具名发布、同版技术报告与模型仓提交，分离报告披露与早期权重。 | 已检查 | 官网 `datePublished` 换算北京时间为 03-26；不以页面的短日期标签入本窗。 |
| 表外：[NVIDIA Toronto AI Lab](https://web.archive.org/web/20240322092033id_/https://research.nvidia.com/labs/toronto-ai/LATTE3D/) | 比较 LATTE3D 本窗 arXiv v1 与历史作者项目全文。 | 已检查 | 03-22 捕获已含同核心两阶段机制，不把 arXiv 公告当首次公开。 |
| 表外：[Amazon Science](https://www.amazon.science/blog/updating-large-language-models-by-directly-editing-network-layers) | 本日官方文章定点回读其关联原研究。 | 已检查 | 介绍旧 MEND，并区分另一个原始论文；没有发现本日同稿新机制事件。 |
| 补检：[日期与官方域检索](https://www.google.com/) | 对窗口相邻日及上述具名家族的一轮标题/官方域补检；[MLPerf Inference v4.0](https://mlcommons.org/2024/03/mlperf-inference-v4/)原件日期 03-27，不构成本日按需事件。 | 已检查 | 排序、转载和边界新闻不作为原始证据；本日未触发其他按需范围。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [FollowIR](https://arxiv.org/html/2403.15246v1) | 2024-03-25 | 固定查询，收紧相关性条件后分开测应留与应降文档的排名。3 + 2 + 2 = 7 | 深入完成 | 整合：`AGENT-RAG`，[Ch76 检索基本度量](../../../../books/part-07-agent/76-rag.md#retrieval-的基本度量) |
| [Can large language models explore in-context?](https://arxiv.org/html/2403.15371v1) | 2024-03-25 | 以合理的交互历史和外部充分统计对照，暴露可见历史不等于可靠探索。3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：`AGENT-PLANNING`，[Ch79 校准与探索](../../../../books/part-07-agent/79-planning.md#先校准不确定性再决定行动询问或探索) |
| [LLaVA-PruMerge](https://arxiv.org/html/2403.15388v1) | 2024-03-25 | 视觉编码后用内容自适应的锚点与聚合替代固定长视觉前缀。2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION`，[Ch23 输入选择与合并](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#ratedistortion-与下游容量必须联合选择) |
| [Defending Against Indirect Prompt Injection Attacks With Spotlighting](https://arxiv.org/html/2403.14720v1) | 2024-03-25 | 比较不同强度的输入来历信号，分开测防御效果和良性任务能力。2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`PLATFORM-SECURITY`，[Ch72 缩小输入影响面](../../../../books/part-06-ai-infrastructure/72-security.md#输入接纳与清洗缩小影响面不授予新权限) |
| [Compiler generated feedback for Large Language Models](https://arxiv.org/html/2403.14714v1) | 2024-03-25 | LLVM 反馈二次候选的局部收益可被更宽的独立抽样反超。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Comparing Plausibility Estimates in Base and Instruction-Tuned Large Language Models](https://arxiv.org/html/2403.14859v1) | 2024-03-25 | 对同一 plausibility 用语言模型概率读出与问答格式分别验，排除“答不出即无隐式知识”。2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [Hierarchical Skip Decoding](https://arxiv.org/html/2403.14919v1) | 2024-03-25 | 按生成步长度调度深度和间隔式跳层，给出计算—质量折中。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [FSD-Inference](https://arxiv.org/pdf/2403.15195v1) | 2024-03-25 | 层内并行拆解函数容量限制；稀疏消息在队列与对象存储间选择，费用随并行度变化。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Early Period of Training Impacts Out-of-Distribution Generalization](https://arxiv.org/html/2403.15210v1) | 2024-03-25 | 相近 ID 结果能掩盖早期冻结策略带来的 OOD 差，中介指标需相对解读。2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [Efficient Attention Skipping](https://arxiv.org/html/2403.15226v1) | 2024-03-25 | 对下游筛掉 MHA，以可吸收 adapter 单独维持局部与全局信息交接。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [InternVideo2](https://arxiv.org/html/2403.15377v1) | 2024-03-25 | 视频遮盖恢复、音视频文本对齐与生成分别取材训练，给出受控分布内消融。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Allspark](https://arxiv.org/html/2403.15069v1) | 2024-03-25 | 在有限 PIM 容量里，把窗口分支、驻留次序和片上换位分开优化。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [SilverSpoon](https://arxiv.org/html/2403.14633v1) | 2024-03-25 | 同一公平场景保留分人群的判断，而非先平均分歧再评模型。2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [VURF](https://arxiv.org/html/2403.14743v1) | 2024-03-25 | 区分程序调用不合法与合法感知模块给出错误证据。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [3D Language Robustness](https://arxiv.org/html/2403.14760v1) | 2024-03-25 | 固定 3D 场景与任务、改写语言表面检视视觉语言接口的退化。2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [Champ](https://arxiv.org/html/2403.14781v1) | 2024-03-25 | 将参考体形与驱动姿态解耦后再做几何条件生成。2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [Hydro](https://arxiv.org/html/2403.14902v1) | 2024-03-25 | 在线用已处理数据更新模型 UDF 的成本/选择性，改变后续执行次序。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [STAG4D](https://arxiv.org/html/2403.14939v1) | 2024-03-25 | 同时约束跨视角与跨帧 diffusion，再优化可变形 3D 状态，保留不同失败环节。2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [CLIP-VQDiffusion](https://arxiv.org/html/2403.14944v1) | 2024-03-25 | 用已有对齐的图文空间连接无配对文本训练与文本条件推理。2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [CondLoRA](https://arxiv.org/html/2403.14946v1) | 2024-03-25 | 用单线性映射读取层原权重产生各层低秩因子，分离共享参数和条件生成。2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [KnowLA](https://arxiv.org/html/2403.14950v1) | 2024-03-25 | 把实体向量作为内部 adapter 的输入，与拼接文本取证不同。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Adapprox](https://arxiv.org/html/2403.14958v1) | 2024-03-25 | 二阶矩用随机低秩表示和自适应秩，显存收益需另计重估与收敛。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [BDoG](https://arxiv.org/html/2403.14972v1) | 2024-03-25 | 用图约束多代理对同一视觉证据的操作范围，减少逐轮总结吞证据。2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [MM-Diff](https://arxiv.org/html/2403.15059v1) | 2024-03-25 | 全局视觉条件与局部主体细节分路进入去噪，并用绑定约束隔开主体。2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [TriHelper](https://arxiv.org/html/2403.15223v1) | 2024-03-25 | 将碰撞、长期目标失效与目标误识别拆成按需恢复分支。2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [Code Training Dataset License Audit](https://arxiv.org/html/2403.15230v1) | 2024-03-25 | 用文件级重复与许可声明反查仓库级资格，揭示来源粒度不足。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [STATM](https://arxiv.org/html/2403.15245v1) | 2024-03-25 | 将历史对象 slots 作为下一步视觉预测输入，分测复杂场景的遮挡与匹配。2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [Imagination-Augmented Generation](https://arxiv.org/html/2403.15268v1) | 2024-03-25 | 用短生成载荷与输入条件 adapter 换上下文费用，模型内部线索不成为外部证据。2 + 2 + 2 = 6 | 标准完成 | 仅报告 |
| [Controlled Training Data Generation with Diffusion Models](https://arxiv.org/html/2403.15309v1) | 2024-03-25 | 将困难样本信号与目标分布约束分开，修正“更难就更有用”的数据选择。2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [Selectively Informative Description](https://arxiv.org/html/2403.15330v1) | 2024-03-25 | 显式描述参考图偶然属性，改变哪些内容被个性化 token 吸收。2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [CoLLEGe](https://arxiv.org/html/2403.15362v1) | 2024-03-25 | 根据少量定义/上下文生成新概念输入与输出 embedding，复用冻结模型。2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [DragAPart](https://arxiv.org/html/2403.15382v1) | 2024-03-25 | 以局部拖拽而非整体移动作为可关节对象的动作条件，检验像素级状态变化。2 + 1 + 2 = 5 | 标准完成 | 仅报告 |
| [ChunkAttention v2](https://arxiv.org/html/2402.15220v2) | 2024-03-25 | 重要修订：新增系统级到达率/共享长度分层与替代部署基线。不重复评分。 | 深入完成 | 仅报告 |
| [E-Sparse v2](https://arxiv.org/html/2310.15929v2) | 2024-03-25 | 重要修订：加零样本/模型家族控制及精确局部 GEMM 操作点。不重复评分。 | 深入完成 | 仅报告 |
| [Simple and Scalable Strategies to Continually Pre-train LLMs v2](https://arxiv.org/html/2403.08763v2) | 2024-03-25 | 重要修订：补回热时长与不同迁移强度的对照。不重复评分。 | 深入完成 | 仅报告 |
| [Eyes Closed, Safety On v2](https://arxiv.org/html/2403.09572v2) | 2024-03-25 | 重要修订：加入相同模型的安全判别与生成分开对照，不外推安全保证。不重复评分。 | 深入完成 | 仅报告 |
| [MoCLE v4](https://arxiv.org/html/2312.12379v4) | 2024-03-25 | 重要修订：从旧零样本切片转为分验 held-in、held-out 与额外 LVLM suite。不重复评分。 | 深入完成 | 仅报告 |
| [llama.cpp #6284](https://github.com/ggml-org/llama.cpp/pull/6284) | 2024-03-25 | OAI 兼容层扩展结构化响应与采样参数映射，区别请求形状兼容与执行语义。2 + 2 + 2 = 6 | 深入完成 | 仅报告 |

## 4. 证据与知识整合

### [FollowIR](https://arxiv.org/html/2403.15246v1)

精确 v1 §3–4/Fig.1/Table 3：在三份已经深标的 TREC 集上，由人把原指令收紧，只需复标原相关文档；改变的只是 relevance contract，不替换查询主题。成对评估把转负和仍正分开，对原排名靠前的变化更敏感。没有用指令的模型往往没响应或响应方向不对；一些强模型或微调后的 FollowIR 能改变排名，但并非全部正例在原位，长指令和关键词提示也不能混用。主实验是候选/已判定人口；附录 A.3 全库版本的基准和评测人口不同，不从表主结果推出全语料召回。配对标注和两次排序要付费；本结果不测回答事实或强制约束的正确性。

整合至 [Ch76](../../../../books/part-07-agent/76-rag.md#retrieval-的基本度量)：在原分解“检索 miss vs 生成器忽略 evidence”后补充配对去留评测，保留普通召回与硬条件独立验收。写后已对照实际段落、相邻上下文与 v1 §3–4，未将排名变化写成全库、规则强制或答案正确证据。

### [Can large language models explore in-context?](https://arxiv.org/html/2403.15371v1)

精确 v1 §2、§3.1–3.4、Figs.3–5 对固定伯努利多臂、回合、提示条件与经典 UCB/Thompson Sampling 反复比较。若只看均值会混淆尾段完全不再试最优臂与近均匀乱试两类失败；所试 GPT-4 只有带外部按臂聚合的统计及相应提示的配置稳定，保存原始互动序列的提示未得到同样结论。实验未训新策略，也不证明换提示、模型或环境都不可能学习；这组统计的充分性属于所设 payoff 过程，通用环境未必有同一种摘要。外置状态、采样和实际工具成本另计。Ch79 已区分可信外显统计、后验一致性、策略选择及实测回报；不重复扩写。

### [LLaVA-PruMerge](https://arxiv.org/html/2403.15388v1)

精确 v1 §3.2–3.3/§4/Figs.3–4/Tables 1–4：用视觉 encoder 的 CLS→patch 重要性离群值选锚；被删 patch 并非全丢，按 key 相似度聚合后交 LLM。保留的是变长的聚合特征，不是原图可还原码流；训练免改权重分支与再微调分支均有对照，部分任务会掉。§4.2 一个 336×336 图、576 原始视觉 token、约 40 个压后 token 搭配 40 文本 token，V100 roofline 只是模型估算，不是墙钟或服务量测；视觉 encoder、选择、聚合与输出生成仍付费，文中不提供整条服务的精度/并发/SLO。Ch23 已有“删选保留原值，合并产生新值”、原位置映射、轻压缩/全表示回退与消费者独立验收。

### [Defending Against Indirect Prompt Injection Attacks With Spotlighting](https://arxiv.org/html/2403.14720v1)

精确 v1 §III–VI 仅采用防御和评价层：将不可信载荷的来源与指令角色分开，使来历在模型输入中可辨；这只是输入信号，不是不可伪造身份或工具权限。§V/Figs.3–8 显示在所测 GPT 家族、摘要/问答套件上，多种信号的防御效果不同，且旧模型会在部分良性任务上显著下降。作者单套实验不认证开放环境下攻击绝不会成功，也不验证任何工具执行授权；变换带来的 token/编码费用、旧回归和控制面仍计。Ch72 已由输入接纳到执行控制区分来历与权限、并建议良性和安全分别回归。本文不传播测试攻击内容、复现方式或绕过细节。

### [Compiler generated feedback for Large Language Models](https://arxiv.org/html/2403.14714v1)

v1 §3–4 将 LLVM IR、可编译性及指令数反馈用于第二次模型提议，对照原提议及多样本搜索。两次调用的反馈分支较基模多获得约 0.53 个百分点的相对 `-Oz` 改良口径，但更大采样预算下无反馈取最好结果可反超。编译器能够量 IR 合法性和替代指标，不证明语义同一或端到端编译/硬件速度；样本数和编译验收费用不能从候选质量中扣掉。结论仅属所测预算和 IR 目标。

### [Comparing Plausibility Estimates in Base and Instruction-Tuned Large Language Models](https://arxiv.org/html/2403.14859v1)

v1 §3–4/Tables 2–5：同一英语事件句用 token 对数似然和多种显式提问读出，分别测整体、目标区域、人类判断与语境操控。原始概率是较稳定的 readout；指令微调后并未稳定改善它，模型仍落后于人类。不能反推像概率排行榜一样普遍衡量知识，也不能由某模型提示表现差宣称能力不存在；配长度、词频、tokenization 与回答格式重验。

### [Hierarchical Skip Decoding](https://arxiv.org/html/2403.14919v1)

v1 §3–4/Tables 2–6：依据生成位置的预算从子层层级中调度跳过，直接改变输出分布；对比 SkipDecode 及其它删层，在 GPT-2/Phi-2 上看五份生成数据的 ROUGE/BLEU/BERTScore 和平均通过层数。较轻取舍有改良，约略相近的质量仍不是原样本逐 token 等价；通过层数不是 GPU 延迟，KV 历史完整与具体执行器需另验，不能当作验证式 speculative decode。

### [FSD-Inference](https://arxiv.org/pdf/2403.15195v1)

v1 §III–IV/VI、Fig.6 与 partition 对照：把同层稀疏中间结果按消费者发给不同 Lambda worker；小负载单函数免 IPC，规模上来时区分 pub-sub 加 queue、对象存储及运维成本，超图分区是额外制备。实验用稀疏 feed-forward DNN 和特定 AWS 服务/计价，另对 HPC/商业单实例；不同并行度和数据体积会改变优先级。没有交互式长自回归、KV 迁移、低比特或 p99/SLO 的证据，不转成 LLM 服务容量结论。

### [Early Period of Training Impacts Out-of-Distribution Generalization](https://arxiv.org/html/2403.15210v1)

v1 §3–6/早期冻结实验把可训练层数量按阶段开放，测分类模型 ID/OOD 及 FIM trace、sharpness。相似 ID 不足以比较 OOD；在给定固定训练路径与参考组，早期相对观测有提示作用，绝对值和单一指标不提供普适阈值。比较还改变每步可训练参数和优化轨迹；额外探针与更长跑需计入，不把相关性当因果中介。

### [Efficient Attention Skipping](https://arxiv.org/html/2403.15226v1)

v1 §4–5/Fig.3、Tables 1–5：基于下游敏感性给 attention module 排序，而不是整层跳过；适配器把局部路径和全局汇聚交给后续 FFN，论文的重参数化仅针对可折叠路径。LaVIN 与 METER 对照看移除层数、FLOPs、精度及组件时延，紧缩更重时不能保证保持质量。作者报告 ScienceQA 对照不等同长序列、多并发或先进 attention kernel 上的 SLO，且仍需任务适配、评估和确实物化的执行图。

### [InternVideo2](https://arxiv.org/html/2403.15377v1)

v1 §3–4/Figs.2–3 把 masked 视频表示学习、多模态对比和 next-token 的阶段输入/消费者分开；按片段做视觉、听觉、语音对齐标注。§5–6 的 action、检索与视频对话结果不能合成一个可互换的尺度规律；消融只支持特定阶段条件，整体还同时改变数据、模型和训练。长视频题目表现不等任意时序记忆或动作动力学，标注生产和长视频编码均计入。作者仓后加的 03-22 行只指向同 arXiv，未发现独立更早正文；[日期辨别](../_sources/daily-20240326/DISCOVERY.md#版本决定和不移动归属)。

### [Allspark](https://arxiv.org/html/2403.15069v1)

v1 §4–8 以窗口分支切割提升局部性，通过 ILP 排驻留与执行次序，再贪心放置减少 NoC 交换；若没有匹配的 PIM 容量/通信特征，最优路径会变。§8 的 PIM 采用 Timeloop/Accelergy 和 DRAM 模拟，与 V100 对照不是同版量产 PIM 实测及同等购买成本；基准是视觉 Transformer 的层/模型组合，不是 LLM decode 吞吐。

### [SilverSpoon](https://arxiv.org/html/2403.14633v1)

v1 §§2–5 同题收集两组社会经济背景受访者的判定，对模型分组比较而非抹去标签分歧；情境与受访人群的选取影响结果，一组多数意见也不是普适真值。不把受限英文、伦理场景问卷推断为所有分布下的模型公平性。

### [VURF](https://arxiv.org/html/2403.14743v1)

v1 §3.2、§5/Tables 1–2 用解释器可用函数的反馈修程序，再对照人工训练样例与部分视频模块替换。30 个 NeXT-QA 样本上的模块反例表明正确的分解也会被差的时间定位破坏，GPT 修复提高可执行性不保证答案真值。修复轮次、视觉调用与 oracle 替换要分开，不从准确率推生产工具可靠性。

### [3D Language Robustness](https://arxiv.org/html/2403.14760v1)

v1 §§3–5/Fig.4 将原问句派生为五种风格，固定 3D 输入对比 grounding/回答等多类任务，并试免训练语言纠偏。变化不全能隔离为语义完全不变，风格改写和语言生成器本身影响输入人口；不能把数据差和融合模块因果等同，更不能据此验收动作安全。

### [Champ](https://arxiv.org/html/2403.14781v1)

v1 §3/Figs.2–3 将参考人形与驱动姿态对齐成 SMPL，再派生深度、法线、语义与骨架条件；§4 条件消融及人体动画基准支持形体约束的局部作用。仍依赖估出的人体与运动，参考图内/外的遮挡、物体交互和多样体形需另验，不把生成一致性当真实动力学。

### [Hydro](https://arxiv.org/html/2403.14902v1)

v1 §§3–5 将 EvaDB 模型 UDF 的执行反馈接入 tuple/batch 分派，结合动态排序、早丢弃和并行复制；比较静态计划及机器学习查询用例。策略价值依赖 UDF 选择率、代价和形态，尤其不能把模型有副作用/随机输出时的谓词次序任意互换。不采 token serving 延迟或跨 DB 等价保证。

### [STAG4D](https://arxiv.org/html/2403.14939v1)

v1 §3–4/Figs.2、6/Tables 2–3：按输入视频帧生成多视角，再用时间锚约束扩散，所得视图进入每场景的动态 Gaussian 优化；阶段之间保留可分别失败的图像/3D接口。时空 attention 和 densification 有受限对照，遮挡、快速动作、输入模糊仍可能破坏效果；拟合还需为每个对象支付多步优化，不是可无条件滚动的物理 world model。

### [CLIP-VQDiffusion](https://arxiv.org/html/2403.14944v1)

v1 §4–5 用图像 embedding 训练离散扩散的条件接口，再用预先对齐的文本 embedding 请求生成，补偿模态间隙；FFHQ/COCO、FID/CLIPScore 和截断分支提供受限比较。训练不使用本任务的配对 caption 不等于没有文本监督：CLIP 已读取图文对；从多候选用 CLIP 同族评分挑优也会影响对齐结果。另计离散 tokenizer、生成与候选评分。

### [CondLoRA](https://arxiv.org/html/2403.14946v1)

v1 §§3–4/Fig.1 分析 RoBERTa-base 中转换矩阵的子空间相似，接着用共享线性层根据各层初始权重生成 A/B，与普通 LoRA 在分类任务比较。相似并非唯一分解，减少可训权重不表示各层因子相同，也不自动减少训练显存/调用成本；不同矩阵形状、任务与 decoder 大模型需另验。

### [KnowLA](https://arxiv.org/html/2403.14950v1)

v1 §3–4 对实体做候选链接并将 KG embedding 交给内部适配层，带关系权重和无知识回退，与 LoRA 和外拼接检索路径对照。Llama2/Alpaca 等 7B 的六类知识测试并不说明事实被精准编辑；链接误差、图谱缺失、额外索引/对齐训练和上下文通路不可抹掉，不替代可回溯证据。

### [Adapprox](https://arxiv.org/html/2403.14958v1)

v1 §3.2–3.4、§4 与 rank/学习率消融，把 Adam 二阶矩近似成可动态选秩因子，另计低秩子空间迭代、临时工作区和 clipping。GPT-2 117M/345M 的作者内存与下游损失结果应按是否保留一阶矩读；和 AdamW/Adafactor 的局部训练预算不保证大模型并行时的精度、稳定或总费用更优。

### [BDoG](https://arxiv.org/html/2403.14972v1)

v1 §§4–5 同一张 blueprint graph 容纳分支证据、允许后续角色受限修改，和串行总结、CoT 或直接 debate 比较 ScienceQA/MMBench。共享结构确实改变操作界面，初始视觉证据错时却可能限制修复；生成图和多轮系统总预算、模型版本与输入区别影响归因，不采通用多 Agent 优势。

### [MM-Diff](https://arxiv.org/html/2403.15059v1)

v1 §§4–5/Fig.2 将 CLS 并入文本条件，同时汇聚含 patch 信息的主体分支给扩散 cross-attention；多主体再加分配约束。单/多主体对照和消融支撑感知质量取舍，但关联位置不能认证主体身份，免逐主体微调不等没有预训/适配；一次图像指标非全请求生产性能。

### [TriHelper](https://arxiv.org/html/2403.15223v1)

v1 §§IV–V 对碰撞、探索僵持、检测错误分别加恢复条件，用 Habitat 模拟器 HM3D/Gibson 的 SR、SPL、DTG 与消融评估。额外验证调用与探索时间仍需计费，模拟标注的区分不是物理安全保证；未采用为通用 policy 或线上动作建议。

### [Code Training Dataset License Audit](https://arxiv.org/html/2403.15230v1)

v1 §§4–6 对多份代码数据建文件级精确重复与 file-leading comment 核查，观察到仓库级许可过滤仍有冲突信号。仅说明数据资格要保持更细 provenance 和判定边界；精确重复不识别改写或法律授权来历，双许可、文件覆盖和推断噪声不可忽略，不做法律事实判定。

### [STATM](https://arxiv.org/html/2403.15245v1)

v1 §§3–4/Table 1 对 SAVi/SAVi++ 更换含时空注意力与缓存 slots 的 predictor，用合成 MOVi 的 mask ARI/mIoU 对照。它改变遮挡时下游可读的对象状态，但缺真实交互与 action-conditioned 反事实；额外缓存长度和计算付费，分割得分不是完整 world model。

### [Imagination-Augmented Generation](https://arxiv.org/html/2403.15268v1)

v1 §3.2–3.3/§4 将长文监督在训练侧用来教短“想象文档”，也生成逐问题 LoRA adapter；分开给开放/闭卷及分布切片比较。在线不取回外部文档并不等不需额外生成和权重条件前向；生成内容是派生条件，不具有 RAG 原文的支持或时效资格。

### [Controlled Training Data Generation with Diffusion Models](https://arxiv.org/html/2403.15309v1)

v1 §§3–5 将监督模型反馈与目标域引导分别约束生成数据，用已知有偏和域外任务比较开环/反馈分支。难度信号单独使用可能偏离真实分布；闭环效果也依赖被优化模型、预训生成器和独立验证。多轮生成评估、训练及标签成本不可忽略。

### [Selectively Informative Description](https://arxiv.org/html/2403.15330v1)

v1 §§3–7 让条件句描述背景、姿态等非主体线索，减小主体 embedding 对偶然干扰的归因；用多个优化个性化系统对照与独立主体/非主体/文字匹配指标。标签来自多模态 GPT，不是物理真值，跨条件生成可能退步；不推出任意内容都可因果解耦。

### [CoLLEGe](https://arxiv.org/html/2403.15362v1)

v1 §§3–5 用冻结 RoBERTa 读取少量支持句，生成冻结自回归模型输入/输出表的新向量；在稀有词、定义与 GRE 特制的 nonce 条件比较。元训练依赖 support/query 语义匹配，污染或多个新概念同现另验；不是任意长期知识注册，也不等价修改已知 token 的事实。

### [DragAPart](https://arxiv.org/html/2403.15382v1)

v1 §§3–5 把局部拖拽作为条件生成新状态，用合成关节数据学习局部变化并在不同对象与真实图像展示。动作到像素结果的局部证据不能支持力学、可执行控制或长期状态一致性；真实图定性效果与合成测试应分开。

### [ChunkAttention v2](https://arxiv.org/html/2402.15220v2)

与 v1 的问题定义和分块合并不同，本日 v2 §4.2/Fig.5 新增 ChunkLlama、vLLM 0.2.7、TGI 1.3.4 在不同 RPS 与共享 token 数的系统对照（Open Llama2 7B、FP16）。按共享与到达率拆开才看得到共享低、负载或实现条件变动时的边际差；归一延迟不是跨硬件绝对 time、P99、SLO 或上线净价。原家族不重收，本次只是补实验。

### [E-Sparse v2](https://arxiv.org/html/2310.15929v2)

与 v1 的结构稀疏/重排主机制相比，v2 §4/Tables 2–5 加宽任务与模型验证，结论仍须分别看质量和局部 kernel。2:4 对照用 FP16/A100 40GB、batch 4、长度 1024；没有量 4:8 在同 Ampere 上的对应吞吐或端到端服务。即使某个 context/decoder 矩阵乘更快，也保含重排制备及端到端开销的边界。

### [Simple and Scalable Strategies to Continually Pre-train LLMs v2](https://arxiv.org/html/2403.08763v2)

精确 v2 新读 §6.1/Fig.2；相对 [本系列 v1 收录](../15/README.md)，用 405M 规模在共同 Pile 起点和弱/强迁移中比较不同线性回热时间，记录旧域与新域验证，不把更长回热的早期变化归成统一优势。预算、语料相似度、重衰减路径和 replay 抽样不可拆成万能配方。原有机制不重评分。

### [Eyes Closed, Safety On v2](https://arxiv.org/html/2403.09572v2)

比 [v1](https://arxiv.org/html/2403.09572v1#S3) 新增的 v2 §3.2/Fig.2 把 LLaVA-1.5-7B 的输出生成与给定结果的危险性识别分开测；作者从其生成物中按安全/不安全各抽 500 段，经独立判分与人工复查，并非自然流量比例。§5 的原主要防御/效用与转写对照不是本修订才有，仍须把外部判别、漏检、图像细节丢失和新增模型调用分开计。不得由有限受测结果推出天然安全或开放环境保证；不提供测试攻击内容或实施步骤。

### [MoCLE v4](https://arxiv.org/html/2312.12379v4)

对照 [v3 Table 1](https://arxiv.org/html/2312.12379v3#S4) 与 v4 §3–4/Table 1：InstructBLIP Vicuna-7B 按指令簇路由 LoRA expert，并保留 always-active expert 的机制非本次首发；本次重新定义/扩展了 held-out、held-in 与多模态 suite，再以直接回答和选择题分别检验。旧表和新表的评价人口、生成协议与分母不互换，不能由换表推出专家更强或成本更低。训练、簇版本与路由始终付费，转为版本评价而不改 Books。

### [llama.cpp #6284](https://github.com/ggml-org/llama.cpp/pull/6284)

精确合入 [`ad3a050`](https://github.com/ggml-org/llama.cpp/commit/ad3a0505e3b6cd777259ee35e61d428357ffc565)的 server utils/README：解析层分开处理 chat template、结构化 response format 和 logprob 参数；某些接口字段仍列不支持，输出也未承诺与原 OAI logprobs 格式匹配。不把客户端能发类似 JSON 当作 schema 支持全集、等价随机采样或线上 SLO；只记录该历史兼容变化。

## 5. 缺口与下一步

本窗终态保留项不用于正面证据、Books 或无遗漏断言。

- 本窗外部保留：Kimi Blog 与智谱、文心、MiniMax 现存目录不提供本日的明确历史切片，[对应入口及停止点](../_sources/daily-20240326/DISCOVERY.md#机构来源)；仅取得本日官方历史日期索引、存档正文或可核版本记录时重开 §2 相关源。Seed 仅返回 47/52 论文、2/31 博客；只接受可过滤本日的完整归档、可复查的 2024 分页或具名原件。这些限制不支撑零命中、候选、Books 或覆盖断言。
- 授权排除：腾讯混元及不可分同源和指定暂停的 OpenReview 条目或等价材料未访问；仅用户明确恢复相关范围时定点重开。
- 窗外线索不阻塞本日：[Stable Code Technical Report](https://stability.ai/s/Stable_Code_TechReport_release.pdf)的 [厂商公告](https://stability.ai/news-updates/introducing-stable-code-instruct-3b)带时区公开字段是 `2024-03-25T19:07:00+0000`（北京时间 03-26 03:07），实际必要工作在对应日报；已早发权重、模型卡不重列。
- 窗外线索不阻塞本日：[LATTE3D](https://arxiv.org/html/2403.15385v1)两阶段体渲染/表面渲染和摊销设计已见于 [03-22 捕获的作者项目全文](https://web.archive.org/web/20240322092033id_/https://research.nvidia.com/labs/toronto-ai/LATTE3D/)，并有 [NVIDIA 03-21 公告](https://blogs.nvidia.com/blog/latte-3d-generative-ai-research/)；较早归属与独立审核由相应日期按原件处理，不移动已有候选。

## 6. 复核

复核者：`root`（未撰写原稿的独立复核角色）
结论：通过

核 38 家族的准入、证据和处置：原榜 32 个 New、5 个 Replacement，另有 llama.cpp 具名兼容变化。独审将 TPC／FOCIL／ATO 等常规图像判别训练策略及有限臂私有比较等不足以改变主线判断的材料留在发现记录；MM1 v3 只有编辑性变更不重报，Stable Code 已定到另一窗、LATTE3D 有较早官方同核心原件。对 5～6 分只加深直接影响发布、安全或具体设计判断的部分。FollowIR 的配对范围与 Ch76 的实际落盘由未编辑该章的本日作者做写后复核，未把固定候选重排、合规过滤和答案事实混为一谈。已检查 §5 原件隔离、V3、链接和空白。
