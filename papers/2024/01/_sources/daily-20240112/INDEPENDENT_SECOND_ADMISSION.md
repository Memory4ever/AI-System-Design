# 2024-01-12 Daily：续批独立准入

复核者：本对话主协调者，非 01-12 作者。只判北京 2024-01-11 的新增家族和受影响证据。对读[同期 CS 原榜](https://web.archive.org/web/20240111050325id_/https://arxiv.org/list/cs/new)、确版、公开项目及实际差分。以下准入不替作者正式 §4、Books 采用或整日通过。

| 对象 | 独立准入与限制 |
| --- | --- |
| R281 [LaMP v2](https://arxiv.org/html/2304.11406v2) → [v3](https://arxiv.org/html/2304.11406v3) | 重要修订，核旧 LaMP-2 新闻分类改为电影标签、表 1/2 及 IPA/FiD 的加入。FiD/IPA 的 U 标签 .642/.556 与 T 引用 .698/.714 方向不同；不比较已经换任务的数字或移日，不能用更多检索项/编码替等预算对照。 |
| R368 [KwaiAgents v2](https://arxiv.org/html/2312.04889v2) → [v3](https://arxiv.org/html/2312.04889v3) | 重要修订。表 3 的三项 overall 与模型增量的分母误读确实存在：v3 Qwen-MAT 39.85 对 GPT-3.5 25.63 为 14.22 个百分点，不能混 v2 各自 base；不猜重算原因，不作在线任务或工具成功的扩张。 |
| R400 [ChartAssistant v1](https://arxiv.org/html/2401.02384v1) → [v2](https://arxiv.org/html/2401.02384v2) | 重要修订。表 4 Pew/OpenCQA 属 Ours-D，两项 BLEU 降低；ChartQA Human 58.2→60.0 属 Ours-S。用 v2 而非后来 v3 的更正说明或数值，不证明算法被替换。 |
| R348 [GLA](https://arxiv.org/html/2310.08106v2)、R402 [XUAT-Copilot](https://arxiv.org/html/2401.02705v2) | 具名排除。GLA 的小幅文字修订未动核到的表与机制；XUAT 的 Complete@1/Pass@1 在 v1 正文已经分开，v2 前置措辞并无新对照。只核受影响公开材料，不扩展测试操作。 |
| [DeepSeekMoE 16B 制品](https://github.com/deepseek-ai/DeepSeek-MoE) | 入，2+2+2=6。01-11 官方公告与随后公开访问证据指向 Base/Chat 16B；HF 先前提交不是当时外部可取证，论文事件在 01-12。只收当时公开共享/路由专家的配置身份、制品与论文独立时点；不把更大模型或吞吐算入。 |
| [千帆 01-11 控制面](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj#2024%E5%B9%B41%E6%9C%88) | 入，2+1+2=5。已查当日历史变更的评估人工/自动分责、优化任务创建和详情、三种打分接口；这只证产品接口及调用人能设置的区别。SDK 01-24、`tool_choice` 01-12 不同窗；不能逆推出算法或兼容线上已验证。 |
| [Qwen 兼容服务差分](https://github.com/QwenLM/Qwen/commit/ab109ced9fe05781f5bbd2c3b41500bc58c17eba) | 入，2+2+2=6，限静态接口纠错。实际差分中请求 `top_k` 和续写分支重新传入当前 system；重新核各 API 模式，不能把可解析字段当全部路径都执行，也不加入模型能力或其它变更。ChatGLM3 #727 仅客户端示例字段，排除。 |
| [llama.cpp #4860](https://github.com/ggml-org/llama.cpp/pull/4860) | 入，2+2+2=6，限历史实现的 listener 与模型加载两种 ready。检查终态 200/500、准备中 503 及无槽/容量不是探针证明。上游 #679 CUDA 同步是窗外既有修复，llama.cpp 当窗搬运只记迁移边界，不独立重计。 |
| [ggml #693](https://github.com/ggml-org/ggml/pull/693) 与 [llama.cpp 移植](https://github.com/ggml-org/llama.cpp/commit/f85a973aa139ae6f37e8b8e1966f1d278b5e0372) | 入，2+2+2=6，一个当窗工程事件。确版删两个公开符号而非所有 alias，普通 cont 走原非 view 分支，梯度标记仍判已有 grad；不推除拷贝、整个 ABI 或所有迁移成本。 |
| N8 [DiffSHEG v1](https://arxiv.org/html/2401.04747v1#S4.T1) | 入，2+1+2=5。普通音频条件虚拟动作，分表达/动作之间条件方向与窗口拼接，即两种约束；读表 1 的单库评价和扩展 baseline，分离串接、对齐和端到端预算。只报告合成表示，不采真实控制。 |
| N57 [ANGO v1](https://arxiv.org/html/2401.04898v1#S5.T2) | 入，2+1+2=5。逐 keypoint 和问题层汇总不同；难度分层 Level 2 只有 2、Level 7 有 236，GPT-4 Level 7 高于人群而总体更低。限该标注人群/权重，不把命中当每题理解或全模型排序。 |
| N123 [xIoD v1](https://arxiv.org/html/2401.05072v1#S6.T3) | 入，2+1+2=5。语境词义说明与草稿/模型选优不同；表 3 两语言方向、E/I 的 no-Draft/no-IQC 降幅不能混；针对挑战集，COMET/QE 不等全体人评或同成本胜出。 |
| N161 [Divide and Conquer v1](https://arxiv.org/html/2401.05190v1#S3.T6) | 入，2+1+2=5。先按多采样置信分层、再缩小答案集合，与外部递归不是同机制。核表 2 的全部分组和表 6 的难题子集，w Prior / w/o Prior、选项数量变更不是同公平随机基线；不向通用推理或成本比例外推。 |
| N185 [PIXART-δ v1](https://arxiv.org/html/2401.05252v1#S3) | 入，2+2+2=6，限定本窗可控组合与独立控制接口。已有 2023 LCM 不能重报；Table 1 不同 batch/训练配置、Table 2 的少步与控制质量分开；合入的控制分支与当窗论文是一个家族。 |
| N194 [Strange Dataset v1](https://arxiv.org/html/2401.05300v1#S5.T4) | 入，2+1+2=5。成对最小语言差异、验证与生成任务、非自指解除的一般性需实核；Table 4 各规模和 prompt 的区间有交错与反向。不能写模型没有理解或因果普适。 |
| N199 [Print Debugging v1](https://arxiv.org/html/2401.05319v1#S4.T1) | 入，2+1+2=5，仅公开良性算法题聚合及把执行观察同自解释分开。GPT-4 一次示例的 Medium 25.6/41.0，而 Hard 多个方案同 5.0；不能泛化到任意代码。只读评价、预算和准确率，不采用复现命令、目标漏洞或攻击操作。 |
| C233 [ANIM-400K v1](https://arxiv.org/html/2401.05314v1#S2.T2) | 入，2+1+2=5，仅不同语言轨同步约束、片段边界和有/无足够比较基准的证据。原榜 Cross、主类截止、DOI 同窗相容，不代表 eess.AS 整栏；版权和可见不等可训练，只报告对齐与评价规格，不使用原语音或人物生成。 |

需继续作者证据：本表 3 重要修订、5 机构/工程家族、7 New、1 Cross，共 16 条；两篇文字修订、#727 及 #679 同机制迁移不新增家族。普通排除按来源、主题和理由抽检，作者不得把本表计为完成证据。
