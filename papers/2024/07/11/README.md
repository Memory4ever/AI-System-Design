# Daily Research — 2024-07-11

**规范：** V3
**窗口：** 2024-07-10 ～ 2024-07-10
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-03T00:50:43+08:00

## 1. 结论

这一天的几项系统证据都要求把平均值拆开。Metron 用用户能感知的逐 token 期限检查流式吞吐；Mooncake 修订稿新增带前缀身份的 trace，说明即使总命中率不错，少数热块也可能令搬运链路过载。dLoRA 和 PUZZLE 则分别把推理时的请求—adapter 放置、训练时的角色切换列为需要独立调度的对象。

模型侧有两组不同的取舍：B’MOJO 区分短窗原样保留、递推压缩和选存旧信息；SOLO 用分阶段训练把视觉表示纳入同一 Transformer，但 BlindTest 表明，较高的综合 VLM 分数不能替代对细粒度视觉操作的核验。保留 34 个材料家族（24 arXiv 首发、6 正式会议论文、4 重要修订），28 项标准审阅、6 项深入审阅。Ch42 和 Ch72 各落实一处。所有性能和能力结果均按原作者实验的配置与指标解释；没有运行或复现作者系统。

收录 34 个家族：24 个 arXiv 首发、6 个会议正式稿和 4 个重要修订；标准审阅 28 项、深入审阅 6 项。Books 补入 Ch42 的消费期限量尺，并纠正 Ch72 关于 MUSE 连续请求覆盖的表述。机构档案缺口与候选证据分开计。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [官方 RSS](https://openai.com/news/rss.xml) 限北京时间 2024-07-10，按原 pubDate 转换；当天一条 [官方公告](https://openai.com/index/openai-and-los-alamos-national-laboratory-work-together)，主题不在当前主线。 | 已检查 | 无；不展开暂缓方向。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research) 与 [News 历史列表](https://www.anthropic.com/news?subjects=alignment) 定位 07-01～07-11；07-09 Prompt Evaluation 是列表原日期，未有足以改归 07-10 的原件。 | 已检查 | 结论限官网可回查的窗口、主题；不外推为所有代码或博客入口。 |
| SRC-GOOGLE-AI | [Google Research 七月归档](https://research.google/blog/2024/07/) 的 07-09 ASR 与 07-18 代码迁移界；[DeepMind 新闻](https://deepmind.google/blog/page/9/) 的 2024 年 7 月段和 [Publications](https://deepmind.google/research/publications/page/4/) 的近期历史切片，仅查主线主题。 | 受阻 | 新闻/博客未发现在窗新技术文；当前 Research/Pubs 无 07-10 可证明完整的历史日切片。 |
| SRC-META-AI | [Research](https://ai.meta.com/research/) 与 [Engineering 07-10 档案](https://engineering.fb.com/2024/07/10/)；两个广告/推荐工程正文都读核心解释，未找到本项目 LLM 推理或基础模型验证。 | 受阻 | Engineering 当日目录已核；FAIR 研究站的当日历史切片没有完整边界，不据此报全量零命中。 |
| SRC-QWEN | [旧站 RSS](https://qwenlm.github.io/blog/index.xml) 返回 44 条；07-10 位于 [Qwen2 06-07](https://qwenlm.github.io/blog/qwen2/) 与 08-08 Qwen2-Math 之间，另核 [Qwen2 报告](https://arxiv.org/abs/2407.10671)在窗外。 | 已检查 | 无；仅指此次核到的来源和主题。 |
| SRC-DEEPSEEK | [官方 changelog](https://api-docs.deepseek.com/updates/) 07-10 落在 06-28 与 07-24 两记录间；对照 [DeepSeek GitHub](https://github.com/deepseek-ai) 的早期 V2 / Coder-V2。 | 已检查 | 可回查官方日期与关联仓库未指向本窗技术事件。 |
| SRC-MOONSHOT | [平台更新记录](https://platform.kimi.com/blog/posts/changelog#2024年7月10日)、[缓存文章目录](https://platform.kimi.com/blog/tags/caching) 与 [Mooncake](https://github.com/MoonshotAI/Mooncake) 论文家族；当天公测 Tier5 扩至 Tier3～5；更新记录列出的三篇正文分别标 07-01、07-02、07-08。 | 已检查 | 资格扩展未改变缓存接口，原文日期优先；Mooncake v3 的公开 trace 差分单列。 |
| SRC-TENCENT-HUNYUAN | 本源按当前授权范围暂停，不打开机构入口，不经相同材料家族替代引入。 | 不适用 | 无；本次不覆盖混元，仅公司署名而无混元依赖的独立工作不在暂停内。 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research) 首查，核 [GLM-4 早期仓库](https://github.com/zai-org/GLM-4) 与 [发布说明](https://docs.z.ai/release-notes/new-released) 的可见窗口。 | 受阻 | 当前动态研究及发布页未提供可封闭的 2024-07-10 切片；不以 GLM-4 仓库无当日公开项代表源完整性。 |
| SRC-BYTEDANCE-SEED | [官方论文目录](https://seed.bytedance.com/en/public_papers)、[Research/Blog](https://seed.bytedance.com/en/research) 对应 2024 接口；英论文游标 0→20→40（19/18/10 行），英 Blog 0→20（2/0 行）；中论文 0→20→40（0/0/0），中 Blog 0→20→40（2/0/0）；均止于 `has_more=false`。核到三条 07-10 目录记录，精确公开日期见[来源记录](../_sources/daily-20240711/DISCOVERY.md#机构证据与缺口)。 | 受阻 | 响应 `total` 与可见条目数不合；已定位的索引条目不是当日首公开正文，不能据其余空页封闭窗口。 |
| SRC-BAIDU-ERNIE | [文心博客](https://ernie.baidu.com/blog/zh/)、[千帆历史变更](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj) 的 2024-07 月节及 [ERNIE 仓库](https://github.com/PaddlePaddle/ERNIE)；当天有 ERNIE-Lite-AppBuilder-8K-0614 SDK 说明和批量预测文档更新，没有新的机制说明。 | 受阻 | 产品变更和现有 ERNIE 仓库不能填补旧技术博客的当日日目录。 |
| SRC-XIAOMI-MIMO | [MiMo 项目仓库](https://github.com/XiaomiMiMo/MiMo) 与首发模型记录均起于 2025 年；2024-07-10 尚不存在本源所指 MiMo。 | 不适用 | 无。 |
| SRC-MINIMAX | [英文博客](https://www.minimax.io/blog)、[中文博客](https://www.minimax.cn/blog)、[Agent Tech Blog](https://agent.minimax.io/docs/techblog)、[官方 GitHub](https://github.com/MiniMax-AI)，定点寻找 2024-07-10 的模型/推理材料。 | 受阻 | 当前目录及可见旧站不能闭合该日的技术档案；不以当前日期最早可见项否认 2024 年已有技术工作。 |
| SRC-ARXIV | [当日官方 CS 榜单快照](https://web.archive.org/web/20240710023045id_/https://arxiv.org/list/cs/new) 三段均完整：New 395／Cross 50／Replacement 263（原始目录数）。以来源清单的主题和分类取样补检，合并同家族，对拟纳入项核版本与较早正文线索。 | 已检查 | 不将 708 条宽目录当作逐条审完或去重后独立家族；详细停止范围见[发现记录](../_sources/daily-20240711/DISCOVERY.md)。 |
| SRC-USENIX | [OSDI '24](https://www.usenix.org/conference/osdi24/technical-sessions) 与 [ATC '24](https://www.usenix.org/conference/atc24/technical-sessions) 当窗公开论文集。限定 LLM Serving、ML Scheduling、LLM Alignment、ML-System Co-Design 和具体资源/编译主题，定位正式论文、原文及既有预印本。 | 已检查 | PDF 和 proceedings 属指定批次，演讲会期或旧预印本不当作首公开；见[详情](../_sources/daily-20240711/DISCOVERY.md#usenix-触发)。 |

其余按需来源未有触发；尤其不通过 OpenReview 寻找暂停项目或其同族。未扫描每周来源。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Metron](https://arxiv.org/html/2407.07000v1#S4) | 2024-07-10 | 以用户消费期限计算有效流畅输出，分离均值和局部停顿；2+2+2=6（确认书稿缺口） | 深入完成 | 整合：`INFER-REQUEST-LIFECYCLE` [Ch42](../../../../books/part-05-inference-system/42-what-happens-during-inference.md#指标必须绑定时间边界)。 |
| [B’MOJO](https://arxiv.org/html/2407.06324v1#S3) | 2024-07-10 | 把短窗、衰减与选留旧状态作为独立容量选择；2+2+2=6 | 标准完成 | 仅报告：有限混合结构实例。 |
| [Data, Data Everywhere](https://arxiv.org/html/2407.06380v1#S3) | 2024-07-10 | 分阶段消融揭示去重保留优先级、选样目标和域权重均会影响结果；2+1+2=5 | 标准完成 | 仅报告：语料／预算特定。 |
| [SoftDedup](https://arxiv.org/html/2407.06654v1#S3) | 2024-07-10 | 以文档常见程度降低采样权重，不将重复全部硬删；2+1+2=5 | 标准完成 | 仅报告：局部数据采样替代。 |
| [Mixture-of-Modules](https://arxiv.org/html/2407.06677v1#S3) | 2024-07-10 | 按 token 逐步路由到可跨深度复用的注意力和 FFN 模块池；2+1+2=5 | 标准完成 | 仅报告：经验架构，不采用运行时扩展。 |
| [FBI-LLM](https://arxiv.org/html/2407.07093v1#S3.SS3) | 2024-07-10 | 用自回归教师分布蒸馏随机初始化二值线性权重；2+2+2=6 | 标准完成 | 仅报告：训练边界，非部署证据。 |
| [A Single Transformer for Scalable Vision-Language Modeling](https://arxiv.org/html/2407.06438v1#S3) | 2024-07-10 | 用分阶段预训将视觉 patch 和语言共同交给同一 Transformer；2+1+2=5 | 标准完成 | 仅报告：单一受测架构／训练方案。 |
| [Vision language models are blind](https://arxiv.org/html/2407.06581v1#S3) | 2024-07-10 | 控制相交、距离、线宽等，单测视觉基本操作而不被综合分掩盖；2+1+2=5 | 标准完成 | 仅报告：诊断集合，不将机制归因写入 Books。 |
| [OffsetBias](https://arxiv.org/html/2407.06551v1#S4) | 2024-07-10 | 借有诱惑性但错误的反例让 judge 区分正确与风格；2+1+2=5 | 标准完成 | 仅报告：目标 judge 的局部干预。 |
| [Composable Interventions](https://arxiv.org/html/2407.06483v1#S4) | 2024-07-10 | 顺序改变模型编辑、压缩、遗忘各自成功率；2+2+2=6 | 标准完成 | 仅报告：选定操作和模型的组合边界。 |
| [Induction Heads as an Essential Mechanism for Pattern Matching in In-context Learning](https://arxiv.org/html/2407.07011v1#S4) | 2024-07-10 | 按行为选头、随机头对照与定点 attention knockout 分离局部 ICL 路径；2+1+2=5 | 标准完成 | 仅报告：行为定位并非完备机制。 |
| [Internet of Agents](https://arxiv.org/html/2407.07061v1#S2) | 2024-07-10 | 将第三方 Agent 以 client/schema 注册后在运行期组队和委派；2+2+2=6 | 标准完成 | 仅报告：无生产授权或故障语义保证。 |
| [Lookback Lens](https://arxiv.org/html/2407.07071v1#S2) | 2024-07-10 | 以头级上下文注意力分配作为低维检测代理，再对候选解码重排；2+2+2=6 | 标准完成 | 仅报告：白盒、标签与搜索预算限定。 |
| [MUSE](https://arxiv.org/html/2407.06460v1#S3) | 2024-07-10 | 区分丧失可复述性、隐私验收、保留效用和连续请求；2+2+2=6（书稿冲突） | 深入完成 | 整合：`PLATFORM-SECURITY` [Ch72](../../../../books/part-06-ai-infrastructure/72-security.md#unlearning-要跨-routingrepresentation-与-decode-三层验收)。 |
| [When in Doubt, Cascade](https://arxiv.org/html/2407.06323v1#S2) | 2024-07-10 | 对比「谈及」与「施用」偏见后，把难例交给更强检测器；2+1+2=5 | 标准完成 | 仅报告：受限检测体系。 |
| [CodeUpdateArena](https://arxiv.org/html/2407.06249v1#S6) | 2024-07-10 | 用可执行新 API 语义而非改写文档测参数更新；2+1+2=5 | 标准完成 | 仅报告：合成 API、候选模型有限。 |
| [ViMi](https://arxiv.org/html/2407.06304v1#S3) | 2024-07-10 | 将检索到的视觉条件放进视频预训而非只在末阶段适配；2+1+2=5 | 标准完成 | 仅报告：消融支持局部，私有语料不可复验。 |
| [DebUnc](https://arxiv.org/html/2407.06426v1#S3) | 2024-07-10 | 区分估计发言不确定性与如何把信号送给下一轮；2+1+2=5 | 标准完成 | 仅报告：同质 Agent、白盒条件下的局部分支。 |
| [Mobius](https://arxiv.org/html/2407.06617v1#S3.SS3) | 2024-07-10 | 将时域更新从冻结空间分支的串行反传链中拆出；2+1+2=5 | 标准完成 | 仅报告：受测视频 adaptation 的局部实现。 |
| [VideoEval](https://arxiv.org/html/2407.06491v1#S4) | 2024-07-10 | 将少样本任务适配与冻结表示的直接使用分开核验；2+1+2=5 | 标准完成 | 仅报告：当前只采非科学应用切片，不采用混合结论。 |
| [LIONs](https://arxiv.org/html/2407.06542v1#S3) | 2024-07-10 | 在同一后训练流水内对比 SFT 与 DPO 设置，区分聊天对齐和核心能力；2+1+2=5 | 标准完成 | 仅报告：数据混合、基座与评审限定。 |
| [SynQT](https://arxiv.org/html/2407.06964v1#S3) | 2024-07-10 | 将可训练查询与冻结主干分离，降低 PEFT 的反向 activation 负担；2+1+2=5 | 标准完成 | 仅报告：ViT 分类实验不是通用 LLM 微调结论。 |
| [Multimodal Self-Instruct](https://arxiv.org/html/2407.07053v1#S4) | 2024-07-10 | 从可渲染抽象图制作对齐的训练样本，并分测迁移；2+1+2=5 | 标准完成 | 仅报告：合成分布与小规模人工对照。 |
| [CopyBench](https://arxiv.org/html/2407.07087v1#S5) | 2024-07-10 | 拆开词面重现与事件、角色重现，检验缓解手段是否只改前者；2+1+2=5 | 标准完成 | 仅报告：有限自动 rubric，不作法律判断。 |
| [PUZZLE](https://www.usenix.org/system/files/atc24-lei.pdf) | 2024-07-10 | 按阶段内角色与阶段间状态相似性两层优化 RLHF 切换；2+2+2=6 | 标准完成 | 仅报告：被测 PPO 流水的调度实例。 |
| [dLoRA](https://www.usenix.org/system/files/osdi24-wu-bingyang.pdf) | 2024-07-10 | 合并模式随 adapter 热度切换，迁移同时考虑请求和 adapter；2+2+2=6 | 标准完成 | 仅报告：特定 runtime 和混合负载实例。 |
| [MagPy](https://www.usenix.org/system/files/atc24-zhang-chen.pdf) | 2024-07-10 | 监视引用图追踪有限 Python 动态行为，减少 eager 图断裂；2+2+2=6 | 标准完成 | 仅报告：被测前端及 Dynamo 基线版本有限。 |
| [MonoNN](https://www.usenix.org/system/files/osdi24-zhuang.pdf) | 2024-07-10 | 用并行补偿把不相容的多个算子纳入同一持久核；2+2+2=6 | 标准完成 | 仅报告：静态单卡 workload 的编译实例。 |
| [USHER](https://www.usenix.org/system/files/osdi24-shubha.pdf) | 2024-07-10 | 将 batch、replica 与 GPU 资源干扰作为联动变量；2+2+2=6 | 标准完成 | 仅报告：不能套用具体 GPU/SLO 推荐。 |
| [Pecan](https://www.usenix.org/system/files/atc24-graur.pdf) | 2024-07-10 | 联合主机/远端数据 worker 放置与变换重排；2+2+2=6 | 标准完成 | 仅报告：有限 tf.data/TPU 评估，不调整 LLM 配方。 |
| [Mooncake v3](https://arxiv.org/html/2407.00079v3#S4) | 2024-07-10 | 重要修订：新增可回放的前缀身份 trace 与按块热度证据；不重复评分 | 深入完成 | 仅报告：证据扩充，非新架构或策略保证。 |
| [AdaInfer v3](https://arxiv.org/html/2403.02181v3#S5) | 2024-07-10 | 重要修订：新增实际运行时间对照，不能由 pruning ratio 等比例换算；不重复评分 | 深入完成 | 仅报告：受测分类和判断边界。 |
| [AdvPO v2](https://arxiv.org/html/2403.05171v2#S5) | 2024-07-10 | 重要修订：补较强 ensemble 参照，展示 proxy/gold 差距的识别代价和误差；不重复评分 | 深入完成 | 仅报告：合成 gold 对照不认定真实偏好。 |
| [BeHonest v3](https://arxiv.org/html/2406.13261v3#S4.T5) | 2024-07-10 | 重要修订（评价纠错）：同分项而综合 consistency 分数改动，明确归一化；不重复评分 | 深入完成 | 仅报告：修正版 benchmark 分数，不批准安全保证。 |

## 4. 证据与知识整合

### [Metron](https://arxiv.org/html/2407.07000v1#S4)

v1 §3–5、Fig. 4、Alg. 1：TPOT 把短发与停顿均摊，单独取尾部 TBT 又可能忽略提前缓冲；Metron 设应用的首 token／后继 token 目标，提前到达可留余量，迟到计错过的槽位后才重置后续时钟。黑盒结果基于三家 API 的 Llama-3-70B／Mixtral-8x7B，客户端流分块既可能将多个 token 捆绑，也含传输延迟，不能由曲线证明服务商用了推测解码。开放引擎对照是单 H100、Llama-3-8B、扩 RoPE 的长摘要 workload，Sarathi 用 vLLM chunked prefill 模拟；不外推到实际用户满意度、任意流量或全部引擎。原 Ch42 已有分布、尾部和逐 token 期限，但未解释缓冲怎样吸收抖动及如何给一次长停顿记账；已追加到 [`INFER-REQUEST-LIFECYCLE` Ch42](../../../../books/part-05-inference-system/42-what-happens-during-inference.md#指标必须绑定时间边界)，未替换原 SLO，不移入调度公平章节。

### [B’MOJO](https://arxiv.org/html/2407.06324v1#S3)

v1 §3.2–3.3、Fig. 3–4、§5：最近窗口保存原样表示，SSM 维护压缩的递推状态，另外用固定短时预测器的误差选存少量旧表示，再经 attention 合流。训练走 chunk，不能把架构描述中的异步存储推成已经测过的外部 memory 服务。作者验证 MQAR，语言模型只到 1.4B；PG-19 的长序列改善与较长上下文训练条件相关，同轮比较的基线窗口有差异，长窗训练在短输入有反退。这里是 `MODEL-LONG-CONTEXT` 的有限实现；不是无损历史压缩或长期吞吐保证。

### [Data, Data Everywhere](https://arxiv.org/html/2407.06380v1#S3)

v1 §2.6–2.7、§3–5 与 Tables 2–6：用 2B 或 8B decoder-only、150B～450B token 的分组实验，避免把整套配方收益都记给一道滤器。2B/300B curation 对照中，去重与质量过滤后评测改善；在其 fuzzy duplicate 决策中优先保留旧来源比保留新来源表现好。逐源 DSIR 比一锅筛选更好但目标样本组成影响结论；UniMax 的英文混配结果不能外推成任意域和规模的最优采样率。映射 `TRAIN-DATA`，采用为历史端到端消融证据而不写通用阈值。

### [SoftDedup](https://arxiv.org/html/2407.06654v1#S3)

v1 §3.2–3.4、§4、§5.1–5.3、§5.6：用语料训练的 n-gram 概率估算文档常见性再降低高常见性样本的抽样权重，不将常见性等同可精确辨认的近重复。比较 RedPajama、SlimPajama、RefinedWeb 的 Common Crawl 语料，1.3B LLaMA 式结构、每组从零训至 40B tokens、序列 1024、batch 512；在严格去重语料对照中，达到相同 perplexity 需要的步数少 26%～39%。这不等总训练／数据成本等比例下降，还要算 n-gram 估计和重采样；支持与硬去重串联，不验证替代泄漏移除。作者工作为 Tencent AI Lab，实际训练使用 LLaMA 式自训模型与公开语料，不依赖混元。映射 `TRAIN-DATA`，保留实例。

### [Mixture-of-Modules](https://arxiv.org/html/2407.06677v1#S3)

v1 §3.2–3.4、§4/Table 1：每个逻辑深度由两个 GRU router 按 top-k 选择共享池中的 attention／FFN 模块，保留历史路由，不只是固定层内替换 FFN；attention 和 FFN 有各自的组合语义。OpenWebText 预训练并在 GLUE、XSum 比较 GPT-2 风格与变体，固定参数下可比较深／窄和浅／宽，但层数、模块数、有效算量同时变化；未固定所有因素，也未测动态路由的生产 KV/通信开销。映射 `MODEL-TRANSFORMER-LAYER`，不因结构可以表达多个基线就假定能无损替代。

### [FBI-LLM](https://arxiv.org/html/2407.07093v1#S3.SS3)

v1 §3.1–3.3、§4/Table 2、§5.1–5.3：forward 线性权重二值化，以 STE 更新训练状态，在真实 token 前缀上拟合高精度教师的 next-token 分布；embedding/head 等不计入主体平均位宽，不能把模型整体称为全 1 bit。130M、1.3B、7B 不是同等数据进度，7B 只跑 Amber 的 8.6%，初始化对照用 TinyLLaMA，同规模和同数据量不保证全面等质。训练有 loss spike 和回滚，需支付教师推理、训练状态和可能的硬件适配。映射 `TRAIN-PRETRAINING`；不由存储估算推设备加速。

### [A Single Transformer for Scalable Vision-Language Modeling](https://arxiv.org/html/2407.06438v1#S3)

v1 §3、§4、§5.1 和 §6：对 raw image patches 做投影加行分隔，让与文本同一 Transformer 直接处理视觉 token；从语言模型初始化，先做 ImageNet 阶段再用 web-scale 数据训练，最后指令微调。跳过第一阶段出现无意义 caption，支持特定训练路径作用，不是架构自然具备视觉能力；对 LLaVA-v1.5-7B 的综合结果与视觉数学优势也不能归因于架构一项。变化分辨率可处理不等于更省 attention 或整体优于双塔。映射 `MULTIMODAL-REPRESENTATION`。

### [Vision language models are blind](https://arxiv.org/html/2407.06581v1#S3)

v1 §2–4、Tables 1–7、§6：BlindTest 用合成几何操作固定正确答案并扫线宽、边距、输入图尺寸；四个商业 VLM 在 7 个任务上存在局部失效。以线交点任务为例，两种 prompt 跨三种线宽取均值，报告的最佳为 Sonnet-3.5 的 77.33%；这不是通用表现、视觉编码失真的因果证据，也不能外推到更新的 API 版本。综合榜和这组极小视觉原语应分开验收。映射 `MULTIMODAL-REPRESENTATION`。

### [OffsetBias](https://arxiv.org/html/2407.06551v1#S4)

v1 §3–4、§5–6：先由不同评审行为构造六类偏好反例和 EvalBiasBench，再合成有偏诱惑但答案较差的负样本，用难例过滤构偏好对；对生成式 judge 和 reward model 分开比较。偏差分项和样本来源不能折算成所有语言、任务或新模型上的稳定性，也需对原始评价质量做回归；这里不把作者合成和同族评审视为独立人类证据。映射 `PLATFORM-EVALUATION-SYSTEM`。

### [Composable Interventions](https://arxiv.org/html/2407.06483v1#S4)

v1 §2–4、Appendix A：给 edit/compression/unlearning 分别记目标及复合前后变化，跨 310 种组合检查相同操作在不同顺序下是否破坏对方。压缩之后再做编辑或遗忘在受测组合中可更难，通用效用分数对这些差额不敏感；不是所有操作均不可交换，也没有把后续保守删除变成隐私认证。由 `PLATFORM-MODEL-REGISTRY` 消费的实践提示是对子版本分别记录变换顺序和回归测试，而非采用文中某个永久发布规则。

### [Induction Heads as an Essential Mechanism for Pattern Matching in In-context Learning](https://arxiv.org/html/2407.07011v1#S4)

v1 §4–7、Table 1、Fig. 4–7：在 Llama-3-8B/InternLM2-20B 上用随机输入的 prefix-matching score 提名「行为 induction head」，对 top 1%/3% 置零并和随机头置零比较，再对指定注意力边做 knockout；抽象序列模式的一些 few-shot 收益明显消失，语言任务影响不均。随机取头不是逐层严格配对，行为指标也未验证全部 QK/OV 因果路径；不由标题推导所有 ICL 必须由这些头实现。映射 `MODEL-MULTI-HEAD-ATTENTION`。

### [Internet of Agents](https://arxiv.org/html/2407.07061v1#S2)

v1 §2.2–2.4、§3、§4.2/Table 5：注册表及消息服务器把接入不同工具或 Agent 框架与临时组队分开，组织者可再委派，讨论与任务结果分别推进。GAIA 的不同基线不是全同工具／预算，RoCoBench 只是受控模拟且没有接外部 Agent；开放指令对照另付沟通费用，异步委派后易发生重复消息。未证实端到端权限委派、失败恢复或开放环境安全。Tencent 为一个合作者的通用单位标注，受测 ReAct/AutoGPT/Open Interpreter 等不依赖混元。映射 `AGENT-MULTI-AGENT`。

### [Lookback Lens](https://arxiv.org/html/2407.07071v1#S2)

v1 §2–4、Tables 2–4：逐头用落在输入的平均注意力和落在新生成 token 的平均注意力构造比值，跨位置聚合后交给线性检测器。Llama-2-7B-Chat 的相对结果与隐藏状态／文本 NLI 比较，7B→13B 还要拟合头空间映射，不是零成本直接应用。8 候选/8 token 的解码重排在 XSum 从 49.0% 到 58.6% 正确（9.6 个百分点），GPT-4o 标签、额外采样和 attention 抽取成本不可省略；不能由「看向上下文」推出事实正确。映射 `AGENT-CONTEXT`。

### [MUSE](https://arxiv.org/html/2407.06460v1#S3)

v1 §3.1 的 C6、§5.3 与 Fig. 6(b) 对应此前书稿误述。MUSE 在 7B 模型的图书／新闻语料测试八种近似方法；其连续请求子实验将 News forget set 分成四个不相交部分，依次遗忘并比较每步的保留效用，图中受测方法随请求增加出现退化。它不是生产连续删除，也不是测试保留效用以外的所有风险或长上下文恢复。已在 [`PLATFORM-SECURITY` Ch72 三层验收段](../../../../books/part-06-ai-infrastructure/72-security.md#unlearning-要跨-routingrepresentation-与-decode-三层验收) 改正“不覆盖连续请求”的概括，旧方案与失败回退不变。

### [When in Doubt, Cascade](https://arxiv.org/html/2407.06323v1#S2)

v1 §2–5、§7：用 taxonomy 驱动的成对样本区分含有某类表达与实际施用偏见，训练检测器；结合同一标注政策下错误类型，把难例交给较强模型而不是所有请求都跑昂贵判断。作者用若干公开分类集与 Llama-Guard-2 等比较，所示收益受标签 taxonomy、难例比例和域限制；昂贵回退与不确定性校准不能从单个 F1 或成本比推出。仅保留防御性解释，映射 `PLATFORM-SECURITY`。

### [CodeUpdateArena](https://arxiv.org/html/2407.06249v1#S6)

v1 §3、§6、Tables 5–7：对照合成 API 新旧实现与独立单测，不把复述 docstring 当成正确调用；测试 CodeLlama 与 DeepSeek Coder 多个 checkpoint，比较提供文档、继续预训练和示例微调。随机更新样本有时也能提高表现，因此原文用它对照「学会答题格式」和「真正吸收版本语义」。由七个 Python 包的合成更新所得，不能推出任意真实依赖升级安全或可直接上线；实际工程仍应做版本锁定和独立测试。映射 `PLATFORM-EVALUATION-SYSTEM`。

### [ViMi](https://arxiv.org/html/2407.06304v1#S3)

v1 §3、§4.1、§4.3/Figs. 6–7、§7：从图片—文本索引以 BM25 找例，把图文同送多模态 encoder 作扩散视频的预训条件，再按多个任务做指令微调。删掉预训检索、改变检索数量和同为 100K step 的微调对照分别回答不同问题；FID/CLIP 与 UCF101 只呈现所测质量，不能证明所有条件主体一致，也不反推大规模检索的端到端成本。内部语料和训练资源约束使配方边界有限。映射 `MULTIMODAL-GENERATIVE-PARADIGMS`。

### [DebUnc](https://arxiv.org/html/2407.06426v1#S3)

v1 §3–5、Table 1、§7：从生成概率估计不确定性；下一轮可以把相对置信度写入 prompt，也可以直接改变对其他发言的 attention 权重。这与单设「大家再辩一轮」不同。主要实验用 Mistral-7B-Instruct-v0.2、同模型同角色、三个 Agent 三轮，比普通辩论并用真值 oracle 作不可部署参照。估计误差与发言顺序会改变结果，抓取 logits、额外调用和白盒 attention 不是黑盒通用选项。映射 `AGENT-MULTI-AGENT`。

### [VideoEval](https://arxiv.org/html/2407.06491v1#S4)

v1 §3–4、Fig. 4、Tables 3–5；只读通用视频表示与评价协议部分。VidTAB 给冻结底座外接适配器／probe 做有限样本任务，VidEB 则测试现成 embedding 对应关系；适配接口和原训练目标都会改变所测信号。V-JEPA-H 的 A100-80G 适配对照说明内存费用和可读出能力要分别描述；任务、video sampling 与 datamix 未完全固定，不从全表排名认定某种模型更强。暂缓类别的结果不用于本窗结论，也不将表内混合平均作证据。映射 `MULTIMODAL-REPRESENTATION`。

### [Mobius](https://arxiv.org/html/2407.06617v1#S3.SS3)

v1 §3.2–3.3/Eqs. 7–9/Fig. 4、§4.1–4.4/Fig. 6：串行结构即使冻结空间权重，时间分支的反传仍穿过空间算子；改为两个状态分支后，通过桥接与融合保留空间条件，但缩短时间权重的反传依赖。作者在 emoji 图像/动图训练上比较串并联，§4.3 配置为 4 张 A100 40GB、每卡 batch 2、梯度累积 2；定性展示不等严格同质，空间/时域融合改动也未独立被控制。只记录梯度路径与代价，不把训练显存推成部署时延。作者为 Tencent WeChat BG 与中科院，实验以独立图像/视频链路进行，未使用或依赖混元。映射 `MULTIMODAL-GENERATIVE-PARADIGMS`。

### [LIONs](https://arxiv.org/html/2407.06542v1#S3)

v1 §3.1–3.4、Tables 3–5、§7：将 Gemma-2B 实验中的 packing／loss mask、offline 偏好量及 online DPO 分开；后者从同一策略采样候选再经 Pair-RM 形成偏好，聊天代理指标在受测配置改善，但 OpenLLM 核心能力不等比例提高。拆开最佳分阶段选项再拼成最终配方，没有穷尽阶段组合，且离线数据混合经经验选择，在线预算另计。只留 `TRAIN-DPO` 的案例，不由最后排名批准通用对齐顺序。

### [SynQT](https://arxiv.org/html/2407.06964v1#S3)

v1 §3、§4.1、§4.3、Tables 1/3/6、§5：独立的小模块合成 task query，再从冻结 ViT 中间表示读取所需信息，而不把可训练适配写入整条主干的反向路径。VTAB-1K 和细粒度分类比较训练内存、任务准确率；新分支有额外投影、FFN 与读取成本，可训练参数可能比其他 PEFT 多。少参数与少反向 activation 是不同优化目标；不能把 ViT 结果当作 LLM 的 KV 或显存结论。映射 `TRAIN-LORA` 的 PEFT 边界。

### [Multimodal Self-Instruct](https://arxiv.org/html/2407.07053v1#S4)

v1 §2–3、§4/Tables 2–4：将图表、路线图、流程图等以程序渲染，并同源构造问题、答案及解释，使合成图和监督信号对齐。LLaVA-1.5-7B 用图表／表格／路线图合成集微调后受训类型改善；外部 ChartQA、MathVista 与未训类型另表，没有把模板内提升一概视为迁移。人工参照仅两人，图形生成模板、视觉复杂度和自动评价会影响结果；不等同真实图表的可靠率。映射 `TRAIN-DATA`。

### [CopyBench](https://arxiv.org/html/2407.07087v1#S5)

v1 §3–5、Tables 3–5：逐字近似与情节事件、人物复现分开，在若干 Llama、Mistral/Mixtral 及闭源模型上比较。指令调优或推理解码干预可降低词面度量，部分非词面指标却不降反升；人工小样本有限校验自动事件 rubrics，开源／专有 checkpoint 的训练数据也未保持固定。这里是 `PLATFORM-EVALUATION-SYSTEM` 的验收分层实例，不判断法律实质相似、训练成员或删除效果。

### [PUZZLE](https://www.usenix.org/system/files/atc24-lei.pdf)

ATC 正式版 §§2–7、Table 2–3、Figs. 8/12：PPO 有 actor、critic、reference、reward 的不同执行状态。阶段内把可并行又不同时冲到峰值的角色做 time-sharing，阶段间根据状态与放置相似性选择搬移方案；生成/训练使用对应 actor 权重，布局转换不是允许异步使用任意旧权重。作者在两套 A100 80GB PCIe/SXM 集群、Dahoas/rm-static、prompt 和输出各 256 下，比较 DeepSpeed-Chat Hybrid Engine 与 PUZZLE-Base，再分看阶段成本；不同模型组合按显存和 GPU 数调整，不能拿跨配置时间批准其他后训练算法。映射 `TRAIN-RLHF`。

### [dLoRA](https://www.usenix.org/system/files/osdi24-wu-bingyang.pdf)

OSDI 正式版 §§4–5、§7/Fig. 9：未合并可让同底座混 batch，却要按 adapter 做增量矩阵计算；热门 adapter 的请求密集时合并有摊薄空间，故以观测阈值和 credit 约束切换。请求长短使同数量副本不均衡，请求 KV 等状态迁移要联动目标 adapter 的放置。32 张 A800 80GB、Llama-2 7B/13B/70B、rank 8、重放生成的 MAF1/MAF2 到达，报告特定 SLO 下每请求平均每 token 时延；不同 vLLM/PEFT/S-LoRA 基线部署语义不全同，不能拼最大倍数或保证所有 rank 的净收益。映射 `INFER-SCHEDULING`。

### [MagPy](https://www.usenix.org/system/files/atc24-zhang-chen.pdf)

ATC 正式版 §§3–6：通过运行时 RefGraph 跟踪 Python 引用与会影响可见行为的值，在实现支持的动态范围内减少图断裂，再向相同的下游编译器交 Torch FX；不是用某个 kernel 速度冒充捕获收益。ParityBench 的 1191 个有限动态模型中 93.40% 能生成完整图；另外八个模型是在相同后端比较图实例化性能，二者不是同一人口。遇到未建模 Python 行为或类型仍可能退回 eager，不主张支持所有可观察副作用。映射 `INFER-TENSORRT-LLM` 的执行图边界。

### [MonoNN](https://www.usenix.org/system/files/osdi24-zhuang.pdf)

OSDI 正式版 §§3–5、§7.1/Fig. 10：整模型单核不是随意串接算子，把资源不相容的 tile 通过并行补偿和分组调优放进同一执行计划，减少 launch 与中间状态的外存往返。A10、T4、A100、不同固定 batch 的静态模型对照有算子支持缺失，较大 batch 下收益边际下降；OPT 的静态参与不等证实动态文本循环、KV 管理或多租户的整图收益。映射 `INFER-TENSORRT-LLM`。

### [USHER](https://www.usenix.org/system/files/osdi24-shubha.pdf)

OSDI 正式版 §§2–3、§5.1/5.5、§6：按 batch 条件测 compute 与 memory 资源需求，先把可能互补的模型归组，再联合选 replica、batch 和 GPU placement；某些有共享权重片段的模型还能合并 operator graph 减少缓存干扰。6 台 AWS p3.8xlarge 的 24 张 V100 测试与多种 GPU 的仿真分开；CNN 与 GPT-2/Llama-2 等是混合负载，Llama-2 的单模型并行由 DeepSpeed 已有方案决定而非 USHER 联合优化。固定集群 goodput 和变规模成本是不同目标，不把仿真规模当物理实测，也不从请求完成 SLO 推 TTFT/TBT 或任意 LLM 共置认证。映射 `PLATFORM-GPU-SCHEDULER`。

### [Pecan](https://www.usenix.org/system/files/atc24-graur.pdf)

ATC 正式版 §§5–6、Table 1：动态利用训练机本地 CPU 与远端 worker，不为解除 data stall 盲目增配远端；把减小表示的变换适度前移以少传数据，重排不以逐操作严格可交换为前提，因此要单独测最终质量。GCP TPUv2-8/v3-8 的 ResNet、SimCLR、RetinaNet、ASR Transformer、tf.data 对照支持特定配置的总成本选择；不是 tokenizer／LLM 预训练 pipeline 的发布保证。映射 `TRAIN-DATA`；六月 artifact 仅先行工件，论文集事件另账。

### [Mooncake v3](https://arxiv.org/html/2407.00079v3#S4)

与 [v2](https://arxiv.org/html/2407.00079v2) 比，v3 新加 §4、Listing 1、Figs. 5–6、Table 1：保留相对到达时间、输入/输出长度及含完整前缀身份的 512-token block ID，不放原始内容。可以在单池假设下比较 LRU/LFU 等，且看到热点集中，即总命中率不能直接推出无搬运瓶颈；模拟的容量—命中结果不能当作任意集群的 goodput，亦未给出通用匿名化保证。PD 分离、KV 调度及 overload 机制并非 v3 首发。映射 `INFER-PD-DISAGGREGATION`；仅保 trace 修订。

### [AdaInfer v3](https://arxiv.org/html/2403.02181v3#S5)

比较 [v2](https://arxiv.org/html/2403.02181v2#S5) 与 v3 §5.2/Table 3、§5.3/Table 4、§5.5：原早退原理仍是用中间层信号和分类器判断是否结束；新 wall-clock 对照给了 MMLU 358、情感 245 条样本的实际时间，区分裁掉的层数和实耗，CRF 在某些同任务训练下会提早停错。与输出 logits 有关的判断开销、硬件和执行配置都影响净时延，不把此 few-shot 协议作为自回归长生成的质量、KV 兼容或服务尾延迟结论。映射 `INFER-DECODE`。

### [AdvPO v2](https://arxiv.org/html/2403.05171v2#S5)

对照 [v1](https://arxiv.org/html/2403.05171v1#S5) 与 v2 §5.1/Fig. 1、§5.2/Fig. 2、§5.3/Table 1：v2 把低开销最后层不确定性与三模型 ensemble 放入同一场景，对照 PPO 中 proxy 随训练继续升、模拟 gold 反而下滑的现象；保守策略优化在试验条件下减轻此趋势，不能把最后层置信区间当成模型实际分布漂移的认证。HH、TL;DR 的 13B gold RM 是模拟参照，不是真值人类；另一个人类辅助评估也不授通用偏好保证。映射 `TRAIN-RLHF`，保评价修订不重授原始方法。

### [BeHonest v3](https://arxiv.org/html/2406.13261v3#S4.T5)

对照 [v2](https://arxiv.org/html/2406.13261v2#S4.T5) Table 5 与 v3 §4/Table 5：v3 增补正/负向指标的 min–max 归一化，GPT-4o consistency overall 从 95.18 改为 96.26；同一行各分项未因此改变，因此不能用综合分差称能力变强或重跑了生产实验。原受测范围限九个模型、十种协议，治理仍需逐项检查自知、非欺骗和一致性，不用该总分作安全 gate。映射 `PLATFORM-EVALUATION-SYSTEM`。

## 5. 缺口与下一步

本窗终态保留项：下列机构历史档案的精确切片在目前公开入口不可重建；不用于正面证据、Books 或无遗漏断言。正文中的已验证项不依赖这些档案。

- Google Research/Pubs 与 Meta FAIR：现有发布新闻/月博客和 Meta Engineering 当日目录能查局部，缺 Google/FAIR 2024-07-10 原始研究日索引或同范围可存档的公告流。取得带日期、正文链接和游标边界的记录后，仅重开相应来源行。
- Z.ai、百度 ERNIE、MiniMax：现有平台变更及模型仓库只能确认若干工程发布，缺 2024-07-10 旧研究站目录或同期官方技术正文。重开条件是可还原当天的原始列表或有日期和可辨版本的官方技术稿。
- ByteDance Seed：英目录三个日期字段仅用于发现，未作为某篇 07-10 首发正文；中英响应总数和可见条目不合。重开条件是能闭合分页 / 过滤语义的当日快照，或针对 IDA-VLM 的 07-10 原始发布正文。已确认 IDA-VLM 的 arXiv 事件为北京 07-11，是窗外线索，不在本报告中再次审阅。
- 混元及指定 OpenReview 条目按授权暂停；仅在用户恢复相应授权后定点重开。

## 6. 复核

复核者：主审（非本日报与 Ch42、Ch72 增量作者）

结论：通过

核对 14 个每日源的实际停止依据、USENIX 的论文单页与 proceedings 开放日期、全部 34 个家族的归入理由及证据链接；24 个 arXiv 首发和 4 个保留修订都能在 07-10 原榜相应栏定位。针对月档边界、Seed 同族元数据、Kimi 资格扩展、早期预印本与 USENIX 工件、撤回/安全/重要修订信号逐项核对；其余排除按推荐负载、编译、语料及多模态应用抽检，不把 708 条目录视为逐篇审阅。以源稿复核 Metron 的播放期限和先记迟滞再复位、MUSE 的连续删除只测所列保留效用，以及 Mooncake trace 热度非集群容量保证；确认该两处书稿实际写入、保留原 SLO 与回退边界。本日仅把 5～6 分中有已确认书稿缺口或冲突的材料加深，不以低分材料重读竞品或其它版本。

V3 格式/一致性、相对引用和变更空白检查通过；未暂存、提交或推送。
