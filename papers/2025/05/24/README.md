# Daily Research — 2025-05-24

**规范：** V3
**窗口：** 2025-05-23 ～ 2025-05-23
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-11-23T14:06:43+08:00

## 1. 结论

**改变历史的表示，不等于缩小历史；减少持久训练状态，不等于优化轨迹不变；减少示范，不等于减少总交互。** PaTH 让相同距离下的相对变换取决于中间内容，且在解码时重写旧 Key；Bottlenecked Transformers 重写整个 K/V 表示但保留形状；LaViDa 则修改计算依赖，使稳定条件可在生成步骤间复用。这是三种状态契约，不是同一种 KV 优化。AdamS 少一份逐参数累积器，却改变归一化，不能直接沿 AdamW 轨迹恢复。RIPT-VLA 在仿真中用稀疏在线成功回报补稀缺示范，仍需为探索、失败轨迹和环境交互计费。

本窗 **105 个**材料家族（104 篇 arXiv、1 项发布；8 项深入、97 项标准）。Ch13 的 PaTH、Ch24 的 LaViDa 与 Ch28 的 AdamS 均已写入并通过独立写后核读；SeCO 和遗忘评估反例已有覆盖，其余 100 项只留报告。Claude 4 正式发布以可核定时活动归窗；SWE-bench 的常规/高计算口径、TAU-bench 的步数与防护等级分别记录，不当作模型能力或充分安全的单一结论。未运行作者程序、复现训练或部署；§5 隔离项不支撑结论或无遗漏声明。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/)、[API Changelog](https://developers.openai.com/api/docs/changelog) 五月段、现有 [Responses API](https://openai.com/index/new-tools-and-features-in-the-responses-api/) 与 [Stargate UAE](https://openai.com/index/introducing-stargate-uae/) 定点 | 已检查 | Responses 5/21 邻近事件不重复；Stargate 是项目/容量公告，不给可复核训练或调度机制 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research) / [Claude 4](https://www.anthropic.com/news/claude-4) 与 [官方 keynote](https://www.youtube.com/watch?v=EvtPBaaykdo)；同次 API 与部署公告，时间见[原字段](../_sources/daily-20250524/SOURCES.md#anthropic-定点原始字段) | 已检查 | 仅归定时正式发布；主站与原始卡分别首次上架的独立时点未证 |
| SRC-GOOGLE-AI | [Research 月档](https://research.google/blog/2025/05/) 已定位到 5/23→5/1，[DeepMind 条带](https://deepmind.google/blog/page/7/) 历史 May 段与 5/22 [I/O 总结](https://research.google/blog/google-research-at-google-io-2025/) | 受阻 | 指定 OpenReview/可能替代路线按用户停止；不确认关联、不计零命中或完整覆盖 |
| SRC-META-AI | [FAIR](https://ai.meta.com/research/) May 22–24 日期和模型/训练/多模态定点检索；可见站点搜索不是历史逐日目录 | 受阻 | 未取得该时段完整归档，当前原件未定位可入选新事件 |
| SRC-QWEN | [Blog 第 2 页](https://qwenlm.github.io/blog/page/2/) 至[第 3 页](https://qwenlm.github.io/blog/page/3/) 及 [Qwen3 Embedding](https://qwenlm.github.io/blog/qwen3-embedding/) 6/5、[Qwen-TTS](https://qwenlm.github.io/blog/qwen-tts/) 6/27 的邻界 | 已检查 | qwen-tts-2025-05-22 是版本名，不能据此归日 |
| SRC-DEEPSEEK | [官网](https://www.deepseek.com/)及 [API News](https://api-docs.deepseek.com/news/news250528/) 公开主模型列表从 03/25 V3 至 05/28 R1 后续 | 已检查 | 无具名当窗公开机制；非工程活动完整目录 |
| SRC-MOONSHOT | [Platform Blog](https://platform.kimi.com/blog) 可见日期由 7/11 K2 跳至 5/6 长思考 API，再到 4/7；[MoonshotAI](https://github.com/MoonshotAI) 的模型/长文/系统条带辅以 May 22–24 检索 | 已检查 | 没找到窗内具名原件，不把作者组织首页当完整时间线 |
| SRC-TENCENT-HUNYUAN | 依用户指令停止该机构及其替代入口 | 受阻 | 未查，不支撑覆盖或零候选 |
| SRC-ZAI | [官方 Research](https://www.zhipuai.cn/zh/research) 默认目录可见的最近研究、[发布说明](https://docs.z.ai/release-notes/new-released) 与五月题名受限补检 | 受阻 | 目录未下探到足以认证本窗历史条带，当前未定位具名事件 |
| SRC-BYTEDANCE-SEED | [Research](https://seed.bytedance.com/en/research)、[论文目录](https://seed.bytedance.com/en/public_papers) 与 [模型组合](https://seed.bytedance.com/en/seed_model_portfolio)（5/13→6/25）；[Seed-Coder](https://seed.bytedance.com/en/blog/seed-coder-open-sourced-llm-based-code-data-building-method-validated) 5/19 | 受阻 | 论文目录当前不支持证明整日，我方只对具名发布和 arXiv 原件作判断 |
| SRC-BAIDU-ERNIE | [官方博客](https://ernie.baidu.com/blog/zh/)、[ERNIE](https://github.com/PaddlePaddle/ERNIE) 和 [ERNIE 4.5 正式技术报告](https://ernie.baidu.com/blog/publication/ERNIE_Technical_Report.pdf) 6/29 | 受阻 | 公开目录未恢复完整五月；未把六月报告或现行 cookbook 前移 |
| SRC-XIAOMI-MIMO | [MiMo](https://mimo.xiaomi.com/) 以及 [作者项目](https://github.com/XiaomiMiMo/MiMo) 中模型和 May 22–24 更新；首次模型与下一次 RL 更新作边界 | 已检查 | 4/30 模型 / 05/30 RL 不是本窗发布；非全部历史 commit |
| SRC-MINIMAX | [国际博客](https://www.minimax.io/blog)、[中文博客](https://www.minimax.cn/blog) 可见模型日期从 2025/10 跳至 2025/01，另 [Agent Tech Blog](https://code.minimax.io/docs/techblog) 与[项目入口](https://github.com/MiniMax-AI) 有界核 | 受阻 | 未取得当期完整技术报告目录，不宣称全面无命中 |
| SRC-ARXIV | 12 分类题名主题切片、官方 API Rate exceeded、两段五月 Atom 及 DOI 结合；[实际分页和停止点](../_sources/daily-20250524/SOURCES.md#arxiv-入口主题和翻页停点)，[后批及处置](../_sources/daily-20250524/SOURCES.md#补检题名批次与处置) | 受阻 | 4 个明确相关家族的公开日跨界；目标历史逐日公告原件不足以进一步解开 |
| SRC-OPENREVIEW | 仅因 AdamS 具名同核心投稿线索核[匿名 ACL 附件](https://openreview.net/pdf/2202024bf6a0d5c1cb7c82d10d1e4df759979f05.pdf)，并对照正式 [EMNLP 刊行](https://aclanthology.org/2025.emnlp-main.543/) | 受阻 | 匿名附件没有当时公开日证明；与用户要求停查的 Google 不是同一任务，不扩到会议目录 |
| 表外：[Sarvam AI](https://www.sarvam.ai/blogs/sarvam-m) | 技术文 §4 显示 FP8 校准与 lookahead 并发约束；从作者正文元字段、工件历史与 API 文档分别追查日期 | 受阻 | 作者文原时区证据不足；准备工件不证对外公开，见 §5 |
| 补检：[DataCite](https://api.datacite.org/) | 三个命名前缀各第一页，111 件精确 DOI 的 `registered`、`findable` 和登记者联合原字段已保存 | 已检查 | 登记上界不是实发时钟；4 件跨日不截取窗内区间 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Is (Selective) Round-To-Nearest Quantization All You Need?](https://arxiv.org/html/2505.15909v1) | 2025-05-23 | 在常用 kernel 下用选择性精度和吞吐检查简单 RTN 的可用工作点；2 + 2 + 2 = 6 | 标准完成 | 仅报告：特定模型、grouped INT4/INT8 和实测执行路径 |
| [Understanding Fact Recall in Language Models](https://arxiv.org/html/2505.16178v1) | 2025-05-23 | 区分分阶段与混合监督产生的共享梯度/可访问事实；2 + 1 + 2 = 5 | 标准完成 | 仅报告：小规模合成事实里的定位和局部干预 |
| [AdamS](https://arxiv.org/html/2505.16363v1) | 2025-05-23 | 将持久二阶矩换成当前量与动量的瞬时尺度，改变 optimizer 状态及更新；2 + 2 + 3 = 7 | 深入完成 | 整合：`TRAIN-PRETRAINING` [Ch28 一次 Training Step 的状态流](../../../../books/part-04-training-system/28-pretraining.md#一次-training-step-的状态流) |
| [PaTH Attention](https://arxiv.org/html/2505.16381v1) | 2025-05-23 | 从仅由距离确定的相对变换转为同距离可有不同内容路径，并改变历史 K 的写法；2 + 2 + 3 = 7 | 深入完成 | 整合：`MODEL-POSITION-ENCODING` [Ch13 位置与内容可以怎样组合](../../../../books/part-02-model/13-position-encoding.md#位置与内容可以怎样组合) |
| [Recursive Offloading for LLM Serving in Multi-tier Networks](https://arxiv.org/html/2505.16502v1) | 2025-05-23 | 用调节阈值的端/边/云级联权衡字节与任务质量；2 + 2 + 2 = 6 | 标准完成 | 仅报告：有限层级仿真，不是生成服务 SLO |
| [REPA Works Until It Doesn't](https://arxiv.org/html/2505.16792v1) | 2025-05-23 | 分阶段终止扩散模型的辅助表征对齐，验证固定对齐的后期反侧；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受测 DiT 训练配置与停止时点 |
| [Bottlenecked Transformers](https://arxiv.org/html/2505.16950v1) | 2025-05-23 | 用联合训练的独立 processor 反复重写同形状 KV，而不是缩短历史；2 + 2 + 2 = 6 | 标准完成 | 仅报告：有限算术/约束推理，不采用一般必要性主张 |
| [Interactive Post-Training for Vision-Language-Action Models](https://arxiv.org/html/2505.17016v1) | 2025-05-23 | 稀疏终局奖励下动态补有学习信号的 VLA rollout；2 + 2 + 2 = 6 | 标准完成 | 仅报告：仿真在线后训练，不是人类示范和在线成本的同一账 |

| [OViP: Online Vision-Language Preference Learning](https://arxiv.org/html/2505.15963v1) | 2025-05-23 | 用当前模型失败产出生成对比图文偏好，而不是只用静态负例；2 + 2 + 2 = 6 | 标准完成 | 仅报告：证据边界见下 |
| [NOVER: Incentive Training for Language Models via Verifier-Free Reinforcement Learning](https://arxiv.org/html/2505.16022v1) | 2025-05-23 | 以答案条件困惑度和训练中的代理同步探索缺验证器的推理奖励；2 + 2 + 2 = 6 | 标准完成 | 仅报告：证据边界见下 |
| [Causal LLM Routing: End-to-End Regret Minimization from Observational Data](https://arxiv.org/html/2505.16037v1) | 2025-05-23 | 从只见已服务模型结果的日志直接学习代价条件化路由，而非全模型逐项实跑；2 + 2 + 2 = 6 | 标准完成 | 仅报告：证据边界见下 |
| [How Memory Management Impacts LLM Agents](https://arxiv.org/html/2505.16067v1) | 2025-05-23 | 通过受控增删试验把相似经验的复用收益与错误、过期经验传播分开；2 + 2 + 2 = 6 | 标准完成 | 仅报告：证据边界见下 |
| [Date Fragments: A Hidden Bottleneck of Tokenization for Temporal Reasoning](https://arxiv.org/html/2505.16088v1) | 2025-05-23 | 把日期碎片化的 token 边界与模型层内重组、格式和时间段一起检验；2 + 1 + 2 = 5 | 标准完成 | 仅报告：证据边界见下 |
| [Tools in the Loop: Quantifying Uncertainty of LLM Question Answering Systems That Use Tools](https://arxiv.org/html/2505.16113v1) | 2025-05-23 | 把外部工具的条件不确定性带入答案置信的联合估计；2 + 2 + 2 = 6 | 标准完成 | 仅报告：证据边界见下 |
| [Plan and Budget: Effective and Efficient Test-Time Scaling on Large Language Model Reasoning](https://arxiv.org/html/2505.16122v1) | 2025-05-23 | 以子问题不确定性给推理预算分配不同起点，而非全局固定 token 上限；2 + 1 + 2 = 5 | 标准完成 | 仅报告：证据边界见下 |
| [Distilling the Implicit Multi-Branch Structure in LLMs’ Reasoning via Reinforcement Learning](https://arxiv.org/html/2505.16142v1) | 2025-05-23 | 把教师可见轨迹解析为元选择与求解、以结构对齐而非逐 token 模仿打分；2 + 1 + 2 = 5 | 标准完成 | 仅报告：证据边界见下 |
| [KNN-SSD: Enabling Dynamic Self-Speculative Decoding via Nearest Neighbor Layer Set Optimization](https://arxiv.org/html/2505.16162v1) | 2025-05-23 | 测到固定跳层跨任务失配，按查询近邻换轻量 draft 所跳的层集；2 + 2 + 2 = 6 | 标准完成 | 仅报告：证据边界见下 |
| [How to keep pushing ML accelerator performance? Know your rooflines!](https://arxiv.org/html/2505.16346v1) | 2025-05-23 | 将性能与能耗 roofline 连接到单位面积、片上 memory 和并行利用率约束；2 + 2 + 2 = 6 | 标准完成 | 仅报告：证据边界见下 |
| [AceReason-Nemotron: Advancing Math and Code Reasoning through Reinforcement Learning](https://arxiv.org/html/2505.16400v1) | 2025-05-23 | 用小中型模型的仅数学、仅代码和分阶段对照核验后训练迁移方向；2 + 2 + 2 = 6 | 标准完成 | 仅报告：证据边界见下 |
| [Tool-Star: Empowering LLM-Brained Multi-Tool Reasoner via Reinforcement Learning](https://arxiv.org/html/2505.16410v1) | 2025-05-23 | 给跨工具轨迹做难度分级并把不同反馈分层，而不是只奖工具调用次数；2 + 1 + 2 = 5 | 标准完成 | 仅报告：证据边界见下 |
| [Mitigating Hallucinations in Vision-Language Models through Image-Guided Head Suppression](https://arxiv.org/html/2505.16411v1) | 2025-05-23 | 以每个文本 query 对图像的读取程度动态门控 head，检验幻觉和吞吐的联合取舍；2 + 1 + 2 = 5 | 标准完成 | 仅报告：证据边界见下 |
| [Attributing Response to Context](https://arxiv.org/html/2505.16415v1) | 2025-05-23 | 逐句消融与 JSD 比较响应分布，避免给每条响应训练新 surrogate；2 + 1 + 2 = 5 | 标准完成 | 仅报告：证据边界见下 |
| [Circle-RoPE](https://arxiv.org/html/2505.16416v1) | 2025-05-23 | 把文本–图像距离去耦并保留图内拓扑，单独检验跨模态伪关联；2 + 2 + 2 = 6 | 标准完成 | 仅报告：证据边界见下 |
| [WebAgent-R1: Training Web Agents via End-to-End Multi-Turn Reinforcement Learning](https://arxiv.org/html/2505.16421v1) | 2025-05-23 | 在真实交互式基准中对比 BC warm-up 后的在线多轮终局奖励；2 + 2 + 2 = 6 | 标准完成 | 仅报告：证据边界见下 |
| [Internal Bias in Reasoning Models leads to Overthinking](https://arxiv.org/html/2505.16448v1) | 2025-05-23 | 把反复反思与首次猜测冲突分开，并用上下文干预测试方向；2 + 1 + 2 = 5 | 标准完成 | 仅报告：证据边界见下 |
| [Benchmarking Retrieval-Augmented Multimodal Generation for Document Question Answering](https://arxiv.org/html/2505.16470v1) | 2025-05-23 | 分测候选证据、跨模态引用选择和综合答案，暴露文本单路评估盲点；2 + 2 + 2 = 6 | 标准完成 | 仅报告：证据边界见下 |
| [Performance of Confidential Computing GPUs](https://arxiv.org/html/2505.16501v1) | 2025-05-23 | 把保密环境迁入模型的加载费用与 steady-state 推理分开测；2 + 2 + 2 = 6 | 标准完成 | 仅报告：证据边界见下 |
| [Edge-First Language Model Inference](https://arxiv.org/html/2505.16508v1) | 2025-05-23 | 把可装模型、跨端协调和云回退一起纳入边缘部署质量/成本比较；2 + 2 + 2 = 6 | 标准完成 | 仅报告：证据边界见下 |
| [Mechanistic Understanding and Mitigation of Language Confusion](https://arxiv.org/html/2505.16538v1) | 2025-05-23 | 针对语言切换点检验晚层转写失败而非把整段串语当同一种问题；2 + 1 + 2 = 5 | 标准完成 | 仅报告：证据边界见下 |
| [Think Silently, Think Fast: Dynamic Latent Compression of LLM Reasoning Chains](https://arxiv.org/html/2505.16552v1) | 2025-05-23 | 以压缩比条件训练连续 latent 思考头，再把更短路径和正确率共同验证；2 + 2 + 2 = 6 | 标准完成 | 仅报告：证据边界见下 |
| [URLs Help, Topics Guide: Understanding Metadata Utility in LLM Training](https://arxiv.org/html/2505.16570v1) | 2025-05-23 | 区分 URL 上下文训速、主题引导和推理提示长度贡献；2 + 2 + 2 = 6 | 标准完成 | 仅报告：证据边界见下 |
| [Seeing Far and Clearly: Mitigating Hallucinations in MLLMs with Attention Causal Decoding](https://arxiv.org/html/2505.16652v1) | 2025-05-23 | 通过对注意干扰与时序可见性的局部干预，而非仅在输出文本上罚幻觉；2 + 1 + 2 = 5 | 标准完成 | 仅报告：证据边界见下 |
| [R1-ShareVL](https://arxiv.org/html/2505.16673v1) | 2025-05-23 | 将同题变体的探索轨迹与两层优势分开汇聚，缓和同组全同奖励；2 + 2 + 2 = 6 | 标准完成 | 仅报告：证据边界见下 |
| [ICYM2I: The illusion of multimodal informativeness under missingness](https://arxiv.org/html/2505.16953v1) | 2025-05-23 | 使完整样本切片的模态收益与目标总体中的收益不再混用；2 + 1 + 2 = 5 | 标准完成 | 仅报告：证据边界见下 |
| [Fixing Data That Hurts Performance](https://arxiv.org/html/2505.16967v1) | 2025-05-23 | 用分级复标与总体裁剪反侧检验检索训练集的假困难负例；2 + 2 + 2 = 6 | 标准完成 | 仅报告：证据边界见下 |
| [LLM as Effective Streaming Processor](https://arxiv.org/html/2505.16983v1) | 2025-05-23 | 分解 streaming/batch 的三种不一致，保留源/目标组内相对位置作为分支；2 + 2 + 2 = 6 | 标准完成 | 仅报告：证据边界见下 |
| [MASLab](https://arxiv.org/html/2505.16988v1) | 2025-05-23 | 统一非算法配置并做 failure analysis，将协作方法本身与评估口径分开；2 + 1 + 2 = 5 | 标准完成 | 仅报告：证据边界见下 |
| [Dimple: Discrete Diffusion Multimodal Large Language Model with Parallel Decoding](https://arxiv.org/html/2505.16990v1) | 2025-05-23 | 用 AR 启动补纯扩散对齐与长度偏置，再比较并行提交和有损 prefill；2 + 2 + 2 = 6 | 标准完成 | 仅报告：证据边界见下 |
| [R1-Searcher++](https://arxiv.org/html/2505.17005v1) | 2025-05-23 | 把何时用内部知识、何时外检纳入反馈，同时不给工具文本模型动作身份；2 + 2 + 2 = 6 | 标准完成 | 仅报告：证据边界见下 |
| [CrossLMM](https://arxiv.org/html/2505.17020v1) | 2025-05-23 | 通过视觉→视觉与文本→视觉双读口将全分辨率视觉状态从自注意主序列中分离；2 + 2 + 2 = 6 | 标准完成 | 仅报告：证据边界见下 |

| [Pre-training Large Memory Language Models with Internal and External Knowledge](https://arxiv.org/html/2505.15962v1) | 2025-05-23 | 把外取事实值从 NTP 损失中排除，训练查找与语言能力承担不同职责；2 + 2 + 2 = 6 | 标准完成 | 仅报告：证据边界见下 |
| [Pixel Reasoner](https://arxiv.org/html/2505.15966v1) | 2025-05-23 | 把放大图块、选帧等视觉动作变成可学习的证据采集，而非只延长文本推理；2 + 2 + 2 = 6 | 标准完成 | 仅报告：证据边界见下 |
| [Toward Theoretical Insights into Diffusion Trajectory Distillation via Operator Merging](https://arxiv.org/html/2505.16024v1) | 2025-05-23 | 用有限优化时间下的算子合并解释分步蒸馏和一次折叠何时交换优势；2 + 1 + 2 = 5 | 标准完成 | 仅报告：证据边界见下 |
| [Dynamic Sampling that Adapts](https://arxiv.org/html/2505.16176v1) | 2025-05-23 | 按当前模型阶段能力再采训练偏好，打破静态难度分箱；2 + 1 + 2 = 5 | 标准完成 | 仅报告：证据边界见下 |
| [SAE-SSV](https://arxiv.org/html/2505.16188v1) | 2025-05-23 | 把监督 steering 限制在探针所选 SAE 子空间而非整个 hidden；2 + 1 + 2 = 5 | 标准完成 | 仅报告：证据边界见下 |
| [NQKV](https://arxiv.org/html/2505.16210v1) | 2025-05-23 | 用块内分布近似为 KV 选择低比特码点，检验容量与小模型反侧；2 + 2 + 2 = 6 | 标准完成 | 仅报告：证据边界见下 |
| [LightRouter](https://arxiv.org/html/2505.16221v1) | 2025-05-23 | 先读少量候选生成前缀再决定保留谁，避免一律完整生成后融合；2 + 2 + 2 = 6 | 标准完成 | 仅报告：证据边界见下 |
| [Don't Judge Code by Its Cover](https://arxiv.org/html/2505.16222v1) | 2025-05-23 | 在功能等价代码上改变注释、命名和格式，检查 judge 的分数不变性；2 + 1 + 2 = 5 | 标准完成 | 仅报告：证据边界见下 |
| [LIFEBench](https://arxiv.org/html/2505.16234v1) | 2025-05-23 | 从长输入窗口分离出满足显式输出长度的能力，识别厂商限额与实际生成落差；2 + 1 + 2 = 5 | 标准完成 | 仅报告：证据边界见下 |
| [Diverse, not Short](https://arxiv.org/html/2505.16245v1) | 2025-05-23 | 长度配平后再比较输出多样性，纠正把短答当作多样的训练偏差；2 + 1 + 2 = 5 | 标准完成 | 仅报告：证据边界见下 |
| [Does Localization Inform Unlearning?](https://arxiv.org/html/2505.16252v1) | 2025-05-23 | 在受控定位实验中反证定位区域必然带来更好的行为遗忘；3 + 1 + 2 = 6 | 深入完成 | 仅报告：与 Ch72 的行为和参数状态区分一致，不支持新的验收等价性 |
| [Think-RM](https://arxiv.org/html/2505.16265v1) | 2025-05-23 | 把生成式成对奖励的长推理及同轮策略更新作为实现替代；2 + 2 + 2 = 6 | 标准完成 | 仅报告：证据边界见下 |
| [DriveMoE](https://arxiv.org/html/2505.16278v1) | 2025-05-23 | 将摄像选择路由和动作专家路由分开，检查闭环难例中多传感/多动作分工；2 + 2 + 2 = 6 | 标准完成 | 仅报告：证据边界见下 |
| [ARPO](https://arxiv.org/html/2505.16282v1) | 2025-05-23 | 在视觉 GUI 的稀疏成功回报下检测成功轨迹跨迭代 replay 的贡献；2 + 2 + 2 = 6 | 标准完成 | 仅报告：证据边界见下 |
| [EquivPruner](https://arxiv.org/html/2505.16312v1) | 2025-05-23 | 以受训判别器识别数学搜索中语义等价动作，划分减少冗余与误剪真分支；2 + 1 + 2 = 5 | 标准完成 | 仅报告：证据边界见下 |
| [Incentivizing Dual Process Thinking for Efficient Large Language Model Reasoning](https://arxiv.org/html/2505.16315v1) | 2025-05-23 | 把显式单双思考模式与在线难度、token 预算用于可适应停止；2 + 1 + 2 = 5 | 标准完成 | 仅报告：证据边界见下 |
| [FPQVAR](https://arxiv.org/html/2505.16335v1) | 2025-05-23 | 结合视觉自回归按尺度变化的 outlier、FP 格式与 FPGA 两级数据流；2 + 2 + 2 = 6 | 标准完成 | 仅报告：证据边界见下 |
| [CUB: Benchmarking Context Utilisation Techniques for Language Models](https://arxiv.org/html/2505.16518v1) | 2025-05-23 | 对比一致、相矛盾及干扰语境，重新评估只在合成材料上得出的 RAG 干预结论；2 + 2 + 2 = 6 | 标准完成 | 仅报告：证据边界见下 |
| [Are the Hidden States Hiding Something?](https://arxiv.org/html/2505.16520v1) | 2025-05-23 | 将简单真假分类与模型自身生成的现实样本分开评估探针可迁移性；2 + 1 + 2 = 5 | 标准完成 | 仅报告：证据边界见下 |
| [Your Pre-trained LLM is Secretly an Unsupervised Confidence Calibrator](https://arxiv.org/html/2505.16690v1) | 2025-05-23 | 把基座与后训模型不同意样本从替代温度校准目标分离；2 + 1 + 2 = 5 | 标准完成 | 仅报告：证据边界见下 |
| [MCP-RADAR](https://arxiv.org/html/2505.16700v1) | 2025-05-23 | 把 MCP 工具选择、时延和最终完成分列，暴露只看答对的测量缺口；2 + 1 + 2 = 5 | 标准完成 | 仅报告：证据边界见下 |
| [Training Long-Context LLMs Efficiently via Chunk-wise Optimization](https://arxiv.org/html/2505.16710v1) | 2025-05-23 | 把严格跨块梯度的重物化和稀疏抽块近似作为两条内存换计算路径；2 + 2 + 3 = 7 | 深入完成 | 已有覆盖：`TRAIN-PIPELINE-PARALLEL` [Ch38 分块、保存与重算](../../../../books/part-04-training-system/38-pipeline-parallel.md#分块保存与重算怎样共同选择) 的跨块 K/V、dKV；局部训练方案保留在报告 |
| [RBench-V](https://arxiv.org/html/2505.16770v1) | 2025-05-23 | 将视觉中间产物或输出作为对照对象，不能用视觉输入文字回答代之；2 + 1 + 2 = 5 | 标准完成 | 仅报告：证据边界见下 |
| [GUI-explorer](https://arxiv.org/html/2505.16827v1) | 2025-05-23 | 以可检索的界面过渡经验减少 UI 版本变化对固定知识的依赖；2 + 2 + 2 = 6 | 标准完成 | 仅报告：证据边界见下 |
| [SimpleDeepSearcher](https://arxiv.org/html/2505.16834v1) | 2025-05-23 | 在开放信息搜索训练中比较真实检索轨迹、查询多样性与采样过滤；2 + 1 + 2 = 5 | 标准完成 | 仅报告：证据边界见下 |
| [LaViDa: A Large Diffusion Language Model for Multimodal Understanding](https://arxiv.org/html/2505.16839v1) | 2025-05-23 | 推理时改变多模态输入前缀对答案的依赖，换得跨步缓存，同时保留答案区域双向填补；2 + 2 + 3 = 7 | 深入完成 | 整合：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24 Block Diffusion](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#block-diffusion局部自回归与块内并行) |
| [Think or Not? Selective Reasoning via Reinforcement Learning for Vision-Language Models](https://arxiv.org/html/2505.16854v1) | 2025-05-23 | 在视觉推理训练先显式提供不思考路径，再按 task 奖励决定是否走长链；2 + 1 + 2 = 5 | 标准完成 | 仅报告：证据边界见下 |
| [Don't Overthink Passage Reranking](https://arxiv.org/html/2505.16886v1) | 2025-05-23 | 用同数据同模型的 direct/CoT pointwise reranker 检验 reasoning 不必要的场景；3 + 1 + 2 = 6 | 标准完成 | 仅报告：证据边界见下 |
| [Latent Principle Discovery for Language Model Self-Improvement](https://arxiv.org/html/2505.16927v1) | 2025-05-23 | 将可复用的行为原则本身作为待估隐变量，而不直接监督全部修订轨迹；2 + 1 + 2 = 5 | 标准完成 | 仅报告：证据边界见下 |
| [Beyond Needle(s) in the Embodied Haystack](https://arxiv.org/html/2505.16928v1) | 2025-05-23 | 分开测长轨迹中的跨时证据读取和持续具身交互表现；2 + 2 + 2 = 6 | 标准完成 | 仅报告：证据边界见下 |
| [LLaDA-V](https://arxiv.org/html/2505.16933v1) | 2025-05-23 | 用同提示数据比较掩码离散扩散和 AR 配对训练，检验纯扩散多模态路线；2 + 2 + 2 = 6 | 标准完成 | 仅报告：证据边界见下 |
| [AGENTIF](https://arxiv.org/html/2505.16944v1) | 2025-05-23 | 按长指令、多约束、工具规范三类测执行，避免只查最终是否作答；2 + 1 + 2 = 5 | 标准完成 | 仅报告：证据边界见下 |
| [Bigger Isn't Always Memorizing](https://arxiv.org/html/2505.16959v1) | 2025-05-23 | 把扩散模型早期有效泛化和后期训练集记忆视为两个数据尺度相关的时钟；2 + 1 + 3 = 6 | 标准完成 | 仅报告：证据边界见下 |
| [Aligning Dialogue Agents with Global Feedback](https://arxiv.org/html/2505.15922v1) | 2025-05-23 | 将一次对话总反馈分解为各轮的文本/多模态局部代理奖励；2 + 1 + 2 = 5 | 标准完成 | 仅报告：证据边界见下 |
| [SLMEval](https://arxiv.org/html/2505.16003v1) | 2025-05-23 | 以少量人类标签重新校准开放输出的 judge，不假定窄任务评分可靠迁移；2 + 1 + 2 = 5 | 标准完成 | 仅报告：证据边界见下 |
| [LLMs Are Not Scorers](https://arxiv.org/pdf/2505.16129v1) | 2025-05-23 | 比较直接数值打分与用生成的参照做语义比较，揭示 segment 评分协议偏差；2 + 1 + 2 = 5 | 标准完成 | 仅报告：证据边界见下 |
| [Position of Uncertainty](https://arxiv.org/html/2505.16134v1) | 2025-05-23 | 在等上下文信息的五语种分层检验偏好位置并非一律靠前；2 + 1 + 2 = 5 | 标准完成 | 仅报告：证据边界见下 |
| [Align-GRAG](https://arxiv.org/html/2505.16237v1) | 2025-05-23 | 让已检索子图的节点筛选与表示对齐共同优化，区分两类 post-retrieval 作用；2 + 2 + 2 = 6 | 标准完成 | 仅报告：证据边界见下 |
| [DOVE](https://arxiv.org/html/2505.16239v1) | 2025-05-23 | 把单步视频超分训练先 latent 后 pixel，检验教师权重适配与高清数据的独立作用；2 + 1 + 2 = 5 | 标准完成 | 仅报告：证据边界见下 |
| [Understanding Differential Transformer Unchains Pretrained Self-Attentions](https://arxiv.org/html/2505.16333v1) | 2025-05-23 | 反证差分必然增加近零注意力系数，并试在已训注意力上适配差分；2 + 2 + 2 = 6 | 深入完成 | 仅报告：不改 Ch15 的有符号读出解释，也不证明可跳算结构 |
| [Embodied Agents Meet Personalization](https://arxiv.org/html/2505.16348v1) | 2025-05-23 | 把用户语义与惯例的多记忆查询从通用具身目标执行中拆开评估；2 + 1 + 2 = 5 | 标准完成 | 仅报告：证据边界见下 |
| [SATURN](https://arxiv.org/html/2505.16368v1) | 2025-05-23 | 用可控生成的 SAT 实例和在线难度标尺提供可检验的 RL curriculum；2 + 1 + 2 = 5 | 标准完成 | 仅报告：证据边界见下 |
| [VL-SAFE](https://arxiv.org/pdf/2505.16377v1) | 2025-05-23 | 把语义风险代理建模与实际约束分离，比较离线想象训练的风险提示收益；2 + 2 + 2 = 6 | 标准完成 | 仅报告：证据边界见下 |
| [Raw2Drive](https://arxiv.org/html/2505.16394v1) | 2025-05-23 | 以特权感知做离线教师来对齐常态传感世界模型，而非让线上继续消费特权状态；2 + 2 + 2 = 6 | 标准完成 | 仅报告：证据边界见下 |
| [FREESON](https://arxiv.org/html/2505.16409v1) | 2025-05-23 | 用模型本身在语料约束下同时选择检索和推理节点，改变成本边界；2 + 2 + 2 = 6 | 标准完成 | 仅报告：证据边界见下 |
| [Unlocking Smarter Device Control](https://arxiv.org/html/2505.16422v1) | 2025-05-23 | 将任务层可修正的界面状态预测与当步真实观察分责，再评估多步计划；2 + 1 + 2 = 5 | 标准完成 | 仅报告：证据边界见下 |
| [Foresight Diffusion](https://arxiv.org/html/2505.16474v1) | 2025-05-23 | 前向预测时将读取条件与未来去噪耦合的反侧显式纳入一致性验收；2 + 2 + 2 = 6 | 标准完成 | 仅报告：证据边界见下 |
| [Teaching Large Language Models to Maintain Contextual Faithfulness](https://arxiv.org/html/2505.16483v1) | 2025-05-23 | 让短答、长答和拒答边界通过独立的可验证上下文训练代理评价；2 + 1 + 2 = 5 | 标准完成 | 仅报告：证据边界见下 |
| [ManipLVM-R1](https://arxiv.org/html/2505.16517v1) | 2025-05-23 | 分开给操作区域与轨迹合理性反馈，检验具身视觉推理支路；2 + 1 + 2 = 5 | 标准完成 | 仅报告：证据边界见下 |
| [Bridging the Dynamic Perception Gap](https://arxiv.org/html/2505.16579v1) | 2025-05-23 | 检验把视觉草图插入动态空间推理，比只验静态文本 CoT 更能看出信息瓶颈；2 + 1 + 2 = 5 | 标准完成 | 仅报告：证据边界见下 |
| [O2-Searcher](https://arxiv.org/html/2505.16582v1) | 2025-05-23 | 在开放答案评价中把知识搜集、覆盖与闭式 exact match 分开；2 + 1 + 2 = 5 | 标准完成 | 仅报告：证据边界见下 |
| [SSR-Zero](https://arxiv.org/html/2505.16637v1) | 2025-05-23 | 比较单语资源自评价与附加外部奖励的翻译后训练边界；2 + 1 + 2 = 5 | 标准完成 | 仅报告：证据边界见下 |
| [Locate-then-Merge](https://arxiv.org/html/2505.16703v1) | 2025-05-23 | 按神经元功能局部融合基座与多模态版本，检查遗忘–视觉保持权衡；2 + 2 + 2 = 6 | 标准完成 | 仅报告：证据边界见下 |
| [KTAE](https://arxiv.org/html/2505.16826v1) | 2025-05-23 | 以局部关键 token 估计改变 GRPO 回合优势同权广播；2 + 1 + 2 = 5 | 标准完成 | 仅报告：证据边界见下 |
| [Efficient Online RL Fine Tuning with Offline Pre-trained Policy Only](https://arxiv.org/html/2505.16856v1) | 2025-05-23 | 区分由离线策略 warm-start 和由离线价值函数复制的探索影响；2 + 2 + 2 = 6 | 标准完成 | 仅报告：证据边界见下 |
| [CASTILLO](https://arxiv.org/html/2505.16881v1) | 2025-05-23 | 以同提示多次生成的长度分布，而非单平均值，指导请求资源估计；2 + 2 + 2 = 6 | 标准完成 | 仅报告：证据边界见下 |
| [FlashBack: Consistency Model-Accelerated Shared Autonomy](https://arxiv.org/html/2505.16892v1) | 2025-05-23 | 用少步一致性策略降低有限共享控制中的生成成本，保留人工目标未知条件；2 + 2 + 2 = 6 | 标准完成 | 仅报告：证据边界见下 |
| [3D Equivariant Visuomotor Policy Learning via Spherical Projection](https://arxiv.org/html/2505.16969v1) | 2025-05-23 | 把腕上单目视觉投到球面以保留可控旋转等变表示，而非先重构点云；2 + 2 + 2 = 6 | 标准完成 | 仅报告：证据边界见下 |
| [T1: A Tool-Oriented Conversational Dataset for Multi-Turn Agentic Planning](https://arxiv.org/html/2505.16986v1) | 2025-05-23 | 将跨轮工具依赖、缓存命中与重规划作为显式评测变量；2 + 1 + 2 = 5 | 标准完成 | 仅报告：证据边界见下 |
| [Know the Ropes（KtR）](https://arxiv.org/html/2505.16979v1) | 2025-05-23 | 用角色级可测量失败定位瓶颈，再将有缺陷的角色拆分并测整链变化；2 + 2 + 2 = 6 | 标准完成 | 仅报告：限定人工拆分与合成优化任务，未证明等预算通用改进 |
| [X-MAS](https://arxiv.org/html/2505.16997v1) | 2025-05-23 | 在异构基座间有意分配角色并与同构 Agent 分开比较；2 + 2 + 2 = 6 | 标准完成 | 仅报告：证据边界见下 |
| [SophiaVL-R1](https://arxiv.org/html/2505.17018v1) | 2025-05-23 | 用可验证结果校准过程奖励的可信重，并随训练逐渐移交终局反馈；2 + 2 + 2 = 6 | 标准完成 | 仅报告：证据边界见下 |
| [GoT-R1](https://arxiv.org/html/2505.17022v1) | 2025-05-23 | 将构图推理的过程反馈和后续图像结果的复合反馈作为独立监督对象；2 + 2 + 2 = 6 | 标准完成 | 仅报告：证据边界见下 |
| [Unlearning Isn't Deletion](https://arxiv.org/html/2505.16831v1) | 2025-05-23 | 用独立表征与后续更新测验反证降低输出分数就删除了训练影响；3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：`PLATFORM-SECURITY` [Ch72 参数擦除与推理拒答](../../../../books/part-06-ai-infrastructure/72-security.md#unlearning-必须分开参数擦除与推理拒答) |
| [Introducing Claude 4](https://www.anthropic.com/news/claude-4) | 2025-05-23 | 定时发布将可切换推理、工具交互、API 状态和部署控制组合为可见接口；2 + 2 + 2 = 6 | 深入完成 | 仅报告：当时的版本与供应商部署边界；不改变 Books 的工具权限原理 |

## 4. 证据与知识整合

### [Is (Selective) Round-To-Nearest Quantization All You Need?](https://arxiv.org/html/2505.15909v1)

v1 §§3–5、表 1–2、图 1–4。Llama 3.1 70B 只提高首层的部分线性模块至 8 bit，其余仍 4 bit；六个 zero-shot 任务均值 71.55 对 71.67 原模型，但 WikiText PPL 4.91 对 3.94，不能宣称无损。RTN 可不使用校准样本，模块选择与模型转测仍有成本。Marlin 需按权重布局打包；大激活行维的 prefill 路径退量化回 16 bit GEMM，因此速度依硬件、实际 batch×token 形状和 chunk；不能把 kernel/生成段速度代替端到端 SLO，也不能将不同 bit 配置称为等预算。

### [Understanding Fact Recall in Language Models](https://arxiv.org/html/2505.16178v1)

v1 §§2–4、表 1、附录 A.4–A.5。作者在合成陈述/问答的 Llama 3.2 和 Pythia 任务中用两类监督共同显著更新的梯度痕迹定位参数，并做 grafting 和去共享参数干预。Llama 的表 1 各自 graft 配方的 OOD 准确率为混合 69.9% 对分段 33.0%，移除共享集合后变 11.7% 对 5.4%；两种 graft 保留比例不同，不能当等大小参数开关。与原文观察混训更易访问事实一致，但不推出任意知识编辑、自然语料因果机制或所有混训优于预训再 SFT。

### [AdamS](https://arxiv.org/html/2505.16363v1)

v1 §2.2 算法 1、§2.3、§3、§4、附录 B。瞬时平方尺度由 `beta2*m_(t-1)^2 + (1-beta2)*g_t^2` 构造，分子仍是当前一阶动量；没有持久 `v_(t-1)` 参与递推。直接收益是少一份逐参数状态而非总显存减半；正负历史梯度可以在动量中抵消，平方动量不能替代二阶原点矩，§2.3 的独立正态比较只解释条件。收敛分析限定 `(L0,L1)` 光滑和条件次高斯梯度噪声；Llama 2 7B 的 C4 对照是 BF16、8×80GB Hopper、4096 context、1024 batch、8K steps/约 32B token，另有受限 GPT‑2、13B 和两组 CountDown GRPO；beta 取大值的反侧和论文限制不能省去。Ch28 在 AdamW 的旧状态解释和 Ch35 恢复交接之间新增这一分支，区分改更新规则和分片/量化；没有外推任意 MoE 或通信收益。书稿 root 写、日报作者独立写后核读。

### [PaTH Attention](https://arxiv.org/html/2505.16381v1)

v1 §§2–4、式 1、图 1、表 2。RoPE 的相对矩阵只由距离决定；PaTH 把两位置之间每步的内容依赖 `I−βwwᵀ` 按次序组合，所以相对距离相同也可能出现不同变换。训练的 UT 紧凑块化仍有成对计算；v1 单 H100 上同 B=32、32 heads、head dim=64 的内核慢于 RoPE（快于 FoX），760M/50B token 与合成追踪只支持有限效用。解码可先对全部历史 K 行做 rank-one 更新再复用 softmax reader；V 不因此重写，内核读取等价不等原 prefix 的可变性和跨请求缓存共享权限。Ch13 已在位置与内容组合段末写入这条路径依赖分支，保留后续固定旋转讨论，root 独立写后核读；历史页隔离为系统推断，不是作者实现 COW 的证据。

### [Recursive Offloading for LLM Serving in Multi-tier Networks](https://arxiv.org/html/2505.16502v1)

v1 §§III、V–VII，表 II–III。用分类最大概率和生成长度正规化 PPL 分别估计置信，按层级/任务状态维护分位阈值。三层仿真中 WMT19，\(\beta=0.3\) 的 RecServe 是 BLEU 26.85、通信总量 449.06 KB，CasServe setting 8 是 25.75/503.30 KB，CloudServe 31.37/1462.26 KB；节约线路与丢分同时出现。分类用 DistilRoBERTa/RoBERTa，Seq2Seq 用 T5/OPUS/fairseq 翻译。上推前先本地计算，分布漂移也可能让滑窗校准落后；消息协议和时延的讨论不构成生成式 LLM 部署、GPU 复现或线上排队 SLO。

### [REPA Works Until It Doesn't](https://arxiv.org/html/2505.16792v1)

v1 §§2、3.2–3.4，表 1–3。先用 teacher feature 和 attention 两条辅助约束，达到预定阶段后关掉对齐而继续去噪目标；不是停止模型训练。ImageNet 256、SiT-XL/2 无 CFG，50 epochs 的 FID 8.39 对 vanilla 1400 epochs 的 8.61；这是优化步数比较，不等壁钟 28×。连续 holistic alignment 的后期退化、不同 `tau` 及 precision/recall 反侧限制对教师 mismatch 的因果解释；MS-COCO 150K 对照未关闭 alignment，仅验证较早的组合监督，不是对 stage-wise termination 的独立复现。

### [Bottlenecked Transformers](https://arxiv.org/html/2505.16950v1)

v1 §§2–5，表 1；采用 v1 的 *Abstraction* 题名，后续 *Consolidation* 不替代。每 B 个已生成 token 用额外 Transformer 无因果遮挡地读取既有完整 KV，向每层原形状 K/V 加残差再替换；不会读取尚未生成的后续 chunk，联合训练方可匹配这个状态语义。4M–16M 验证为乘法、多项式、Sudoku 等 OOD；裁剪在 Sudoku 等任务抹掉可回读细节，无界版本因而有额外容量和处理费。理论的 deterministic mapping/逐步推理假设及 lower-bound 关系不能单独推出实际 decoder 必须全局重写（优化一个下界不等联合最大化各项）。不据此提出 KV 省显存、未经训练的 runtime 透明替换或普遍泛化。

### [Interactive Post-Training for Vision-Language-Action Models](https://arxiv.org/html/2505.17016v1)

v1 §§4–5、表 1–2、图 2–4。只用稀疏成功奖励，不再训练 critic；同起点多次 rollout 用 leave-one-out 分配优势，全同奖组重采直到得到有效 batch，这仍付出生成失败或全成功轨迹的时间。LIBERO 四 suite 的 OpenVLA-OFT 96.7%→97.5%，QueST 82.7%→93.6%；表 2 的长任务 5-shot 增益 21.2 点是另一设置。跨场景 1-shot 还依赖源场景 50 条示范、目标场景交互与多次训练，并不代表全生命周期只用一条轨迹；跨目标 3-shot 均值 59.7% 非近满分。作者用仿真任务、不同模型的 rollout/优化配置，不认证实机或安全保证。


### [OViP: Online Vision-Language Preference Learning](https://arxiv.org/html/2505.15963v1)

v1 §§2–3、表 1 和消融。给同一图像取模型正负回答，再按实际语义差异生成对比图像，分别加入图像和回复偏好。跨 VLM 用 CHAIR、POPE 等幻觉指标及 TextVQA/MMStar 等一般能力评估；模型与生成器同时改变所见负例分布，需支付采样、核对与扩散制图成本。答复更少出错不等同保住所有表达内容，也不批准合成图作真实观测。

### [NOVER: Incentive Training for Language Models via Verifier-Free Reinforcement Learning](https://arxiv.org/html/2505.16022v1)

v1 §§4–6、表 2、图 5。奖励代理比较有无中间推理时对给定监督答案的可预测性，并随着采样策略调整；不要求外部可执行验证器，不等于不需有监督答案。3B/7B 的 General Thoughts 等任务与只留部分代理的消融说明对长度与 reward hacking 仍敏感；代理分数、生成长度与独立任务质量须分开，不接管可验证正确性的判定。

### [Causal LLM Routing: End-to-End Regret Minimization from Observational Data](https://arxiv.org/html/2505.16037v1)

v1 §§2–4。把路由价值写为准确度减偏好系数乘费用，以身份可识别的反事实效用训练端到端 regret；成本偏好端点插值依问题定义及训练覆盖。实验用公开题的模型结果模拟部分反馈，不能把日志中的选择偏差抹去；无共同支持、部署混杂或费用漂移时，须单设探索与校准预算，不能把分流的历史相关性当因果效用。

### [How Memory Management Impacts LLM Agents](https://arxiv.org/html/2505.16067v1)

v1 §§3–6。比较固定库、全量加入、自动筛选与人工更严格筛选，再观察记忆删除、分布迁移和容量。相似输入带来的相似输出既可减少重复推理也可复制错误；不以任一领域任务成绩外推真实领域效果。选择/删除须看效果与检索时效，相关性、终局成功和可复用的中间行为正确性不是一回事。

### [Date Fragments: A Hidden Bottleneck of Tokenization for Temporal Reasoning](https://arxiv.org/html/2505.16088v1)

v1 §§3–6、表 2–3。对日期字段的分片、历史/未来分层、格式切换与运算任务，结合逐层探针观察模型怎样拼回字段。碎片率关联受模型家族、年月字符串分布和训练熟悉度混杂；层内注意力干预也不是把 tokenizer 换掉的全量因果实验。保留为日期/数字类结构单元的诊断。

### [Tools in the Loop: Quantifying Uncertainty of LLM Question Answering Systems That Use Tools](https://arxiv.org/html/2505.16113v1)

v1 §§3–5。以条件关系分解工具和答复的预测不确定性，用强工具近似替代完全枚举，比较两套合成 QA 及 RAG 概念验证；外部工具错、LLM 忽略返回和样本内高置信不是同一错误。依赖工具输出分布可量化与模型样本成本，不能用语言自信批准工具事实或高风险行动。

### [Plan and Budget: Effective and Efficient Test-Time Scaling on Large Language Model Reasoning](https://arxiv.org/html/2505.16122v1)

v1 §§3–5、表 2。BBAM 以子问题决策抽象计算分配；执行时先分解再用递减预算。论文比较无规划和全局定额，并以相同任务下准确度/ token 及复合指标评估。保留规划成本、错误分解和排序与真实难度不一致；不把 E3 的相对改善当 wall-clock 或动态服务 SLO。

### [Distilling the Implicit Multi-Branch Structure in LLMs’ Reasoning via Reinforcement Learning](https://arxiv.org/html/2505.16142v1)

v1 §§3–4、结构奖励算法及数据量/训练分支对照。生成式结构评估器把可读轨迹再表述为选择子问题和求解阶段；学生以该代理而不是逐句目标接受反馈。所测数学推理结果支持替代监督配方，结构解析不观察教师真实内部搜索，额外解析模型和 RL 采样仍要计费。

### [KNN-SSD: Enabling Dynamic Self-Speculative Decoding via Nearest Neighbor Layer Set Optimization](https://arxiv.org/html/2505.16162v1)

v1 §§3.2、4–5、图 2。预先从不同领域采代表样本、为簇选择跳层组合，在线借 query 表示挑 draft；target 的验收权限不交给近邻。不同任务（如摘要和推理）对同跳层集的收益方向不同；近邻提取、建簇和搜索代价要与 decode 收益同算，分布外或高负载不能直接照搬公布倍率。

### [How to keep pushing ML accelerator performance? Know your rooflines!](https://arxiv.org/html/2505.16346v1)

v1 §IV、图 22 及结论。把 MAC 面积与存储 banking 的共同预算画成硬件探索的两侧界，而不是只追芯片峰值 TOPS。映射、片上流量和算子利用率决定实际落点；论文侧是解析模型/架构例子，不能拿屋顶读数当端到端大模型走实机或保证最优分配。

### [AceReason-Nemotron: Advancing Math and Code Reasoning through Reinforcement Learning](https://arxiv.org/html/2505.16400v1)

v1 §§3–4、表 1 及消融。强 SFT/蒸馏 checkpoint 后，以有可核答案的 GRPO 先训数学，再用编码测试开展代码阶段；表 1 的 math-only RL 对部分代码评估迁移，而 math-only SFT 对照不必同向。两类任务的筛选、长输出 curriculum 和 on-policy 更新都改变收益，不能从一组迁移推出任意排序或省略蒸馏；不把评测样本内容当攻防任务证据。

### [Tool-Star: Empowering LLM-Brained Multi-Tool Reasoner via Reinforcement Learning](https://arxiv.org/html/2505.16410v1)

v1 §§3–4。合成无工具也可作答的例子与工具轨迹，冷启动后用层级奖励训练；多项问答和计算任务及定量分析主要支持受控工具集，成本含合成、执行和奖励，不将调用工具者的得分当任意权限和可靠性。

### [Mitigating Hallucinations in Vision-Language Models through Image-Guided Head Suppression](https://arxiv.org/html/2505.16411v1)

v1 §§3–4、表 1 及 throughput estimation。动态保留图像注意量最高的 heads，比较 LLaVA 等模型的 CHAIR、POPE、MMHal 与辅助 evaluator；保留适度抑制与已测试的速度对照。注意权重是视觉消费的代理，低图像分数 head 也可承载必要语言信息；不当作判真或已在所有硬件实现的免费门控。

### [Attributing Response to Context](https://arxiv.org/html/2505.16415v1)

v1 §§4–6、表 1–2。对 TyDi QA、HotpotQA、MuSiQue 的稀疏原句逐个消融，与需 256 个随机组合的 ContextCite 对照；前者仍约为上下文句数次 forward，依句子可分和相关证据规模。分布变动不是事实正确，也会漏掉两个冗余证据同时失效或多句交互。

### [Circle-RoPE](https://arxiv.org/html/2505.16416v1)

v1 §§3–5。以 per-token distance 检查跨模态位置几何，文本路径和图像圆周投影拉开、与保图内关系的帧布局分层交替。Qwen2.5-VL 的训练比较冻结 Vision Encoder/投影并更新 LLM，局部几何消融不是任意模型直接替换的无损声明；跨轴梯度和实际语义检索仍需评价。

### [WebAgent-R1: Training Web Agents via End-to-End Multi-Turn Reinforcement Learning](https://arxiv.org/html/2505.16421v1)

v1 §§2–3。WebArena-Lite、开源 Qwen2.5/Llama 骨干，行为克隆起步后异步采集轨迹、压缩交互上下文，按任务成功的稀疏二元信号优化。零起步、提示和增加交互预算的消融表明不能把全部收益归给单一 RL 算法；采样、环境 reset 与失败尝试计费，不外推开放网页安全或权限。

### [Internal Bias in Reasoning Models leads to Overthinking](https://arxiv.org/html/2505.16448v1)

v1 §§3–4、表 1。先测对题目形成的预猜测，再比较受测计数、逻辑和数学任务的推理长度与正确率，在特定生成段遮挡输入做干预。缩短仅是局部行为证据；多样任务需要继续读输入信息，不能把遮挡作为通用推理优化或证明单一内部因果。

### [Benchmarking Retrieval-Augmented Multimodal Generation for Document Question Answering](https://arxiv.org/html/2505.16470v1)

v1 §§2–4、表 3–5。用人工检查的跨页图文证据给出处与生成并验，控制可见 quote 数再比较图文、仅文和图像描述文本化。带多模态原页的设置在不同能力模型上反应相反，通用评分和 OCR/图像描述损失不合并；不把正确答案代替原证据覆盖。

### [Performance of Confidential Computing GPUs](https://arxiv.org/html/2505.16501v1)

v1 §§III–IV。单 VM、单 H100，在活跃换模与 relaxed batching 下比较 CC/No-CC，控制请求分布、负载、调度与 SLA。作者观测赶不上加载和利用的成本；这是多模型换入的条件结果，常驻模型、硬件、流量和 runtime 不同不可外推。吞吐差额不是保密部署不可行，也不是实际信息安全审计。

### [Edge-First Language Model Inference](https://arxiv.org/html/2505.16508v1)

v1 §§III–V。用单端设备上的通用/专用 SLM、分布式边缘条件与云回退做对照；GSM8K 的参数规模小抽样和特定平台时延、费用模型只说明工作点。有本地能力不等满足所有请求；分区传输、可靠性和质量失败时的 fallback 才决定真实系统费用。

### [Mechanistic Understanding and Mitigation of Language Confusion](https://arxiv.org/html/2505.16538v1)

v1 §§3–5、表 2、编辑干预。LCB 上用层间语言读出、切换点替换和受限神经元编辑辨认影响，比较多语对齐；对比模型、目标语种和字符串检测会影响结果。局部干预不会验证表达流畅、语义事实和所有语种泛化。

### [Think Silently, Think Fast: Dynamic Latent Compression of LLM Reasoning Chains](https://arxiv.org/html/2505.16552v1)

v1 §§3–4。随机压缩率合并相邻思考 token embeddings、SFT 学下一段 latent 分布，再用 GRPO 探索。GSM/MATH 的数学设置报告压缩比与准确率对照，仍有性能损失和不同训练预算；少 latent steps 不等同推理墙钟、可解释推理或变长 token 全等。

### [URLs Help, Topics Guide: Understanding Metadata Utility in LLM Training](https://arxiv.org/html/2505.16570v1)

v1 §§3–4、图 3–4、表 3。训练把 URL、质量或主题/版式作为不参加目标损失的上下文；URL 工作点加速，额外再拼其它元数据没有同增益。下游改善依推理提示长度，主题主要服务生成引导。例示的 token 数差不是精确等 FLOPs 或来源 provenance 正确性。

### [Seeing Far and Clearly: Mitigating Hallucinations in MLLMs with Attention Causal Decoding](https://arxiv.org/html/2505.16652v1)

v1 §§4–5、表 1 及消融。FarSight 单独调整 outlier 吸收和视图位置的关注衰减；CHAIR/POPE 与视频实验验证被测解码设置。额外可见性的因果边界、位置映射和质量指标是条件，不能以一定 mask 形状认证任何 checkpoint 相容或真实观测。

### [R1-ShareVL](https://arxiv.org/html/2505.16673v1)

v1 §§3–4。Share-GRPO 组织相关图文题变体，分别共享轨迹和估计相对优势，按六组多模态推理评价与消融观察训练信号。只有变换保留答案语义可共享相应监督；更多题型/rollout 与每步成本须计入，不能认为组差异都能提高正确性。

### [ICYM2I: The illusion of multimodal informativeness under missingness](https://arxiv.org/html/2505.16953v1)

v1 §§3–5，只采用合成逻辑/缺失机制理论与表 2，不纳入临床应用。若完整模态的出现概率取决于特征/标签，完整样本上的 ablation 估计的是被选择的群体；作者引入可识别条件下的重加权/信息量分析。未知缺失机制或支持不足不由重算消除，不把离线模态互补当部署 guaranteed improvement。

### [Fixing Data That Hurts Performance](https://arxiv.org/html/2505.16967v1)

v1 §§3–7、表 2–3。复标 BGE 的假负例与同参数的纯裁剪对照，在 E5/Qwen 检索和 BEIR/AIR-Bench 上以 nDCG@10 评估，再用人类小样本复核标签。少掉数据反而更好只说明原集合存在混杂，不能保证所有标签或真实查询正确，复标费和跨域回归保留。

### [LLM as Effective Streaming Processor](https://arxiv.org/html/2505.16983v1)

v1 §§2–4、表 3。分步干预输入 attention、输出 attention、position IDs；观察输入冻结影响大，保持两组内相对位置可削弱固定全局偏移的影响。wait-k 翻译/语音和 BLEU 条件限制，不能将无需重算旧输出扩大为无需新前缀编码或任意缓存兼容。

### [MASLab](https://arxiv.org/html/2505.16988v1)

v1 §§3–4。复现既有 MAS 方法的中间输出，在共同输入、可访问资源和 evaluator 比较 scaling/failure；这比增加工具集合多一层比较协议，但不是独立证实所有被测实现或一类拓扑普适。多代理开销和不同任务定义须一起计入。

### [Dimple: Discrete Diffusion Multimodal Large Language Model with Parallel Decoding](https://arxiv.org/html/2505.16990v1)

v1 §§3–4、图 1、表 1/3。先 AR 学多模态对齐，再扩散学并行复原；高置信度 commit 控步数。prompt 预读不等理论无损，表 3 只在给定长度和 batch 下测 TPS/ACC，纯扩散偏短和所用较少数据也限制跨模型名次。

### [R1-Searcher++](https://arxiv.org/html/2505.17005v1)

v1 §§4–6、主要对照和消融。SFT 学动作格式，使用 RL 在内部作答/外检间取舍；训练 loss 对 retrieved observation 置掩码，知识吸收分支是另一环节。外检正确性、可访问范围、测试工具版本和搜索总成本不能由 QA 分数代理；不认证无证据回答或新知识永远可复现。

### [CrossLMM](https://arxiv.org/html/2505.17020v1)

v1 §§3–4、表 1、图 4。视觉 pooling 形成少量显式 token，保留原视觉 embedding 经两条 cross-attention 回读；32–256 帧的 RTX/GPU 内存与 prefill 对照是受测实现，计算分离不等细节无损或原多帧历史无需驻留。视频 QA 不能自动提升时空归因或其他模型净吞吐。


### [Pre-training Large Memory Language Models with Internal and External Knowledge](https://arxiv.org/html/2505.15962v1)

v1 §§2–3/局限。3B 量级 Wikipedia 训练语料，先抽取外部事实与其位置，再 mask 已由查找提供的值，仅学习生成键和使用输出；比较记忆事实、事实精度和 TOFU 部分测试。抽取、索引和查找可错，训练信号屏蔽也不禁止其他位置重复事实，不能作真实遗忘或删除保证。

### [Pixel Reasoner](https://arxiv.org/html/2505.15966v1)

v1 §§2–5、表 1 和 warm-start/curiosity 消融。SFT 给出可用视觉动作轨迹，再用奖励改善早期视觉工具不会用时的探索不足；V*、TallyQA 与 InfographicVQA 上分别对照。多次图块编码与视觉环境观察成本不由分数抵消，视觉裁剪和文本合理也不认证全图忠实。

### [Toward Theoretical Insights into Diffusion Trajectory Distillation via Operator Merging](https://arxiv.org/html/2505.16024v1)

v1 §§3–5。在线性、Gaussian 协方差和对角化设定下，有限 student 优化反映成 signal shrinkage；动态规划比较合并顺序，大小特征方差区间会改变首选策略。固定每段优化预算与线性假设是定理边界，不代替真实扩散 score、网络容量、采样 NFE 或墙钟。

### [Dynamic Sampling that Adapts](https://arxiv.org/html/2505.16176v1)

v1 §§3–4/局限；用能力估计分层获得阶段适配的数据，再迭代做 DPO，与静态和普通 iterative DPO 比较数学任务；能力评估生成和偏好准备也须纳入预算。处置为离线 DPO 的受限结果，不用后续改版题名或将其实验推广至在线 RL。

### [SAE-SSV](https://arxiv.org/html/2505.16188v1)

v1 §§3–4、表 4。Gemma 2/9B 与 Llama 3.1 8B 先用预训练 SAE 定义特征，再用线性 probe 选并监督 steering 方向；去监督或 LM loss 的消融显示两者对保可读性有影响。属性预测不等事实判定，依赖 SAE 可用性、层和设定，不把线性 probe 的定位当唯一因果。

### [NQKV](https://arxiv.org/html/2505.16210v1)

v1 §§3–4、表 2–4。按块量化 OPT 的 KV 为 normal-float 4-bit 存储，有 padding、缩放和反量化；SmoothQuant 与 KV 分别组合，与原 FP16、SQ 和 SQKV 设定对比。9.3× 对不使用 KV 的基线不能代表替代常规 KV 的净收益；OPT-1.3B 有非小退化，维持块近似和 workload 的范围。

### [LightRouter](https://arxiv.org/html/2505.16221v1)

v1 §§2–4、图 6–7。自适应 early routing 与完整候选选优/融合比较，200-token 工作点仅是作者观察，预算再增分数边际收益下降而费用持续。所有候选的 boot token、评分与聚合都计费；未定域的 prefix 好看不等正确终点或总时延合格。

### [Don't Judge Code by Its Cover](https://arxiv.org/html/2505.16222v1)

v1 §§3–5、表 2。五种语言上逐类比较六种表面变体，增加生成测试的提示仍不能消除受测偏置；对需功能正确的场景保留真实测试和人工评估，把渲染、风格偏置与正确性分开。不是所有编程语言、所有模型或可复现的攻击方案。

### [LIFEBench](https://arxiv.org/html/2505.16234v1)

v1 §§3–5。四类任务、两种语言、16–8192 words 指令和 26 个 LLM；另将部分长度指令推进至 32K words，观测过早结束或拒答。长输入上下文不等可用输出长；words/token、API max_output_tokens、提示和模型具体版本不混算，不以长度代质量。

### [Diverse, not Short](https://arxiv.org/html/2505.16245v1)

v1 §§4–7。用三千偏好对控制输出长度、质量和多样性，在 Llama-3.1 8B/OLMo-2 的创意任务分别评估 lexical/semantic diversity 和答复质量。单一多样性筛选代理与少数任务不能批准普适质量，生成/过滤数据与每次策略更新的成本分列。

### [Does Localization Inform Unlearning?](https://arxiv.org/html/2505.16252v1)

因检验定位能否作为遗忘的充分依据，定点加深至 v1 §§3–4、表 2、附录 D。作者控制遗忘集在事先限定的区域学习，比较同规模定位区域与外部随机区域的编辑；两个受测模型的遗忘／保留指标在五种随机种子平均下没有显著差别。未检出差别不是等价检验，人工定位也不能推出自然训练数据的真实归属。Ch72 区分参数状态和现行行为，本实验只为这条边界加局部反例，不添加新的验收指标，不证明物理删除或隐私合规。

### [Think-RM](https://arxiv.org/html/2505.16265v1)

v1 §§3–4、图 3。以 HelpSteer2 偏好在 common baseline 上先暖启动理由、后用规则奖励适配长推理，并训练直接消费 pairwise 选择的策略；二元评估和奖励生成预算单列。对照不能证明更多思考词都增加信号，套用 pointwise score 时仍须独立验尺度与成本。

### [DriveMoE](https://arxiv.org/html/2505.16278v1)

v1 §§3–4，含单改视觉/动作消融。由 Drive-π0 到两种 MoE，teacher-forcing 与适配均参与；Bench2Drive 趋势支持仿真闭环工作点，不是把摄像可见性和控制路由视作同对象。省部分传感计算仍须样本安全、分布和执行成本实车验收。

### [ARPO](https://arxiv.org/html/2505.16282v1)

v1 §§3–4、表 1、图 4；在当前多回合 rollout 中，对历史成功做可控复用，另用任务选择提升有效样本。OSWorld 与无 replay 对照验证受测训练工作点，付出模型采样、真实环境状态和策略陈旧风险，不从成功率推广至开放 UI、生产权限或安全。

### [EquivPruner](https://arxiv.org/html/2505.16312v1)

v1 §§3–4，表 1、图 3。MathEquiv 训练轻量动作比较器，以相同树搜索、GSM8K 等对照测 token 与正确率；相似度不提供形式等价证书，超出训练域有误剪，额外判断、恢复与搜索费用皆不能从原 token 节省中省略。

### [Incentivizing Dual Process Thinking for Efficient Large Language Model Reasoning](https://arxiv.org/html/2505.16315v1)

v1 §§3–4、表 1/奖励消融。冷启动给出两种模式，再在数学任务上以预算/难度信号和 GRPO 对照；较难题的保准与节省不是所有题同一变化。模式标记不代表该模型内部存在可识别的双系统，严格服务预算仍需外部执行和回归。

### [FPQVAR](https://arxiv.org/html/2505.16335v1)

v1 §§III–V、表 III/VII；ImageNet 256/512 条件生成，W4A4/W6A6 和格式/变换消融，VCK190 的 LUT datapath/流水对实际吞吐敏感。量化保 FID 的实验与 FPGA/GPU 不同实现的能效不相等；必须给运行尺寸、数据布局和实际硬件分账。

### [CUB: Benchmarking Context Utilisation Techniques for Language Models](https://arxiv.org/html/2505.16518v1)

v1 §§3–6、图 3 及局限；七种上下文操纵、九模型、三组数据和分层 BCU。合成比自然样本容易导致选法误判；限段落上下文，不能外推长文或把所有模型的参数事实与外部事实冲突当同诊断。

### [Are the Hidden States Hiding Something?](https://arxiv.org/html/2505.16520v1)

v1 §§2–5、表 1–3；复核 Llama 2 7B/OPT 6.7B 的 SAPLMA，再用更可能/真实的 QA 生成样本评价。受测探针在合成 factoid 存在线索、在模型来源变化时迁移不足；不从 AUC 推真实答复可验证，也不等对模型内部真值的证据被抹去。

### [Your Pre-trained LLM is Secretly an Unsupervised Confidence Calibrator](https://arxiv.org/html/2505.16690v1)

v1 §§3–5；DACA 使用两模型对同输入的相符条件来估计温度，比较 ECE 及不同模型来源。基座不是独立正确标签，剔除争议项可能丢最难内容，对额外推理、选择偏差和正确/错误分层仍要计；不直接用于高风险动作许可。

### [MCP-RADAR](https://arxiv.org/html/2505.16700v1)

v1 §§3–5、表 1。按多工具选择和输出正确性、多任务场景、工具配置对比 7 个模型；MCP 是受测调用接口，结果及时延不外推协议所有版本或 provider 线上 SLO，也不代替权限审计。

### [Training Long-Context LLMs Efficiently via Chunk-wise Optimization](https://arxiv.org/html/2505.16710v1)

v1 §§4–6、图 1/4/7 和局限。先无训练图顺序产生 K/V 缓存，反向按逆序重建单块图并将依赖后块传来的 dKV 合流；保留 full gradient 路径，SpaCO 才按 chunk 预算近似。Llama3-8B LoRA 和单 RTX3090 效率对照不能等全参、多卡或所有长度；SeCO 的重算随序列变重，SpaCO 改 credit 支持，KV/梯度及完整运行成本仍在。Ch38 在原有序列切块/activation 重算论证中已明确后块依赖旧 K/V、反向 dKV 单独回收；Ch28 已要求同状态重物化。论文补的是本地调度选择，不另立一套跨块知识 owner。

### [RBench-V](https://arxiv.org/html/2505.16770v1)

v1 §§3–4、表 2–3。803 道、四类题，评估要求图像生成/修改而非仅文本；与 MMLU/MMMU 的能力覆盖比照，并报告零样本 GPT‑4o judge 和人类参考。视觉产物的作用、评估者一致性及模型调用限制仍需独立核，不由排行榜宣布模型实际用图推理。

### [GUI-explorer](https://arxiv.org/html/2505.16827v1)

v1 §§3–5、表 1–2。以已见界面、动作和后续结果构造 app 内可检索状态过渡，并限制用于端点指导；SPA-Bench 的单 app/英文与逐步 API 成本有界。界面版本更新、跨应用和过期轨迹仍须独立校验，不把探索记录当许可或正确状态。

### [SimpleDeepSearcher](https://arxiv.org/html/2505.16834v1)

v1 §§2–4，表 1 和 Bamboogle/GAIA 消融；与仅固定知识 QA 相比，逐步搜集、筛选真实网页问答轨迹可改变 SFT 的动作分布。仍付网页请求、教师/模型核对及失败时效，不能把受测轨迹当实时来源正确或自动授权。

### [LaViDa: A Large Diffusion Language Model for Multimodal Understanding](https://arxiv.org/html/2505.16839v1)

v1 §§3.1–3.3、4.1/4.4/4.6、表 4 和[附录 B.4](https://arxiv.org/html/2505.16839v1#A2.SS4)。默认用全 mask 训练；只在推理时让固定图文前缀不反读答案，前缀和答案各自保留双向可见性，答案仍读前缀。复用等价于在修改后的图上重算前缀，不等价于原全双向模型的采样。匹配 mask 的 Prefix-DLM-FT 是额外训练分支，训练成本更高且任务质量并非一致改善。COCO caption/infilling 的结果和视觉 K/V 驻留成本不外推至通用吞吐或无损。Ch24 原来承载不断提交的块如何取得稳定 KV，本次补入固定输入的推理期替代分支，保留原双向重算以及训练/采样同时 block-causal 的不同适用条件。

### [Think or Not? Selective Reasoning via Reinforcement Learning for Vision-Language Models](https://arxiv.org/html/2505.16854v1)

v1 §§4–5、表 2/3、图 5。SFT 用 thought dropout 同时保留两种行为，再用 GRPO 校准选择；用 AITZ 的 action-type/exact match 和一般视觉任务分开检查节省 token/准确率。不同 dropout 触发比、分布外和评估时的 greedy 口径限制普适性，不把较短文本等成更快 runtime。

### [Don't Overthink Passage Reranking](https://arxiv.org/html/2505.16886v1)

v1 §§3–4、表 1–2/6。同训练样本，不加推导的 StandardRR 与先给理由的 ReasonRR 重排 top-100；域内 BM25 与域外增引导的候选生成不同。多数对照下额外推导不改善且分数粒度变粗；这不否定 listwise、困难闸控等其它设计，不因更长链自动分配算力。

### [Latent Principle Discovery for Language Model Self-Improvement](https://arxiv.org/html/2505.16927v1)

v1 §§3–5。STaPLe 以自我修订的候选原则、聚类和近似 posterior-regularized MCEM 交替学习选择/压缩原则；受测任务评价与自改失败不证明反馈的一致性或原则为真，外部验证和自评分选择成本仍在。

### [Beyond Needle(s) in the Embodied Haystack](https://arxiv.org/html/2505.16928v1)

v1 §§3–5、图 3。可复现仿真轨迹中分散多个线索，离线 QA 与在线多步目标单列；模型用交错 goal/state/action，扩窗和 context parallelism 使长序列可训。命中某线索、增大上下文与闭环完成不同，不能把合成场景精确 GT 当真实环境安全和泛化。

### [LLaDA-V](https://arxiv.org/html/2505.16933v1)

v1 §§3–4。接视觉 encoder/MLP 到 LLaDA 再视觉指令调优；与 LLaMA3-V 的同数据和数据规模设置相比更接近强模型，但不像现成 Qwen2-VL 的训练条件完全对应。理解能力与输出步数、响应控制和推理吞吐需分别验，不依据单榜判生成范式全面替代。

### [AGENTIF](https://arxiv.org/html/2505.16944v1)

v1 §§3–4，从 50 种应用提取实际的约束，再分别用严格逐条/整题指标评估；受测最佳 constraint 分数也不能保 instance 全通过。程序规则和模型评分覆盖不同、真实工具执行状态未由文本还原；不以 benchmark 签线上审计合格。

### [Bigger Isn't Always Memorizing](https://arxiv.org/html/2505.16959v1)

v1 §§3–5、图 4/7。图像 iDDPM 与语言/合成语法的实验用不同口径辨别训练样本近邻与结构掌握；观察记忆起点随样本量推迟，数据不足也可只学到浅层结构。早停是条件策略，不是大模型必不记忆、隐私或通用比例；真实分布、预算与判重阈值须单测。

### [Aligning Dialogue Agents with Global Feedback](https://arxiv.org/html/2505.15922v1)

v1 §§4–6、图 2–3/表 1–2。用冻结模型推断每轮代理，蒸馏为轻量奖励并比较 CANDOR 与域外 SODA 中人工评分。表情/语调的文字表示非真实动机读出；局部显著性与跨轮 credit 仍是可检验假设，不推出适用所有长程 Agent。

### [SLMEval](https://arxiv.org/html/2505.16003v1)

v1 §§3–5、表 1–2。用熵相关的少量人类偏好校准小模型，再以 Spearman/Kendall 与 FairEval 对照。校准与评估需分离；4-bit 本地配置和窄应用偏好不能代理所有人群、评分尺度或输出语义真值。

### [LLMs Are Not Scorers](https://arxiv.org/pdf/2505.16129v1)

v1 PDF §§3–4、表 1。在 WMT22 Metrics 的八个语言对上，以人类评估为参照，比较模型直接评分与生成参考后的语义匹配；改善是自动 MTQE 的受限相关结果，生成参考也可能引入偏置。没有给任意开放任务 universal judge。

### [Position of Uncertainty](https://arxiv.org/html/2505.16134v1)

v1 §§3–7、表 1–3。Qwen2.5-7B-Instruct 的某些组更偏后置证据，外加相关性提示不保证更准确；位置、语言、已知答案和语境共同影响熵与准确率。单项问答组不等通用长 context 或某个位置编码的唯一失败。

### [Align-GRAG](https://arxiv.org/html/2505.16237v1)

v1 §§3–4、表 1–2。在 ExplaGraphs、SceneGraphs、WebQSP 用固定检索输入、Llama2-7B/GraphTransformer 和三 seed 比较节点 KL 与表示对比，对照各关闭一侧。输出流畅度不验证子图信息无损；推理摘要、编码和筛选开销须计入净收益。

### [DOVE](https://arxiv.org/html/2505.16239v1)

v1 §§3–4、图 2/表 1。以 CogVideoX 和混合图像/视频训练逐步得到保真适配，然后以 UDM10 等比较多步/单步及过滤消融。已知低清输入的恢复约束不同于无条件生成，所报最大速比不能替代同质量视频、完整 codec 和记忆成本。

### [Understanding Differential Transformer Unchains Pretrained Self-Attentions](https://arxiv.org/html/2505.16333v1)

因直接检验“差分通过提高传统稀疏度起效”，定点加深至 v1 §§2.2–2.4、图 2–5 和 §§3–4 的迁移对照。相减可抵消共同成分，但在所测模型非底层，两个阈值下接近零的系数比例反而较低；按绝对值归一后计算的熵也不是有符号读出的概率解释。作者另从已训 softmax 路径出发适配差分，部分指标反退，不证明无需适配或任意 checkpoint 通用。Ch15 已指出双分支名称不证明真实信号与噪声，保留原解释；近零系数比例、任务表现和能否跳算的成本分别考察。

### [Embodied Agents Meet Personalization](https://arxiv.org/html/2505.16348v1)

v1 §§4–6、表 2–3。MEMENTO 对同环境比较完整轨迹、摘要或仅指令记忆，同时测对象个人语义和来自多次交互的规则。更长记忆可能引入歧义，用户模式可变；仿真/基准不足以认证设备真实偏好和授权。

### [SATURN](https://arxiv.org/html/2505.16368v1)

v1 §§2–4、图 2–3/表 2–3。循环以模型的当前通过率校准问题生成再做规则奖励训练，与纯数学/代码测验保持区分；难度参数对特定模型的拟合不是所有推理任务共享难度，验真、生成和采样费用不能略。

### [VL-SAFE](https://arxiv.org/pdf/2505.16377v1)

v1 PDF §§III–V 解释离线观测与代理风险评分，§VI A/B 对应 CARLA/CarDreamer 指标和仿真评估。预测误差、原数据质量和 VLM 评分限制适用种群；仿真碰撞指标与任务成功要分开，不把代理改善写成真实道路的独立安全保证。

### [Raw2Drive](https://arxiv.org/html/2505.16394v1)

v1 §§3–4、表 2–3。训练两个 world models，在 rollout 对齐 latent/多头，再用无特权传感政策部署于 CARLA/Bench2Drive；validation/devtest 与关闭的在线排行榜不是同一跑法。教师泄漏、仿真到现实与后一政策如何使用表征需分测，非实车安全证据。

### [FREESON](https://arxiv.org/html/2505.16409v1)

v1 §§2–4、表 1–2/图 2。CT-MCTS 用可搜索语料结构生成候选，不调用独立 retriever 作每节点打分；7B 模型、单跳与多跳 QA 及节点粒度的净延迟反侧仍需保留。没有免去语料处理、树探索以及候选验证，召回边界并不透明。

### [Unlocking Smarter Device Control](https://arxiv.org/html/2505.16422v1)

v1 §§2–5、表 1–2。FPWC 在 MobileAgentBench 仿真和少量真实 app 任务中以分步评价对照 reactive 方案，状态假设靠后续观察更正。正式操作仍由环境反馈与独立权限保护；推测状态不等真实，无本地部署/安全复现。

### [Foresight Diffusion](https://arxiv.org/html/2505.16474v1)

v1 §§3–4、图 3。预测任务分别看样本生成质量和同一真实轨迹的缺乏一致性，相比泛用扩散的 FVD 不差也可能在预测上误。分离条件处理与去噪只缩减受测的场景误差，不把一组预测样本当真实转移或通用物理模拟。

### [Teaching Large Language Models to Maintain Contextual Faithfulness](https://arxiv.org/html/2505.16483v1)

v1 §§3–4、表 1–2。合成四种可校验短任务，用 Dual-GRPO 奖励与跨短/长 11 数据集实证对照；模型遵循冲突上下文可有代价，正确引用不等上下文真实，也不签隐藏知识已删除。

### [ManipLVM-R1](https://arxiv.org/html/2505.16517v1)

v1 §§3–4、图 2–3 与奖励消融。把可作用区域和轨迹基准分成两种训练信号，ShareRobot 及域外评估是预测目标而非真实控制器在线反馈。所依基准仍有人类核过标注，不因训练使用规则 reward 就称完全不需标注；不能用 IoU 或轨迹匹配替代扰动与闭环执行测试。

### [Bridging the Dynamic Perception Gap](https://arxiv.org/html/2505.16579v1)

v1 §§3–5、表 2–3。GRASSLAND 把迷宫状态判断和多步导航分测，比较有无动态视觉序列提示；人为提供分步可见状态和实际闭环采集费用不同，不推广真实物理动作或通用动态推理。

### [O2-Searcher](https://arxiv.org/html/2505.16582v1)

v1 §§2–3、表 1–2。同一本地搜索环境中训练多步查询与合成/筛选监督，开放 O2-QA 与闭式 exact-match 分别对照。特殊格式、人工/自动评判和 corpus 版本限制；开放搜到内容不等事实、来源及新鲜度都正确。

### [SSR-Zero](https://arxiv.org/html/2505.16637v1)

v1 §§3–5。Qwen2.5-7B、13K 单语训练样本，英↔中 WMT23/24、Flores200 与外部 judge 对照；COMET 加入形成不同方案。自 judge 与译文分数相关不保证罕见领域泛化、无共同偏差或反馈免费。

### [Locate-then-Merge](https://arxiv.org/html/2505.16703v1)

v1 §§4–5，定位、混合和 ablative 对照；筛出语言能力相关参数再做受限合并，比较只用多模态、基础/简单融合；结构与表示坐标共用是前提。没有证明定位集合唯一或合并可跨不同架构稳定保原功能。

### [KTAE](https://arxiv.org/html/2505.16826v1)

v1 §§3–4。在数学可核终局奖励中按关键程度局部分配优势，比较相同环境的粒度效应；terminal reward 与 proxy 的 token 作用不是已验证的因果 credit，训练额外评分、样本处理和模型泛化需分账。

### [Efficient Online RL Fine Tuning with Offline Pre-trained Policy Only](https://arxiv.org/html/2505.16856v1)

v1 §§3–5.2、附录 §14.2.4。PORL 复用离线策略但重新初始化 critic，另从热启动策略收集初期在线样本，再比较复用既有 Q 或离线数据的路线。RLBench 子实验是低维状态加 MLP，不是视觉语言输入；真实上线交互、奖励口径和预采样均计费。受限有效不意味着所有 critic 都应丢弃。

### [CASTILLO](https://arxiv.org/html/2505.16881v1)

v1 §§3–5。分析模型、prompt 和 sampling 各维的响应分布；判断服务能否预留而不是把任务改成固定答长。训练/服务上的长尾、版本及采样策略变化限制长度拟合；离线估计得分不代表已降低排队或达到尾延迟目标。

### [FlashBack: Consistency Model-Accelerated Shared Autonomy](https://arxiv.org/html/2505.16892v1)

v1 §§3–4、局限。把扩散策略蒸馏到较少推断步骤，在限定共享操作任务和用户参与条件对时延与行为做对比。少采样步不是所有控制链路时延或状态安全认证；弱指导和域外用户仍需保障退出、真实观测和独立验收。

### [3D Equivariant Visuomotor Policy Learning via Spherical Projection](https://arxiv.org/html/2505.16969v1)

v1 §§4–5。固定表示/动作空间下的 SO(3) 分支与强策略在仿真和有限实机任务比较数据效率；球面投影没有补齐单目深度，视野和由相机位姿到实际动作的误差仍需验。

### [T1: A Tool-Oriented Conversational Dataset for Multi-Turn Agentic Planning](https://arxiv.org/html/2505.16986v1)

v1 §§2–5。T1-Agent 按不同领域覆盖跨工具依赖，分别比较原重算或读取已有结果的完成；是对离线/合成的受限状态例子。可复用工具输出不等事实和权限持久有效，真实工具副作用、刷新和数据暴露需另验。

### [Know the Ropes（KtR）](https://arxiv.org/html/2505.16979v1)

v1 §§5.2.1–5.2.2、图 5。用同一 o3-mini 的合成分配任务分别验证各角色接口，定位随规模上升而退步的 cover solver，再人工拆成 matcher 和 painter 并复测整条链。价值在于按可测的中间失败决定分解点，而非已知优化算法本身。角色细分改变调用、通信和验证预算；未给等预算普遍净收益，也不代理真实复杂工作流的可靠性。不动 Books。

### [X-MAS](https://arxiv.org/html/2505.16997v1)

v1 §§3–4。多种骨干组合通过统一任务接口评价，收益依分工、模型强弱差、单代理能力及汇总设计，不由不同基座自动产生有效协作。调用次数、token、评估者和失败路径仍须跟同预算基线对照。

### [SophiaVL-R1](https://arxiv.org/html/2505.17018v1)

v1 §§3–5。按同题正确/错误答案比较过程奖励以估权，再用 annealing 减弱可被代理偏差放大的成分；MathVista/MMMU 及消融只支持所测视觉推理。终局正确不认证过程忠实，也不证明所有偏差能靠权重消除。

### [GoT-R1](https://arxiv.org/html/2505.17022v1)

v1 §§3–4。将布局和语义计划交给图像生成，在 T2I-CompBench 按组合与属性/空间关系比较，受 MLLM evaluator 偏误和两阶段成本制约。提示关系评估提升不等图像现实真实性或主干生成净加速。

### [Unlearning Isn't Deletion](https://arxiv.org/html/2505.16831v1)

v1 §§3–5、表 1、图 4 和附录 A.1。Yi-6B/Qwen2.5-7B 中的六种遗忘变体，在文本、常规代码和数学条件下可见目标输出/PPL 与深层表征不一致；作者观察到一部分受测模型后续更新后恢复旧行为，强更新又可能同时损伤保留任务。表征相似度或其破坏均不是数据影响证明、永久擦除或准许恢复内容的证书。仅采防御验收：用可信重训参照、可见行为和保留集分别判断，不以即时拒答承诺删除；Ch72 已说明目标删除对象、恢复者的状态访问、合法保留能力的三条验收轴。没有复现恢复方法、不展开绕过步骤。

### [Introducing Claude 4](https://www.anthropic.com/news/claude-4)

用于归日的是 [Anthropic 官方定时首发帖](https://x.com/AnthropicAI/status/1925591505332576377) 与 [Code with Claude 官方直播](https://www.youtube.com/watch?v=EvtPBaaykdo)，而非 date-only 主站内容或历史系统卡上架；[日期回执](../_sources/daily-20250524/SOURCES.md#anthropic-定点原始字段) 保存两个原始字段。公开版本是 Opus 4 与 Sonnet 4 的双模式、extended thinking 与工具交错 beta，及同次宣布的[API 工具接入、文件对象、沙箱执行与长 TTL](https://claude.com/resources/articles/agent-capabilities-api)；不等同 MCP 自身发版、无限期状态留存，也不由厂商宣称推出 provider 隔离与授权结果。

正式报告的方法附注给常规 SWE-bench Verified 的两个工具、无 extended thinking、500 项口径，并另列 high compute 的多路采样/可见测试筛选/评分器；不能与不同题集及选择器预算直接比较。TAU-bench 使用附加指令并将最大循环从 30 提到 100，模型变化与 harness/预算不是同一因果。部署方面，[供应商同期声明](https://www.anthropic.com/news/activating-asl3-protections)对 Opus 4 预防性启用更高标准；部署防护与权重访问管控分开，先采用更严控制不等能力阈值已被证实，也不认证第三方平台或任一防护充分。范围仅取公开版本、评估条件和防御治理，未采用敏感测试内容、绕过材料、训练泄漏或未披露架构。

## 5. 缺口与下一步

本窗外部缺口作为终态保留项（均不用于正面证据、Books、性能或无遗漏断言）：

- [AutoData](https://arxiv.org/abs/2505.15859v1)、[OCR Heads](https://arxiv.org/abs/2505.15865v1)、[InfoDeepSeek](https://arxiv.org/abs/2505.15872v1)、[GRIT](https://arxiv.org/abs/2505.15879v1) 的 v1 公告证据跨 05-22/23；目前作者仓库、题目收录和提交字段不足以确定具体北京时间自然日。仅接受公布同核心正文的作者/机构明确时区公告、官方历史日公告，或对应历史产物可见性的原始证明。定点在[原字段与版本说明](../_sources/daily-20250524/SOURCES.md#本窗需要保留的日期和版本边界)重开，不移动其他论文。
- [Sarvam-M](https://www.sarvam.ai/blogs/sarvam-m) 的技术正文有足以改变 FP8 校准与并发验收的反侧，但首公开的本窗证据不足；需要带可界定日期的原厂技术公告或同内容公开版本原件。工件起建、API 条目或现行页归档均不代理技术稿首次公开。
- Anthropic 只采用已经定时证明的正式发布与同次披露；若要给 [主站](https://www.anthropic.com/news/claude-4) 或原始系统卡另作首次公开或重要修订事件，需要该版本固定正文和单独公开凭证。AdamS 的精确 arXiv v1 公告有独立依据；匿名附件只作同家族映射，不给它更早日期。若出现公开日早于 arXiv 的同核心原件，只重核 AdamS 的归属和重复关系。
- FAIR、Z.ai、Seed、ERNIE 与 MiniMax 缺本窗可校验的历史主题条带；只在取得原厂日期分页/快照、同日原始发布或带历史可见性的模型素材后补查对应来源。腾讯混元全部入口与指定 Google OpenReview 及其替代查找按用户要求保持停止；不确认任何潜在替代身份，不计无事件。

## 6. 复核

复核者：audit_20250524（独立整日及 Ch24 写后）；root（分别独立首批校准及 Ch13 写后）；日报原作者（独立核读 root 写入的 Ch28）。

结论：通过

独立复核按层核完原冻结的 104 个入选家族，并定点复核后纳 KtR 的角色级干预、日期和报告处置。111 条 DOI 原字段核对中，107 条可限定北京时间 05-23，4 条跨日保留；正式公告与主站上架不混。逐类抽查应用、综述、损失提案、诊断代理和具名反证，检查 16900 当前撤回状态；不扩大禁查来源。实质修正为 LaViDa 推理期前缀隔离及实际 Ch24 写入（来源锚点、训练变体和相邻块机制复核通过）、两项具体反证的定点深入、WMT22 八个语言对、VL-SAFE 的实验位置及 PORL 的验证范围。未重复无差别审阅全文或附件，不作复现实验或无遗漏声明。V3 结构校验通过，独立结论不由校验器代签。
