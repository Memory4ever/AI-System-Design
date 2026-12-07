# Daily Research — 2024-03-02

**规范：** V3
**窗口：** 2024-03-01 ～ 2024-03-01
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-03T06:54:23+08:00

## 1. 结论

在固定状态内做近似全局读写，与在近期窗口做精确读写，是两类不同的预算。Based 用可变 Taylor 特征宽度和窗口大小暴露这两种预算，Griffin 则用门控递归与局部注意力的组合检查长程传递和精确读取的分工。两项历史实验都不支持「固定状态等同完整历史」。执行侧，FlexLLM 在保证跨窗梯度仍累积的前提下，使 PEFT 前反向变为可穿插的迭代工作；DistriFusion 用上一步的远端 patch 激活换取通信遮挡，代价是近似和启动同步，不是无损的带宽所需下降。

原榜 New、Cross-lists、Replacements 共 689 个唯一身份，是宽发现面而非候选数。主题筛选后保留 23 个家族：17 篇论文首个正文版本、5 个重要修订、1 个含两项主干合入事件的工件家族；其中 14 项深入、9 项标准审阅。Ch56 补入 FlexLLM 的跨窗梯度和调度关系、已做写后复核；另 4 项已有覆盖、18 项仅报告。历史目录与证据权限的限制见 §5；此处不以作者审阅或机器校验代替全日独立终审。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/) 及[官方 RSS](https://openai.com/news/rss.xml) 1437 项，下至 2015-12-11；发布序列夹窗为 02-15 Sora、03-05 公司新闻。 | 已检查 | 所查机构目录未见窗内机制披露。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)及[新闻存档](https://www.anthropic.com/news?subjects=alignment)近邻：02-29 [提示工程文章](https://www.anthropic.com/news/prompt-engineering-for-business-performance)、03-04 [Claude 3](https://www.anthropic.com/news/claude-3-family)。 | 已检查 | 02-29 为原文日期口径，且是客户提示工程说明；不把 03-04 Claude 3 提前。 |
| SRC-GOOGLE-AI | [DeepMind 论文目录](https://deepmind.google/research/publications/)及 [Google Research 2024](https://research.google/pubs/?category=2024)按 03-01 与训练／模型／多模态定点；可核 [Griffin 作者精确原稿](https://arxiv.org/abs/2402.19427v1)，与 arXiv 计一次；实际同日结果见[发现记录](../_sources/daily-20240302/DISCOVERY.md)。 | 受阻 | 现有日期搜索、页码与具名作者稿不足以重建两个目录的完整当日历史段。 |
| SRC-META-AI | [Research](https://ai.meta.com/research/)在[最近旧站回放 03-09](https://web.archive.org/web/20240309005405id_/https://ai.meta.com/research/)实现精选页；[工程 03 月归档](https://engineering.fb.com/2024/03/)最早可见 03-06，按 03-01 定点查研究／模型／多模态。 | 受阻 | 精选页不是当日论文总表；工程归档未见 03-01，不能当其他研究入口的零命中。 |
| SRC-QWEN | [博客 p8](https://qwenlm.github.io/blog/page/8/)，在 02-04 Qwen1.5 和 03-28 Qwen1.5-MoE 两项之间检查历史段。 | 已检查 | 该公开博客段未见目标日的机制条目，不能外推未公开研究。 |
| SRC-DEEPSEEK | [官方技术披露](https://deepseek.com/en/transparency/)，及[DeepSeek-Math](https://github.com/deepseek-ai/DeepSeek-Math)／DeepSeek-LLM／DeepSeek-Coder 主干按同窗查询，三仓均无当日 commitGroups；[V2 原仓](https://github.com/deepseek-ai/DeepSeek-V2)不提前计入。 | 已检查 | 有界主干与公开模型发布检查，不外推旧分支或私下披露。 |
| SRC-MOONSHOT | [平台 Blog](https://platform.kimi.com/blog)、[官方组织](https://github.com/MoonshotAI)、[Kimi Latest 回顾](https://platform.kimi.com/blog/posts/kimi-latest)；定点恢复只定位[旧主站 02-29](https://web.archive.org/web/20240229125732id_/https://www.moonshot.cn/)与[旧平台首页 02-22](https://web.archive.org/web/20240222112908id_/https://platform.moonshot.cn/)。 | 受阻 | 主页与 01-31 公测回顾不支持 03-01 历史研究发布的完整判断。 |
| SRC-TENCENT-HUNYUAN | 已暂停的整源和不可分材料均不打开，不尝试替代入口。 | 受阻 | 只在用户明确恢复对应范围后重开。 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)、[发布目录](https://docs.z.ai/release-notes/new-released)、[ChatGLM3 历史](https://github.com/zai-org/ChatGLM3/commits/?since=2024-02-29T16%3A00%3A00Z&until=2024-03-01T15%3A59%3A59Z)及 CogVLM 同窗。CogVLM 无记录，ChatGLM3 主干合入文档澄清，核[原差分](https://github.com/zai-org/ChatGLM3/commit/948485dd83d0d080bf174cbe4a60063d91034c1b)。 | 受阻 | 文档未改 checkpoint 语义；现 Research 未到可核日级旧段，不能从具名仓范围断言整源无新增。 |
| SRC-BYTEDANCE-SEED | [论文目录](https://seed.bytedance.com/en/public_papers)的[2024 官方 API](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2024&page_token=40&count=20&order_desc=true)，论文页标 0/20/40/60 得 19/18/10/0，已到 01-19；Blog 同页标得 2/0/0/0。 | 受阻 | 论文实返 47/52，Blog 2/31，所返条目无窗内机制披露；不能由 API 计数差额证明无遗漏。 |
| SRC-BAIDU-ERNIE | [技术 Blog](https://ernie.baidu.com/blog/zh/)、[ERNIE 主干限窗](https://github.com/PaddlePaddle/ERNIE/commits/?since=2024-02-29T16%3A00%3A00Z&until=2024-03-01T15%3A59%3A59Z)无记录，[erniebot 0.5.3](https://pypi.org/project/erniebot/0.5.3/)发布日期标 02-28；Blog 最近的可定位回放为 [2025-06-30](https://web.archive.org/web/20250630092452id_/https://ernie.baidu.com/blog/zh/)。 | 受阻 | 工件近邻与空仓历史不能证明当期官方技术 Blog 覆盖。 |
| SRC-XIAOMI-MIMO | [MiMo 原仓](https://github.com/XiaomiMiMo/MiMo)的首模型阶段为 2025 年春，[原始稿](https://arxiv.org/abs/2505.07608v1)为 2025-05。 | 不适用 | 历史窗口不存在该项目系列。 |
| SRC-MINIMAX | [英文](https://www.minimax.io/blog)、[中文](https://www.minimaxi.com/blog)、[Agent 技术博客](https://agent.minimax.io/docs/techblog)均以近年文章为主；旧站探针只定位 [04-05 首页](https://web.archive.org/web/20240405132604id_/https://www.minimaxi.com/)。 | 受阻 | 找不到覆盖目标日的技术目录，MiniMax-01 后续文章不能代替。 |
| SRC-ARXIV | [原榜](https://web.archive.org/web/20240301130608id_/https://arxiv.org/list/cs/new)为 03-01，1–689 单页，New/Cross/Replacements 380/47/262；同窗 DOI 登记、前一批区分和主题停止点见[发现记录](../_sources/daily-20240302/DISCOVERY.md)。 | 已检查 | 分类与原榜标题是有界发现，交叉不重计；保留切片的重点修订已作原版本差分，不声称全分类召回。 |
| SRC-LLAMA-CPP | [主干限窗](https://github.com/ggml-org/llama.cpp/commits/?since=2024-02-29T16%3A00%3A00Z&until=2024-03-01T15%3A59%3A59Z)定点核 Gemma 转换正确性（#5810）和 SYCL 批量路径执行条件（#5591），以合入补丁冻结，未扩扫其他 PR。 | 已检查 | 没有把已合并当部署、版本边界或端到端性能验证。 |
| SRC-TENSORRT-LLM | [0.8 官方公告](https://github.com/NVIDIA/TensorRT-LLM/discussions/1193)时间 02-29 09:54:50Z，[0.9 公告](https://github.com/NVIDIA/TensorRT-LLM/discussions/1451)为 04-16；只查相邻发布是否真的触发。 | 未触发 | 0.8 同日下午为北京时间 02-29，不在本窗。 |
| SRC-OPENREVIEW | 没有触发全站扫描；仅发布角色校核未来源的项目，不打开指定暂停身份或等价入口。 | 未触发 | 若出现其他明确当窗会议事件，只恢复其已授权身份。 |

原始来源、筛选样本和恢复位置见[发现记录](../_sources/daily-20240302/DISCOVERY.md)。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [FoFo: A Benchmark to Evaluate LLMs’ Format-Following Capability](https://arxiv.org/html/2402.18667v1) | 2024-03-01 | 单独定义复杂格式全满足的读数，检验内容榜能否代为选模型。2+2+2=6 | 标准完成 | 已有覆盖 · PLATFORM-EVALUATION-SYSTEM · [Ch66 合同与语义分层](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#http-成功只是质量判断的第一道门) |
| [Simple Linear Attention Language Models Balance the Recall-Throughput Tradeoff](https://arxiv.org/html/2402.18668v1) | 2024-03-01 | 独立调 Taylor 特征宽度和局部历史窗口定位 recall–state Pareto。3+2+3=8 | 深入完成 | 已有覆盖 · MODEL-LONG-CONTEXT · [Ch22 两种状态分工](../../../../books/part-02-model/22-long-context.md#hybrid-与迁移明确两类状态怎样共同承担历史) |
| [FlexLLM: A System for Co-Serving Large Language Model Inference and Parameter-Efficient Finetuning](https://arxiv.org/html/2402.18789v1) | 2024-03-01 | 保留跨窗因果梯度，把 PEFT 的前反向供给推理优先的迭代调度。3+3+2=8 | 深入完成 | 整合 · INFER-SCHEDULING · [Ch56 共服小节](../../../../books/part-05-inference-system/56-inference-scheduling.md#从固定-workload-隔离到-slo-约束的-co-serving) |
| [Griffin: Mixing Gated Linear Recurrences with Local Attention for Efficient Language Models](https://arxiv.org/html/2402.19427v1) | 2024-03-01 | 用门控线性递推与局部精确读取的组合对照纯递归和注意力基线。3+2+2=7 | 深入完成 | 已有覆盖 · MODEL-LONG-CONTEXT · [Ch22 递归与局部历史分工](../../../../books/part-02-model/22-long-context.md#hybrid-与迁移明确两类状态怎样共同承担历史) |
| [ArCHer: Training Language Model Agents via Hierarchical Multi-Turn RL](https://arxiv.org/html/2402.19446v1) | 2024-03-01 | 将高层回合级 TD credit 与低层 token policy 改进分开，令 replay 可复用。3+2+2=7 | 深入完成 | 仅报告 · 回放与分级 credit 的特定训练证据，不改 Ch31 的训练粒度与验收判断 |
| [DistriFusion: Distributed Parallel Inference for High-Resolution Diffusion Models](https://arxiv.org/html/2402.19481v1) | 2024-03-01 | 用上一去噪步的远端 patch 激活维持交互，同时遮挡跨卡通信。3+2+2=7 | 深入完成 | 已有覆盖 · MULTIMODAL-GENERATIVE-PARADIGMS · [Ch24 邻步激活与状态年龄](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md) |
| [Priority Sampling of Large Language Models for Compilers](https://arxiv.org/html/2402.18734v1) | 2024-03-01 | 确定性扩展尚未消费的候选前缀，把有限生成预算的目标改成独特候选，而非随机抽样。2+2+2=6 | 标准完成 | 仅报告 · 编译旗标搜索可比较，不代表开放文本的分布采样 |
| [Dual Operating Modes of In-Context Learning](https://arxiv.org/html/2402.18819v1) | 2024-03-01 | 把示例对旧任务识别与新任务参数推断的两种信息分开，从而构造「更多示例先更坏」的条件。2+2+2=6 | 标准完成 | 仅报告 · 混合线性任务的机制解释 |
| [Dr. Strategy: Model-Based Generalist Agents with Strategic Dreaming](https://arxiv.org/html/2402.18866v1) | 2024-03-01 | 把想象 rollout 的远程可达与局部达成拆成不同策略和采样支持，以便检验纯无目标探索的局限。2+2+2=6 | 标准完成 | 仅报告 · 可学习 landmark 的部分可观测导航实证 |
| [Theoretical Foundations of Deep Selective State-Space Models](https://arxiv.org/html/2402.19047v1) | 2024-03-01 | 用受控路径积分区分输入相关的状态过渡、普通时不变滤波、以及单层对角状态的高阶表达限制。2+2+3=7 | 深入完成 | 仅报告 · 依赖理想 CDE 门控和对角/非对角条件，不改已有工程选型结论 |
| [Controllable Preference Optimization: Toward Controllable Multi-Objective Alignment](https://arxiv.org/html/2402.19085v1) | 2024-03-01 | 偏好条件先进入模型输入，再参与构造偏好比较；控制已指定维度的匹配与未指定维度的最大化分开。2+2+2=6 | 标准完成 | 仅报告 · 有限打分标签的条件化后训练结果 |
| [TEncDM: Understanding the Properties of Diffusion Model in the Space of Language Model Encodings](https://arxiv.org/html/2402.19097v1) | 2024-03-01 | 用上下文编码替代裸 token embedding 作为噪声状态，并将潜状态恢复和文本读出拆开分别消融。2+2+2=6 | 标准完成 | 仅报告 · 特定潜空间和解码器下的文本扩散对照 |
| [GSM-Plus: A Comprehensive Benchmark for Evaluating the Robustness of LLMs as Mathematical Problem Solvers](https://arxiv.org/html/2402.19255v1) | 2024-03-01 | 对同一原题造不同类型的变体，分别报告性能下降和原题/变体的共同正确。2+2+2=6 | 标准完成 | 仅报告 · 小学应用题的配对鲁棒性度量 |
| [Heavy-Tailed Class Imbalance and Why Adam Outperforms Gradient Descent on Language Models](https://arxiv.org/html/2402.19449v1) | 2024-03-01 | 将汇总训练损失拆成按目标频率分组，并对比方向预条件与单纯全局步长。2+2+3=7 | 深入完成 | 仅报告 · 频率和数据几何相互作用，不作统一优化器推荐 |
| [Functional Benchmarks for Robust Evaluation of Reasoning Performance, and the Reasoning Gap](https://arxiv.org/html/2402.19450v1) | 2024-03-01 | 固定生成脚本产生同模板不同实例，把单次静态答对与跨实例全对分开。2+2+2=6 | 标准完成 | 仅报告 · 给定题族的测量覆盖和阈值 |
| [Beyond Language Models: Byte Models are Digital World Simulators](https://arxiv.org/html/2402.19155v1) | 2024-03-01 | 原始字节统一身份仍须在 patch 级历史与 byte 级读出拆账；同数据比较说明忽略模态先验会有质量代价。2+2+2=6 | 标准完成 | 仅报告 · 有限文件长度和多源码格式的受限对照，不采普适模拟器主张 |
| [Training Dynamics of Multi-Head Softmax Attention for In-Context Learning: Emergence, Convergence, and Optimality](https://arxiv.org/pdf/2402.19442v1) | 2024-03-01 | 在可分解初始化与高维线性任务中解析「有效任务分头」何时出现，并把梯度流收敛与最优性比较分开。2+2+3=7 | 深入完成 | 仅报告 · 不更改多头模型的真实训练结论 |
| [Differential Diffusion: Giving Each Pixel Its Strength (2306.00950v2)](https://arxiv.org/html/2306.00950v2) | 2024-03-01 | v1→v2 加入像素控制强度与实际变化的专用有条件检验，并计内存、时间和用户偏好。 重要修订，不重复评分，参照[前版](https://arxiv.org/html/2306.00950v1) | 深入完成 | 仅报告 · 跨模型图像编辑与新量尺的受限验证 |
| [Towards Green AI in Fine-tuning Large Language Models via Adaptive Backpropagation (2309.13192v2)](https://arxiv.org/html/2309.13192v2) | 2024-03-01 | v1→v2 追加显存／DP 分辨率的成本控制和运行期动态选择假设的针对性对照。 重要修订，不重复评分，参照[前版](https://arxiv.org/html/2309.13192v1) | 深入完成 | 仅报告 · 特定数据与回传成本约束 |
| [OPERA: Alleviating Hallucination in Multi-Modal Large Language Models via Over-Trust Penalty and Retrospection-Allocation (2311.17911v2)](https://arxiv.org/html/2311.17911v2) | 2024-03-01 | v1→v2 新增生成质量与惩罚／回看的消融，把抑制幻觉和普通语言质量分开测。 重要修订，不重复评分，参照[前版](https://arxiv.org/html/2311.17911v1) | 深入完成 | 仅报告 · 多模态生成质量证据增量 |
| [WebVoyager: Building an End-to-End Web Agent with Large Multimodal Models (2401.13919v3)](https://arxiv.org/html/2401.13919v3) | 2024-03-01 | v2→v3 把网页任务成功扩到有固定响应的 GAIA 与 SeeAct，留下不同评价器可见证据的边界。 重要修订，不重复评分，参照[前版](https://arxiv.org/html/2401.13919v2) | 深入完成 | 仅报告 · 特定环境的旧代理评价差额 |
| [Sequoia: Scalable, Robust, and Hardware-aware Speculative Decoding (2402.12374v2)](https://arxiv.org/html/2402.12374v2) | 2024-03-01 | v1→v2 修正 L40 CPU offload 的 Table 5 性能值；保留固定实验口径，不重算树机制。 重要修订，不重复评分，参照[前版](https://arxiv.org/html/2402.12374v1) | 深入完成 | 仅报告 · 历史测量更正，不改树验证语义 |
| [llama.cpp：Gemma 导出与 SYCL 批量路径](https://github.com/ggml-org/llama.cpp) | 2024-03-01 | 同项目两项合入见证：权重导出 dtype 操作顺序改变数值、对可分批输入放宽 SYCL GEMM 入口仍受 dtype 限制。2+2+2=6 | 深入完成 | 仅报告 · 两个具名合入支持历史转换／执行约束，不作为同一发布版本或普遍性能 |

## 4. 证据与知识整合

### [FoFo: A Benchmark to Evaluate LLMs’ Format-Following Capability](https://arxiv.org/html/2402.18667v1)

New #35，v1 §§3–4/Tables 3–4：494 个 Format-Instru 跨 10 域，GPT-4 逐题将全部格式条件视作合取；少一条即失败。两种内容评估上分数相近的 Openchat V3.2-super / WizardLM 13B v1.2，FoFo 分别得 31.22% / 63.54%。这是不同任务和判分器下的不一致排名，不是随机控制所得的统计独立、完整 schema 验证或正确事实。开放模型沿各自提示格式，温度 0.7，最多 5120 新 token；域和格式组成、LLM judge 的误判、无同题内容双评均约束外推。Ch66 已将合同、语义、任务完成和运行层信号分开。

### [Simple Linear Attention Language Models Balance the Recall-Throughput Tradeoff](https://arxiv.org/html/2402.18668v1)

New #36，v1 §§3–6/Figs.2–4。[2023 年 12 月作者预览](https://hazyresearch.stanford.edu/blog/2023-12-11-zoology2-based)已公开 Taylor 特征与短卷积，此处的当窗增量是以可变长度的局部 softmax 窗保留近期精确地址，并和 Taylor 核投影宽度做召回—状态权衡；不把旧核的首次公开重计。本稿用有损因果聚合覆盖全局历史，受控 MQAR 与 Pile recall slice 只支持特定测试。单 H100、1.3B、batch 128、生成 1024 token、无 prefill、CUDA Graph 的对照显示相对 FlashAttention-2 有吞吐收益；Fig.4 另报 batch 2 prefill 和其他长度，不能合为服务端到端速度。Ch22「线性Attention的最小读写桥梁」「Fixed-state Recall」及 Hybrid 小节已覆盖固定矩阵读写、串扰、有限宽度和近端精确／远端有损的分工。

### [FlexLLM: A System for Co-Serving Large Language Model Inference and Parameter-Efficient Finetuning](https://arxiv.org/html/2402.18789v1)

New #92，v1 §§5–7/Figs.9–11/Alg.2：dependent parallelization 与图剪枝缩小训练通信或 activation 驻留，动态 token 窗让训练进度能交给推理优先的调度器。前向为因果读写留 Q/K/V；反向从末窗向前积累跨 token K/V 梯度，token 窗不提交 optimizer；反向使用两条 CUDA stream，不等于和 inference 反向融合。§8/Fig.12 同设备总额对照 HF PEFT + S-LoRA 独立分池，Perlmutter A100 40GB 的 4/8/16 卡分别跑 OPT-13B、LLaMA-30B、LLaMA-2-70B，均值 prompt 256 / output 64，微调长度 1024、Adam，各 50/80/110 ms 推理阈值；最紧负载分池微调停止，作者方案仍能推进。Fig.16 是不同的 LLaMA-30B / 4 A100、缩放 6 分钟 Azure trace、64/32 token、50 ms 每迭代阈值和 1024-token 微调 mini-batch。持续线上尾分位和不同到达形态不由两项实验共同证明。Ch56 已在共服的 admission 和所有权之间补入「窗口能调、梯度不丢」的必要条件并独立写后核验。

### [Griffin: Mixing Gated Linear Recurrences with Local Attention for Efficient Language Models](https://arxiv.org/html/2402.19427v1)

New #355，v1 §§2–6/Figs.1–6 与附录。Hawk 以 recurrent block 替换 MQA，Griffin 交错两种块，在一组三块中用两个递归块和一块 1024 窗局部注意力；递归块还含短卷积、门控和 RG-LRU；不能将所有 gain 独立归于局部注意力。作者固定训练数据、比较内部 MQA／Hawk／Griffin 的 held-out loss 并把 Griffin 扩到 14B；Fig.6 的合成复制、induction 与预训练电话簿实验分别衡量不同召回边界。Fig.5 的 held-out books 困惑度外推不是逐字召回。外部 Llama-2 或 Mamba 对比的不同语料、词表和训练配方不证明固定的 token 优势；TPU-v3 的延迟/吞吐不是 GPU 通用结论。Ch22 已分清压缩远端、局部显式寻址与需保留完整历史的消费者。

### [ArCHer: Training Language Model Agents via Hierarchical Multi-Turn RL](https://arxiv.org/html/2402.19446v1)

New #363，v1 §§3–5/Figs.2–5/Table 1：环境 state 与完整 utterance 才是高层 transition，off-policy TD/Q 值将环境多回合奖励回传。新生成的 utterance 在 token actor 层得到终局 advantage，不替代真实环境结算。Fig.3 在 4 个互动任务对比，取 3 seeds 中位，3 项优于所列方法、简单 Detective Game 持平；Fig.5 对 Guess My City 改 replay 容量；Table 1 离线已有轨迹仍需处理分布外动作，不把 replay 等同免费或高 Q 等同因果真值。WebShop 是环境模拟器；不同基础模型的提示 baseline 不构成等预算或 OOD 成功保证。归属 [Ch31：TRAIN-RLHF](../../../../books/part-04-training-system/31-rlhf.md#tool-call-boundary-可以成为-turn-level-credit-的状态切面)的训练分级 credit，而非 Ch79 在线规划；相邻正文已分清环境状态、回合级 credit 及终答验收，这里保留特定 replay 实例，不增加一套训练消费合同。

### [DistriFusion: Distributed Parallel Inference for High-Resolution Diffusion Models](https://arxiv.org/html/2402.19481v1)

New #380，v1 §§4–6/Figs.6–9/Tables 1–2：同步首步并按配置 warmup，之后本地 patch 用新激活、远端用上个去噪步的值；把当前激活通信提交给下一步，没有在同一步重获完整同步语义。Corrected asynchronous GroupNorm 将本地一阶／二阶差分补进前一步全局统计，不保证等于精确同步。Table 2 的 8 A100、SDXL 1024²、50 步 DDIM 同为单图，sync patch 与该方法均报 0.42G 通信量，后者用时更短，说明在该设置里遮挡而非进一步削减了链路字节。Fig.6 的大分辨率实验不可直接迁移到低分辨率；速度随负载、同步段和 NVLink 变化，DPM-Solver 10 步实验不热身时有可见质量下降。精度／线上并发 Not Disclosed；单图样本与 COCO／原模型评价不等服务 SLO。Ch24 已分开同代差分、跨步旧激活、同步回退与状态年龄风险。

### [Priority Sampling of Large Language Models for Compilers](https://arxiv.org/html/2402.18734v1)

New #64，v1 §§2–4、§6/Figs.1–3/Table 1。保存完整候选前缀和未扩展 token 的局部概率，从定长优先队列选择下一分支；返回候选不重复，但排序不是完整序列联合概率，更不是原语言模型概率分布的无偏样本。50,000 个未见 LLVM IR 程序上，用实际编译后的代码大小与同一微调模型的 greedy/nucleus 等比较；前缀跳转见到更多不同 flags，但需保存队列并串行选分支。正则和分支限制改变合法候选集合，去掉几何平均权重也非无条件更好。候选数相同不等端到端模型/编译时间相同；效果不能迁移到不具确定验证器的开放生成。

### [Dual Operating Modes of In-Context Learning](https://arxiv.org/html/2402.18819v1)

New #107，v1 §§2–4/Thm.3/Fig.4/App.B.3、I。先验由不同线性任务组和任务条件输入分布混成，最优预训练器在 squared loss 下是给定示例标签的 MMSE 读出。若新任务输入分布更像错误的旧任务组，开始增加示例会使后验朝错误组集中；标签证据更足时该错向可被纠正。App.B.3 直接构造误导输入先验，支持在样本数量外单独检查示例兼容性。Toy prior、最优平方损失读出及少数 Transformer 受控观察，不认证真实 LLM 一定做字面 Bayesian 更新；GPT-4 加法实验检验另一条 biased label 的有界收益，并非自然语料里定理已复现。

### [Dr. Strategy: Model-Based Generalist Agents with Strategic Dreaming](https://arxiv.org/html/2402.18866v1)

New #128，v1 §§2–3/Figs.2、4、6/Tables 1–2。学习离散 latent landmarks，由 highway policy 在世界模型想象中走向一个 landmark；explorer 从选定位置扩展，achiever 用较近的目标训练，不把所有目标等概率配给同一条 rollout。初始 world model 仍用环境执行数据；纯想象的是三条策略的训练轨迹，不是零真实交互。与 LEXA 等比的三 seed 图中，大多数 2D/3D 导航改善，RoboKitchen 大致相当；去掉 achievement strategy 的实验同时去掉依赖它的 focused sampling，不能完全隔离两者。未测真实实体或走到丢失/错配 landmark 时的通用恢复。

### [Theoretical Foundations of Deep Selective State-Space Models](https://arxiv.org/html/2402.19047v1)

New #203，v1 §§3–6/Thms.4.1、4.5/Fig.3。对分段常数输入的连续近似，S4 门时钟是 t，近似 Mamba 的时钟由当前输入激活调制，因而同一时间间隔不必给相同衰减。对紧路径族和具体时钟坐标条件，一般 Linear CDE 的闭包可依赖门控路径的有序积分；若过渡矩阵对角，式 (10) 只依赖门控路径的端点差来构造读出，不具有一般非交换积分的自由度。随机高维定理是 N 趋于无穷在特定分布下存在合适读出，不保证定宽 Mamba 无损、语言训练可收敛或实测速度。Fig.3 只预测合成反对称签名，有限对角 Mamba 单层仍弱，串接可改善，这是比「非线性门控会记更多」更窄的结构判断。

### [Controllable Preference Optimization: Toward Controllable Multi-Objective Alignment](https://arxiv.org/html/2402.19085v1)

New #217，v1 §2/Eqs.3–7/Figs.2–4/Table 1。CPSFT 对带有多个目标标签的回答拟合；CDPO 比较时已指定维度按偏离目标扣分，未指定维度仍用原偏好效用。只采用良性偏好条件与多目标评价的分责，不把偏好提示用作降低安全约束、绕开防护或代替独立政策。作者以 Mistral-7B 等固定基座用同一收集数据与 SFT/DPO 对比，换评分目标或评分器会改变比较对象；报告的几组经验 Pareto 侧面不是理论最优或标量真实效用。多维标注、阶段训练及新条件的独立回归都计入。

### [TEncDM: Understanding the Properties of Diffusion Model in the Space of Language Model Encodings](https://arxiv.org/html/2402.19097v1)

New #222，v1 §§4–8/Tables 1–5/Figs.1–4。扩散训练对象换为 contextual encodings，另用能够读上下文的 Transformer decoder 恢复词元；分别替换编码器、读出器和 self-conditioning，不能把合成指标差异全归编码一个部件。作者在 XSum、QQP 用指定采样步数和 MBR 候选对照旧扩散基线；QQP 的结论不如 XSum 一致。固定时刻重复 self-condition 的输出幅度变化支持特定降步设置，不保证所有 sampler 同等少步，也不构成相同质量下超过强 AR 模型的系统速度证据；v1 明列高维长序列 latent 与独立分阶段训练成本。

### [GSM-Plus: A Comprehensive Benchmark for Evaluating the Robustness of LLMs as Mathematical Problem Solvers](https://arxiv.org/html/2402.19255v1)

New #284，v1 §§3–5/Tables 2–3、Fig.3。八类改变不全是保持原答案的措辞扰动；例如反求条件和信息不足改变目标读数，应按类型比较。PDR 是按种子题准确率归一的变化，ASP 衡量原题与相应变体都解对的比例，两者不能用单次原榜准确率互相代替。25 个模型比较含不同 prompt/shot 与后训练，尽量在各模型的同一协议内读原题与变体，不把跨模型差值全归 SFT 数据。来源题共享结构且变体并非独立试验，不能宣布广义数学能力或训练去污染。

### [Heavy-Tailed Class Imbalance and Why Adam Outperforms Gradient Descent on Language Models](https://arxiv.org/html/2402.19449v1)

New #364，v1 §§2–4/Figs.1、3–4/Appendix C。GPT2-Small/WikiText-103 对照中按类频由高到低整理损失；本文的线性 softmax 合成与冻结模型末层实验用 sign、归一化 GD 及 momentum 条件区别方向变化、全局步长和动量。作者理论限于特定类失衡及数据结构；附录还显示输入接近正交时即使标签重尾 GD 也可较快拟合，不是仅频率就足够。固定训练步数上的训练损失和稀频切片不等同 QA 效用、验证泛化或 AdamW 所有环境优于 SGD。

### [Functional Benchmarks for Robust Evaluation of Reasoning Performance, and the Reasoning Gap](https://arxiv.org/html/2402.19450v1)

New #365，v1 §§3–6/Figs.5–8。把可参数化 MATH 题改写成函数，产生固定 snapshots，功能准确率要求同题在原版及各指定 snapshot 都答对。v1 根据既有模型无强化提示的可答范围优先改写 2060/5000 题，不是随机全量。GPT-4 的三快照全对 541 道里还包括 239 道标为不可泛化而保留原样的题；变化题全对 302 道。静态与函数版的差额混入题型、人口选择和全对评分的严格性，不足以给「记忆／真实推理」逐题作因果诊断。对照 GSM-Plus：后者显式声明变体类型和成对正确，这里按一个参数模板、多实例交集验收。

### [Beyond Language Models: Byte Models are Digital World Simulators](https://arxiv.org/html/2402.19155v1)

New #246，v1 §§4–5.2/Tables 1–4。固定 16 bytes 一组，patch-level Transformer 编码跨组历史，byte-level Transformer 读回局部词元；输入不用 BPE/图像专用词典，不等每字节按原长度全局交互。110M、512 patches 限实验文件长约 8 KB；同一 Wikipedia 预训练比较中 GPT2-small 的 BPB 与 AG News 准确率仍更好，CIFAR-10 与 ViT 的 baseline 也有不同训练配方。统一输入便利不抵消表示、组边界与模态先验损失；不采用「通用数字世界模拟」归纳或外推硬件仿真。

### [Training Dynamics of Multi-Head Softmax Attention for In-Context Learning: Emergence, Convergence, and Optimality](https://arxiv.org/pdf/2402.19442v1)

New #361，精确 v1 PDF §§2–4/Def.3.1/Thms.3.3、4.2、4.4/Fig.1。多任务线性回归经固定基变换分解成独立任务；仅一层 softmax attention，权重初始化与任务基对齐且可同时对角化、相应奇异值足够小、上下文足够长。论文将梯度流谱变量的秩序分成 warm-up、主导任务出现及收敛；随着每项任务由一个主导头承担，低噪窗口呈现明确定向，不意味着其他头没有贡献。最优性进一步比较特定同质任务和 equiangular 权重类，而非无假设的全参数最优。Fig.1 是 3 头、3 同质合成任务，并非预训练模型头语义。此证据改变了「容量是否自动导致分工」的假设核验，不可推广到任意优化器/数据/多层模型。

### [Differential Diffusion: Giving Each Pixel Its Strength (2306.00950v2)](https://arxiv.org/html/2306.00950v2)

Replacement #478：v1 已有 pixel strength 改写的机制；v2 §§5.2–5.4、附录新增 CAM/DAM 与耗时显存和用户研究，把空间变化是否同向与实际差值读数分开。CAM 的 Pearson 对整体线性缩放不敏感，不能证明绝对编辑强度被严格遵循；DAM 的拟合也依赖所定义感知映射。模型执行扩展、同样本对照和用户子集不是任意编辑质量承诺；未把首版机制重列新贡献。

### [Towards Green AI in Fine-tuning Large Language Models via Adaptive Backpropagation (2309.13192v2)](https://arxiv.org/html/2309.13192v2)

Replacement #521：v1 已有依赖感知的 tensor subset 选择。v2 App.A.1/A.2 Tables 6–7 把重要度估计的显存和 FLOP 网格/DP 搜索时间分开；粗分辨率可能改变选择/质量。App.A.5/6 检查更新频率与动态选择，不保证静态数据上始终需要重选；§4 的 OPT 6.7B 部分对照 OOM，不能当成功完成的可比对照。仅采用测量成本边界，不外推系统节能。

### [OPERA: Alleviating Hallucination in Multi-Modal Large Language Models via Over-Trust Penalty and Retrospection-Allocation (2311.17911v2)](https://arxiv.org/html/2311.17911v2)

Replacement #568：v1 已有基于关注聚合的候选惩罚和回看，v2 §4.2–4.4/Tables 5–8 补 1,000 个 MSCOCO 图像的 LLaVA-1.5-7B 文字 PPL、GPT-4 形式评分，以及 MME/MMBench 与参数/组件对照。GPT-2 PPL 与 GPT-4 语法评分不测图像真值；降低 CHAIR 等也不保证内容完整、等延迟或防护完备。只收本次评估证据，不重计旧机制。

### [WebVoyager: Building an End-to-End Web Agent with Large Multimodal Models (2401.13919v3)](https://arxiv.org/html/2401.13919v3)

Replacement #599：v3 §§5.1–5.4/Fig.5，增加 90 条 GAIA Level 1/2 网页任务和 50 条 SeeAct 相应线上任务；原 643 项的人工评价与截图判分协议不是新增。300 项标注子集比较评估者可见截图量，κ 为观察一致性而不是外部真实操作成功证书。网站变更、是否提供正确响应及起始页都改变任务；不合并成证明任意网站可自主操作，也不把输入画面、prompt 与模型差异混成纯视觉收益。

### [Sequoia: Scalable, Robust, and Hardware-aware Speculative Decoding (2402.12374v2)](https://arxiv.org/html/2402.12374v2)

Replacement #629，§4.1/Table 5 和 App.D Table 7 两版本逐项比。表 5 的 70B 目标模型配 Llama2-7B 草稿，单 L40 offload，128 输入／128 生成，作者以 100 条 offload 样本作评价，v2 下调原来最高倍数而非新换树目标。A100 on-chip 属另一表、模型与成本位置，不能用该 v2 的更正数回填 v1 文本或跨负载外推；只采在明确历史配置内存在的勘误，不援引未完整复算的通用速度。

### [llama.cpp：Gemma 导出与 SYCL 批量路径](https://github.com/ggml-org/llama.cpp)

[Gemma #5810](https://github.com/ggml-org/llama.cpp/pull/5810)主干合入 [e743386](https://github.com/ggml-org/llama.cpp/commit/e7433867288d2f142cffe596f3751bda5d7ee2c7)，时间 03-01 14:08:08Z／北京时间 22:08:08。补丁移动 `norm.weight` 的 +1 到不受支持 dtype（含 BF16）转换为 FP32 之后，避免低精度加法先舍入再宽化；最终 F16 也不能恢复已丢的位。作者在 Gemma 2B 的部分 Attention Norm、FFN Norm 权重切片和其 GGUF→ONNX Runtime 对照观察到修复；这不是全部 GGUF/模型/token logits 的等价证明，也没有性能试验。只作特定历史导出实现的精度反证。

[SYCL #5591](https://github.com/ggml-org/llama.cpp/pull/5591)主干合入 [38d1521](https://github.com/ggml-org/llama.cpp/commit/38d152160898b0173ffe4dc7df5daadcbd2eceb0)，时间 03-01 07:36:47Z／北京时间 15:36:47；在 02-19 打开的提案不重作当日首披露。该补丁允许在非 split、全张量已在设备、启用 XMX、首操作数 FP16 且无转置的分支移除第二操作数必须 FP32 的入口限制。实际可用仍受内层类型/形状 guard 约束；必要时转 FP16，批量 GEMM 写临时 FP16 结果再转 FP32，历史 oneMKL 组合尚不能恢复非默认精度路径。PR 仅声称提高测试通过数量和避免误用单 GEMM，不给匹配硬件/负载的端到端速度或全模型数值等价。

## 5. 缺口与下一步

- 本窗终态保留项不用于正面证据、Books 或无遗漏断言：Google Research／DeepMind、Meta／FAIR、Kimi、智谱、ERNIE、MiniMax 的[具名历史目录缺口](../_sources/daily-20240302/DISCOVERY.md#机构入口与续跑位置)，及 Seed API 返回差额。已恢复的具名原稿或公开工件仅支持自己的身份及证据角色，不拿它填目录余量。恢复时要求目标日一方完整索引、带当期公开依据的作者正文或官方发布历史，按机构入口只重开这一日，不把未知当作零。
- 用户暂停：Hunyuan 与不可分材料，以及 OpenReview 指定身份和其等价入口，未访问、未采用；只在用户明确解除同范围后定点重开。新材料不会改变已入候选日。

## 6. 复核

复核者：`root`（未撰写本报告的独立复核角色）
结论：通过

核对 14 个每日来源和编辑中实际触发；归并后的 22 个 arXiv ID 全部位于 03-01 公告原榜，另验 llama.cpp 两项主线合入时间和补丁，合计 23 个家族。逐项复查入选理由、精确版本证据和 Books 处置；核版本增量时只定位本次改动，例如 Sequoia 同一 offload 表内的勘误，而不重新审读旧方法。抽检综述／任务局部比较／普通版本增量等关闭理由，区分 Panda70M 的数据规模与训练数据控制、HallusionBench 模型行增加与评价合同变化；不无差别重读排除正文。审核中将 llama.cpp 的同家族合入聚合，ArCHer 的训练处置与运行时规划分开，并重读 Ch56 写入位置与 FlexLLM v1 §§6–8。在独立实际写后检查中，确认短 token 窗仍保存跨窗梯度，不将作者回放当生产尾延迟承诺。V3 结构校验通过，外部保留不计作完整历史覆盖，未复现论文或项目实验。
