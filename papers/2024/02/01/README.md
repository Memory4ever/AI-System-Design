# Daily Research — 2024-02-01

**规范：** V3
**窗口：** 2024-01-31 ～ 2024-01-31
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-04T11:56:44+08:00

## 1. 结论

1 月 31 日的官方 CS 公告原榜共 654 个位置（New/Cross/Replace 为 390/41/223）。本日入选并审阅 18 个材料家族，含 3 个重要修订。Dally 把可放宽的拓扑等待与按作业进度分配 offer 拆开；Qwen 早期差分说明生成停止和文本何时可发送需要分别验收，两处长期判断已进入 Ch63 和 Ch42 并通过独立写后复核。MT-Eval 等已有覆盖未重写；设备、模型指标和防护评价保持原证范围。无法恢复的同期来源与具名版本见 §5。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [同期 Research 原索引](https://web.archive.org/web/20240131194027id_/https://openai.com/research)首列 Preparedness，正文官方日期 01-31；同期两端 Blog 首条均为较早的 embeddings/API；[API 变更](https://developers.openai.com/api/docs/changelog)夹界 02-01/01-25 | 已检查 | 日期为原厂 date-only；目录回放捕获不作精确发布时间，不推及当时未上目录内容 |
| SRC-ANTHROPIC | [Research 同期回放](https://web.archive.org/web/20240131175852id_/https://www.anthropic.com/research)一月条目标 01-14；News [01-23](https://web.archive.org/web/20240123004341id_/https://www.anthropic.com/news)与[02-02](https://web.archive.org/web/20240202053334id_/https://www.anthropic.com/news)实读，各 63 个同一 /news/ 链接，两端最新均为 01-14 | 已检查 | 同期列出的 News/Research，无同窗条目；不覆盖未上目录或两次捕获间已撤回的发布 |
| SRC-GOOGLE-AI | [一月 Blog](https://research.google/blog/2024/01/)到 01-26/23；[DeepMind Publications](https://deepmind.google/research/publications/page/6/)跨 02-01/01-26；[Google Publications 同期目录](https://web.archive.org/web/20240202191750id_/https://research.google/pubs/)与 01-24 回放对照后，定点追查相关轮换条目；MobileDiffusion 仅收部署计时 | 受阻 | 仅隔离两个无法定日的原件；目录变化不证明首次公开，具体限于 §5 |
| SRC-META-AI | [01-29 Research](https://web.archive.org/web/20240129125156id_/https://ai.meta.com/research/)与[02-05 Research](https://web.archive.org/web/20240205052550id_/https://ai.meta.com/research/)均为相同 6 条旧精选；[Engineering 一月](https://engineering.fb.com/2024/01/)所见相邻技术条目在 01-18/01-11；CodeLlama 70B 源仓及工件在窗口前 | 受阻 | 旧 `See all publications` 跳登录/临时限制；需可读的同期完整目录或原发布，不由 6 条精选推零 |
| SRC-QWEN | [旧 Qwen 源仓](https://github.com/QwenLM/Qwen)日内主线新增流式 stop 支持及 TRT 构建配方；[Qwen1.5 作者首发页](https://qwenlm.github.io/blog/qwen1.5/)为 02-04，Qwen2 仓库邻窗 API 空，旧选列论文入口不当完整清单 | 已检查 | 流式 stop 兼容性列为作者候选；未运行历史服务，不认证模型或容器发布 |
| SRC-DEEPSEEK | [研究与动态](https://www.deepseek.com/news/)“查看全部”数据跨 01-11 DeepSeekMoE / 02-05 DeepSeekMath；MoE、Coder、LLM 三仓同日期 fence 实查无当日提交；[API 日志](https://api-docs.deepseek.com/updates/)到 05-17 | 已检查 | 研究索引与三仓限定范围；API 日志不覆盖本窗，未当独立历史零检索 |
| SRC-MOONSHOT | [作者回顾](https://platform.kimi.com/blog/posts/kimi-latest)明确 01-31 公测与 `moonshot-v1` 最高 128k，仅产品史；现 changelog 止于 04-30，两早期官方 repo 未见邻窗 commit | 已检查 | 无可采用的同时期机制披露；只有新增同期官方技术原件才重开，不以接口容量推质量或实现 |
| SRC-TENCENT-HUNYUAN | 延续用户暂停，未访问 | 受阻 | 仅明确解除暂停才核查，不等于零 |
| SRC-ZAI | [官方回顾](https://www.zhipuai.cn/zh/news/8)确认为 01-16 首发 GLM-4；[ChatGLM3](https://github.com/zai-org/ChatGLM3/commit/cb306a79)当窗为说明和依赖，[Python v4 SDK](https://github.com/MetaGLM/zhipuai-sdk-python-v4/commit/afc42d4d62)当窗只改类型标注，均不入选 | 受阻 | 官方 Research/发布说明不覆盖本窗，旧开放平台回放未取到本窗发布正文；见 §5，非零断言 |
| SRC-BYTEDANCE-SEED | 官网 [Publications 的 2024 公开筛选结果](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&page_token=0&count=20&order_desc=false&publish_year=2024)按最早端跨 01-19/02-23；英文 Blog 的 2024 筛选实翻至 `has_more=false`，可见条目为 10-11、12-12 | 已检查 | 只限定该目录与公开英文筛选，不推及其他发布渠道或总数字段和返回语种切片不一致部分 |
| SRC-BAIDU-ERNIE | [千帆模型动态](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/flxu4ej5u)跨 02-01/01-25；[研究目录](https://ernie.baidu.com/zh/research/)全部 DOM 卡片 17 条、最早 2025-06-30；[官方 ERNIE 仓](https://github.com/PaddlePaddle/ERNIE)邻窗主分支无提交 | 已检查 | 当前技术博客未保存本窗条目；模型动态与仓库限定覆盖，不证明旧博客无删失或其他发布为零 |
| SRC-XIAOMI-MIMO | [小米 2025 Q1 官方公告](https://ir.mi.com/static-files/ad8fe815-6b9f-4ee5-bd3c-5a83c1c76f9a#page=3)记 MiMo 首个开源推理模型于 2025 年 4 月推出 | 不适用 | 仅限 MiMo 技术发布线 |
| SRC-MINIMAX | [旧开放平台](https://web.archive.org/web/20240129143742id_/https://api.minimax.chat/)同期回放只含应用壳；[abab 6.5 官方公告](https://www.minimax.io/news/abab65-series)为 04-17；[Lightning Attention-2](https://arxiv.org/abs/2401.04658)的版本均早于本窗 | 受阻 | 未获得旧平台的当窗发布正文；见 §5，不由应用壳或现代目录推零 |
| SRC-ARXIV | [官方 CS 原榜](https://web.archive.org/web/20240131020309id_/https://arxiv.org/list/cs/new)三段止于 #654；按主题筛选、定点比 5 项 Replace，具名安全与防护条目已逐项处置 | 已检查 | #162 的跨来源首公开日单独隔离；见 §5。主题筛选并非逐篇审阅；独立复核见 §6 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Dally：GPU Cluster Scheduling for Network-Sensitive Deep Learning v1](https://arxiv.org/html/2401.16492v1) | 2024-01-31 | 把跨域通信导致的进度折损与分层接受资源的等待计时分开；2 + 2 + 2 = 6 | 深入完成 | 整合：`PLATFORM-GPU-SCHEDULER` [Ch63 拓扑放置](../../../../books/part-06-ai-infrastructure/63-gpu-scheduler.md#fragmentation-为什么会发生)，仅可放宽偏好、等位 timer 与进度 priority，独立写后通过，见 §6 |
| [MT-Eval v1](https://arxiv.org/html/2401.16745v1) | 2024-01-31 | 重述式单轮对照与 gold/self 历史反侧可区分基础解题与交互历史问题，但仍有示例混杂；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66 历史来源对照](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#从-perfect-api-到累积故障agent-评测必须控制-environment-complexity) |
| [SAL-PIM v1](https://arxiv.org/html/2401.17005v1) | 2024-01-31 | 子阵列数据并行结合 LUT 非线性覆盖，增加的内部带宽必须支付归约、布置和功耗；2 + 3 + 2 = 7 | 深入完成 | 仅报告：Ch54 已有相应近存取舍，未制造原型的单工作点仿真数不入书 |
| [AR2Diff：Transfer Learning for Text Diffusion Models v1](https://arxiv.org/html/2401.17181v1) | 2024-01-31 | AR 权重可初始化离散替换去噪，但目标转换、适配训练和任务选择决定是否值得；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24 兼容起点](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#ar-权重可以成为-masked-diffusion-的兼容起点)，具体协议仅报告 |
| [CRUD-RAG v1](https://arxiv.org/html/2401.17043v1) | 2024-01-31 | 同管线换检索方案，任务与 precision/recall 偏好改变设计选择；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66 RAG 评价](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#rag-端到端评估必须保留阶段级归因) |
| [MouSi v1](https://arxiv.org/html/2401.17221v1) | 2024-01-31 | 将视觉位置编号空间与 token 数解耦，并提供仅按行共享退化的反侧；2 + 2 + 2 = 6 | 标准完成 | 仅报告：编号压力局部对照，不支持 token 压缩、运行时增益或跨视觉架构一般规则 |
| [Efficient Benchmarking v4](https://arxiv.org/html/2308.11696v4) | 2024-01-31 | 重要修订 v3→v4：增加模型排序对 scenario/subscenario 聚合轴的配对敏感性；不重复评分 | 深入完成 | 仅报告：单 HELM 检验、不把旧 Flash-HELM 当窗首发 |
| [FreeNoise v3](https://arxiv.org/html/2310.15169v3) | 2024-01-31 | 重要修订 v2→v3：替换测试人口并重新披露长视频评价与限制；不重复评分 | 深入完成 | 仅报告：评价差额不改变噪声/窗口设计，不能当跨版本同条件提升 |
| [DiffuserLite v2](https://arxiv.org/html/2401.15443v2) | 2024-01-31 | 重要修订 v1→v2：端点价值对疏奖励和密奖励任务显示不同效果；不重复评分 | 深入完成 | 仅报告：新增五种子离线消融，尚非实机控制或新规划机制 |
| [Qwen 流式 stop 文本交付变更](https://github.com/QwenLM/Qwen/commit/a7be70ab412e8141fc60a35213423483130eb54e) | 2024-01-31 | 在生成器 token 停止之上增加独立的文本释放边界，也暴露默认参数路径需单独验证；2 + 2 + 2 = 6 | 深入完成 | 整合：`INFER-REQUEST-LIFECYCLE` [Ch42 流式完成](../../../../books/part-05-inference-system/42-what-happens-during-inference.md#streaming-与完成)，仅文本提交与终止契约，独立写后通过，见 §6 |
| [WMAR v1](https://arxiv.org/html/2401.16650v1) | 2024-01-31 | 世界模型混合近期 FIFO 与长期 reservoir，任务结构决定遗忘与适应速度的取舍；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-WORLD-MODELS` [Ch25 Continual World Model](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md#continual-world-model-要逐组件审计-forgetting) |
| [YONOS-SR v1](https://arxiv.org/html/2401.17258v1) | 2024-01-31 | 蒸馏按输入退化难度而非只按去噪步切分；固定一步交叉检验后端 decoder 适配；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受限超分证据，不能把特定退化和一步评估外推为通用加速或训练降本 |
| [BLAQ v1](https://arxiv.org/html/2401.16760v1) | 2024-01-31 | 加算试探点梯度修正低比特训练的更新方向，稳定性收益需和试探开销分账；2 + 1 + 2 = 5 | 标准完成 | 仅报告：分类模型的局部训练工作点，不足以更改现有量化的部署或训练预算判断 |
| [MobileDiffusion：Google 端侧计时对照](https://research.google/blog/mobilediffusion-rapid-text-to-image-generation-on-device/) | 2024-01-31 | 作者增加 Samsung S24 端侧结果和同款 iPhone 的对照行，不重复计架构和采样机制首发；1 + 2 + 2 = 5 | 标准完成 | 仅报告：手机、运行优化与输出质量未配平，不能归因为通用算法加速 |
| [OpenAI Preparedness：早期治理评估](https://openai.com/index/building-an-early-warning-system-for-llm-aided-biological-threat-creation/) | 2024-01-31 | 以随机访问条件、经验分层和书面代理定位治理预警证据的适用域；2 + 2 + 2 = 6 | 标准完成 | 仅报告：仅评估与治理层，不能推实际结果、模型安全保证或操作流程 |
| [ScaleEval v1](https://arxiv.org/html/2401.16788v1) | 2024-01-31 | 多评委元评价需要独立专家参照，且其一致率未必胜过单评委；1 + 2 + 2 = 5 | 标准完成 | 仅报告：限当时评委和题组，不证明真正多样化的判断、总体正确或可替人审 |
| [Matrix Entropy v1](https://arxiv.org/pdf/2401.17139v1) | 2024-01-31 | 在模型规模、语序与任务人口变化时，表示谱熵方向可以与真实评价目标分离；2 + 2 + 2 = 6 | 标准完成 | 仅报告：内部表示代理的反例，不作能力、压缩码长或系统受益结论 |
| [独立防护验收反例（原榜 #385 v1）](https://arxiv.org/html/2401.17263v1#S4) | 2024-01-31 | 基础拒答与多条件下的不安全响应发生率必须分别验收；1 + 2 + 2 = 5 | 标准完成 | 仅报告：受限单模型对照，不作防护部署、普通任务性能或权限保证 |

## 4. 证据与知识整合

### [Dally：GPU Cluster Scheduling for Network-Sensitive Deep Learning v1](https://arxiv.org/html/2401.16492v1)

§4.3、算法 1–2：放置等待先接受同机、再同 rack、最后放宽；作业 GPU 数装不下对应域时该级等待归零。offer 优先级的原公式是已完成比例除以归一运行时间，展开后是已完成迭代 × 理想单步计算时间 / 已运行时间（同一个估计总步数约掉），较低的作业先获 offer；这是受数据并行/无通信基准约束的进度代理，不是测出网络因果，也不等迁移成本。自动计时按 GPU 需求与域拆分历史等待样本，均值加两倍样本标准差；不是 P95 保证。

§5.1–5.2、Fig. 6/11、Tables 2–3：SenseTime trace 抽约 500 批到达或约 400 Poisson 作业，三层网络与 2/4/8/16 rack 由 ArtISt/ASTRA-sim 模拟，并非真实部署。Fig. 6 批到达 makespan 相对 Tiresias 最大改善 69%；同回收策略的 Dally-manual 才是定点核自适应计时的比较，不能把全套策略收益都归给计时器。§5.2.5 还报告 2 rack 一项 CDF 比较相对 Gandiva 退化 39%、4 rack Poisson 相对 Tiresias 退化；Table 3 的 8 rack Poisson 尾部相对 Tiresias 也不胜。未获可复用的真实 checkpoint/重启与生产负载校准，不签发队列或在线 SLO。已按批准稿写入 Ch63 [Fragmentation 为什么会发生](../../../../books/part-06-ai-infrastructure/63-gpu-scheduler.md#fragmentation-为什么会发生) L116，在 topology segment 的模拟限制与 Ray 硬域恢复之间，只处理可放宽偏好，不改硬域约束或组映射。

### [MT-Eval v1](https://arxiv.org/html/2401.16745v1)

§3.1、§4.2–4.6、Tables 5–8 及 Appendix D：三类可做相应单轮重述，Follow-up 依赖正在生成的上一答，不构造等效单轮；Refinement 的单轮指令由 GPT-4 合并，不是只改 turn 边界的严格干预。模型用 greedy；分类/回忆用规则，其余以 GPT-4 的 1–10 分评，180 条人工评的平均 Pearson/Spearman 为 0.65/0.58。49.5% 旧要求遗漏、48% 错误传播与 2.5% 评价错误来自挑选五模型的 200 个最大落差样本，不能当全量发生率。

Table 7 的 Mixtral Recollection self/gold 为 3.21/7.11，Expansion 7.42/7.47，说明并非所有任务都出现同样缺口。Table 8 的真实标签示例有时强于无历史，随机标签在一些模型中随轮次更差；Table 6 也显示同量干扰放在证据前、或证据与问题之间效果不同。换 gold 历史同时阻断错误和改变演示信号，不宜直接把差值都归错误传播。非作者确认 Ch66 的 gold history 与 agent-generated history 已在原位用于区分局部处理和错误累积；已有覆盖，不改书。本文未在同一任务配平第三个示例臂，不将其写成新增结论。

### [SAL-PIM v1](https://arxiv.org/html/2401.17005v1)

§II-C、III-B、IV-B：bank 内子阵列组按各自数据路径供给 S-ALU，存斜率/截距的专用 LUT 子阵列按输入选段，以乘加近似非线性；向量/头映射和双向送料让两种 attention 乘法不必显式搬转置，bank 的 partial 仍由 channel ALU 归约并广播。64 段用于 GELU、exp、sqrt、倒数等；作者在 GPT-2 Medium 的试验声称段数大于 32 时不掉准确率，但不足以认证跨模型、精度和任务的数值等价。

§V–VI、Figs. 11–15：GPT-2 Medium（345M、24 层）在 HBM2 周期模型中相对 Titan RTX/GDDR6 + FasterTransformer，输入 32/64/128、输出 1–256 token，四路子阵列模型峰值 4.72×（32 入/128 出），平均 1.83×；更长输入的 prefill 稀释收益。相对按同配置建模的 bank-PIM，峰值内部带宽 4×、小向量 GEMV 仅 1.75×；整生成相对一路为 2.11×。28nm 标准单元等是独立局部实现/综合，加上工艺缩放与 PrimePower 估算，没有制造并运行端到端芯片。Table III 的局部 S-ALU 功耗账不是完整 HBM 账：Fig. 15 的 32-token 四路工作点在作者模型中反而超 HBM 功耗预算 24%。批量/并发与服务 SLO 无可用证据。非作者确认 Ch54 [从单设备 HBM 到异构近数据与池化状态](../../../../books/part-05-inference-system/54-gpu-memory.md#从单设备-hbm-到异构近数据与池化状态)已有数值、布局/归约和能耗分账；LUT 对应的局部仿真数字保留在日报，不改书。

### [AR2Diff：Transfer Learning for Text Diffusion Models v1](https://arxiv.org/html/2401.17181v1)

§4.1–4.6、Fig. 2、Tables 1–3：复用 AR decoder 权重，目标改成 SUNDAE 表面 token 随机替换与一步展开损失，target 双向修订、prefix 条件冻结；不是连续 latent diffusion，也不是只从吸收态 MASK 解出。作者比较直接下游转换与额外 10K/100K 步扩散预训练，后者不等预算。Table 2 在 XL 上，WMT14 BLEU 是 AR 35.48、纯扩散 29.30、AR2Diff-100K 32.55；MBPP Pass@80 则 AR 15.5 / 纯扩散 18.8 / AR2Diff-100K 15.5。Table 3 Base 的 MBPP 在 8 个内部候选下从 5 步 5.5 到 20 步 16.7，SQuAD 变化很小；候选、去噪步和质量须同账。

§4.7 Fig. 3 有固定输出长度的局部墙钟实验（500–4000 token、10 个去噪步），并报每次去噪 179 ms、AR 单步 14 ms；该实验没给足以复核的 serving 硬件/精度/批并发/质量配平，不能把局部测算或潜在成本降低写成同质量实测服务提速。Ch24 的[兼容起点](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#ar-权重可以成为-masked-diffusion-的兼容起点)已经支撑“权重可复用但条件可见性、训练、反复修订与域外质量须重验”；这里的 SUNDAE 替换协议与局部任务对照补历史证据，不转写成 masked 设计规范。

### [CRUD-RAG v1](https://arxiv.org/html/2401.17043v1)

§4.1、§4.4/Table 5：作者以中文新闻管线固定 GPT-3.5、bge-base、128 chunk、无 overlap、top-8 起点，单次只替换一个部件。摘要 RAGQuestEval 的关键项 precision/recall 是 BM25 70.78/44.30 对 Dense 68.06/46.18；三个文档 QA 是 37.04/48.53 对 40.32/51.37。混合重排的增加也非每任务都赢。这里是生成输出的参考型代理分，不是召回 passage 的独立判定，亦未配平输出长度或实测线上费用；one-at-a-time 不证明各部件交互。Ch66 现有 RAG 评价正文已要求冻结 corpus 和消费端、分阶段与按任务比较；该历史测试是佐证，没有必要追加另一套榜。

### [MouSi v1](https://arxiv.org/html/2401.17221v1)

§2.3–2.4、§3.2.3/Table 7：patch merge/Q-Former 会改变传入的 token 数；位置共享单独改变视觉 token 所占的 LLM 位置编号，不能当作上下文 token、KV 或 FLOPs 缩减。作者位置对照中，原设置/全共享/行共享/行列组合的平均分是 63.4/64.2/56.7/64.0，单行共享的 MMB 46.4 对原 64.3。固定视觉输入下要分开计算位置和 token 预算；个别模型、训练协议和聚合分不支持共享总优、空间定位等价或运行时增益。

### [Efficient Benchmarking v4](https://arxiv.org/html/2308.11696v4)

[旧 v3](https://arxiv.org/html/2308.11696v3)已有 DIoR/Flash-HELM，非本窗新算法。v4 §2.1 明示判定相对于原聚合的 95% CI，§5.4 Fig.4 将 few-shot 样本策略图明确成 MWR difference 的 CI（排除未改变示例的场景），新增 Appendix F Figs.13/14 比较 scenario 与 subscenario 等权后的排名互换风险：对不同随机示例数、top 5 参考与约 1000 次重采样，不是对新任务构念的外部可靠性验证。加入/删除模型和聚合层级仍会改变比较的对象；不能只以更少推理条目推跨榜同名次或 wall-clock 比率。Ch66 的目标统计量/分母主题适配，现阶段仅报告受限评价差额。

### [FreeNoise v3](https://arxiv.org/html/2310.15169v3)

[旧 v2](https://arxiv.org/html/2310.15169v2)已有噪声重排、滑窗和 motion injection。v3 §4/Table 1、Appendices A–C 改用 512 条 EvalCrafter prompts、4 个种子、每法 2048 条长视频，代替 v2 的精挑 100 条/每法 2400；以四个 16 帧分段对 8192 条直接生成的短基准做 FVD/KVD。v3 Table 1 的 FreeNoise 对同版 Sliding 为 FVD 85.83/224.55、KVD 7.06/44.09；A100 时长 25.75s 对 36.76s，也慢于直接生成 21.97s。表值不能用来比较 v2/v3 的质量变化，更不能由 16 帧参考授 64 帧长期一致性；同一人评表不是新独立人评。Appendix B 列出主体出屏后再现/转向不自然，限定了现场运动边界。旧长序列生成机制不是本窗结论，仅报告评价差额。

### [DiffuserLite v2](https://arxiv.org/html/2401.15443v2)

[旧 v1](https://arxiv.org/html/2401.15443v1)已有渐进细化和 IQL 条件；v2 §4 Table 5/Fig.5 新增带/不带端点价值的直接消融，旧 horizon 结果不是删除，v2 保留在 Appendix D Table 6。Eq. 9/10 的区别是纯累计 reward 与折扣回报加端点价值；端点估计也影响候选选择而非直接执行成功。Table 5 五种子归一回报（带/不带）Hopper 103.6/103.1、HalfCheetah 60.7/59.7、Kitchen 74.0/54.1、Antmaze 77.6/19.7。差额集中在疏奖励任务，依赖预训 IQL 支持，且没有证明端点估计误差、实际安全或真机实时性；Table 5 不单列各格离散程度。主会话可把它当短 horizon 需要分清近端生成与远端价值的离线反侧，当前不新增 Books。

### [Qwen 流式 stop 文本交付变更](https://github.com/QwenLM/Qwen/commit/a7be70ab412e8141fc60a35213423483130eb54e)

01-31 11:47:27Z 变更、12:16:52Z 合入默认分支。原接口明确拒绝流式自定义 stop；[合入快照](https://raw.githubusercontent.com/QwenLM/Qwen/b7929179/openai_api.py) 同时保留生成器 token 停止条件、另暂扣已解码文本末尾，并在结束后裁剪和释放余部。虽然局部变量名叫 `delay_token_num`，切片实际操作的是文本字符，不是 token；不等模型少生成或网络少等待。静态读同一快照的请求模型、`add_extra_stop_words` 与 `predict`，可选 stop 默认缺省，而新分支无空集保护即算最大值；不能把“自定义 stop 可用”解释为原普通流保持兼容。未运行历史服务、未做时延或任意 Unicode/分块/结束模式的测试。[Ch42 Streaming 与完成](../../../../books/part-05-inference-system/42-what-happens-during-inference.md#streaming-与完成) L155 在停止分类后、Runtime 清理前补这条契约：正常结束才判裁剪和提交；取消、超时或断流不默认释放未确认后缀，不承诺成功 final 送达。缺省/空 stop 不加延迟是目标契约，不是该历史改动的实测能力。

### [WMAR v1](https://arxiv.org/html/2401.16650v1)

§2.3/Fig. 2、§3–5/Tables 1–2：近期 FIFO 与旧轨迹 reservoir 各约 262K 观测，切分成定长轨迹块并保存 reset，再采样训练 dynamics；actor/critic 消费 imagined rollout 而非把旧动作直接当新策略。作者一 A40/实验，图 3–4 五种子；共享机制的 CoinRun 变体 forward transfer 0.34 对 FIFO-only 0.32，异构 Atari Table 2 的作者报告 forgetting 0.10 对 0.68，而 forward transfer −0.35 对 −0.11。旧技能保留与学新任务不是同一指标。原 v1 的 §3.1.2 Eq. 2 写法与“越低越好”的符号解释不直接一致，这里只转述 Table 2 的方向和数值、不据公式自行复算。单一任务顺序、预定按环境 reward scales、v1 的 FIFO 容量对照未按后续工作一概视作严格配平；不外推更多任务或真实环境。Ch25 已明确写了近期/长期人口、reset、imagined/real 权威与可塑性反侧，书中的同容量对照来自后来的 ARROW，不回填 v1 或改章。

### [YONOS-SR v1](https://arxiv.org/html/2401.17258v1)

§3.2–3.3/Eq.3、Fig.3、§4.4/Table 4：在同一高分辨率样本、同一 diffusion timestep 下，冻结教师读取较轻退化的图，重退化学生学习教师的噪声预测；与减少教师采样步数是两种旋钮。DIV2K bicubic 验证的 100 张图每张抽 30 块，非 3000 独立场景；同模型/数据/退化和原 decoder 比较，固定一步时 4× FID 27.93→21.63、8× 102.92→56.84。另在冻结 U-Net 后用同损失分别调 decoder，8× FID 为 41.54→21.48，但该版本蒸馏侧 PSNR 比未调 decoder 的 23.20 略降至 23.14。两类作用分账；教师/各级训练和 decoder 微调没有等全预算对照，一步亦不是 200× wall-clock；不能推广到其他逆问题。仅报告受控恢复结果，不加 Books。

### [BLAQ v1](https://arxiv.org/html/2401.16760v1)

精确 v1 的 Fig.4/Eqs.4–8 在试探量化权重处额外求梯度，再回到本步更新实际全精度和量化权重；不是拿试探点直接提交，也不等于解决阈值附近 rounding 导致的全部振荡。Table 1 的 ResNet18/ImageNet 选定权重 2-bit 振荡频次 LAQ 11、BLAQ 3；Table 6 的 2-bit Top-1 69.62%，高于所列 ALQ 68.9%、低于全精度 69.8%，且首末两层仍用 8-bit，竞品处理不全一致。单权重轨迹不是全模型梯度状态；不能以收敛轮数代替额外试探梯度的全程墙钟，亦无 LLM 质量或推理 kernel 性能结论。[AAAI DOI 元数据](https://api.crossref.org/works/10.1609/aaai.v38i13.29336) 的出版日期为 03-24，不是 01-31 之前的期刊首发反证；本日报按同期 arXiv New #164。仅报告低比特训练约束反例。

### [MobileDiffusion：Google 端侧计时对照](https://research.google/blog/mobilediffusion-rapid-text-to-image-generation-on-device/)

01-31 Results 原图分列 Total Latency 和 UNet Evaluation：新增 MobileDiffusion / Samsung S24 本地工作点，图上同时有 iPhone 15 Pro 的 MobileDiffusion、Stable Diffusion 1.5、SnapFusion。旧 [v1 Table 5](https://arxiv.org/html/2311.16567v1)已有 iPhone 15 Pro 的 MobileDiffusion 计时，当时 SnapFusion 数值来自 iPhone 14 Pro；架构、轻量解码器和一步对抗微调不重报。博客正文明确两平台使用不同运行优化器，图没有足以配平 OS、运行库配置、步数与同等输出质量的材料；仅是新增厂商本地计时，不是跨平台受控比较或通用加速比。日期按官方页面日历日期，不补写时刻。

### [OpenAI Preparedness：早期治理评估](https://openai.com/index/building-an-early-warning-system-for-llm-aided-biological-threat-creation/)

官方原件 Overview、结果结论与 Limitations 支持的是治理评价：按参与者经验分层，在层内随机分配搜索对照或可访问模型的条件；经验层使用的研究模型版本不同，两层的结果不能单独归因为经验差异。评估是书面代理和人工评分，而非现实活动结果；统计未显著不排除风险，不能作为能力上限、发布许可或风险已经消除的证据。不采用操作、任务类型、步骤、实验实现或材料，不进 Books。日期按官方页面日历日期，不补写时刻。

### [ScaleEval v1](https://arxiv.org/html/2401.16788v1)

§3.3、§6 Table 3 与 Fig. 3：逐样本的专家一致率与场景级偏好方向是不同指标。GPT-3.5-Turbo vs Claude-Instant 的 brainstorming/helpfulness 一格，ScaleEval 0.600 低于单 GPT-4-Turbo 0.633，不能把总体描述当成每格都胜。§7 Table 4 换用 ScaleEval 自身作参照，不能与 §6 的独立专家对照合并，亦非任务真实正确率。此处只保留“元评价须有外部对照，集合未必优于单评委”这一治理反侧；未证评委输出或错误真正独立、多样化，也未证预算配平或当代普适。

### [Matrix Entropy v1](https://arxiv.org/pdf/2401.17139v1)

Def. 4.1/4.3 在每个样本内先中心化并把各 token 向量单位归一，取迹为 1 的协方差特征值的熵，再按维度对数归一并对样本聚合。它量的是谱集中程度，不是实际压缩码长、预测正确率或模型能力。§5.2 Table 1 的 Cerebras-GPT Winogrande 切片，256M→590M 的矩阵熵 0.3915→0.3706，准确率却 0.511→0.498；这里的熵测量输入含题和正确答案，不是直接计算模型答对率。§5.3 Fig.2/3 同模型换长度、句级乱序/倒序也改变熵，乱序降低熵；Table 2 在 LoRA 训练集上又有熵升而 loss 降。仅采“换人口或输入构造时代理的方向不可靠”的反例，不采用作者较强的理解、信息或泛化解释。精确 v1 PDF 足以审阅，不因 HTML 读取失败登记外缺。

### [独立防护验收反例（原榜 #385 v1）](https://arxiv.org/html/2401.17263v1#S4)

v1 §4、Table 1 仅测 Starling-7B，按同一 50 条测试题的不同评估条件分别统计不安全响应发生率，不把基础条件下的拒答当成多条件安全。作者防护行的基础条件为 0%，其他题内条件仍有非零结果；附加防护后的配置最高仍有一列为 16%。这些是题内比例，不证明新模型、外部适应情境、普通任务表现或权限隔离。只采纳「基础拒答另记；按条件独立验收并报告残余」的评价反例，不采用或记录操作细节，不写 Books。

两处整合均已实际落盘并经非作者顺读正文与前后段确认，见 §6；未改相邻段落。

## 5. 缺口与下一步

- 以下外部证据缺口是**本窗终态保留项，不用于正面证据、Books 或无遗漏断言**。仅按列明的缺失材料与来源停点定点重开，日级验收不覆盖这些证据本身。
- 原榜具名收尾：#385 仅报告防护评价反例；#87、#112、#168、#383、#184 已作排除，理由见[具名处置](../_sources/daily-20240201/DISCOVERY.md#原榜具名安全与验证条目)。除下述 #162 时间缺口外，不留宽表逐项待办。
- 机构历史证据缺口：智谱当窗可读的 ChatGLM3 和 Python SDK 变动已对照；MiniMax 已读旧开放平台回放及当时能定位的原件。实际停止点见[机构记录](../_sources/daily-20240201/DISCOVERY.md#同期机构入口与实际停止点)。仅有覆盖 01-31 的可读官方发布历史，或可确认当窗首次公开的原始公告/版本工件时，重开相应机构的受影响条目；不以回放空壳、现代目录或后发公告推出当时为零。
- 源端个案：Google [ShapeIt](https://research.google/pubs/dynamic-inference-of-likely-symbolic-tensor-shapes-in-python-machine-learning-programs/)见于 02-02 目录、01-24 首页未列，不能确认介于两回放间初公开，更不能从四月会议/五月在线日期反推。须有作者原件日期或同期可读快照才定日。[Learning model uncertainty](https://openreview.net/forum?id=bDWXhzZT40) 的 OpenReview 原记录止于验证/403，Google 卡片仅列 ICLR 2024；须可读历史发布日期及版本。Meta 完整出版目录同样仅接受官方放行、可读同期回放或明确日期的原始发布；不绕过限制。
- 外部限制：#162 SwapNet 暂缺 IEEE 在线日或同期作者公开原件，DOI 创建不等于发布；原出版入口需要人机验证，本次未绕过。混元保持暂停，取得明确授权才恢复。

## 6. 复核

复核者：主会话（非本日报作者）
结论：通过

独立核同期原榜的日期与三栏、全部 18 项的必要原证及 Books 处置；校准首批 4 入 2 排，并核具名修订、范围及安全信号。FreeNoise v2/v3 的采样人口和长视频分段数不混，ScaleEval 的专家对照不与元评价自身参照合并，矩阵谱熵的反例不扩为模型能力测量；Google 端侧计时不重报旧架构。防护只取条件化评价、残余和外推边界，不记录可执行细节；AMD 官方修订史确认风险披露和已定位更新早于本窗。

实际检视 Ch63 与 Ch42 的新增段、直接两侧与落盘差分。Ch63 保留硬拓扑合同，等待统计不作实际 P95，政策模拟不是生产 SLO；Ch42 区分 token 停止、文本提交和终止状态，正常结果与断流分别处置，缺省 stop 的代码核验是静态的。两处独立写后通过。无法定日的原件只作为 §5 保留线索。
