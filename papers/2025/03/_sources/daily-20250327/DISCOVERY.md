# Discovery — Daily 2025-03-27

## 原榜与窗口

只处理北京 2025-03-26 全天（UTC 03-25 16:00 至 03-26 16:00，右开）。实际 [03-26 12:45:17Z CS 官方原榜重放](https://web.archive.org/web/20250326124517id_/https://arxiv.org/list/cs/new) HTTP 200、解包 2,674,115 B、SHA-256 `0ef2440cad427436ee9d0e53d19f017e776e2e125a58b02d76da40794898bc64`。页头 Wednesday, 26 March 2025；New #1–440、Cross #441–493、Replacement #494–887。北京时间日界与 [2025 年适用的公告规则](https://github.com/arXiv/arxiv-docs/blob/46793211923f3e84140efe04524a250a93b2577b/source/help/availability.md)一致；不使用 Catchup、提交时间、其他日报或 Weekly 判断本日覆盖。

## 首批拟入与分层排除

原榜第一批用分布式训练、模型适应性、词表、视觉编码、world/action 和长上下文标题发现，下列六个具名题摘实际读完。所有提案等待非作者校准，再进入精确原件审阅；归属已有前身疑点的先处理日期。

| 原位次／精确版本 | 贡献与对应边界 |
| --- | --- |
| New #47 [Mist v1](https://arxiv.org/abs/2503.19050v1) | **拟 3+2+2=7。** 为同时搜索内存、并行度与 overlap，把 PP stage 间失衡与 stage 内的多目标配置分开，通过 Pareto 候选近似连接。先核可能的同核 EuroSys 早稿，再核符号时间/内存评估和实物负载的局限；不从 Aceso 与 Megatron 最好倍率拼全局最优。 |
| New #111 [Overtrained Language Models v1](https://arxiv.org/abs/2503.19206v1) | **拟 3+2+3=8。** 更低 pretraining loss 不能替代下游可修改性；沿相同训练轨迹、匹配微调及加入直接参数扰动，核原因和上升前后共同影响；特别保学习率、base 及不同训练预算交叉、低维理论和实际指令微调的区别。 |
| New #344 [AdaptiVocab v1](https://arxiv.org/abs/2503.19693v1) | **拟 2+2+2=6。** 在固定词表容量中选替换项并初始化新 n-gram token embedding，压缩目标域的拼写 token 交换域外能力保持。核共享 tokenizer/id 与输入输出层联动、初始化/少量适配以及 tokenizer 打包与实际延迟、通用表达损失；不能把 token 降低直接写成每 token 更快。 |
| New #371 [Dita v1](https://arxiv.org/abs/2503.19757v1) | **拟 2+2+2=6。** 把历史视觉 token 与连续动作 denoiser 通过 in-context condition 连接，替代用融合压缩后的浅动作 head，核跨机体行动接口、十次演示适应、模拟／真机各自证据和失败。作者项目若有可定日的同核早公开，先去重。 |
| New #429 [TokenHSI v1](https://arxiv.org/abs/2503.19901v1) | **拟 2+2+2=6。** 在共享本体状态上使用有 mask 的各任务 token，允许现有控制技能组成与更换载荷；核模拟约束、真实可行性与额外 tokenizer 训练。不是将“符号能表达两技能”当作环境中一定可达。 |
| New #431 [PS3 v1](https://arxiv.org/abs/2503.19903v1) | **拟 3+2+2=7。** 将高分辨率部分在视觉端主动选读，并用低分辨率地图、文本相关性和局部说明训练，而非等全图已经编码才剪主干 token。核固定 patch 预算、选择器成本、4KPro 标签来源和较近同输入条件，取 v1 而非随后 CVPR 数字。 |

- 代表排除：#12 [规划模型综述](https://arxiv.org/abs/2503.18971v1)完整题摘为建模方法分类，没有新执行、求解保证或作者对照；#57 [PDE 基础模型](https://arxiv.org/abs/2503.19081v1)是本阶段暂缓的科学方向；#217 [光学/SAR 变化检测](https://arxiv.org/abs/2503.19406v1)比较专门遥感任务中 MoE 与蒸馏组合，不证通用语言、多模态或训练设施变化。安全相关 #26 只在可核防御性对照确有可迁移差额时推进，不记录攻击做法或凭偏好分签安全。
- 已定位具名 Replacement #752 [CalibQuant v2](https://arxiv.org/html/2502.14882v2)、#795 [CacheOPT v2](https://arxiv.org/html/2503.13773v2)、#800 [Expert Race v2](https://arxiv.org/html/2503.16057v2)，先比较紧邻旧版的机制、安全/纠错、质量与运行时数字；旧 CacheOPT 证据是上一事件，只能定点查重。不用其填本日覆盖或改变已存在家族归属。

## 具名机构来源

- [Gemini 2.5 Pro Experimental 原公告](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/gemini-model-thinking-updates-march-2025/)原始 HTML 同列 date-level 03-25 和 `datePublished=2025-03-25T17:00:00+00:00`，公告落在北京 03-26。最近目标近窗的档案请求实际重定向到 [2026-01-08](https://web.archive.org/web/20260108171700id_/https://blog.google/innovation-and-ai/models-and-research/google-deepmind/gemini-model-thinking-updates-march-2025/)；不将快照当初稿，也不把 03-28 站内修改、后续系统卡或 GA 放回本窗。以 [Gemini 发布日志](https://gemini.google/release-notes/)继续核能否只保“实验端点把推理与多模态长上下文组合交付”的可复查差额；营销榜分和模型架构不视为已证。
- [OpenAI 官方 RSS](https://openai.com/news/rss.xml)本窗具名 03-26 10:00Z [Security on the Path to AGI](https://openai.com/index/security-on-the-path-to-agi/)实际核心是赏金／资助规则与防御研究协作，不足以把“增大赏金”当新的模型、隔离或平台机制。保治理观察，不进入技术候选；非作者需抽检此排除。RSS 中 OpenAI 4o 图片原发属于前窗，当前只做身份去重，不移候选。
- [Anthropic News 同期实档](https://web.archive.org/web/20250327175937id_/https://www.anthropic.com/news)实得 558,320 解包 B。继续对目录文章的原 `publishedOn` 日界和链接做核对，不能单凭页面 HTTP 200 盖过 Research/Engineering。
## 第二轮主题及同义入口

原榜 New #1–440、Cross #441–493，按 ROADMAP 的 Attention/量化、图编译/分布式、训练数据与后训练、扩散与多模态、工具与评估做了相关标题回读，不把 394 Replacement 或全 New 当审阅队列。下列原榜全题摘已消费；提交独立准入，仅按支持的具体差额继续。既有首批与三项 Replacement 不重做。

| 榜位和原件 | 拟准入的设计差额 |
| --- | --- |
| #22 [SplitFrozen](https://arxiv.org/html/2503.18986v1) | 2+2+2=6；终端只做被冻结的前段 forward，服务端 LoRA 及可重叠的后向另排；核更多数据/设备和暴露 activation 权限，不把少反向认证保密或全集群加速。 |
| #25 [HAT](https://arxiv.org/html/2503.18989v1) | 3+2+2=7；用端侧首尾层构成 draft、云内层验证，hidden 要跨设备，按可重叠前缀 chunk 选切点；核模型语义、预填和生成通信带宽及相同输出目标，hidden 未传原文不等隐私。 |
| #108 [Shared Low-Rank Personalized RLHF](https://arxiv.org/html/2503.19201v1) | 2+2+2=6；低秩在用户 reward 参数的聚合层而非各策略独立 LoRA，同一强用户与长尾样本约束分别检验；样本复杂度在假设族内，不授任意用户偏好模型泛化。 |
| #174 [Substance over Style](https://arxiv.org/html/2503.19328v1) | 2+2+2=6；同场景的第一人称与第三方/模型评分存在直接错位，可改变对话代理评估验收顺序；仅局部用户组，不给健康或好坏 coaching 通用结论。 |
| #187 [QUAD](https://arxiv.org/html/2503.19353v1) | 3+2+2=7；用校准 PCA/SVD 方向把 outlier 留在高精度余量，低位主体仍运行，余量又能适配；核训练、在线乘法、packing 和 kernel 实测，不能将平均保留准确率改为无损。 |
| #207 [Flow/RBF v1](https://arxiv.org/html/2503.19385v1) | 3+2+2=7；确定性 flow 改为可供 particle search 的过程，再重分配 budget；只有实际控制对照才支持质量/全预算，不把次窗明确的重采样修订倒填 v1。 |
| #267 [VectorFit](https://arxiv.org/html/2503.19530v1) | 2+2+2=6；少量更新独立谱成分能产生不等同 LoRA 的权重差，核固定分解、可训练子空间、实际秩和成本；训练参数数不等显存和运行时。 |
| #277 [Scaling Laws of Synthetic Data](https://arxiv.org/html/2503.19551v1) | 3+2+2=7；内容图重新组合合成数学文档后，验证 loss 下限和随样本增长的饱和证据；模型训练目标、数学域、重复量及 teacher 费用不被“通用尺度”继承。 |
| #296 [Optimizing Inference Time Objectives](https://arxiv.org/html/2503.19595v1) | 3+2+2=7；在训练时直接对多个生成候选成功/多数投票优化，而非只按单条奖励再测 pass@k；对比 k、概率估计与全生成费，允许 pass@1 反退。 |
| #361 [Picard Consistency Model](https://arxiv.org/html/2503.19731v1) | 3+2+2=7；学习预测固定点再切回原迭代校正，区分加速初始化与理论精确收敛条件；核实际小步/固定容差并行平台和一阶失配的质量成本。 |
| #379 [PyGraph](https://arxiv.org/html/2503.19779v1) | 3+2+2=7；让编译器按数据依赖、地址稳定性和拷贝预算决定是否 capture，不是无条件应用 CUDA Graph；核负收益样本与支持的 shape/主机快慢。 |
| #386 [PAVE](https://arxiv.org/html/2503.19794v1) | 2+2+2=6；在预训练视频模型外按已知模态和任务加载额外补丁，主路径维持稳定；核可省的是 adapter 参数还是整路 FLOPs，够不够覆盖新模态输入与原任务。 |
| #419 [Scaling Evaluation-time Compute](https://arxiv.org/html/2503.19877v1) | 2+2+2=6；流程/结果评分与生成位置的预算有竞争，核各基准的过程标签、候选采样与同总费用比较，不把更长评价答复当独立证据。 |
| #427 [Scaling Down Text Encoders](https://arxiv.org/html/2503.19897v1) | 2+2+2=6；任务特定蒸馏换文本条件编码器，显存驻留、提示表达与真实生成不同；核同 diffusion 主干、长文本覆盖、训练数据及整条服务费用。 |

代表排除供复核：#139 多个 Agent 角色加记忆/反思的题摘没有可单独复核的更改消息、分工或对照；#316 的蒸馏数据规模、去重与报告分数有实际开放价值，但同条件去重/验证控制未隔离，若确有足以改变数据选型的反证再续，而非按条目规模晋级。#300 若同模型提示和可观测 token 的多因素只是工作点则不动通用推理知识；#259 多阶段 VLM、#140 的多源对话在无同一接口消融时不从任务分数批准通用架构。已避开与本任务无关的攻击、医疗使用及 AI for Science 范围。
