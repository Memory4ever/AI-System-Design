# Daily Research — 2025-07-19

**规范：** V3
**窗口：** 2025-07-18 ～ 2025-07-18
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-11-23T11:43:19+08:00

## 1. 结论

官方 7/18 CS 通告：391 New、56 Cross、267 Replacement，714 个不同 ID。16 个候选家族均完成必要审阅（7 标准、9 定点深入）与独立复核。Books 三处实际整合，全部通过独立写后；五项已有覆盖，八项仅报告。启动要把排队和已配 GPU 后空等分开；可学习 byte 分段的软阈值不是运行保证；离线监督回报代理不等价在线 RL。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [官方直播](../_sources/daily-20250719/openai-agent-official-live.html)、[7/17 17:18 UTC 发布原件](../_sources/daily-20250719/openai-agent-launch-20250717t171806.html)、[18:20 UTC system card 入口原件](../_sources/daily-20250719/openai-agent-card-20250717t182019.html)同一发布族，落 7/18 BJT；[Research 档](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2025/07/_sources/daily-20250719/openai-research-20250717.html)限可见条目 | 已检查 | 签公开发布与所列防护内容，不签所有历史文章或未公开实现 |
| SRC-ANTHROPIC | [7/20 Research 历史原页](../_sources/daily-20250719/anthropic-research-20250720.html)可见出版记录到 6/27 等；目标日官网定点补查未见具名技术原文 | 已检查 | 仅 Research 归档可见记录及日期定点检索 |
| SRC-GOOGLE-AI | [Google Research 7 月博客](../_sources/daily-20250719/google-research-july.html) 7/22 → 7/17；[DeepMind 7/25 出版原件](../_sources/daily-20250719/deepmind-publications-20250725.html)可见日期 8/1 → 7/16；Google Research [学术归档首屏](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2025/07/_sources/daily-20250719/google-research-pubs-20250717.html)仅给年与首 15 项 | 受阻 | 学术页缺目标日排序或具名首公开原件；Blog 与 DeepMind 所见范围不代替该缺口 |
| SRC-META-AI | [7/19 Meta AI Blog 存档](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2025/07/_sources/daily-20250719/meta-blog-20250719.html)；[7/21 FAIR 原页](../_sources/daily-20250719/meta-fair-20250721.html)可见 featured 项；[官方索引 p5](../_sources/daily-20250719/meta-index-p5.html) 7/21 合作消息 → 6/27 技术帖 | 已检查 | 限实际 FAIR 首屏和跨窗 Blog 索引，不签全部 FAIR 出版历史 |
| SRC-QWEN | [官方博客 p2](../_sources/daily-20250719/qwen-blog-p2.html) 7/22 → 6/27，窗口内无日期条目 | 已检查 | 限博客所见段，不替 GitHub 全仓 |
| SRC-DEEPSEEK | [官方 API 更新目录](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2025/07/_sources/daily-20250719/deepseek-api-updates.html) 8/21 → 5/28；[7/19 官方主页原件](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2025/07/_sources/daily-20250719/deepseek-home-20250719.html)可见 R1 更新横幅和具名 Research 导航 | 已检查 | 只签 API 可见序列及历史首页；横幅不另立首发，也不替未列研究正文 |
| SRC-MOONSHOT | [Kimi Platform Blog](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2025/07/_sources/daily-20250719/moonshot-blog.html) 8/1 → 7/17 → 7/11；[K2 作者历史](../_sources/daily-20250719/k2-model-history.json)与 [模板](../_sources/daily-20250719/k2-6a1f5e6-commit.html) / [卡说明](../_sources/daily-20250719/k2-4f23950-commit.html)实际 diff | 已检查 | 具名实质修订 1 家族，不签全 GitHub 或运行稳定性 |
| SRC-TENCENT-HUNYUAN | 用户暂停，未发送任何请求或访问替代入口 | 受阻 | 仅明确恢复授权后重开 |
| SRC-ZAI | [官方 Research](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2025/07/_sources/daily-20250719/zai-research.html)及[发布说明](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2025/07/_sources/daily-20250719/zai-release-notes.html)已取回；[目标日存档查询](../_sources/daily-20250719/zai-research-availability.json)最近是 2026-06-28 | 受阻 | 缺 2025-07-18 附近的可读 Research 列表或具名当日原文；不以现代首屏签零 |
| SRC-BYTEDANCE-SEED | 正常英文 Blog [p0](../_sources/daily-20250719/seed-blog-p0.json) 15 条显示，含 7/22→7/15；[p20](../_sources/daily-20250719/seed-blog-p20.json) 18 条从 7/14 起；具名 [BootSeer](../_sources/daily-20250719/12619v1.html) 复用官方公告身份 | 受阻 | [论文目录响应](../_sources/daily-20250719/seed-pubs-p0.json)只有总数/游标无条目，缺带日论文清单；Blog 不替代论文目录 |
| SRC-BAIDU-ERNIE | [中文研究实际日期列表](../_sources/daily-20250719/ernie-research.html)从 8/14 到 6/30 | 已检查 | 限官网研究列表可见段 |
| SRC-XIAOMI-MIMO | [官方 Paper / Blog](../_sources/daily-20250719/mimo-research.html)可见 MiMo-Audio 9/19 → MiMo-VL 6/4 | 已检查 | 限所列日期化官网作品，不由域首页推仓库事件 |
| SRC-MINIMAX | [英文 Research](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2025/07/_sources/daily-20250719/minimax-research.html)、[中文技术](https://github.com/Memory4ever/AI-System-Design/blob/c0bcfe3aeecd8f02fdedf38fc9a9285d8b3cc5c3/papers/2025/07/_sources/daily-20250719/minimax-zh-tech.html)、[Agent Tech](../_sources/daily-20250719/minimax-agent-tech.html)的现代可见页，及[近邻 M1 活动原件](https://www.minimax.io/news/minimax-m1-technical-seminar-2) 7/14 | 受阻 | 缺 7/18 前后正式技术历史序列；单个 7/14 原件和较晚博客不是负面证明 |
| SRC-ARXIV | [7/18 官方 CS 公告存档](../_sources/daily-20250719/arxiv-cs-20250718-official.html)解析头尾、按主题和重要事件筛选；精确批次在[交接](../_sources/daily-20250719/HANDOFF_AUTHOR_20261123.md) | 已检查 | 只签可读 CS 公告和有界主题/版本路由；不是所有分类全文覆盖，不启用 Catchup |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [BootSeer](https://arxiv.org/html/2507.12619v1) | 2025-07-18 | 以真实训练启动拆分镜像、依赖与恢复开销；2 + 2 + 2 = 6 | 深入完成 | 整合：`PLATFORM-TRAINING-OPERATOR` [Ch60 启动分账](../../../../books/part-06-ai-infrastructure/60-training-operator.md#L84)，独立写后通过 |
| [Mono-InternVL-1.5](https://arxiv.org/html/2507.12566v1) | 2025-07-18 | 在旧单体路线之上增加视觉 Q/K/V 专家、EViP++ 与融合执行；2 + 2 + 2 = 6 | 标准完成 | 仅报告：1.5 的局部实现与条件对照不改变模态专家及执行分账 |
| [FLEXITOKENS](https://arxiv.org/pdf/2507.12720v1) | 2025-07-18 | 以分段率单侧约束替代固定目标，让 byte 分段在新分布中可适配；2 + 1 + 2 = 5 | 深入完成 | 整合：`MODEL-TOKENIZER` [Ch11 单侧分段阈值](../../../../books/part-02-model/11-tokenizer.md#L520)，独立写后通过 |
| [Supervised Fine Tuning on Curated Data is Reinforcement Learning (and can be improved)](https://arxiv.org/html/2507.12856v1) | 2025-07-18 | 用加权监督目标构造可局部收紧的稀疏奖励下界，不等价 RL；3 + 1 + 2 = 6 | 深入完成 | 整合：`TRAIN-SFT` [Ch29 离线回报代理](../../../../books/part-04-training-system/29-sft.md#L217)，独立写后通过 |
| [DMQ](https://arxiv.org/html/2507.12933v1) | 2025-07-18 | 按去噪步和通道区分低位误差；2 + 1 + 2 = 5 | 标准完成 | 仅报告：特定模型的按步代理与异常层对照，不改通用校准或部署处置 |
| [VisionThink](https://arxiv.org/html/2507.13348v1) | 2025-07-18 | 低分辨率先读，按样本要求重新获取高分辨率；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION` [Ch23 触发高分辨率回读与双轮计费](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#L438)；学习式触发的局部对照留报告 |
| [MindJourney](https://arxiv.org/html/2507.12508v1) | 2025-07-18 | 由世界模型提供假设视角以辅助空间推理；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`MULTIMODAL-WORLD-MODELS` [Ch25 预测供候选排序](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md#L1211)，[生成视图不是观测](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md#L455)；静态问答留报告 |
| [Benchmarking Deception Probes via Black-to-White Performance Boosts](https://arxiv.org/html/2507.12691v1#S6) | 2025-07-18 | 在同一合成及受控标签人口上测额外内部读数增加多少监测价值；2 + 1 + 2 = 5 | 深入完成 | 仅报告：固定标签人口的聚合增量与反退，不改上线监测门限 |
| [ChatGPT agent](https://openai.com/index/introducing-chatgpt-agent/) | 2025-07-18 | 同一代理横跨资料、浏览、终端，多工具下分开读取、接管、确认与终端网络约束；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`PLATFORM-SECURITY` [Ch72 授权沿委托链收窄](../../../../books/part-06-ai-infrastructure/72-security.md#L3923)和[凭据及网络边界](../../../../books/part-06-ai-infrastructure/72-security.md#L3935)；历史发布不另写机制 |
| [Kimi K2 Instruct 工具模板修订](https://huggingface.co/moonshotai/Kimi-K2-Instruct/commit/6a1f5e6be5b1ddfd220836faed223dd70fbc091e) | 2025-07-18 | 重要修订：保留上游调用 ID 与已序列化字符串的身份，改变多轮消费者兼容性；不重复评分 | 深入完成 | 仅报告：固定版本的静态兼容性变化，不替代通用工具合同或运行回归 |
| [Scaling Up RL：ProRL 同核补充消融](https://arxiv.org/html/2507.12507v1) | 2025-07-18 | 重要修订：新 arXiv ID 的同家族补充实验，比较两个阶段的 rollout 温度反侧；不重复评分 | 深入完成 | 已有覆盖：`TRAIN-GRPO` [Ch33 rollout 的两个时间尺度](../../../../books/part-04-training-system/33-grpo.md#L191)；两 checkpoint 对照不新增控制量 |
| [ThinkLogit](https://arxiv.org/html/2507.12759v1) | 2025-07-18 | 同词表下用小模型的适配前后 logit 差值干预大模型解码，区分指导与单纯加长；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MODEL-SAMPLING` [Ch20 双小模型 logit 差与执行成本](../../../../books/part-02-model/20-sampling.md#L408)；加长对照留报告 |
| [VAR-MATH](https://arxiv.org/html/2507.12885v1) | 2025-07-18 | 原题、逐实例平均与同模板全对分开，定位变体一致性缺口；3 + 1 + 2 = 6 | 深入完成 | 仅报告：当前模板族的严格与宽松分母，不把分数差作为污染判据或替换评估协议 |
| [Training Transformers with Enforced Lipschitz Constants](https://arxiv.org/pdf/2507.13338v1) | 2025-07-18 | 全训练过程强制范数约束，并给出小证书与接近原质量不能兼得的尺度反例；2 + 2 + 2 = 6 | 标准完成 | 仅报告：145M 单配置的证书与预算反例，不用于推广稳定训练策略 |
| [AutoSteer](https://arxiv.org/html/2507.13255v1) | 2025-07-18 | 冻结基座上的风险探针与条件拒绝；分开视觉人口的探针退化和普通任务分数；2 + 1 + 2 = 5 | 深入完成 | 仅报告：纯图像切片的固定臂反侧，不改既有条件防御或部署边界 |
| [The Generative Energy Arena](https://arxiv.org/pdf/2507.13302v1) | 2025-07-18 | 说明资源标签可改变偏好测量，并暴露定向二次询问与总体胜率不能混报；2 + 1 + 2 = 5 | 标准完成 | 仅报告：定向追问的条件分母与平局规则，不支持能耗排序或路由决策 |

## 4. 证据与知识整合

### [BootSeer](https://arxiv.org/html/2507.12619v1)

v1 §3.1–3.3 的生产 trace 中，排队和分配有用户等待但尚未占用 GPU；真实占用空等的是镜像、环境、模型初始化，作业进度还受最慢节点的同步门限。§4.2–4.4 把上次同镜像的热块记录、任务环境制品复用和 HDFS checkpoint 并行读取分开，不改 checkpoint 恢复正确性。§5.1–5.3 的 16–128 H800、413 GB checkpoint、28.62 GB 镜像的 8 层 MoE 启动实验，回合前清本机镜像缓存，三次平均，排除排队和资源分配；与已有 lazy load 的平台相比，Fig. 12 所测启动约减半，不是训练 step 或全流程提速。热块记录、后台冷块流量、环境缓存失配及 HDFS 辅助容器开销仍要计。

只把这项计量边界写入 [Ch60 gang admission 相邻正文](../../../../books/part-06-ai-infrastructure/60-training-operator.md#L84)，不搬实验倍率；主会话独立写后已通过。

### [Mono-InternVL-1.5](https://arxiv.org/html/2507.12566v1)

只取 1.5 差额。v1 §III–IV 区分旧单体视觉 FFN 专家/EViP 与新增视觉 Q/K/V 投影；视觉和文本走不同投影但保留同一 attention 计算。EViP++ 重组阶段和数据，Table I 的 1.1B→0.5B 是数据规模，不是隔离了注意力专家后的算力下降。Table XIII 的 A100、LMDeploy PyTorch、并发 16、固定输出 120、输入 2,048 tokens：modular 0.453 s，旧 Mono 和未融合的 1.5 均 0.151 s，融合 1.5 为 0.139 s；69.3% 是相对 modular 的组合差，不是 kernel 单独收益。同表 4,096 tokens 时未融合 1.5（0.810 s）还慢于旧 Mono（0.795 s）。不把这一工作负载的 TTFT 转成普遍吞吐或训练收益。

### [FLEXITOKENS](https://arxiv.org/pdf/2507.12720v1)

v1 §2 式 (2)–(3) 的 `max(r - β, 0)` 只在实际段率 `r = k/N` 高于 `β` 时非零；`β` 是对过细切分的软阈值，不是段率下界或运行期硬上限。一套共享边界预测器用并行语料估计的语言阈值训练，不等每语言独立 tokenizer 或无语言数据依赖。§4/Fig. 2–3 分看 bit/byte 和同一 FLORES 文本的模型分段数；Table 3 的 3× 设定下，XNLI Urdu（训练未见）`λ3` 为 57.33，BPE 为 54.11，但同配置在 SIB-200 均值 74.35，低于 BPE 的 75.65。少分段只降低中间主干的部分长度，原始字节、边界计算、适配和解码仍付费；不由分段数推 API 计费、同质量或实际墙钟。[Ch11 实际正文](../../../../books/part-02-model/11-tokenizer.md#L520) 仅采用软阈值方向、共享预测器和局部反侧，修正版待独立写后。

### [Supervised Fine Tuning on Curated Data is Reinforcement Learning (and can be improved)](https://arxiv.org/html/2507.12856v1)

v1 §3.1–3.3/Eqs. 3–10：目标轨迹须在行为分布的支持内；对有正权重的奖励轨迹把重要性比率换成对数下界，二元奖励时等价于在成功样本上优化似然的方向，而不是两个目标数值相等。条件化成功集会去掉成功概率这一固定因子，作者还省略与 `θ` 无关项，不能拿有限样本未加回常数的数值充当期望回报。辅助分布 `q` 接近当前策略可局部减小下界差，但离行为分布越远权重估计越困难。§4.1/Table 1 同一 1K 数据的 iw-SFT 在 AIME24 为 66.7，s1.1 无预算强制为 56.7；MATH500 的 94.8 低于 s1.1 启用预算强制的 95.4，不混为同生成成本。实验以起点模型近似数据生成者且平滑/裁剪权重；旧轨迹生成、筛选、额外似然计算仍付费，不签在线 RL 等价、有限样本无偏或普遍更紧。

[Ch29 实际正文](../../../../books/part-04-training-system/29-sft.md#L217)只补离线支持、代理目标及近似开销，保留其上方的精确条件分布与策略改善两段；主会话独立写后已通过。

### [DMQ](https://arxiv.org/html/2507.12933v1)

v1 §4/Fig. 4 的早去噪步可有较小当步误差却在后续传播；校准对各层通道作等价缩放，并依各步累计损失调权，不是统一把早步位宽提高。§5.2 的 LDM-4 / FFHQ / W4A8，Table 6 的 uniform/linear/adaptive FID 为 33.46/36.58/31.83；Table 7 把幂次缩放加在所有层不如只加在异常 skip 连接层（同投票策略 31.91 vs 30.37）。校准搜索、缩放/时间嵌入和真实执行仍要计；附录 Fig. 8 有 GPU 上融合 W4A8 GEMM 对 PyTorch FP32 的局部切片，5.17× 不是整条采样链，也不外推到 W4A6 或其他模型。

### [VisionThink](https://arxiv.org/html/2507.13348v1)

v1 §3.1–3.4/Fig. 2：先喂低分辨率图，模型可输出请求信号，引出原分辨率的后续轮；优化目标同时含答对和请求代价。Table 2 的 Qwen2.5-VL-7B-Instruct 固定低分辨率、全分辨率和动态策略的 OCRBench 分别为 68.8/81.5/80.8，普通 RealWorldQA 为 68.8/68.6/67.1；动态策略跨榜平均约保留 51.3% 视觉 token，Fig. 5 的请求率是不同数据集各自的观测，不能当每项都减半或每次请求都正确。KL/判分及分辨率配对影响训练；实际执行还需计首轮、再编码和附加文本/上下文，原对照不给完整请求时延。不能把它读成无损通用剪枝。

### [MindJourney](https://arxiv.org/html/2507.12508v1)

v1 §3.2 分开「值得继续探索」和「对本题有帮助」的打分，后者进入最终问答的生成视角缓冲；不把其中帧当实拍。§4.2/Table 1 是 150 个真实来源图像的静态 SAT-Real 问答，GPT-4.1 均值从 67.3 到 SWM 组合 82.6，但 InternVL3 的视角转换 `Pers` 列从 45.4 降到 42.4。无生成视图基线不支付同样的生成/搜索费，o1 组合还使用另一模型做搜索；§4.3/Fig. 4 的真实图切片深搜反退，而近训练分布的合成切片仍可受益。保留渲染、打分、上下文预算及漂移；不承认等预算归因、遮挡事实或真实动作可靠性。

### [Benchmarking Deception Probes via Black-to-White Performance Boosts](https://arxiv.org/html/2507.12691v1#S6)

仅核 v1 §6/Table 3/Fig. 1 的防御测量。固定论文给定的五组标签、在同一监测模型的黑盒反事实下看内部读数增量；同一 Sonnet-3.5 用外部观测的平均 AUROC 为 0.879，增加 Pairs 探针后的推理为 0.925，但一组分布偏移切片为 0.899→0.776。Fig. 1 是按各数据集 1,000 次重采样的 95% 区间，不能视为线上各部署人群区间；ROC 排名也不能替代部署低误报点、真实流量基率及成本。报告只采有限聚合增量与反退，不记录样例构造、规避或复现，不以内部可见性批准安全。

### [ChatGPT agent](https://openai.com/index/introducing-chatgpt-agent/)

[作者直播](../_sources/daily-20250719/openai-agent-official-live.html) `startTimestamp=2025-07-17T16:53:51Z` 为 7/18 00:53:51 BJT；[发布页](../_sources/daily-20250719/openai-agent-launch-20250717t171806.html)和[卡入口](../_sources/daily-20250719/openai-agent-card-20250717t182019.html)当窗已各自可读。归属公开发布事件，不把任何快照时间当正文独立首发的精确分钟。相对旧 Operator 的网页交互，发布文和[官方卡 Product-Specific Risk Mitigations](https://deploymentsafety.openai.com/chatgpt-agent)说明同一任务可跨浏览、连接器与有限联网终端；人工接管保护输入、结果性操作前确认、部分任务主动监督、限制终端网络。接管输入可见性不同于会话持续授权；网页与连接器可读数据也不是对行动授权。这些是新增组合下的防御分责，不核攻击案例、不把厂商声明当隔离证明，不迁到当前产品。

### [Kimi K2 Instruct 工具模板修订](https://huggingface.co/moonshotai/Kimi-K2-Instruct/commit/6a1f5e6be5b1ddfd220836faed223dd70fbc091e)

[作者提交](../_sources/daily-20250719/k2-6a1f5e6-commit.html) `2025-07-18T06:28:42Z` 的 `tokenizer_config.json` 实际 diff：由模板重造序号改为读取上游调用 ID；参数若已是字符串则不再额外 JSON 序列化，结构化值仍用 JSON；同提交更换默认系统文案。随后[卡变更](../_sources/daily-20250719/k2-4f23950-commit.html) `07:24:53Z` 仅补说明，标题中的 `2027.7.18` 与原提交时间不符，不作为事件时钟。只签 checkpoint 的静态协议变化：调用端和结果端须在相同版本与 ID 契约下交接；未运行多后端回归，不签安全转义、任意输入的可靠性或新权重。7/11 首发与 7/15 修订仍各在原日。

### [Scaling Up RL：ProRL 同核补充消融](https://arxiv.org/html/2507.12507v1)

榜单列为 New，但该论文指向与[五月 ProRL v1](https://arxiv.org/html/2505.24864v1)相同的 Nemotron-Research-Reasoning-Qwen-1.5B。旧文已公开 RL 延长、KL、解耦裁剪、动态采样与参考模型/优化器重置；今日不重报为新训练机制。实际差额在 §5.1/Fig. 4 的 Run 1 与尚未扩上下文的 Run 7 两个阶段切片：较高温度早期已减少验证反退，较晚阶段也比低温对照稳定。旧文 §2 有高温策略及只延缓熵下降的关联说明，没有该两阶段比较。只记同家族补充实验证据；不得由其推出通用温度、等 rollout 总成本或唯一因果。

### [ThinkLogit](https://arxiv.org/html/2507.12759v1)

v1 §3 在共享词表的目标 logits 中加入小推理模型相对小基座的差，同一已生成前缀同时供应三者。指导前置不足会重复，原文延后启用。§4.3/Table 2 的 Qwen2.5-32B，AIME2025 基线 8.3、单纯预算强制 7.1、ThinkLogit 19.2（pass@1）；平均输出分别 1,103、8,003、5,977 tokens。加长不是充分解释，但也不是严格相等 FLOPs 对照。两小模型的额外前向、缓存驻留、延长生成都计入；DPO 版还付样本/偏好训练费用。只保部署时可改变解码分布的对照，不宣称无额外算力或跨词表成立。

### [VAR-MATH](https://arxiv.org/html/2507.12885v1)

v1 §3/Fig. 2 将固定常数改成受可行域约束的参数，并对照模板解；同一题最多五个变体，严格指标只给全部答对的模板记分。§4.3.1/Table 5–6 用逐实例平均隔离「多次都对」比「一次答对」更难的口径差。Qwen2.5-Math-7B-Oat-Zero 在 AIME24 原题 34.0，变体逐实例均值仍只有 22.4；即便放宽分母仍有差距，却不能识别污染、断言变体完全同难度或把模板关联样本当独立题。保留模板审校、可行域、未参数化特例与多次生成预算；7/15 新题复测是不同家族，不挪旧日。

### [Training Transformers with Enforced Lipschitz Constants](https://arxiv.org/pdf/2507.13338v1)

v1 §4.1–4.4 先传播各层 activation 范数上界，再把残差和重缩放 attention 的上界组成整网证书；每步约束权重，不是只检测初始化或观察到低激活。145M NanoGPT 切片 Table 1：约束到 10 的配置在 0.7B 训练 tokens 下为 21.2% 验证准确率；接近 speedrun 39.4% 的谱归一化配置为 39.5%，但用 2.8B tokens 且证书上界放宽至 `10^264`。无同类权重约束且去除常规稳定器的改造对照发散。上界可能松，不等真实局部敏感性；不把小模型结果或单独证书当大模型低成本、无退化、鲁棒性或安全保证。

### [AutoSteer](https://arxiv.org/html/2507.13255v1)

只取 v1 §3 的防御分工与 §4 的聚合评价：可替换的风险探针决定是否触发拒绝控制，冻结生成基座，不等探针无需训练。[Table 1](https://arxiv.org/html/2507.13255v1#S3.T1) 中，Chameleon 的 VLSafe 文本切片不良响应率由 67.8% 降至 15.4%，与固定干预相同；所测纯图像切片上探针有效性不足，不良响应率由 52.0% 降至 43.7%，仍高于固定干预的 29.3%。RealWorldQA 底座与防御版在 Chameleon 同为 6.0%、在 LLaVA-OV 同为 61.8%；正常任务准确率不是误拒率，不能用均值持平或文本侧结果批准跨模态上线。保留低误报工作点和执行费用的证据限制，不合并不同架构的评价人口，不取危险输入或生成流程。

### [The Generative Energy Arena](https://arxiv.org/pdf/2507.13302v1)

v1 §2.1–2.3 / §4–5：同家族模型先做无身份的回答偏好比较，只有先选被标为更耗能模型的人才会收到二次询问；标签来自同家族尺寸的相对顺序，不是每条请求实测焦耳。Fig. 2 的约 46% 是该条件人口的改票量，不是全部用户的转向率；换算总体小模型胜率的公式还把原平局归给小模型。共 694 个问题，295 个是西语课程指定题，其余人群并非可靠随机样本。只采用质量盲评与资源偏好应分别报告及其条件分母，不签二次询问的独立因果、实际能耗排名或通用路由策略。

## 5. 缺口与下一步

- **本窗终态保留项：** 外部历史缺片和用户停查不计为零命中，不用于正面证据、Books 或无遗漏结论。
- 三处实际书稿已独立复核，不重做。
- 外部覆盖缺口保留为 Google Research 学术列表、Seed 论文列表、Z.ai 和 MiniMax 的目标日期原件；已有可见切片在 §2，隔离缺失部分，不称零命中。arXiv 只在已有具名勘误、撤回或早稿信号能改判断时定点重开。
- 外部暂停：混元不访问、不替代。平台拒绝不绕过；安全只限非操作防御或纯测量，不查危险复现。

## 6. 复核

复核者：主会话（非日报及书稿作者，准入、分层排除、两批证据、书稿写后与整日语义）
结论：通过

从公告分层抽检、机构历史切片到两批各八项必要原证均有[独立复核](../_sources/daily-20250719/INDEPENDENT_20261123.md)。AutoSteer 的图像人口措辞已按原表限定；三处实际书稿均已独立写后，含 Ch11 修正版的截断项方向。外部历史缺片的定点重开条件保留在 §2、§5。
