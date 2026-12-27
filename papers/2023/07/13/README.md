# Daily Research — 2023-07-13

**规范：** V3
**窗口：** 2023-07-12 ～ 2023-07-12
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-22T12:57:58+08:00

## 1. 结论

本窗 22 个候选家族完成证据审阅和独立复核。PPO 的代理奖励、训练稳定性与独立偏好必须分别验收；PowerFusion 显式建模搬运，但依然受厂商计算库可融合边界限制；Emu 的统一因果序列不要求统一输出头或解码器；视频-语言骨干内的融合可保留双塔与交叉编码两条执行路径。

arXiv 恢复的是 473 个唯一条目的宽 CS 公告（含 Cross 和 Replace），不是 473 篇当日新贡献。约定主题、相关修订与具名机构检查已完成；无法取得的具体原件隔离在 §5。Books 的[独立复核](../_sources/daily-20230713/BOOKS_INDEPENDENT_REVIEW.md)确认 Ch49 PowerFusion 段实际写后通过，Ch24 已覆盖 Emu 而不写。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [官方 RSS](https://openai.com/news/rss.xml)，解析 1,487 个带时区条目；发布时刻跨目标日，界前界后最近条目分别为 07-07 和 07-18，窗内 0 | 已检查 | 当前官方 RSS 的可见条目范围，不声称不可见、已撤下内容为零 |
| SRC-ANTHROPIC | [2023-07 Research 历史目录](https://web.archive.org/web/20230711191335id_/https://www.anthropic.com/research) 前后两份捕获同一摘要，实际读到最近研究项为 06-29；[Alignment Blog](https://alignment.anthropic.com/) 2023-07 有两项均为 07-18；[Claude 2](https://www.anthropic.com/news/claude-2) 有 [07-11 09:30 EDT 同期已公开记录](https://tollbit.forbes.com/sites/alexkonrad/2023/07/11/anthropic-ai-claude-2-release)（北京时间 07-11 21:30，窗前） | 已检查 | 仅两个保留目录的可见范围及具名模型发布；不推称可捕捉一天内增删 |
| SRC-GOOGLE-AI | [Google Research 2023-07 月页](https://research.google/blog/2023/07/) 边界为 07-11 ArchGym、07-13 Symbol Tuning，技术本体分别已由 [6 月论文](https://arxiv.org/abs/2306.08888v1) 与 [5 月论文](https://arxiv.org/abs/2305.08298v1) 披露；[07-15 Publications 回放](https://web.archive.org/web/20230715082624id_/https://research.google/pubs/) 仅 Angular 搜索壳；DeepMind [07-11 治理文章](https://deepmind.google/blog/exploring-institutions-for-global-ai-governance/) 不属机制 | 受阻 | 出现可按日期核对的旧 Publications 搜索结果或 DeepMind 2023-07 目录时定点补查，不以模板为零条 |
| SRC-META-AI | [同期 AI Blog 首页](https://web.archive.org/web/20230712202603id_/https://ai.meta.com/blog/) 可见最新为 06-29；[同期 Meta Research Publications](https://web.archive.org/web/20230713100311id_/https://research.facebook.com/publications/) 可见首组也在 06-29 或早；[07-14 Research](https://web.archive.org/web/20230714141513id_/https://ai.meta.com/research/) 为精选；FAIR 合作 EgoVLPv2 不重复计 | 已检查 | 仅已回放的首组列表，以 [07-13 语音叶页](https://ai.meta.com/blog/improving-fairness-and-robustness-in-speech-recognition/) 作邻日定点，不能据此签全部项目/文章无遗漏 |
| SRC-QWEN | [Qwen 官方家族发布表](https://qwenlm.github.io/zh/blog/qwen/)，最早列出的 7B 为 2023-08-03 | 不适用 | 判定只针对登记的 Qwen 模型技术入口，不代表同期所有阿里研究 |
| SRC-DEEPSEEK | [官网](https://www.deepseek.com/) 与 [DeepSeek-Coder 官方主支早期历史](https://github.com/deepseek-ai/DeepSeek-Coder/commits/main/?until=2023-11-03) 共见 23 个提交、无后页，最早为 2023-11-02 初始化；[早期许可](https://github.com/deepseek-ai/DeepSeek-Coder/blob/main/LICENSE-MODEL) 的版本日期为 10-23 | 已检查 | 窗内无已见官方发布线条目；只对所查模型线和公开入口成立，不用仓库首提替所有公司活动下界 |
| SRC-MOONSHOT | 官方[开发者日志](https://platform.kimi.com/blog/posts/changelog)记载 blog 2024-05-29 上线，[平台回顾](https://platform.kimi.com/blog/posts/kimi-latest)记载公测 2024-01-31；[官方 GitHub 组织页](https://github.com/MoonshotAI)可达，组织历史 API 限流、未见本窗技术发布 | 已检查 | 日志渠道在窗口尚未上线；组织现页不证明其他历史渠道无材料 |
| SRC-TENCENT-HUNYUAN | 用户已暂停，未访问原入口或替代入口 | 受阻 | 仅用户解除暂停时恢复；暂停范围内不作覆盖断言 |
| SRC-ZAI | [官方 Research](https://www.zhipuai.cn/zh/research) 可达；[ChatGLM2 主支 07-11～07-13](https://github.com/THUDM/ChatGLM2-6B/commits/main/?since=2023-07-11&until=2023-07-13) 有 2 项、无次页；窗内 [07-12 16:52 BJT 的 README](https://github.com/THUDM/ChatGLM2-6B/blob/0ba4f565a291f7c9e48b6be120261137c5aa996e/README.md) 相对前一提交更新示例媒体和教程链接，不改所述机制 | 受阻 | 主支已查；同期 Research 目录的多 URL 回放均未得，取得同期日期/分页或正式增量原件时仅恢复该源 |
| SRC-BYTEDANCE-SEED | [官方 Papers](https://seed.bytedance.com/en/public_papers) SSR 与 [论文 API](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&order_desc=true&page_token=0&count=10) 未指定年份的首 10 个 ID 逐个匹配；2023 查 token 0、10 共 11 项、无下页，窗内 0；[博客 API 2023](https://seed.bytedance.com/api/get_article_list_v2?article_type=2&publish_year=2023&order_desc=true&page_token=0&count=10) 成功返回 total 0、无下页 | 已检查 | 仅当前官方回填目录，不能证明没有未回填的同期发布 |
| SRC-BAIDU-ERNIE | [官方 develop 网页](https://github.com/PaddlePaddle/ERNIE/commits/develop/?since=2023-07-11&until=2023-07-13) 返回空 commitGroups 且无次页；[百度同年季度披露](https://ir.baidu.com/news-releases/news-release-details/baidu-announces-second-quarter-2023-results)确认 3.5 在 5 月已推出 | 受阻 | [技术博客](https://ernie.baidu.com/blog/zh/) 现页不够恢复 2023 年目录，两个历史博客路径邻月回放无结果；恢复同期目录或发布日期字段后只重开此源 |
| SRC-XIAOMI-MIMO | [MiMo 初代项目](https://github.com/XiaomiMiMo/MiMo)、[小米官方投资者材料](https://ir.mi.com/static-files/5e0e71ff-8769-45f0-ba3e-fc8a37ab9feb#page=5) 均将 MiMo 首代推理模型放在 2025 | 不适用 | 只判登记的 MiMo 发布渠道，不外推其他小米研究 |
| SRC-MINIMAX | [全球](https://www.minimax.io/blog)和[中文](https://www.minimaxi.com/blog)技术博客 HTTP 200；中文博客同域有/无 www 两个路径在 2023-06～08 CDX 均无匹配；同期已存在相关产品，不能记不适用 | 受阻 | 缺同期带日期的技术发布目录或模型原始说明，取得后再定点恢复；不以当代目录填零 |
| SRC-ARXIV | [07-12 宽 CS 公告](https://web.archive.org/web/20230712122906id_/https://arxiv.org/list/cs/new)；257 New、55 Cross、161 Replace，共 473 个唯一 ID；按 12 类与研究主题缩筛，定点核具名 New/Cross 与高信号精确修订；[复查范围](../_sources/daily-20230713/DISCOVERY.md) | 已检查 | 仅约定主题及所列修订的作者检查，不宣称逐条阅读全文或全学科召回；DyCL/GPT4Graph 外部保留见 §5 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Collaborative Score Distillation for Consistent Visual Synthesis](https://arxiv.org/abs/2307.04787v1) | 2023-07-12 | 把多视角或相邻帧的联合一致性移入共享去噪先验下的联合优化；2 + 2 + 2 = 6 | 标准完成 | 仅报告：复用图像先验的编辑证据不能推出一般时空或几何约束 |
| [Secrets of RLHF in Large Language Models Part I: PPO](https://arxiv.org/abs/2307.04964v1) | 2023-07-12 | 以对照区分 PPO 训练稳定性、代理奖励与独立偏好改善；3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：`TRAIN-PPO` [Ch32](../../../../books/part-04-training-system/32-ppo.md#kl-penalty-与-ppo-clipping-不是同一约束)，目标质量归 `TRAIN-RLHF`，见 §4 |
| [PowerFusion: A Tensor Compiler with Explicit Data Movement Description and Instruction-level Graph IR](https://arxiv.org/abs/2307.04995v1) | 2023-07-12 | 显式描绘跨算子的搬运与依赖，联合搜索局部性和内存算子融合；2 + 2 + 3 = 7 | 深入完成 | 整合：`INFER-TENSORRT-LLM` [Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md#融合决策与数据搬运可以分层表达) 不透明厂商计算库边界；[独立 PRE 和实际 POST 通过](../_sources/daily-20230713/BOOKS_INDEPENDENT_REVIEW.md) |
| [Towards Understanding In-Context Learning with Contrastive Demonstrations and Saliency Maps](https://arxiv.org/abs/2307.05052v1) | 2023-07-12 | 在同一任务中分别改动示例标签、文本和解释，区分示例敏感性与归因强度；2 + 1 + 2 = 5 | 标准完成 | 仅报告：单任务和模型条件，归因图不闭合识别路径 |
| [TIAM -- A Metric for Evaluating Alignment in Text-to-Image Generation](https://arxiv.org/abs/2307.05134v1) | 2023-07-12 | 把对象出现、条件属性绑定及 prompt/seed 敏感性分开测；2 + 2 + 2 = 6 | 标准完成 | 仅报告：保留评价拆分，不用所选检测器/颜色规则作为通用标准 |
| [Generative Pretraining in Multimodality](https://arxiv.org/abs/2307.05222v1) | 2023-07-12 | 共享因果历史，但离散文字与连续视觉走不同头，像素生成另有扩散解码；2 + 2 + 3 = 7 | 深入完成 | 已有覆盖：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md) 已分开连续视觉历史、输出头与独立成图；[独立确认不写](../_sources/daily-20230713/BOOKS_INDEPENDENT_REVIEW.md) |
| [Unleashing Cognitive Synergy in Large Language Models: A Task-Solving Agent through Multi-Persona Self-Collaboration](https://arxiv.org/abs/2307.05300v1) | 2023-07-12 | 同一模型会话按任务选 persona，与静态角色和 CoT 作对照；2 + 1 + 2 = 5 | 标准完成 | 仅报告：协议没有独立代理、外部状态或独立验证；效果不能推广 |
| [One-Versus-Others Attention: Scalable Multimodal Integration](https://arxiv.org/abs/2307.05435v1) | 2023-07-12 | 把其余模态先聚合再打分，换掉成对融合的交互分辨率和计算成本；2 + 1 + 2 = 5 | 标准完成 | 仅报告：所测输入是已编码模态，不能代替 token 级交互或直接套用到多模态 LLM |
| [AutoDecoding Latent 3D Diffusion Models](https://arxiv.org/abs/2307.05445v1) | 2023-07-12 | 以 2D 多视图渲染监督学习共享 3D 解码空间，再在未渲染的体潜变量上扩散；2 + 2 + 2 = 6 | 标准完成 | 仅报告：单主体、多视图数据及渲染指标边界，不据此确认一般场景的几何一致或效率 |
| [EgoVLPv2: Egocentric Video-Language Pre-training with Fusion in the Backbone](https://arxiv.org/abs/2307.05463v1) | 2023-07-12 | 骨干内跨模态模块可切换，同一预训练资产承载双编码与融合编码；2 + 2 + 2 = 6 | 标准完成 | 仅报告：第一视角任务证明局部取舍，不证明统一替代检索/精排两阶段部署 |
| [TOAST: Transfer Learning via Attention Steering](https://arxiv.org/abs/2305.15542v2) | 2023-07-12 | 重要修订：加入 Vicuna 指令调优对照，并改变稠密预测的适用边界证据；原 [v1](https://arxiv.org/abs/2305.15542v1)，不重复评分 | 深入完成 | 仅报告：新的对照条件不支持改变通用 PEFT 选型，双程成本仍未测定 |
| [Retrieval-augmented GPT-3.5-based Text-to-SQL Framework with Sample-aware Prompting and Dynamic Revision Chain](https://arxiv.org/abs/2307.05074v1) | 2023-07-12 | 将相似示例检索与基于执行反馈的有限修订分开，且以多实例 test suite 评价查询；2 + 1 + 2 = 5 | 标准完成 | 仅报告：受 Spider 系列任务、数据库环境和额外推理轮次约束，不是通用 Agent 执行策略 |
| [My3DGen: Building Lightweight Personalized 3D Generative Model](https://arxiv.org/abs/2307.05468v1) | 2023-07-12 | 区分可共享的生成骨干、低秩适配及仍全量更新的渲染组件；2 + 1 + 2 = 5 | 标准完成 | 仅报告：受限于 EG3D 人像负载；参数差不等常驻或延迟差 |
| [Directed Diffusion: Direct Control of Object Placement through Attention Guidance](https://arxiv.org/abs/2302.13153v2) | 2023-07-12 | 重要修订：从变更位置条件再生成，增加复用原样本去噪状态的对象迁移/合成路径；原 [v1](https://arxiv.org/abs/2302.13153v1)，不重复评分 | 深入完成 | 仅报告：有限二维编辑案例，未量化身份、画质和完整重做成本 |
| [CREPE: Learnable Prompting With CLIP Improves Visual Relationship Prediction](https://arxiv.org/abs/2307.04838v1) | 2023-07-12 | 同一平移式谓词预测框架里让 union-box 上下文用可学习的提示表示，不只迁移单物体文本向量；2 + 1 + 2 = 5 | 标准完成 | 仅报告：给定对象对的谓词估计，不推为完整场景图发现或开放词表质量 |
| [Articulated 3D Head Avatar Generation using Text-to-Image Diffusion Models](https://arxiv.org/abs/2307.04859v1) | 2023-07-12 | 用共享可动几何约束文本引导的纹理与形状，并显式暴露独立 2D 解码造成闪烁的边界；2 + 1 + 2 = 5 | 标准完成 | 仅报告：窄头像模型、代理评价与七个提示，不通用到几何真值或视频一致性 |
| [Unmasking the giant: A comprehensive evaluation of ChatGPT's proficiency in coding algorithms and data structures](https://arxiv.org/abs/2307.05360v1) | 2023-07-12 | 区分题库时间分层、提示信息完整性与通过测试，指出用公开题库一次成功率评估生成器的盲区；2 + 1 + 2 = 5 | 标准完成 | 仅报告：发布日期不是训练数据成员关系，不能据此定量认证记忆或泛化 |
| [Metropolis Sampling for Constrained Diffusion Models](https://arxiv.org/abs/2307.05439v1) | 2023-07-12 | 可行域只提供成员判定时，可以交换边界反射计算与拒绝导致的停留；2 + 1 + 2 = 5 | 标准完成 | 仅报告：限一般数学假设和合成多面体对照，不采应用配方、不推实体约束或语义控制 |
| [Are Large Language Models Really Good Logical Reasoners? A Comprehensive Evaluation and Beyond](https://arxiv.org/abs/2306.09841v2) | 2023-07-12 | 重要修订：以 NeuLR 三类构造和分项提示对照补实际结果，不把更早样本库称当日新数据；原 [v1](https://arxiv.org/abs/2306.09841v1)，不重复评分 | 深入完成 | 仅报告：题型、来源、推理步数同时变化，原表不识别“中性化”的单独因果影响 |
| [RecallM: An Architecture for Temporal Context Understanding and Question Answering](https://arxiv.org/abs/2307.02738v2) | 2023-07-12 | 重要修订：将重复状态更新与长间隔事实保持分开做盲评；记忆机制已见 [v1](https://arxiv.org/abs/2307.02738v1)，不重复评分 | 深入完成 | 仅报告：合成单序列和普通检索对照不代表任意记忆后端或生产工作负载 |
| [Explaining Competitive-Level Programming Solutions using LLMs](https://arxiv.org/abs/2307.05337v1) | 2023-07-12 | 分开描述已知正确程序、解释为何正确、以及解释条件下独立通过隐藏测试；2 + 1 + 2 = 5 | 标准完成 | 仅报告：解释以 oracle 解为条件，证据不支持正常上线时的无解条件性能 |
| [Boosting Feedback Efficiency of Interactive Reinforcement Learning by Adaptive Learning from Scores](https://arxiv.org/abs/2307.05405v1) | 2023-07-12 | 一轮完整轨迹评分可构造多对比较，并以分差缓和含噪标签更新；2 + 1 + 2 = 5 | 标准完成 | 仅报告：模拟机器人反馈的可用性条件，标注数不等人时、不外推语言模型 RL |

## 4. 证据与知识整合

### [Collaborative Score Distillation for Consistent Visual Synthesis](https://arxiv.org/abs/2307.04787v1)

[v1 PDF](https://arxiv.org/pdf/2307.04787v1) §3.1–3.3 将多个相关窗口、帧或视角当作联合优化对象：用固定图像扩散先验提供单样本方向，同时加粒子间相互作用；并非另训视频模型。§4.2/Table 1 DAVIS 编辑中 CSD 的 CLIP directional、帧相似度、LPIPS 为 0.320、0.957、0.236，FateZero 为 0.314、0.948、0.267；§4.3/Table 2 相对 IN2N 的 novel-view 相似度只由 0.994 到 0.995，不能用小差异证明几何正确。§4.4 与附录拆耦合 vs 单独 SDS；代理分数和定性例子不代人工、运动/遮挡或完整延迟验收。使用 v1 的约束，不混用后来题名为 Editing 的版本。

### [Secrets of RLHF in Large Language Models Part I: PPO](https://arxiv.org/abs/2307.04964v1)

[v1 PDF](https://arxiv.org/pdf/2307.04964v1) §5.1–5.2/Fig. 4 在固定模型/数据子集、每机 8×80 GB A100、采样 batch 128 / 训练 batch 32 的设定下观察到，vanilla PPO 的 loss 可以看似稳定、RM 分数上升，但输出质量可恶化；只保留防御性诊断，不记录代理失效的触发样例。§5.3–5.4/Fig. 9 展示多个控制合用后的较长训练曲线，不是各控制在相同充分训练预算下各自有效的因果证明。§6.1–6.2/Fig. 10 的单次候选输出由人标与 GPT-4 分两套评价，胜/平/负分布不同，不用一个评委代另一个，更不签发布安全。Ch32 的 [reference KL 与新旧 policy ratio 分离](../../../../books/part-04-training-system/32-ppo.md#kl-penalty-与-ppo-clipping-不是同一约束) 已有；Ch31 [奖励代理与独立评价的边界](../../../../books/part-04-training-system/31-rlhf.md) 也已承载，不把 PPO-max 超参数清单写成新规则。

### [PowerFusion: A Tensor Compiler with Explicit Data Movement Description and Instruction-level Graph IR](https://arxiv.org/abs/2307.04995v1)

[v1 PDF](https://arxiv.org/pdf/2307.04995v1) §§4–7 以 GIR 图把搬运、范围、依赖和并行映射暴露给搜索器，优先优化访存部分，重计算仍调用成熟库。§8.1–8.3/Fig. 10 包括 A100 40 GB PCIe/MI100/MLU-370x4，七个模型（GPT-2 batch 128，其余 batch 1）；在 A100 的 BERT/ViT 上接近 TensorRT 而非普遍优势。Fig. 10(a) 的 EfficientNet、RedNet-50 标出小于 1 的比值，正文总括不可扩读成逐模型全胜；§8.4 的 SAR-DRN 中 TVM 能把内存 kernel 融进计算而该库路径不能。§8.5 的搜索时间考量同时包含复用厂商计算 kernel 和剪枝，未单独隔离 GIR；不将模型实验算作服务并发、任务质量或 SLO。[独立实际 POST](../_sources/daily-20230713/BOOKS_INDEPENDENT_REVIEW.md)确认原文及两侧衔接：仅区别于可链接对象的不透明调用边界，落在 LTO 对照后、repair 前，单段唯一来源标记 `SF-2023-ARXIV-2307-04995`。

### [Towards Understanding In-Context Learning with Contrastive Demonstrations and Saliency Maps](https://arxiv.org/abs/2307.05052v1)

[v1 PDF](https://arxiv.org/pdf/2307.05052v1) §4 从 SST-2 **训练分区**随机抽取 288 条至少 20 tokens 的记录，作为本文准确率测试，并另抽 20 条用于 saliency；不是 SST-2 官方测试集，也不是 288 条全部做归因。§5.1/Figs. 3–4 中 GPT-3.5-Turbo 在所测标签对照由 96% 下降至 4-shot 73% / 8-shot 17%，GPT-2 的偏向及基线较弱，不能按降幅当成因果属性排名。作者在 8-shot 改了文本扰动方式，主动不纳入 Fig. 4 的这一对照；解释未改善不等复杂任务也无用。§5.2 的 saliency 比较限 4 个示例的提示，归因图是解释线索，不替代反事实干预。

### [TIAM -- A Metric for Evaluating Alignment in Text-to-Image Generation](https://arxiv.org/abs/2307.05134v1)

[v1 PDF](https://arxiv.org/pdf/2307.05134v1) §3 用模板固定所要求的对象和属性，通过检测/分割和颜色判据检查逐图符合条件；§4.1–4.4/Table 3 与 Figs. 7/9 分开计算“发现对象”与“已发现对象才考核属性”。SD 1.4 单对象带颜色提示时对象判据约 95%，正确颜色约 45%（作者口径）；两对象添加颜色后仅对象项也从 0.40 降至 0.18。后位对象较少生成，已生成子集也有绑定落差；不同 seed 的差异另报，并不选最好 seed 代替分布。检测漏检、颜色阈值、模板人口及相关性是限制；不能称模型的真实组合成功率就等于 TIAM，也不从两个分项相关性推断唯一原因。

### [Generative Pretraining in Multimodality](https://arxiv.org/abs/2307.05222v1)

[v1 PDF](https://arxiv.org/pdf/2307.05222v1) §§2.1–2.3 用视觉 encoder 和 Causal Transformer 将每图或帧转为连续视觉序列，与文字交错喂同一 causal backbone；文字是词表交叉熵，视觉是单独的 L2 回归头。§3.3 冻结视觉 encoder、多模态 LLM 和 VAE，用 LLM 自回归产生的视觉 embedding 作条件，另适配扩散 U-Net；不是统一 token 分类，也不是直接回归像素。§5.1/Table 2 在 COCO validation 随机 30k 提示、Emu/SDv1.5 都用 PNDM 50 步（CFG 各取 5.0/3.0）时，Emu FID 11.66，GILL 12.20，SDv1.5 9.93；该对比没有隔离条件或训练时长。Ch24 不只已有 GIVT：[视觉草稿](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#生成-workflow-也可以被训练进-intermediate-state)覆盖连续自回归视觉状态回流语言与独立显示 decoder，Omni123 明言共用 prefix 不要求共用各模态 head/codec，按视觉 embedding 解码和 RISE-T2V 条件接口已要求分验 producer 与最终媒体。Emu 的历史实例留日报，不把特定 L2/Stable Diffusion 配方当缺口。

### [Unleashing Cognitive Synergy in Large Language Models: A Task-Solving Agent through Multi-Persona Self-Collaboration](https://arxiv.org/abs/2307.05300v1)

[v1 PDF](https://arxiv.org/pdf/2307.05300v1) §2.1–2.2 是单个 GPT-4-32k 会话中选择和模拟多个 persona，不是独立模型对话。§3/Tables 2–4 比 Standard/CoT，以同一模型、temperature 1、top-p 1 的设置运行；表对有/无默认 system message 两种设置取平均，附录展开。§4/Fig. 9 与 Appendix Table 8 的 fixed-persona 对照有提前结束，并受 system message 影响，因此不能把所有差异都归为动态分工；未报告与对照严格匹配的推理 token 预算。适用于所测三任务的 prompt 观察，不构成开放域、独立一致性或多 Agent 部署证据。

### [One-Versus-Others Attention: Scalable Multimodal Integration](https://arxiv.org/abs/2307.05435v1)

[v1 PDF](https://arxiv.org/pdf/2307.05435v1) §3.1–3.3/Eqs. 3–8 共享相似度矩阵，先把其余模态的已编码表示聚合，再为当前模态评分；关注的是打分次数从成对缩为逐模态，不是仍能显式读每一对的不同权重。§5.2/Table 2 的 Amazon Reviews 图像、文字、表格实验，10 随机种子平均 accuracy 93.1 vs 成对注意力 91.6、纯文字 92.6；融合开销 0.23 vs 1.90 百万 FLOP 都是相对拼接的每样本增量，不是端到端倍率。两模态对照无主要扩展收益，另一组多模态对照的均值并不领先；§6.1 明确无 early-fusion baseline。只记录一般融合权衡，不将模态权重当因果重要性。

### [AutoDecoding Latent 3D Diffusion Models](https://arxiv.org/abs/2307.05445v1)

[v1 PDF](https://arxiv.org/pdf/2307.05445v1) §3.1–3.3 先通过可微渲染约束共享体解码器和每个对象的 latent，再学对 latent 的 3D 扩散；相机监督、每对象多视图和前景不是免费。§4.2/Table 1，PhotoShape Chairs 的渲染 FID 11.28 vs DiffRF 15.95，ABO Tables 为 18.44 vs 27.06，不是同一真实对象的三维误差。§4.3/Table 2 中小嵌入的逐步消融 PSNR 25.985 vs 完整 27.719，消融是依次去除，不可将差额全部归给嵌入；表里的去 attention 行也不支持同节文字对改善方向的叙述，不从该行推出跨规模结论。§5 明示单主体及需要多视图/视频，不支持只有单张的训练集，也没有完整部署延迟可比。官方 abs 的早几日提交字段不替代公告日期；该 ID 未见于交界之前的 07-11 公告，见发现记录。

### [EgoVLPv2: Egocentric Video-Language Pre-training with Fusion in the Backbone](https://arxiv.org/abs/2307.05463v1)

[v1 PDF](https://arxiv.org/pdf/2307.05463v1) §3 把可启停交叉注意力插入两侧骨干，而不是末端只接独立融合栈；共享预训练模型能分别读双塔、融合或两路分数集成。§4/Table 7 的 EgoMCQ 六层对照，骨干内融合 381.6M 参数/300.16 表列计算量，额外融合栈 414.6M/437.90，同表 Inter/Intra 分别 91.0/60.9 与 90.5/60.8；以额外栈为分母计算，计算量约低 31%，不照录正文把两个口径混用的“45% lesser”。Table 8 把目标与推理读口分开，但两个打分的集成另付计算；不足以证明索引可刷新、在线精排延迟下降或适用于非第一视角。作者团队在 [EgoVLP README](https://github.com/showlab/EgoVLP/blob/main/README.md) 同日标出 v2 发布；不将其另计 Meta 家族。

### [TOAST: Transfer Learning via Attention Steering](https://arxiv.org/abs/2305.15542v2)

[v1](https://arxiv.org/pdf/2305.15542v1) 已有保留骨干、额外 top-down 反馈以及 TOAST-Lite 在反馈路径用 LoRA；不把这三项当 v2 发明。[v2](https://arxiv.org/pdf/2305.15542v2) §4.3/Table 3、Appendix A.2 新增同一 ShareGPT 数据上训练的 Vicuna-7B/13B 对照，在 30 个问题、GPT-4 judge 下平均分分别为 TOAST 8.3/8.4、重训全参 8.1/8.2，但一些 Fermi、反事实、角色类别反退，Vicuna 行没有对应 LoRA 值。§4.4/Table 6 改为 PASCAL VOC/ADE20K（v1 为 PASCAL VOC/Cityscapes），用中间层反馈的 TOAST 高于所列 VPT/LoRA、仍低于全参，不能把不同数据集重拼成单个 v1→v2 提升率。新增证据扩大负载与反证范围，不支持 GPT-4 分数的普适性或额外前向免费。

### [Retrieval-augmented GPT-3.5-based Text-to-SQL Framework with Sample-aware Prompting and Dynamic Revision Chain](https://arxiv.org/abs/2307.05074v1)

[v1 PDF](https://arxiv.org/pdf/2307.05074v1) §3.1–3.2 按问题骨架匹配示例，初稿与数据库反馈后的局部改写分属不同环节；只讨论公开基准的正确性。§4.1 的模型是 `text-davinci-003`，不是据标题推断的聊天端点。Table 1 在 Spider 的 EX/TS 为 85.0/83.2，同模型零样本为 73.1/71.6；跨模型对照并非同主干/同预算。EX 在一个数据实例上可能假阳性，TS 用多个增强实例反验而非形式等价证明。§4.4–4.5/Figs. 2–3 区分不简化检索和去修订的分项对照，额外轮次收益主要在前两轮，不能分离更长推理预算与反馈内容的所有作用，不据此批准任意数据库执行、时延或服务质量。

### [My3DGen: Building Lightweight Personalized 3D Generative Model](https://arxiv.org/abs/2307.05468v1)

[v1 PDF](https://arxiv.org/pdf/2307.05468v1) §3.2/Fig. 2 在 StyleGAN2 和超分辨率模块采用低秩更新、保留底座，但全量调整小型 neural renderer，并用对称视角的表征约束训练。§4.1–4.3/Tables 1、3：同用对称项，LoRA 分支需存约 0.6M 个个体参数 vs 全参 31M，输入视角 LPIPS 0.199 vs 0.157；测试锚点间插值 ID 0.622 vs 0.643。不能将个体增量称整个模型缩小 50 倍，ID 是有限参考集的代理，不代真实三维或新视角验收。§4.4/§5 在 10→50 张继续改善、50→100 张边际小，未见表情和严重裁剪仍失败。只保留适配预算与质量分项，未测通用服务代价。

### [Directed Diffusion: Direct Control of Object Placement through Attention Guidance](https://arxiv.org/abs/2302.13153v2)

[v1 PDF](https://arxiv.org/pdf/2302.13153v1) §3/Fig. 7 已有 cross-attention 位置引导与滑动位置的样图。[v2 PDF](https://arxiv.org/pdf/2302.13153v2) §§4.1–4.2/Figs. 5、9 增加把各对象的中间去噪状态用于共同合成，以及从已生成对象提取掩码、移动已记录的 latent 后局部补背景再去噪的 placement 分支；不是训练微调。§5 对照说明给同一城堡改位置时，普通重新引导可换掉外观，而状态复用可在示例中维持近似身份；§4 和 §6 同时限制多框可靠性、方位与所选 seed/编辑起点。只报告“保留一份采样状态与换条件重采样不相同”的二维局部例证，不把 attention 掩码当真值、单例当总体身份保留，也不等于连续视频或物理一致。

### [CREPE: Learnable Prompting With CLIP Improves Visual Relationship Prediction](https://arxiv.org/abs/2307.04838v1)

[v1 PDF](https://arxiv.org/pdf/2307.04838v1) §§3–4 在 UVTransE 主体、客体、union-box 三路表示中更换联合框的条件：单独的物体类别词不提供两个框的关系；用联合图像和关系候选的对比监督构造可学习提示。附录 B/Table 1 的 Visual Genome 对照中，加语言但不学 union 提示的 UVTransE mR@20 14.33，检索 K=3 的伪标签变体 19.48，完整分支 31.95。伪标签还更改了候选集合与权重，不能由差值推出等算力唯一因果；附录 C 的 UnRel 只作定性，Fig. 3 也说明可成立的关系未必在标注中。固定给定对象对及类别、平均召回与未知关系的证据边界，不称发现全图关系或新的开放词表覆盖。

### [Articulated 3D Head Avatar Generation using Text-to-Image Diffusion Models](https://arxiv.org/abs/2307.04859v1)

[v1 PDF](https://arxiv.org/pdf/2307.04859v1) §§3.1–3.3 在可形变模板中先固定几何改纹理，再用轮廓约束加几何更新；与只用图像空间指导相比，引入可驱动网格对纹理和几何的对齐要求。§4.3–4.4/Table 1 按三个 CLIP 模型，在七个提示上分别评有纹理与无纹理渲染的检索代理；完整模型平均 Color/Geo 83.2/10.4，不经过预先纹理阶段是 73.6/11.2，说明纹理与几何代理不一起单调上升，也不能把 CLIP-R 当真实形状。§5 明示同一低分辨率网格仍逐视角做二维升采样，因而动画可能闪烁。保留这一分工失效，未展示通用几何重建、动作真值或实时。

### [Unmasking the giant: A comprehensive evaluation of ChatGPT's proficiency in coding algorithms and data structures](https://arxiv.org/abs/2307.05360v1)

[v1 PDF](https://arxiv.org/pdf/2307.05360v1) §3.2 基本条件是同一 723 个完整题目分别给两种 ChatGPT 模式，另有去掉约束/例子等信息的部分；其所谓 train/test 是 2021-09 前后的公开题目分层，不是已知的真实训练样本身份。§4.1/Figs. 5、7 中标为 GPT-4 的完整题通过率从旧题 65.25% 降到后期题 26.38%，旧题在删信息后近似维持的现象只揭示评价敏感性：分层混有题目难度、题型与可能的近重复，不能宣称已量出背诵或验证泛化。只在指定 LeetCode 判题与人类历史提交口径下成立，不是生产代码正确率或安全保证。

### [Metropolis Sampling for Constrained Diffusion Models](https://arxiv.org/abs/2307.05439v1)

[v1 PDF](https://arxiv.org/pdf/2307.05439v1) §§3.1–3.2/Table 1 区分判定可行域成员与求边界交点/反射：对不合约束的提案保留当前状态，避免昂贵边界几何运算，但更窄的可行域会增加无进展步。Theorem 2 在指定有界光滑域及边界正则假设下只证明步长趋零的弱收敛，不保证有限步混合或把证明直接套到有角多面体。§5.1/Table 2 的合成 10 维盒状任务三次运行中，表列反射方法与该方法的训练时间分别为 10.15 与 0.90 小时、测试 log-likelihood 7.42 与 10.80；这是两套离散化的局部对照，不是通用 wall-clock、语义属性满足或应用部署保证。只取非应用的合成条件仍须独立验收。

### [Are Large Language Models Really Good Logical Reasoners? A Comprehensive Evaluation and Beyond](https://arxiv.org/abs/2306.09841v2)

[v1 PDF](https://arxiv.org/pdf/2306.09841v1) §6 仅预告 NeuLR，已有旧基准的严谨性、冗余与推理步数分析；[作者 07-09 树](https://github.com/DeepReasoning/NeuLR/tree/d7d501c61bc8d5ad28689328bffdd82a945c7628)已放出三类样本但未给指标表。本窗新的是 [v2 PDF](https://arxiv.org/pdf/2306.09841v2) §6/Table 4 的 3,000 样本分项结果：ChatGPT zero-shot 归纳 15.10、演绎 85.20，而 text-davinci-003 归纳 86.90、演绎 59.00；各用同一派生题库，不能把汇总的类型排序套给每个模型。ChatGPT 的溯因从 zero-shot 11.50 到 one-shot CoT 6.10，和整体的 few-shot 改善并存；三类题的模板、输出任务、步数并未匹配，不能从新旧基准比较推出内容中性化单独造成排名移动。只视为压力测量新增证据，不把图表重新归给旧评测设计或发表时间更晚的版本。

### [RecallM: An Architecture for Temporal Context Understanding and Question Answering](https://arxiv.org/abs/2307.02738v2)

[v1 PDF](https://arxiv.org/pdf/2307.02738v1) 已公开时变图存储思路、TruthfulQA 与 DuoRC；[作者仓库](https://github.com/cisco-open/DeepVision/commits/main/recallm/?until=2023-07-12) 所见初始实现也早于本窗。[v2 PDF](https://arxiv.org/pdf/2307.02738v2) §V.A/Table I/Figs. 5–6 新增重复状态更新、顺序及久远事实的分项盲评，所设最近有效陈述覆盖旧冲突信息；附录为 10 道标准题和 5 道长程题。普通 VectorDB 在这一序列上很弱，但没有专门的同预算时间索引对照；长程题中 RecallM 随重复仍衰减，不能称消除遗忘、改写模型权重或普遍优于向量检索。新采用的是评价拆分，不采用后来 v3 的扩展数字。

### [Explaining Competitive-Level Programming Solutions using LLMs](https://arxiv.org/abs/2307.05337v1)

[v1 PDF](https://arxiv.org/pdf/2307.05337v1) §§4.2–4.3 中 50 道题的人工评读分开可读/有用、论证正确和关键思路。Table 4 在 CodeContests 用 GPT-3.5 解题，普通提示 solve@1 1.8%，一步步说明作提示时 13.3%；同分支 solve@10 42.4% 低于 public@10 47.9%。解释虽不含直接程序片段，仍来自真实正确解；不同候选由不同人类解派生，额外提示及搜索不等同普通采样预算。公开测试通过不等隐藏测试和资源约束通过；从已知解写说明也不能用作无 oracle 解题能力保证。会议页为同一作品，不另计。

### [Boosting Feedback Efficiency of Interactive Reinforcement Learning by Adaptive Learning from Scores](https://arxiv.org/abs/2307.05405v1)

[v1 PDF](https://arxiv.org/pdf/2307.05405v1) §§III–IV.B/Fig. 2 将整段评分保留供成对采样重用，并以分差控制偏好更新；分数不是直接写入真奖励。PEBBLE 的一次反馈比较两个 50-step 片段，这一方法的一次反馈看 300-step 回合，且主对照评分由脚本提供；不能用反馈次数直接交代人工阅读时间、独立标注数量或训练总成本。§IV.C/Fig. 3 的含噪对照中高噪声下复杂任务仍可受益，但 HalfCheetah 上自适应更新未比硬更新多出优势；§IV.E/Fig. 5 四个真实用户只补受限外推，非真实部署或语言模型 RLHF 对照。作者另报相对已知奖励直接训练的 SAC 收敛较晚。

## 5. 缺口与下一步

本窗无待执行项。#367 的 E2E 主张与 #178 的逐样本条件已有 [ACL 07-09 公开导入](https://github.com/acl-org/acl-anthology/pull/2600)证据，只记在本窗去重记录。

- **本窗终态保留项：** [#57 DyCL](https://arxiv.org/abs/2307.04963v1) 的早期实现已确认，精确对照的初公开仍需有日期身份的同版结果或早期正文；[#425 GPT4Graph](https://arxiv.org/abs/2305.15066v2) 需要作者解释 Table 1 的同数异列名或给出任务映射。两项均不用于正面证据、Books 或无遗漏断言。仅在取得所列原件时定点重开。
- **部分机构档案：** §2 的历史目录受阻，只按对应说明在取得同期具日原件时定点重开；暂停源仅经用户明确解除后恢复。不把现站、限流或空响应当完整覆盖。

## 6. 复核

复核者：本轮主协调对话（非报告和 Books 研究主稿作者）
结论：通过

- **来源与日期：** 复算原 [CS 榜](../_sources/daily-20230713/DISCOVERY.md#公告恢复) 257 New / 55 Cross / 161 Replace 的唯一条目，读有修订信号的必要父子版本；按本窗分层抽检范围、发布去重与排除依据。官方候选日期及窗口不动，机构范围只取实际入口和停止依据，外部保留已在 §5 隔离。
- **证据与 Books：** 22 个候选按[首批 11](../_sources/daily-20230713/FIRST_BATCH_INDEPENDENT.md)、[第二批 3](../_sources/daily-20230713/FOLLOWUP_INDEPENDENT.md)和[终批 8](../_sources/daily-20230713/FINAL_BATCH_INDEPENDENT.md)逐项核验。#93 已拆分准确率与 saliency 人口。复用 [Ch49 PowerFusion 实际 POST 和 Ch24 Emu 现文比较](../_sources/daily-20230713/BOOKS_INDEPENDENT_REVIEW.md)。
- **检查：** V3 结构和一致性校验、42 项窗口测试及 `git diff --check` 通过，机器结果不替代本节语义复核。
