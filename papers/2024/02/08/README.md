# Daily Research — 2024-02-08

**规范：** V3
**窗口：** 2024-02-07 ～ 2024-02-07
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-04T10:58:43+08:00

## 1. 结论

共有 34 个唯一家族，11 项深入、23 项标准审阅。ZeroPP 的分块宽度如何耦合 FSDP 参数复用、激活驻留和空泡，以及 DistiLLM 的回放为何不能脱离蒸馏目标判断，分别融入 Ch38、Ch31，两处均通过独立写后复核；另有 10 项已有覆盖、22 项仅报告。其余材料约束了内容来历声明、长上下文流式压缩的比较分母、记忆的阶段性检索，以及低精度递归能否跨任务保真；不从受限实验外推线上性能。未恢复的目录或日期证据留在 §5，不代表来源无遗漏。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [官方 News RSS](https://openai.com/news/rss.xml)复用非作者本窗 1,444 个可解析时间、北京 02-07 为 0；[厂商原帖](https://x.com/OpenAI/status/1754930271970005161)经平台公开嵌入与[当窗旧帮助页](https://web.archive.org/web/20240206220746id_/https://help.openai.com/en/articles/8912793-c2pa-in-dall-e-3)互证 Web/API 公告 | 受阻 | C2PA 公告按北京时间入选，不推分端实际部署日；现 Research 索引与发布记录不能推出其它研究无发布 |
| SRC-ANTHROPIC | [窗前 Research](https://web.archive.org/web/20240205172420id_/https://www.anthropic.com/research)与[窗后](https://web.archive.org/web/20240207213219id_/https://www.anthropic.com/research)各 32 条研究/新闻路径集合相同；同期 [News 左](https://web.archive.org/web/20240202053334id_/https://www.anthropic.com/news)／[右](https://web.archive.org/web/20240208221243id_/https://www.anthropic.com/news)各 63 条路径集合相同 | 已检查 | 只覆盖两官方入口的同期可见切片；未恢复独立历史子专题目录，索引不外推到全站 |
| SRC-GOOGLE-AI | [DeepMind p6](https://deepmind.google/research/publications/page/6/)跨 02-08、02-06、02-02；Blog 去重与排除不重做。[Research Pubs 窗内快照](https://web.archive.org/web/20240207043104id_/https://research.google/pubs/)和相邻各 15 项，窗内与上邻差分新增为电动车充电网络论文，范围外 | 受阻 | 仅覆盖快照可见前页；缺可按日的完整历史 Publications，#406 已收作者原稿 |
| SRC-META-AI | [历史 Research](https://web.archive.org/web/20240205082526id_/https://ai.meta.com/research/)只有推荐论文和旧 Results 路由；新 Results 同查询的[回放索引邻界](https://web.archive.org/cdx/search/cdx?url=ai.meta.com%2Fresults%2F%3Fcontent_types%255B0%255D%3Dpublication&from=20240201&to=20240214&filter=statuscode%3A200&output=json)为 UTC 02-09；[02-06 标注计划](https://about.fb.com/news/2024/02/labeling-ai-generated-images-on-facebook-instagram-and-threads/)不是上线 | 受阻 | 缺当窗可取的 Publications／Blog 发布切片；现博客排列非单调 |
| SRC-QWEN | [官方博客 RSS](https://qwenlm.github.io/blog/index.xml)的 44 个时间跨过本窗，北京 02-07 为 0；[Qwen1.5](https://qwenlm.github.io/blog/qwen1.5/)标 02-04；72B Chat GGUF 官方历史跨过本窗，未见当窗产物事件 | 已检查 | 按现存博客历史与具名制品核对，不由该分支推其它模型产物 |
| SRC-DEEPSEEK | [DeepSeekMath v2](https://arxiv.org/html/2402.03300v2)对上 #800，复用已独立核。其 [Base](https://huggingface.co/api/models/deepseek-ai/deepseek-math-7b-base/commits/main)、[Instruct](https://huggingface.co/api/models/deepseek-ai/deepseek-math-7b-instruct/commits/main)、[RL](https://huggingface.co/api/models/deepseek-ai/deepseek-math-7b-rl/commits/main) 官方可见提交全在窗外 | 受阻 | 只核具名分支，不能以提交确证公开日；[机构索引](https://www.deepseek.com/news/)和同期快照检索未恢复当窗其它研究目录 |
| SRC-MOONSHOT | [Kimi Platform Blog](https://platform.kimi.com/blog)页脚前止于 2024-05-29；[旧域历史索引](https://web.archive.org/cdx/search/cdx?url=platform.moonshot.cn&from=20240128&to=20240215&filter=statuscode%3A200&output=json)首个 200 邻界为 UTC 02-15，旧域 /blog 无同期索引 | 受阻 | 同期长上下文/模型发布切片仍缺，不记零 |
| SRC-TENCENT-HUNYUAN | 用户暂停，未访问来源或不可拆分材料 | 受阻 | 仅用户明确恢复时重开 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)静态到 2025-12-09；旧站根的历史索引首个邻界为 UTC 02-15，/research、/zh/research 无同期索引；[CogCoM 作者项目](https://github.com/zai-org/CogCoM)与榜 #428 去重 | 受阻 | 缺 2024 研究目录；#428 的论文判断已有局部非作者复核，当前仓不是独立 artifact 日期证据 |
| SRC-BYTEDANCE-SEED | [论文目录](https://seed.bytedance.com/en/public_papers)的 [2024 官方分页](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2024&order_desc=true&count=20&page_token=0)复核至末页；CN/US 的论文及博客分别实得 0/2/47/2 项，北京 02-07 均无返回 | 受阻 | 标称总数 52/43/52/31 与实返不符；不能证明当窗无材料。取得缺失的同期实体或具名研究正文后，仅恢复 Seed 此窗 |
| SRC-BAIDU-ERNIE | [旧产品入口窗前](https://web.archive.org/web/20240206131547id_/https://yiyan.baidu.com/)／[窗后](https://web.archive.org/web/20240208125742id_/https://yiyan.baidu.com/)均为产品壳，无研究/发布链接；[千帆](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/2lktec9ey)确认 ERNIE-Speed-8K 初发 02-05 | 受阻 | 当窗研究与发布目录未恢复，不用产品空壳或现 ERNIE 4.5 仓推断 |
| SRC-XIAOMI-MIMO | [小米 2025 Q1 公告](https://ir.mi.com/static-files/ad8fe815-6b9f-4ee5-bd3c-5a83c1c76f9a#page=3)指出 2025 年 4 月才推出首个开源推理模型 MiMo | 不适用 | 仅指定技术发布线 |
| SRC-MINIMAX | [Research 英文](https://www.minimax.io/blog)到 2025-10-27，[中文](https://www.minimax.cn/blog)到 2025-01-15；2024-02-01～14 定点查同期博客/旧 API 入口的 200 快照，已响应的查询未返回记录 | 受阻 | 未获同期 ABAB 公告或足够的历史切片；CDX 空与访问失败不作零命中 |
| SRC-ARXIV | [本窗全 CS 原榜](https://web.archive.org/web/20240207050557id_/https://arxiv.org/list/cs/new)原件 SHA 对账；436 New、65 Cross、299 Replace，编号至 #800。New/Cross 按主题筛完题名信号并定点读榜摘要／必要正文，Replace 只核具名版本 | 已检查 | [当轮实际停止点](../_sources/daily-20240208/DISCOVERY.md#author-screening)；未把 800 条当逐篇队列，具名日期留项见 §5 |
| SRC-OPENREVIEW | 仅定点追 #7、#8、#207、#692 的同核心版本；[Slot Structured 论坛](https://openreview.net/forum?id=OFF38XvszP)、[INSIDE 论坛](https://openreview.net/forum?id=Zj12nzlQbz)及 Connect Later 的原稿入口要求验证 | 受阻 | 缺具体版本的首个公开时间，未绕过；处理理由及每项恢复条件见 §5 和当日笔记 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Adaptive Blockwise Task-interleaved Pipeline Parallelism](https://arxiv.org/html/2402.03791v1) | 2024-02-07 | 有界的排程块在短激活寿命与 FSDP 参数复用之间选择；2+2+3=7 | 深入完成 | 整合：`TRAIN-PIPELINE-PARALLEL` [Ch38 排程合法性](../../../../books/part-04-training-system/38-pipeline-parallel.md#schedule-abstraction-要先证明依赖合法再比较-bubble)；独立写后通过 |
| [DistiLLM](https://arxiv.org/html/2402.03898v1) | 2024-02-07 | divergence 目标与学生样本回放必须联调；2+2+3=7 | 深入完成 | 整合：`TRAIN-RLHF` [Ch31 样本新鲜度](../../../../books/part-04-training-system/31-rlhf.md#异步-on-policy-distillation-需要-sample-freshness)；独立写后通过 |
| [Can Mamba Learn How to Learn?](https://arxiv.org/html/2402.04248v1) | 2024-02-07 | 稀疏 parity 与键值检索的架构排序不同，有限 hybrid 对照；2+1+3=6 | 标准完成 | 已有覆盖：`MODEL-LONG-CONTEXT` [Hybrid 与迁移](../../../../books/part-02-model/22-long-context.md#hybrid-与迁移明确两类状态怎样共同承担历史) |
| [Self-Discover](https://arxiv.org/html/2402.03620v1) | 2024-02-07 | 把模块组合移到任务级、按样本复用，改变准备/执行预算；2+1+2=5 | 标准完成 | 仅报告：局部 prompt 对照，无等 token 成本或 Agent 执行增量 |
| [Understanding the Effect of Noise in LLM Training Data with Algorithmic Chains of Thought](https://arxiv.org/html/2402.04004v1) | 2024-02-07 | 轨迹写完再破损与错误沿计算传播不宜用同一污染率判断；2+1+2=5 | 标准完成 | 仅报告：小模型合成算法监督，对通用语料不定阈值 |
| [Scaling Laws for Downstream Task Performance of Large Language Models](https://arxiv.org/html/2402.04177v1) | 2024-02-07 | 扩预训练规模时下游 CE 和实际翻译质量可背离；2+1+3=6 | 标准完成 | 已有覆盖：`WORLDVIEW-SCALING-LAW` [Scaling 的适用边界](../../../../books/part-01-worldview/07-scaling-law.md#scaling-的适用边界) |
| [AnyTool](https://arxiv.org/html/2402.04253v1) | 2024-02-07 | 实质评价纠错：候选检索失败不应成为“任务不可解并计通过”的近路；3+2+2=7 | 深入完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [独立参照](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#先验证-benchmark-的-reference-artifact再比较-agent)与[正确停止](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#proactive-agent-必须同时测-actsilent-与-stop)；保留旧协议反例，不新增段落 |
| [Diffusion World Model](https://arxiv.org/html/2402.03570v1) | 2024-02-07 | 用联合片段预测代替逐步累积，用于离线 value expansion；2+2+2=6 | 标准完成 | 已有覆盖：`MULTIMODAL-WORLD-MODELS` [Imagined rollout](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md#imagined-rollout) |
| [QuEST](https://arxiv.org/html/2402.03666v1) | 2024-02-07 | 分别修复时步信息与量化敏感层，改变低位扩散恢复预算；2+2+2=6 | 标准完成 | 仅报告：受限精度/画质工作点，不认证 kernel |
| [VLM-RLAIF](https://arxiv.org/html/2402.03746v1) | 2024-02-07 | 为偏好判定增加片段字幕视图，改变监督信号；2+1+2=5 | 标准完成 | 仅报告：视频局部对照，未建立独立监督真值 |
| [Behavior Critics](https://arxiv.org/html/2402.04210v1) | 2024-02-07 | 目标达成不能替代过程约束验证，定位与建议各有失败路径；2+2+3=7 | 深入完成 | 已有覆盖：`MULTIMODAL-EMBODIED-VLA` [Safety envelope](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#safety-envelope) |
| [CogCoM](https://arxiv.org/html/2402.04236v1) | 2024-02-07 | 监督中间视觉操作，让区域重读成为多轮输入而非只输出解释；2+2+2=6 | 标准完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION` [主动补充 Observation](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#固定表示之后可以按未决-claim-主动补充-observation) |
| [CAST](https://arxiv.org/html/2402.04239v1) | 2024-02-07 | 训练以簇内直读和跨簇摘要分账，代价随分簇形状变化；2+1+2=5 | 标准完成 | 已有覆盖：`MODEL-LONG-CONTEXT` [稀疏选择](../../../../books/part-02-model/22-long-context.md#保留可寻址历史从访问图约束到稀疏选择) |
| [DeepSeekMath v2](https://arxiv.org/html/2402.03300v2) | 2024-02-07 | 重要修订：外部 tool-integrated 基线与比较区间改变；不重复评分 | 深入完成 | 仅报告：不改变 Ch33 的 GRPO 机制，无旧数值需要修正 |
| [LLMCompiler v2](https://arxiv.org/html/2312.04511v2) | 2024-02-07 | 重要修订：WebShop 反例将成功率和端到端时延分开；不重复评分 | 深入完成 | 仅报告：只新增局部反例，未隔离并行与探索；不重复写既有流程层次 |
| [AQLM v2](https://arxiv.org/html/2401.06118v2) | 2024-02-07 | 重要修订：加入超低比特 MoE 质量与另组硬件码本速度对照；不重复评分 | 深入完成 | 已有覆盖：`INFER-TENSORRT-LLM` [码本与执行](../../../../books/part-05-inference-system/49-tensorrt-llm.md#先解码再乘与直接查表是不同算术路径) |
| [OpenAI DALL·E 3 图像 C2PA 公告](https://x.com/OpenAI/status/1754930271970005161) | 2024-02-07 | API 与 ChatGPT 分层来历声明；标准凭据可验证申明而非像素真伪；2+2+2=6 | 深入完成 | 已有覆盖：`PLATFORM-SECURITY` [内容来源证据](../../../../books/part-06-ai-infrastructure/72-security.md#内容来源证据声明统计与归属分别负责)已区分来源声明、消费端和不确定结论 |
| [Low-rank Attention Side-Tuning v1](https://arxiv.org/html/2402.04009v1) | 2024-02-07 | 低秩注意力替代较重旁路，分开可训练参数、基座反传和旁路质量；2+2+2=6 | 标准完成 | 仅报告：Ch30 的适配与运行预算仍分账，ViT 旁路不等价于可合并 LoRA 或 LLM 通用路径 |
| [Neural Rank Collapse v1](https://arxiv.org/html/2402.03991v1) | 2024-02-07 | 定点区分数据簇内散度和 L2 权重衰减如何共同约束后层权重逼近低秩；2+1+3=6 | 标准完成 | 仅报告：Ch5 表示学习的条件性诊断，非 Transformer 剪裁规则或低秩适配容量证明 |
| [Compressed Context Memory v2](https://arxiv.org/html/2312.03414v2) | 2024-02-07 | 重要修订：新增等 KV 条目数的 PG19 流式对照和有限窗口维护；不重复评分 | 深入完成 | 仅报告：Ch45 已分记账、实际读取与状态保真；只用本窗新增评估，不重报早版压缩机制 |
| [HarmonyDream v2](https://arxiv.org/html/2310.00344v2) | 2024-02-07 | 重要修订：新增 DreamerV3 同配置复现对照，核观测/回报损失协调在不同底座的反侧；不重复评分 | 深入完成 | 仅报告：Ch25 的动力学和奖励评价分责不变，合成游戏的训练预算无法批准真实执行 |
| [ReLU² Wins v1](https://arxiv.org/html/2402.03804v1) | 2024-02-07 | 稀疏 FFN 要同时验质量、激活可预测性和底层执行适配；2+2+2=6 | 标准完成 | 仅报告：Ch16/49 的激活与 kernel 分责不变；不从 proxy 选择默认激活或服务性能 |
| [Positional-to-Semantic Phase Transition v1](https://arxiv.org/html/2402.03902v1) | 2024-02-07 | 同模型在数据少时可利用位置捷径，简单生成模型内两解随样本密度交换；2+1+3=6 | 标准完成 | 仅报告：Ch14 的位置与内容两条信号不变；仅取固定合成设定的反例，不写通用相变门槛 |
| [Provably Learning a Multi-Head Attention Layer v1](https://arxiv.org/html/2402.04084v1) | 2024-02-07 | 表达能力不能代替有限样本可学习性；单层多头学习的上界和查询下界分别依赖假设；2+1+3=6 | 标准完成 | 仅报告：Ch15 的头数并非免费能力不变，单层随机序列证明不提供 SGD 训练预算 |
| [Attention with Markov v1](https://arxiv.org/html/2402.04161v1) | 2024-02-07 | 固定两态数据源，绑输入/输出权重影响退化到边缘分布的解是否为局部极小；2+1+3=6 | 标准完成 | 仅报告：Ch17/28 的结构和数据条件要分别验；不据二值源改预训练默认绑权 |
| [Attention Meets Post-hoc Interpretability v1](https://arxiv.org/html/2402.03485v1) | 2024-02-07 | 单层分类器的归因拆出 Value 路径和 Key 所致的重分配，注意力权重不是解释值；2+1+3=6 | 标准完成 | 仅报告：Ch14 的中间权重与下游输出分开，单模型公式不保证任意归因或因果解释 |
| [RL-VLM-F v1](https://arxiv.org/html/2402.03681v1) | 2024-02-07 | 同视觉反馈模型下用成对比较学习 reward，区别直接请求单帧标量与真实任务回报；2+2+2=6 | 标准完成 | 仅报告：Ch26/31 已分视觉证据、偏好代理和真实执行；受限模拟不改执行权限 |
| [Vision Superalignment v1](https://arxiv.org/html/2402.03749v1) | 2024-02-07 | 按弱教师置信调整目标与学生监督的混合，检验增量不只是教师更弱；2+2+2=6 | 标准完成 | 仅报告：Ch31 不从局部视觉分类超过弱教师推出通用对齐或能力上界 |
| [The Instinctive Bias v1](https://arxiv.org/html/2402.03757v1) | 2024-02-07 | 相关但不支持答案的图像与有根据的图像分开比较，揭示视觉相关性不能代证据；2+2+2=6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [配对干净样本](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#judge-的输入扰动必须保留-clean-twin)支持控制输入扰动，不采用规避路径 |
| [Leak, Cheat, Repeat v1](https://arxiv.org/html/2402.03927v1) | 2024-02-07 | 从各评测论文和入口口径重建测试样本潜在暴露，不能把暴露当已进入训练；2+2+2=6 | 深入完成 | 仅报告：Ch66 的数据污染审计仍要区分暴露代理、权威日志和同分母对照；不宣称厂商实际训练数据 |
| [In-context Learning Agents Are Asymmetric Belief Updaters v1](https://arxiv.org/html/2402.03969v1) | 2024-02-07 | 已执行和反事实反馈的行为拟合会反序；强制选择控制又消除不对称；2+1+3=6 | 标准完成 | 仅报告：Ch8 的行为解释不等参数或内部状态机制；任务 framing 是受限反例 |
| [RAP: Retrieval-Augmented Planning v1](https://arxiv.org/html/2402.03610v1) | 2024-02-07 | 对比动作／观测检索视图，切换的独立证据限于受测配置；2+2+2=6 | 标准完成 | 仅报告：`AGENT-MEMORY` Ch77 已分读取资格与事实权限，不因同模拟对照加入执行默认项 |
| [Reinforcement Learning from Bagged Reward v1](https://arxiv.org/html/2402.03771v1) | 2024-02-07 | 分段总奖励与终局奖励的信息粒度不同，将优化目标等价和局部奖励可识别性分开；2+1+3=6 | 标准完成 | 仅报告：`TRAIN-RLHF` Ch31 已分终局拟合与真实 credit；不批准 LLM 奖励拆分或更换 owner |
| [Quantized Approximately Orthogonal RNNs v1](https://arxiv.org/html/2402.04012v1) | 2024-02-07 | 同一递归量化路径的保真门槛可随查询任务、递归长度和状态宽度而变；2+1+2=5 | 标准完成 | 仅报告：`MODEL-LONG-CONTEXT` Ch22 的动力学与历史容量分责不变，非 SSM 或 LLM bitwidth 建议 |

五个修订事件均不重复评分或计作新材料首发；独立复核范围见 §6。

## 4. 证据与知识整合

### [Adaptive Blockwise Task-interleaved Pipeline Parallelism](https://arxiv.org/html/2402.03791v1)

§3 的新增不是拆反向，而是按 `U` 个微批形成可回收的单元，用组内层级参数复用减少 all-gather，同时限制驻留。Table 3 同行中，较小单元以较低峰值换部分吞吐；固定显存、跨节点 FSDP 与通信重叠决定适用域。已在 `TRAIN-PIPELINE-PARALLEL` 的合法性段之后补这项联动，不采用普遍提速。对照、限制及 Books 差异见[首批证据](../_sources/daily-20240208/DISCOVERY.md#续查首批证据与-books-对照)。

### [DistiLLM](https://arxiv.org/html/2402.03898v1)

§3 的 skew loss 改比较分布，而动态学生采样与回放改训练访问状态。Table 3/Fig. 7 在 Dolly 指令设置呈现时间与 ROUGE-L 取舍，回放并非无退化；Table 4 换其他 loss 又有不同损失。已在 `TRAIN-RLHF` 的样本新鲜度附近补同目标、同 teacher 和数据的新鲜 rollout 对照，不给默认比例，不把训练时间代理写成部署降本。见[首批证据](../_sources/daily-20240208/DISCOVERY.md#续查首批证据与-books-对照)。

### [Can Mamba Learn How to Learn?](https://arxiv.org/html/2402.04248v1)

Table 3 的 vector MQAR 中纯 Mamba 明显失准，部分 hybrid 接近 Transformer；Fig. 5 的小维度 sparse parity 却反向。它不是任意任务上的预训练能力或复杂度结论。现 Ch22 已把压缩背景与显式访问分工、保留显式历史作为回退；这组受控探针不要求调整正文。

### [Self-Discover](https://arxiv.org/html/2402.03620v1)

§3 的任务级结构可复用于同类实例；Table 1 的 MATH 收益弱于 BBH。§4.3 的两项 BBH 对照只数每任务三次准备加每实例一次执行，长输入/输出成本不知，不能当 10–40 倍端到端降本。机构页只有摘要并指回 arXiv，在现有证据下保留 02-07 官榜归属；无独立更早全文或代码运行证据。

### [Understanding the Effect of Noise in LLM Training Data with Algorithmic Chains of Thought](https://arxiv.org/html/2402.04004v1)

v1 §3–4 用 TInt 造加减乘除及中位数轨迹。Pythia-410M 的受控微调对写完后局部数字污染比在计算发生时注入、继而改变所有后继状态的污染更稳健，few-shot prompt 又更敏感。两种强度的分母不同，动态还会改变 trace 长度和终止方式。仅用来提醒数据审阅区分局部破损与错误传播，不从 20,000 条合成训练和同分布测试批准真实 CoT 噪声阈值。

### [Scaling Laws for Downstream Task Performance of Large Language Models](https://arxiv.org/html/2402.04177v1)

v1 Fig. 1–4 在 MC4 语言混合和 WMT 微调条件下，较小规模拟合、较大预训练规模留出检验。部分 en→fr 条件中下游 CE 仍降而 BLEU 拟合破裂，en→de 未一律出现同问题。只采“规模外推需固定预训／下游域、监督预算与任务尺子”的反证；Ch7 已从数据 mixture 的 regime change 和平均 loss 的边界说明此处，不加入通用新拟合公式。

### [AnyTool](https://arxiv.org/html/2402.04253v1)

v1 §3.2 随机 API 候选的 99.0% 是作者在其采用的旧评分实现观察到的反例，不是所有 ToolEval 变体。对照 [ToolLLM v2 附录 A.5](https://arxiv.org/html/2307.16789v2#A1.SS5)，旧规则试图给正确停止/拒答信用，也会把捏造成功判失败，并非所有不可解一律判对。新指标先人工筛出可解子集再判最终完成，不能据此评价真实不可解时的合理退出；GPT-4 judge、API 实际可用和预算仍需分开。Ch66 已要求在固定工具和设施条件下保留可运行的独立参照，不让被测失败轨迹决定题目可解性；正确停止也有独立行为项。本文提供工具筛选的具体反例，不复制通用规则。见[第二批证据](../_sources/daily-20240208/DISCOVERY.md#续查第二批三项原件)。

### [Diffusion World Model](https://arxiv.org/html/2402.03570v1)

§3/4 以当前状态、动作与目标回报为条件联合生成未来状态和奖励，接到离线 critic；不自行生成未来动作，也不跳过去噪迭代。D4RL 的 9 个仿真任务中延长片段并非都提高实际回报。Ch25 已分开状态递归、训练想象轨迹和在线闭环消费，不增加“扩散可替任意动作模拟”结论。

### [QuEST](https://arxiv.org/html/2402.03666v1)

§3.3 与 Tables 5–7 把扩散时间嵌入、注意力敏感层与教师重构监督分开，Stable Diffusion v1.4 的 W4A4 CLIP 分低于 FP，准备成本对照不等去噪执行速度。保留这组配置下的质量边界，不改通用量化执行规则。

### [VLM-RLAIF](https://arxiv.org/html/2402.03746v1)

§3.2、Table 5 支持片段字幕能改变自评偏好及下游若干视频问答分项；三段较一段并非所有指标更好。不能由额外上下文推出标签正确、低成本或安全性，也不把全流程的 SFT 和偏好数据预算变化归给字幕。

### [Behavior Critics](https://arxiv.org/html/2402.04210v1)

§§4–5 的过程反例把已达成目标与遗漏/误认不当事件分开。Table 1 的完美定位是诊断条件，不是可部署 sensor；闭环展示中，有反馈仍可能因为归因描述不够明确而改错方向。Ch26 已保留独立监视和可信后备，不从评论质量外推物理安全。

### [CogCoM](https://arxiv.org/html/2402.04236v1)

§2.3 把裁剪后的图像和有限 KV 历史交给下一轮，让视觉动作真正改变观测；TextVQA、grounding 和轨迹正确不互相替代。§5 的定位错误和重复编码是必要反侧；Ch23 已解释为何回读只能增加当前可见信息，不授证据真值。

### [CAST](https://arxiv.org/html/2402.04239v1)

§3.4 把簇内范围与跨簇摘要预算分开，满覆盖下不将两个分簇参数都当与输入长无关；§5 的 LRA 对照和限制不包含自回归解码。Ch22 已覆盖读取图、跨簇关系与任务质量回退。这六项的配置、反侧和 owner 对照见[具名榜余项证据](../_sources/daily-20240208/DISCOVERY.md#续查具名原榜余项)。

### [DeepSeekMath v2](https://arxiv.org/html/2402.03300v2)

v2 新列 SeaLLM-v2 7B 的 CoT 对照，并修改 MAmmoTH 70B 的 tool-integrated GSM8K/MATH；MATH 基线由 21.1% 变 41.8%，不是 DeepSeekMath-RL 7B 自身 58.8% 变动，也不是 §4.1 的 GRPO 组内基线变动。不同模式不拼接；名义差异没有同重试/工具预算或完整评估 lineage，不是 GRPO 单项收益。Ch33 未承载该旧表数值，只更正本日引用。见[原表差额](../_sources/daily-20240208/DISCOVERY.md#重要修订预检deepseekmath)。

### [LLMCompiler v2](https://arxiv.org/html/2312.04511v2)

WebShop（GPT-4-0613、500 例）比 ReAct 的任务成功率更高、时延却更长；多探索与 planner 同时变化。该反侧修订了“并行即净加速”的读法，而非重新发布 v1 的调度 DAG。其他 baseline 的论文转录数据不能视作同场对照。`AGENT-WORKFLOW` [并行 Workflow](../../../../books/part-07-agent/81-workflow.md#并行-workflow-需要分离-dagtaskplacement-与-commit)已把执行重叠与协调成本分开；本窗只记录这组新证据，不重写生命周期。见[版本证据](../_sources/daily-20240208/DISCOVERY.md#续查两项具名-replace)。

### [AQLM v2](https://arxiv.org/html/2401.06118v2)

Table 3 新增约 2-bit 的 Mixtral 质量，仍不及原 16-bit。Table 4 的 RTX 3090 matvec 快点与质量表码本不一定同配置；CPU 比 FP32，不能与 GPU 的 FP16 基线拼排行。端到端数据在附录 H 针对 Llama 2，不外推成 Mixtral throughput。Ch49 已要求码本、layout、shape 和质量/完整执行同时验收，本修订未证明新的 MoE 路由或执行合同。见[版本证据](../_sources/daily-20240208/DISCOVERY.md#续查两项具名-replace)。

**OpenAI C2PA 接口说明的历史原件。** [本窗回放](../_sources/daily-20240208/DISCOVERY.md#机构补证openai-c2pa)支持当时 Web/API 的图像产物及 ChatGPT 附加产品 manifest，不支持移动端同日全量、文本或语音覆盖。原件可见不等于精确上线日期；下节以厂商原帖确立公告事件，不另计帮助页。

### [OpenAI DALL·E 3 图像 C2PA 公告](https://x.com/OpenAI/status/1754930271970005161)

平台[公开嵌入回传](https://publish.twitter.com/oembed?url=https%3A%2F%2Ftwitter.com%2FOpenAI%2Fstatus%2F1754930271970005161&omit_script=true)的作者为 `OpenAI`，原帖标识按 Snowflake 为 UTC `2024-02-06T18:09:16.522Z`（北京时间 02-07），区别于 01-15 宣布计划。原帖称 ChatGPT 与 API 生成图像包含 C2PA；当窗[旧帮助页原件](https://web.archive.org/web/20240206220746id_/https://help.openai.com/en/articles/8912793-c2pa-in-dall-e-3)进一步区分 Web/API 已宣布的路径与移动端后续 rollout 计划。API 的 manifest 说明生成器来源，ChatGPT 另给交付产品声明；消费者应分别核验来源和交付，不把凭据当内容真值、权属或生成覆盖率。帮助页文件大小仅是示例，不推端到端开销；声明、验证和存储仍有成本，缺证只表示未核实。只认公告事件，不由此推后台启用秒或移动端全部生效；Ch72 现文已覆盖这组分责。

### [Low-rank Attention Side-Tuning v1](https://arxiv.org/html/2402.04009v1)

#340 New。[§§3–4](https://arxiv.org/html/2402.04009v1#S4)中基座是冻结的特征提取器，旁路消费中间层但不回传至主干；普通 LoRA 即使冻结权重，若适配器插在层内，仍要沿主干传输入梯度。新增是把既有 Ladder 旁路压为薄注意力、移去旁路 FFN 的可行性，不是发明 side-tuning。[表 1](https://arxiv.org/html/2402.04009v1#S4.T1)同 ViT-B/16、IN21k 预训和 VTAB-1K，batch 32 时 LAST/LoRA/LST 分别为 1.33/3.40/2.65 GB，组均准确率 76.5/74.5/74.3，但 LAST 可训练参数 0.66M 高于 LoRA 0.29M，部分单任务亦反退。[附表 7](https://arxiv.org/html/2402.04009v1#S3.T7)同 TITAN Xp、224×224、无混合精度，测训练而非推理。基座前向、中间特征与不可直接并回基座的旁路仍付费；只支持该视觉适配选择，不推全部 LLM PEFT 或部署收益。

### [Neural Rank Collapse v1](https://arxiv.org/html/2402.03991v1)

#335 New。[§3.2 定理 3.4](https://arxiv.org/html/2402.03991v1#S3.SS2)是带正 L2 惩罚的非线性逐层网络在损失驻点的条件界：用前层样本与标签在 K 个簇内的散度控制后层权重到 rank ≤ K 集合的距离。精确坍缩时可从有限中心的梯度秩得到后层约束；非零散度时只保证逼近，正则强度出现在分母，但常数和训练得到的表示也随工作点变化。[图 1/3](https://arxiv.org/html/2402.03991v1#S6.F1)跟踪合成和 MNIST 全连接网的谱尾，非语言模型训练的实际秩、剪裁后质量或端到端提速。只报告为何小簇内变化与权重衰减要合看，不能从权重谱直接定 LoRA rank 或压缩安全阈值。

### [Compressed Context Memory v2](https://arxiv.org/html/2312.03414v2)

#692 Replace；[历史](https://arxiv.org/abs/2312.03414v2)定位本窗 v2（UTC 02-06 05:53:02 提交）。[v1](https://arxiv.org/html/2312.03414v1)已有条件 LoRA、压缩 token 和在线 KV 压缩；只认 v2 新[流式图和写入示意](https://arxiv.org/html/2312.03414v2#S4.F9)的差额。LLaMA-7B / PG19 validation，最大 KV 160、CCM 8，每次 64→2；超出 CCM 预算逐出最旧摘要，短窗仍直接读取。作者把 StreamingLLM 调到每步相同 KV 条目数，在这一配置下报告 PPL 反侧；示意图的 4/8 是说明，不是实测配置。等条目不是等预训练/适配成本、等物理访问或同 SLO，不能以 PPL 证明超长任意回读。另见[会议稿](https://proceedings.iclr.cc/paper_files/paper/2024/hash/97dc07f1253ab33ee514f395a82fa7cc-Abstract-Conference.html)同一技术，[OpenReview](https://openreview.net/forum?id=64kSvC4iPg)验证页停止；记录当窗 arXiv 确版增量，不认定跨站最早出现。

### [HarmonyDream v2](https://arxiv.org/html/2310.00344v2)

#639 Replace；[历史](https://arxiv.org/abs/2310.00344v2)定位本窗 v2（UTC 02-06 13:40:35 提交）。[v1 §3–4](https://arxiv.org/html/2310.00344v1#S3)已有观测与奖励损失加权及 DreamerV2 反侧，非本窗新机制。[v2 图 7、附录 E.1](https://arxiv.org/html/2310.00344v2#A5.SS1)才加入 Atari 100K，官方配置复现的 DreamerV3 与协调版同用 100K 策略步、5 seeds，定期用 100 episodes 评分，归一均值 108%→136.5%、中位数 42%→67.1%；前者是同文复现对照，不用原 DreamerV3 报告 112% 代替，且并非 26 个环境逐一都改善。新证据是换基座/负载后验证观测与奖励目标的配比，不是部署可靠性。计算、独立任务回归和真正环境反馈仍要另验，Ch25 不据此改真实动作权限。

### [ReLU² Wins v1](https://arxiv.org/html/2402.03804v1)

#243 New。[§5](https://arxiv.org/html/2402.03804v1#S5)分别测截断后质量、预测召回与硬件友好性；ReLU 类的精确零和 SwiGLU 的小幅输出不是同一种可跳过条件。[附表 2](https://arxiv.org/html/2402.03804v1#A1.T2)的 1B 模型，ReLU²/SwiGLU/ReLU 的八任务均值为 50.48/50.53/48.85，ReLU² 在 ARC-C 仍低于 SwiGLU（31.66 vs 34.04）。[图 5](https://arxiv.org/html/2402.03804v1#S5.F5)固定预测保留 top 20% 时，ReLU² 和 ReLU 召回相近；不能只把质量数字和另一个召回工作点拼接。预测器本身约 FFN 大小 6%，还需索引、稀疏聚合及 workload 实测，不把 proxy 当端到端提速。

### [Positional-to-Semantic Phase Transition v1](https://arxiv.org/html/2402.03902v1)

#289 New。[§5.3、图 2–4](https://arxiv.org/html/2402.03902v1#S5.SS3)对共享低秩 Q/K 的单层学生与混合 teacher，在序列长 2 等给定设置下，按样本数/维度改变候选解的比较，位置型和内容型两支的损失排序可反转。数值例用已知位置或 teacher 方向初始化，不证明一般训练会从一个机制自然跳到另一个；[附录 B.5](https://arxiv.org/html/2402.03902v1#A2.SS5)写明非凸全局对应的严格证明仍未完成。合成条件、初始化和有限维控制不可移植为普通 LLM 的样本阈值或训练阶段。

### [Provably Learning a Multi-Head Attention Layer v1](https://arxiv.org/html/2402.04084v1)

#375 New。[定理 1.2](https://arxiv.org/html/2402.04084v1#S1.Thmtheorem2)在均匀 ±1 序列、能观测未知单层的输出与头参数非退化时，给出 `(kd)^O(m^3) × log(1/δ)` 时间上界，其中 `k` 是序列长度、`d` 是输入宽度、`m` 是头数、`δ` 是允许的失败概率。误差是输入分布上的层输出误差，不是各头的唯一解释。[定理 1.3](https://arxiv.org/html/2402.04084v1#S1.Thmtheorem3)对应最坏情形，甚至 `k=2` 时统计查询数或所需精度也要在 `m` 上付指数代价；到一般算法的困难再依赖 LWR 变体假设。两侧不是同一假设集，不互证训练不可能，也不是 SGD 或交叉熵下的计算成本。

### [Attention with Markov v1](https://arxiv.org/html/2402.04161v1)

#401 New。两态一阶 Markov 源上，设 `p=P(1|0)`、`q=P(0|1)`，两项条件转移概率之和可以大于 1。[定理 2](https://arxiv.org/html/2402.04161v1#Thmtheorem2)在 `p+q>1` 时给一处 tied 模型坏局部极小，输出退到不看历史的平稳边缘；[定理 4](https://arxiv.org/html/2402.04161v1#Thmtheorem4)相同参数嵌入 untied 空间后成为鞍点。[图 2](https://arxiv.org/html/2402.04161v1#S3.F2)不等同普遍摆脱坏解的保证。收益是定位何时结构约束和序列相关性相撞，代价是改变参数共享、更多自由度与再训练；只适用于文中的简化模型，不据此决定多层 LLM 是否绑词嵌入。

### [Attention Meets Post-hoc Interpretability v1](https://arxiv.org/html/2402.03485v1)

#462 Cross；[v1 历史](https://arxiv.org/abs/2402.03485v1) UTC 02-05 19:56:56，按 arXiv 榜日规则最早名义界 UTC 02-07 01:00，同 DOI [DataCite](https://api.datacite.org/dois/10.48550/arxiv.2402.03485) `arxiv.content/findable` 登记 UTC 02-07 02:16:57，区间均在北京时间 02-07。[定理 4.1](https://arxiv.org/html/2402.03485v1#S4.Thmtheorem1)对单层注意力分类器的梯度，第一项是按权重的 Value 路径，第二项是 Key 改变后与聚合 Value 对比的权重重分配；相同权重不意味着同样的输出影响。[定理 5.1](https://arxiv.org/html/2402.03485v1#S5.Thmtheorem1)对 LIME 还需给定扰动、采样与渐近假设。梯度或多次模型扰动都付费；公式不推普遍因果说明、解释质量或多层生成的唯一归因。

### [RL-VLM-F v1](https://arxiv.org/html/2402.03681v1)

#171 New。[§6、图 4](https://arxiv.org/html/2402.03681v1#S6.F4)在同模拟任务、同 policy 超参下，比较用同 VLM 成对判断图像进展再训 reward，或者让 VLM 给单帧连续分数再拟合。作者 7 个任务、3 seeds，成对方法胜过单帧评分，在 6 项达到或超过由原任务规则给偏好的一组；折布任务改用 GPT-4V（其余为 Gemini-Pro），不能把跨任务差当相同评价器的可比效果。图片反馈和代理 reward 不代每步真实状态，采样/标注/拟合与独立环境回归仍费，只记录普通模拟反馈选择。

### [Vision Superalignment v1](https://arxiv.org/html/2402.03749v1)

#211 New。[§§3–4](https://arxiv.org/html/2402.03749v1#S3)比较固定混合和依据弱教师置信调整的蒸馏目标；关注分数落差而非“弱者对齐强者”的命名。[表 2](https://arxiv.org/html/2402.03749v1#S4.T2)同 CIFAR-100，ShuffleNet-V1 教师 72.40，ResNet32×4 学生 79.90，AugConf 80.62、AdaptConf 80.99；学生本来已超教师，不能把 80.99 对 72.40 的全部差额归给目标设计。教师监督、额外训练和小幅同组差的复验都要计入，不把局部视觉分类等同开放模型安全或无真标签的一般结论。

### [The Instinctive Bias v1](https://arxiv.org/html/2402.03757v1)

#217 New。[§3、表 2](https://arxiv.org/html/2402.03757v1#S3.T2)给普通问答配置事实图与相关但不支持答案的图，以配对准确率差核模型是否误用视觉相关性；自然图组 GPT-4V/Qwen-VL/LLaVA-7B 平均 accuracy drop 0.32/0.29/0.02。较小跌幅也可来自事实图和对应条件下本来就低的准确率，需联读图 4/附表，不能据 drop 单独排鲁棒性。真值/相关性标注、分层采样与推理重复都要计价；只采用防御性的输入证据核查，不扩展到规避细节或域外识别。

### [Leak, Cheat, Repeat v1](https://arxiv.org/html/2402.03927v1)

#305 New。[§§4–5](https://arxiv.org/html/2402.03927v1#S5)从 255 篇筛成 212 篇相关，由论文明确写的产品入口、样本数量和当时数据处理政策回溯暴露可能；90 篇涉及 263 个数据集、约 4.7M 是作者按跨论文重叠假定的暴露估计，不是经厂商确认的训练集合。18 个有重叠的数据集用最大提交量作为合并估计，图 4 另查评测样本数不等，公平性与泄漏风险不共用一个证据分母。论文覆盖偏差和未公开日志限制结论；审计、去重、闭源验证都付费，不从风险指示认定已污染或量化厂商性能影响。

### [In-context Learning Agents Are Asymmetric Belief Updaters v1](https://arxiv.org/html/2402.03969v1)

#324 New。[§4–5、图 3/4](https://arxiv.org/html/2402.03969v1#S5.F4)对受控双选任务比较自选、未选择选项的反事实结果和强制告知结果：从选择获得的正负误差不对称，在反事实反馈反向，强制选择条件拟合趋于对称。附录 B 用行为拟合比模型，系数是描述选项分布的代理，不是 transformer 参数更新或内部信念真值。提示、提供的反馈人口和行为拟合成本都改变外推边界；只保留按反馈来源分层的实验判断，不据此改 Agent 默认策略。

### [RAP: Retrieval-Augmented Planning v1](https://arxiv.org/html/2402.03610v1)

#130 New。[§5 表 4](https://arxiv.org/html/2402.03610v1#S5.T4)同 GPT-3.5、ALFWorld、最多三次试验，动作键 RAPact 为 82.1%，表注所称仅观测的 RAPobs 为 84.3%，图像观测的 RAPclip 为 86.6%，完整 RAP 为 85.8%。正文将该组用于说明切换视图，但表注未把 RAPobs 定义为切换，因此不把两行差额归给动态切换。[表 5](https://arxiv.org/html/2402.03610v1#S5.T5)是另一组 WebShop、Llama2-13b，RAPobs 才明确在动作检索上增加观测，成功率 33.0% 不变而 score 由 68.6 到 69.0。同表两指标分列，不能同 ALFWorld 拼一个效果。经验采集、embedding/检索、重试与整段上下文仍要付费；旧经验不验证当前实体、权限或物理执行。

### [Reinforcement Learning from Bagged Reward v1](https://arxiv.org/html/2402.03771v1)

#225 New。[§3、定理 1](https://arxiv.org/html/2402.03771v1#Thmtheorem1)在有限时域、连续子段划分轨迹且段标签真是原逐步奖励之和时比较两个最优策略集合；相同总目标不使训练拟合出的每步 reward 成为真值。[表 1](https://arxiv.org/html/2402.03771v1#S5.T1)四个 MuJoCo 环境、六次试验、每次训练 100 万步；Narrow/Broad 同时变段长区间与奖励区间（25–200 / ±10 对 100–200 / ±40），不可由两行差归因给段长。[图 5](https://arxiv.org/html/2402.03771v1#S5.F5)另比包含或去掉预测分支的 reward model；拟合、环境采样和双向读取整段都需计费。只取受限任务里的监督粒度选择，不外推在线逐步反馈或真实责任。

### [Quantized Approximately Orthogonal RNNs v1](https://arxiv.org/html/2402.04012v1)

#342 New。[§4、图 2](https://arxiv.org/html/2402.04012v1#S4.F2)和[§5、图 3](https://arxiv.org/html/2402.04012v1#S5.F3)比较正交投影后量化的 QAT 与后训练量化或仅约束的 STE。Adding 是长度 750、隐宽 170，STE-Bjorck/STE-projUNN 在 2 或 3 bit 已胜朴素基线；Copy 是长度 1020、隐宽 256，同两方法需至少 5 bit 才收敛，PTQ 在受试至 9 bit 仍退化；[附录 E/F](https://arxiv.org/html/2402.04012v1#A6.F11)更长 Copy 下到 6 bit 才及朴素基线。不同任务/宽度不用于归因某个统一阈值；训练正交约束、投影及硬件执行分别计费，不由 recurrent weight bitwidth 推状态/激活位宽、吞吐或生产安全。

## 5. 缺口与下一步

以下为本窗终态保留项，不支持正面证据、Books 或无遗漏断言；仅按各自条件定点重开。

- **本窗终态保留项：外部来源。** OpenAI、Google、Meta、DeepSeek、Moonshot、Z.ai、Seed、百度文心、MiniMax 未恢复完整的同期目录，Anthropic 仅覆盖两对目录快照的可见范围。仅在取得[各源列明的同期目录、分页缺口或具名发布正文](../_sources/daily-20240208/DISCOVERY.md#作者交接机构档案的实际停点)时局部重开；无正面候选、Books 改动或覆盖保证来自这些空处，Seed 实返与声明分母不符也不记作零命中。
- **外部日期缺口：** #7 Connect Later、#8 Slot Structured World Models、#207 INSIDE 有同核心早稿或会议稿线索，未取得可复查的首次公开版本／差额，不进 §3/§4 或 Books；只在取得同 ID 的带公开时间版本或可定时的首末原件时重开。#222 MobileVLM V2 的窗前发布线索已定位，不收整套首发；仅当能证明论文内具有当窗初次可见的技术或实验增量时重开该增量。详见[日期原件和版本锚点](../_sources/daily-20240208/DISCOVERY.md#author-screening)。
- **日期保留边界：** Self-Discover 只在发现带可验证早于官榜的同核心公开全文时重开。OpenAI C2PA 已恢复当窗厂商公告，未恢复实际部署时间；只有带日期、按产品端区分的厂商启用记录才可扩结论，并不阻塞公告审阅。CCM 的本窗 arXiv 修订与同题会议稿不重复；会议附件若补到可定位的早期可公开版本，只重核流式增量归属。
- **范围限制：** 混元继续暂停，未查不代表零命中。

## 6. 复核

复核者：主会话（非本日报作者）
结论：通过

独立复核覆盖 §3–4 的 34 个家族与五项版本差额，按原榜与必要证据核了日期、准入、受测设置、反例和 Books 处置。早轮代表包括 TInt 图 7 的污染单位差异、下游 Scaling 图 3/4 的 CE 与 BLEU 分离、AnyTool 的新旧分母、DWM 表 4.2 的片段长度反侧，以及 CAST 不具备自回归 Decode 版本的限制。后轮核了 C2PA 的原帖与同期帮助页、Cross #462 的 arXiv 提交史和 DataCite 登记区间、两个新增修订的旧版与新版对照，并校正了 RAP 表 4 与表 5 各自的变量、Markov 条件概率之和以及多头学习置信项。不把实验代理转成实现或产线保证。

复核 §2 的可见历史切片和 Seed 实返限制；按原因抽验 #24 多查询组合、#143 十库原型、#760 无正文差额和 #765 非机制修订，#674 仅核安全排除的身份。复核 §5 具名早稿及短缺原件，不重访验证墙，也没有逐条审阅 800 个原榜条目。保留项不作正面证据、Books 或无遗漏判断。

已独立读 Ch38 与 Ch31 两个实际新增段及完整相邻段，分别复验 ZeroPP v1 §3 和表 3、DistiLLM v1 §3/§5 与表 3/4。分块参数不许承诺必能掩盖通信；回放不授通用比例，也不能替相同蒸馏目标下的新鲜学生样本对照。两处写后通过。V3 结构及一致性校验与 Git 空白检查通过，不代替语义复核。
