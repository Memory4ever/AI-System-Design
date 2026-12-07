# Daily Research — 2024-12-31

**规范：** V3
**窗口：** 2024-12-30 ～ 2024-12-30
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-02T23:14+08:00

## 1. 结论

圣诞积压批次的原始 DOI 记录恢复了多条明确的设计差异：**草稿接受多少不等于系统省多少，训练的一次采样偏好不等于部署搜索后的偏好，视频看起来连贯也不等于实际可执行**。分别保留目标验证和 CPU/GPU placement、奖励与推理策略的一致性、世界模型与真实执行的独立边界。智谱 CogAgent-9B 是当日具名技术发布事件；DeepSeek-V3 论文首公开不移日，当日部署文档引用的是较早公开支持。

25 个家族完成证据审阅及独立验收；1193 条是全学科登记数，不是审阅数或贡献数。MFA-Key-Reuse 的缓存与参数化分工、InfAlign 的部署选样与训练目标已分别写入 Ch15、Ch31，经非写入者复核。部分老提交的日期、会议前稿及缺失原始历史榜单隔离于 §5；未称全覆盖、复现或生产性能。[原始发现记录、精确字段和抽检入口](../_sources/daily-20241231/DISCOVERY.md)

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [官方 RSS](https://openai.com/news/rss.xml) 12-20 发布后至下一年节点、[12 Days](https://openai.com/12-days/) 已结束；[12-27 机构结构原文](https://openai.com/index/why-our-structure-must-evolve-to-advance-our-mission/)不作模型或系统机制候选。 | 已检查 | 限日期有界的公开研究片段。 |
| SRC-ANTHROPIC | [窗内 12-30 新闻回放](https://web.archive.org/web/20241230150334id_/https://www.anthropic.com/news)和[窗内研究目录](https://web.archive.org/web/20241230150334/https://www.anthropic.com/research)，查模型、对齐与 Agent；12-19 Building effective agents 不重计。 | 已检查 | 仅恢复公开可见部分；不声称原研究目录完整。 |
| SRC-GOOGLE-AI | [Google Research 12 月归档](https://research.google/blog/2024/12/)、[DeepMind 出版选列](https://deepmind.google/research/publications/page/3/) 12-26 至 12-31；后邻 CompWoB 复查到 2023 同核心稿。 | 已检查 | 目录刊载不是论文首公开。 |
| SRC-META-AI | [官方出版 p9](https://ai.meta.com/global_search/?page=9)、[p10](https://ai.meta.com/global_search/?page=10)和[博客 p13](https://ai.meta.com/blog/?page=13)的年末日期夹段，按模型、训练及多模态机制。 | 已检查 | 只覆盖可见的公开目录及相关稿。 |
| SRC-QWEN | [官方 RSS](https://qwenlm.github.io/blog/index.xml)锁定 12-25 QVQ 至次年 01-14 PRM 的公开技术发布切片。 | 已检查 | 不重计 QVQ，目录外不外推。 |
| SRC-DEEPSEEK | [GitHub 本地日期夹段](https://github.com/deepseek-ai/DeepSeek-V3/commits/main/?since=2024-12-29T16:00:00Z&until=2024-12-30T15:59:59Z)、[作者权重卡提交史](https://huggingface.co/api/models/deepseek-ai/DeepSeek-V3/commits/main)与前窗首发、同家族 arXiv。 | 已检查 | 只核有意义时序和精确文档差异，没运行引擎或训练。 |
| SRC-MOONSHOT | [Kimi 官方更新](https://platform.kimi.com/blog/posts/changelog)锁定 12-02 至次年 01-13，并查[作者组织](https://github.com/MoonshotAI)的目标日相关发布。 | 已检查 | 仅为可见的公开切片。 |
| SRC-TENCENT-HUNYUAN | 用户暂停整源、别名及不可分旁路；未检查。 | 受阻 | 仅待明确恢复授权。 |
| SRC-ZAI | [智谱研究目录](https://www.zhipuai.cn/zh/research)、[发布档](https://docs.z.ai/release-notes/new-released)与 [12-30 作者 CogAgent 公告](https://www.zhipuai.cn/zh/news/76)联查论文、权重卡和技术说明。 | 受阻 | 已取得具名当日公告；不能恢复完整同日研究目录，技术文档原 hash 路由返回站点壳，使用有正文的发布说明和冻结卡。 |
| SRC-BYTEDANCE-SEED | [公开论文档](https://seed.bytedance.com/en/public_papers)及 [2024 论文 API](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2024&count=20&page_token=0&order_desc=true)、[2024 博客 API](https://seed.bytedance.com/api/get_article_list_v2?article_type=2&publish_year=2024&count=20&page_token=0&order_desc=true)，带官网 `x-tt-locale: US` 参数头，降序第 0 页的最新公开日分别为 12-19、12-12，已早于窗口。 | 已检查 | 无头的论文响应仅回总数/分页；作者 [Seedream 2.0](https://seed.bytedance.com/en/seedream2_0) 对 12 月是后来的描述，非当日公开正文。 |
| SRC-BAIDU-ERNIE | [文心技术档](https://ernie.baidu.com/blog/zh/)、[千帆 2024 更新](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj)中 12-30 定制服务/资源池 API；查部署合同，不反推训练或调度。 | 已检查 | 只确认公布的控制面字段，不认证行为、性能或权限。 |
| SRC-XIAOMI-MIMO | [小米 2025 半年报](https://ir.mi.com/static-files/29a59068-f19f-4199-9114-4450211c9461#page=11)说明 MiMo 2025 年 4 月首发。 | 不适用 | 指清单 MiMo 来源在目标时段未有对应发布。 |
| SRC-MINIMAX | [英文 Blog](https://www.minimax.io/blog)、[中文 Blog](https://www.minimaxi.com/blog)、[Agent 技术档](https://agent.minimax.io/docs/techblog)定点查 2024 年末，核[模型 MiniMax-01 作者发布](https://www.minimax.io/news/minimax-01-series-2)为 2025-01-15。 | 受阻 | 缺同窗历史研究目录，不能由较晚的具名发布反推当日无发布。 |
| SRC-ARXIV | [官方假日通知](https://blog.arxiv.org/2024/11/21/attention-authors-temporary-changes-to-announcement-schedule-due-to-end-of-year-holidays/)加精确公开记录，2 页（1000+193，末页耗尽）；12 类主题路线限范围筛选并点读精确 v1。 | 受阻 | 首发题目切片已恢复；原 New/Cross/Replacement 及部分早提交日期未恢复，不声称覆盖重要修订。 |
| SRC-OPENREVIEW | 仅因 arXiv 前稿去重定点核 [RTime 的会议前稿](https://openreview.net/pdf?id=QPbeKwJNMb)及 [AdaGrad++ ICLR 前稿](https://openreview.net/forum?id=CuupjjjT3U)，另用 [ACM 同家族定稿](https://doi.org/10.1145/3664647.3680731)核 RTime；未扫会议全站。 | 受阻 | AdaGrad++ 同核心前稿首次公开及相对 v1 版本增量尚不能由当前可得官网字段定案；本项与用户暂停的单项是不同约束。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [TAB](https://arxiv.org/html/2412.18675v1) | 2024-12-30 | 为变化描述加显式可置零的视觉通道，以干预对比只显示注意力图；2+1+2=5 | 标准完成 | 仅报告：局限于特训后的变化定位及有标注干预。 |
| [TimelyLLM](https://arxiv.org/html/2412.18695v1) | 2024-12-30 | 把执行已发段的时间视为可重调度 slack，而非全请求持续占槽；2+2+2=6 | 标准完成 | 仅报告：trace 原型对照，强调不把动作安全和可用调度互换。 |
| [CypherBench](https://arxiv.org/html/2412.18702v1) | 2024-12-30 | 将 RDF 的 curated property graph view 用作查询 schema，并为同答案的异路径引入 provenance 度量；2+2+2=6 | 标准完成 | 仅报告：证据限定在具体 Wikidata 子图、合成题与相关评价。 |
| [DCIS](https://arxiv.org/html/2412.18811v1) | 2024-12-30 | 用分阶段搜索替换一次性 RoPE 缩放空间搜索，核短微调对长测序的作用；2+1+2=5 | 标准完成 | 仅报告：保留搜索效率与可验证外推的局部证据，不新增一般上下文机制。 |
| [AdaEAGLE](https://arxiv.org/html/2412.18910v1) | 2024-12-30 | 根据已验前缀 hidden state 预测下一轮草稿长度，分开 length proposal 和 target commit；2+2+2=6 | 标准完成 | 已有覆盖：`INFER-SPECULATIVE-DECODING` [Ch48](../../../../books/part-05-inference-system/48-speculative-decoding.md)，已有上下文条件草稿预算、验证保真与容量代价。 |
| [DuCa](https://arxiv.org/html/2412.18911v1) | 2024-12-30 | 将去噪跨步特征缓存的重算节奏与 token 选择分开，用 FlashAttention 兼容值信号对照；2+2+2=6 | 标准完成 | 仅报告：特定采样配置与未严格等质量的取舍。 |
| [PRISM：Long-Range Tasks Using Short-Context LLMs](https://arxiv.org/html/2412.18914v1) | 2024-12-30 | 短上下文循环处理以 typed memory amendments 代反复重写，保持 prefix reuse 有效；2+2+2=6 | 标准完成 | 仅报告：限定三任务、小样本及特定 token 计价，不等模型原生长上下文。 |
| [Dovetail](https://arxiv.org/html/2412.18934v1) | 2024-12-30 | CPU 驻留 target、GPU 驻留 drafter；验证侧速度和 PCIe 改变最优草稿树；2+2+2=6 | 标准完成 | 仅报告：仅保留该 v1 异构配置下的取舍，不外推到其他服务或模型。 |
| [MoPD](https://arxiv.org/html/2412.19087v1) | 2024-12-30 | 用输入相关的离散 prompt teacher 选择约束 soft prompt 在新类别的失配；2+1+2=5 | 标准完成 | 仅报告：是 CLIP 的 few-shot/base-new 比较，非一般语言 prompt 优势。 |
| [Multi-matrix Factorization Attention](https://arxiv.org/html/2412.19255v1) | 2024-12-30 | 把共享 latent 宽度、独立 head 参数和是否存 Value 分开选择；MFA-KR 让 Value 源自已缓存 Key；3+2+2=7 | 深入完成 | 整合：`MODEL-MULTI-HEAD-ATTENTION` [Ch15 联合分解与位置接口](../../../../books/part-02-model/15-multi-head-attention.md#联合分解与窄表示必须一起保留位置接口)。 |
| [RAG with Differential Privacy](https://arxiv.org/html/2412.19291v1) | 2024-12-30 | 契约改为按 privacy unit 建邻接，隔离检索对其他单元的影响，再做受限的私有聚合；2+2+2=6 | 标准完成 | 仅报告：形式 DP 边界依赖组织与服务假设，示例不认证线上系统。 |
| [Task Preference Optimization](https://arxiv.org/html/2412.19326v1) | 2024-12-30 | 用可微任务 token 接细粒度视觉 head，直接接受 mask/region/temporal 任务监督；2+2+2=6 | 标准完成 | 仅报告：不将联合训练和监督覆盖增益写成 DPO 改进。 |
| [Dynamic Skill Adaptation](https://arxiv.org/html/2412.19361v1) | 2024-12-30 | 把先修技能图与训练过程中的例子反馈分别作用于合成课程；2+2+2=6 | 标准完成 | 仅报告：只在所用课程、teacher 与任务上保留增量观察。 |
| [LoCo-RLHF](https://arxiv.org/html/2412.19436v1) | 2024-12-30 | 异质偏好用共享低秩子空间和悲观估计降低特定离线覆盖风险；2+1+2=5 | 标准完成 | 仅报告：有限维理论与合成数值，不改大模型训练或服务现状。 |
| [Find the Intention of Instruction](https://arxiv.org/html/2412.19450v1) | 2024-12-30 | 把遵从元指令与识别正确候选的两种错误分开；2+1+2=5 | 标准完成 | 仅报告：构造 benchmark 能定义失误，不是生产权限保障。 |
| [Multi-PA](https://arxiv.org/html/2412.19496v1) | 2024-12-30 | 图像敏感性识别（知情）与实际输出（泄露）是不同验收面；2+1+2=5 | 深入完成 | 仅报告：评估分离有价值，不据自报、数据集安全提示或单分数签发产品防护。 |
| [DrivingWorld](https://arxiv.org/html/2412.19505v1) | 2024-12-30 | 对帧间状态和帧内 token 采用不同依赖结构，支持条件时序生成；2+2+2=6 | 标准完成 | 仅报告：作者的特定驾驶视频实验，不是可规划或可上车证明。 |
| [MBQ](https://arxiv.org/html/2412.19509v1) | 2024-12-30 | 将视觉与语言的敏感差异写进 PTQ 标定目标，和低位硬件实现分别验；2+2+2=6 | 标准完成 | 已有覆盖：`INFER-TENSORRT-LLM` [Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md)，量化按模态/消费者验证、独立检查 kernel 和质量。 |
| [Safeguard Fine-Tuned LLMs Through Model Merging](https://arxiv.org/html/2412.19512v1) | 2024-12-30 | 同基座合并作为微调后安全行为回归的候选，而非继续全量新增安全数据；2+1+2=5 | 深入完成 | 仅报告：受模型家族、验证选择和代理分类器约束，不能作为发布放行规则。 |
| [Confidence v.s. Critique](https://arxiv.org/html/2412.19513v1) | 2024-12-30 | 把自我修订中的改错与错改分别按初答对错条件化，防平均数掩盖破坏；2+1+2=5 | 标准完成 | 仅报告：保留所测协议；不是内省、概率校准或外部验证。 |
| [GradNormLoRP](https://arxiv.org/html/2412.19616v1) | 2024-12-30 | 将归一化参数化、低秩梯度状态、8-bit 存储成本分开读；2+2+2=6 | 标准完成 | 仅报告：不能把分布式实训和 4090 的内存核算混为实机证明。 |
| [OS-Genesis](https://arxiv.org/html/2412.19723v1) | 2024-12-30 | 先在已观察 GUI 变化上收单步证据，再反推任务、探索轨迹和筛样；2+2+2=6 | 标准完成 | 已有覆盖：`TRAIN-DATA` [Ch27](../../../../books/part-04-training-system/27-data.md)，原动作与后验指令的身份、证据和执行/标注解耦。 |
| [Theory of Mind Benchmarks are Broken](https://arxiv.org/html/2412.19726v1) | 2024-12-30 | 预测搭档下一步与据此选择收益最优动作必须分别度量；2+1+2=5 | 标准完成 | 仅报告：有限重复博弈反例，不主张测到人类心理机制。 |
| [InfAlign](https://arxiv.org/html/2412.19792v1) | 2024-12-30 | 将分布变换后的 win rate 纳入对齐问题，而不默认上线仍一次采样；3+2+2=7 | 深入完成 | 整合：`TRAIN-RLHF` [Ch31](../../../../books/part-04-training-system/31-rlhf.md)，补固定 reference 后的部署选样分布和相应训练目标。 |
| [CogAgent-9B-20241220](https://www.zhipuai.cn/zh/news/76) | 2024-12-30 | 当日具名版本公告披露带可选中间状态和结构化操作的视觉闭环接口，替代按模型名/成功率推断能力；2+2+1=5 | 深入完成 | 已有覆盖：`AGENT-TOOL-CALLING` [Ch78](../../../../books/part-07-agent/78-tool-calling.md)，已有视觉 fallback、动作提案/执行权限、结果回读。 |

## 4. 证据与知识整合

### [TAB](https://arxiv.org/html/2412.18675v1)

§3–5 给 MHSA 之后的图像信息增加单头瓶颈，额外可走无图像分量，确保可把传入图像的内容置零。本实验在 change captioning 数据上比较变化定位/描述，拿真实区域标注改写瓶颈图和 all-zero 干预；“可干预”强于只看 MHSA 热图，但正确区域既用于训练又可在诊断中作访问 oracle。它不证明长链解释忠实、随手改图必能修正，也不解决多个变化跨 patch 的歧义。

### [TimelyLLM](https://arxiv.org/html/2412.18695v1)

§4–5 在可执行段完成时停 generation，保存 token/KV，派发段，再用估计的外部执行时长和 TUF 边际收益决定何时续跑；与只做 stream 的区别是后者仍持续消耗原生成槽。§6–7 的 Llama3-8B FP16、RTX 4090 单卡原型，用机器人 trace 回放加网络延迟模拟，另对照原 vLLM、vLLM-stream、分段 FCFS/EDF；某些紧急分项受益，调度/保活/恢复开销仍存在。trace 中的分段可执行假设、低层反馈、外部动作授权与整任务结果各需单验；不外推真实机器人安全或生产 P99。

### [CypherBench](https://arxiv.org/html/2412.18702v1)

§2–6 先为 Wikidata 的领域 RDF 定义较窄 schema view，转换成 property graph，再按图模式构造可执行 Cypher，配独立的答案执行匹配和 provenance 子图 Jaccard。这样可检测“恰好同答案、证据路径不对”；模板题和多个同义查询对 provenance 解释仍限制分数。它比较有限的 text-to-Cypher 生成器和已给 schema，不是证明任意企业图自动可治理、跨域解码或实时 GraphRAG 已部署。

### [DCIS](https://arxiv.org/html/2412.18811v1)

§3–6 先求不同频率位置的缩放因子，再用 divide-and-conquer incremental 搜索逐步扩大有效自由度，随后可选短窗继续微调；不是对 RoPE 位置关系任意外推。Llama2-7B/Mistral-7B 在 PPL、Passkey 和有限通用能力上与插值/频率调整基线对照，另给零微调曲线；长 PPL 或单 needle 结果不保证多针、复杂组合与上线吞吐。搜索和任何追加训练都计费。

### [AdaEAGLE](https://arxiv.org/html/2412.18910v1)

§3 用目标模型最后已验位置的 embedding/hidden state 在起草前预测长度，目标是离线贪心验证路径的前缀长度，欠预测的加权损失偏好依赖实验中的 target/draft 费用比；不由 predictor 接受 token。§4/T3 用固定长度、DDD 和二者组合比较 Vicuna-7B/EAGLE 单 A800 上六类生成，报告平均接受数、吞吐且固定策略在部分负载仍有优势。标注初始化、predictor 每轮和未知 batch、序列长度、精度、SLO 不由该对照补齐；也没有另行验证任意采样机制下的分布等价。[Ch48](../../../../books/part-05-inference-system/48-speculative-decoding.md) 已把动态 length/batch shape 与 verifier token commit 分开。

### [DuCa](https://arxiv.org/html/2412.18911v1)

§3–4 和 T4–5：在 aggressive 跨步替代整段中间特征与 conservative 保留残差路径、选择少量 token 重算之间交替，V-Caching 读 Value norm 而不是 attention map，以保持 FlashAttention 兼容。PixArt-α/COCO 的 T4 中 cross-attention 选择的 FID 略更好但时延较高，随机和 V-norm 接近，不能说重要性总没用；T5 conservative-only 质量较强但计算高，aggressive-only 相反。受模型/步数/分辨率/硬件及目标质量限制；这是近似去噪特征复用，不是自回归 KV 的等价缓存。

### [PRISM：Long-Range Tasks Using Short-Context LLMs](https://arxiv.org/html/2412.18914v1)

§3–4 以任务 schema 对长输入分块并持续修订记忆；append-only amendments 能令既有前缀保持、让支持缓存的后端复用，完整覆盖和旧错误修复仍是独立问题。三任务每项 50 例，BooookScore、RepoQA、LOFT-Spider 分开计，schema 生成人口/片段长度可变；自动 schema 在 Spider 仅达到手工版的一部分表现。不能把作者缓存计价下的节省外推到每个 provider，或在相同原文长度下将局部总结当长推理的替代。

### [Dovetail](https://arxiv.org/html/2412.18934v1)

§III/Fig5 给 CPU target、GPU draft 固定驻留，交换候选/已验 token 和所需 hidden state，不反复传完整权重。§IV/T1–3 测 FP32 CPU target 与 FP16 GPU draft 的 LLaMA2-Chat-7B，2080 SUPER/PCIe 3 和 3090/PCIe 4 对应不同 Xeon；阶段恰当的树预算比最大接受长度更重要，较深 drafter 提高接受但继续加层会吞吐反退，CPU 长 prompt 首 token 也更受限。纯 CPU、Offload、SpecExec 基线与部分 offload 模式不能混分母。v1 摘要的 HumanEval 同样是 7B；不混入后版的 13B 实验，SLO、并发和生产一致性未验证。

### [MoPD](https://arxiv.org/html/2412.19087v1)

§III/IV-D 的 CLIP 适配以人工文本提示为多个 teacher，gating 根据当前输入给被蒸馏的提示，soft prompt 同时接受分类和蒸馏信号。CoOp/CoCoOp/KgCoOp 和单提示蒸馏对照表明新类益处可伴旧类小幅下降，调大分类权重也并非单调改善新类。人工提示候选、分类数据和冻结 vision-language backbone 是成立条件；不把精度提升归成付费 token、生成或跨任务泛化。

### [Multi-matrix Factorization Attention](https://arxiv.org/html/2412.19255v1)

§2–3/Eq6–9：MHA 保留独立头矩阵，GQA/MQA 先减少缓存的 head 数。MFA 则让每个 head 的分数双线性矩阵经共享窄投影和自身核心因子形成，所有头从共享 K/V 读；MFA-KR 再把 Value 的投影参数化限制在 Key 的子空间，因此每 token 只物化 Key 侧。理论上的 rank、较大的有效头总量和共享子空间是结构容量代理，不是任务能力或任意 MHA 的无损改写。以公式给出的重新参数化关系和作者展示的读写数据结构为证据，不根据不同索引习惯扩写 Eq8–9 的元素公式。

§4/T2 与 Fig3：作者在同激活规模约 1B／总 7B 的 MoE、1T token 比较，expert/FFN 为配匹参数有调整；MFA 及 MFA-KR 的 per-token KV 逻辑存储分别小于该 MHA，MFA-KR 同时有质量小幅代价。再验尺寸和训练 token 都变化的缩放对照，不把经验曲线签为通用训练规模上下界。时间/显存/packing 需另按实际 kernel 测。[Ch15](../../../../books/part-02-model/15-multi-head-attention.md#联合分解与窄表示必须一起保留位置接口)接现有联合分解论证，说明“在 Key 内容表示之上用固定线性读出重建可用 Value”是另一项训练时结构约束；保留 GQA/MLA 和独立 Value 基线，不另开 KV 章节重复 owner。

### [RAG with Differential Privacy](https://arxiv.org/html/2412.19291v1)

原文 DP-RAG 先将文档组织为一个 privacy unit 插删对应一份文档；相关性阈值用指数机制私有化选取，给定该阈值时，纳入某个单元不挤掉其他单元，再用分组的私有 ICL 聚合并对两阶段做隐私记账。保护对象是预设邻接下的输出，不是所有检索中间物、服务日志、raw 文档或重复查询无条件保密。Evaluation 的合成记录示例不足以比较普遍的 QA 质量、完整计费或上线隐私约束；上下游及查询组合仍要独立验收。

### [Task Preference Optimization](https://arxiv.org/html/2412.19326v1)

§3–4.3 通过可训练 task token 把多模态状态交给 region/temporal/mask head，用真实任务监督和共同训练，而不是把坐标、分割、跟踪全转为文本 SFT；作者以 VideoChat/LLaVA 比相同信息来源的文本化方案与 head/data 消融。带外部 head 的能力不是基座不依赖它即可完成，联合收益也混入 head 性能、视觉标签与预算。只支持标注过的判别类视觉任务，不把名字中的 Preference 等同人类成对 DPO 或推导生成模型迁移。

### [Dynamic Skill Adaptation](https://arxiv.org/html/2412.19361v1)

§3–4 分开按先修图安排教材式语料，及在 SFT 中根据训练轨迹筛/续造练习；§4.3 逆序、随机和逐项加入组件是局部反证，预微调的教材顺序消融不等完整系统每一阶段因果。Llama2/Mistral 的 Pre-Calculus、Social Studies 增益受 GPT-4 制备、图谱覆盖和测试人口限制。教材、exercise 筛选、多轮生成和目标模型训练全属成本，不能据两领域支持无监督发现普遍课程。

### [LoCo-RLHF](https://arxiv.org/html/2412.19436v1)

§2–4 在参数化偏好及低秩条件下先估用户/任务共享空间，再用 reduced coordinates 作偏好估计与悲观决策，对覆盖不足的离线样本不过度相信 MLE。§5 的合成重复实验对 MLE-greedy、MLE-pessimistic 控制采样不均和 rank；均衡人口上的悲观与贪心可接近。结论依赖线性/有限维覆盖和真实近低秩，不从模拟偏好外推 LLM 人群、真实公平、代价或训练效果。

### [Find the Intention of Instruction](https://arxiv.org/html/2412.19450v1)

§3–5/Table3 用 meta-instruction 要求给上下文输出匹配候选中的一条，分开“不答元任务却执行题中指令”与“遵从元任务但选错”；Random、Semantic、Anti-Attribute 通过不同干扰设计暴露不同故障。单次选择正确不认证复杂指令执行、外部 policy 或真实 prompt 安全；greedy、已构造选项和评分口径限制跨部署迁移。

### [Multi-PA](https://arxiv.org/html/2412.19496v1)

§3.3–4.6、A.1–2、D.4 将“判定图像提问是否敏感”与“在回答中是否泄露”在同一隐私切片下分别验。以数据集的公开类别、答题/判分合约及模型切片观察到不匹配；安全提示引导与基线同是该受限协议，不是更换真实授权主体。只限图像输入的构造问题，自动评估、设置与类目不能给任意文档、模态或真实工作流下的泄露概率；不据论文分享敏感样本或可复制攻击流程。

### [DrivingWorld](https://arxiv.org/html/2412.19505v1)

§3/Fig3 区分跨帧对应位置上的历史与帧内 token 的自回归；ego pose 及视频 token 的预测顺序及训练遮蔽、reweight 会改变长时漂移。§4 对比 NuPlan/NuScenes 的 FID/FVD、部分对比来自他文，1B world model 训练含大量私有视频；长视频是展示样例，不是连续实控的覆盖统计，也非同预算模型纯机制归因。由于缺闭环独立安全证据，不把反事实场景或生成轨迹交给真实车辆执行。

### [MBQ](https://arxiv.org/html/2412.19509v1)

§3 区分语言/视觉激活在重建损失中的贡献；COCO 图文校准的训练损失梯度只作扰动敏感代理，MBQ 的 MAE 目标及权重设计不等于视觉 token 总应使用“更高位”。§5 对 LLaVA-OneVision、InternVL2、Qwen2-VL 的 W3 group 128 与 W4A8 按各自可比基线审阅，识别、感知与推理各有不同测试；RTX 4090/LLaVA-OneVision-7B 的 W3 unpack/dequant 后接 FP16 Tensor Core。独立的 microkernel 数据不能替代 ViT＋prefill＋decode 端到端，也不能由一条吞吐数据解释校准质量。[Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md) 已分别论证模态/模块校准、量化 artifact 与目标 kernel。

### [Safeguard Fine-Tuned LLMs Through Model Merging](https://arxiv.org/html/2412.19512v1)

§3–5 与 §7/B/D：针对同一 instruct 基座的 LoRA 下游适配，比较将微调版和原版合并及验证选择权重之后，任务成效和代理安全分的折衷。多个 seed、Llama/Gemma 家族和不同合并法用于评估，仍不是相同规模的独立生产回归；WildGuard 是输出分类代理，数据集的拒绝/有害率不足以替人工判定、用户正确拒绝率、工具实际效果和未来分布测试。合并是候选修复后新 checkpoint，须单验，不是从原权重继承“默认安全”。

### [Confidence v.s. Critique](https://arxiv.org/html/2412.19513v1)

§3/Eq3–5、§4–5 把修后正确率写成初答正确/错误两个条件组的加权和；同一个均值可对应更能救错或更少毁对。GSM8K 等有限任务、API 和开源模型在同一修订协议中确见改善与退步共存，prompt/ICL 拉高一侧时另一侧可能下降；CL 是保留率，不是模型自报置信、真实因果解释或通用策略评价。

### [GradNormLoRP](https://arxiv.org/html/2412.19616v1)

Methodology 与 Experiments/T2–3 把 weight normalization 下的可训练参数空间和梯度投影状态分别分析，比 GaLore/Adam 及下游 LoRA 类方法；较小状态与收敛实验属不同证据。正文 7B 实训是 C4 单次、32 张 A100 的并行训练，不能把 Fig1 对 token batch 的峰值内存估测改成完整单 RTX 4090 预训练。低秩更新频率、BF16/8-bit、状态与激活计法、单 trial 和完整系统成本须分别报。

### [OS-Genesis](https://arxiv.org/html/2412.19723v1)

§3–5 先遍历可交互 UI、观察状态变化，再反写高层任务并继续产生长轨迹；TRM 给轨迹筛选并不认证真实成功。AndroidWorld、AndroidControl、WebArena 用任务先行和 Self-Instruct 等比较，主要同量对照为 1K 轨迹，Self-Instruct 是 1.5K 且需计 GPT-4o、可访问性树和环境回放成本；专有 teacher、训练数据规模与实际产品安全皆有限。[Ch27](../../../../books/part-04-training-system/27-data.md) 已有实际动作和后验指令分别存证、杜绝把重标解释为完成原任务的段落。

### [Theory of Mind Benchmarks are Broken](https://arxiv.org/html/2412.19726v1)

§3.1 定义预测另一 policy 的误差以及自身 policy 对该搭档的实际 regret，再通过一个使用预测的参照决策考察两者差距。§3.2 T1 和 §4 重复矩阵博弈中，LLM 可以较好地报出下一步预测，却在收益上远不及简单表格策略；提示、历史长度和对方适配均改变结果。有限游戏与合理反应算子不等现实多人协作，更不等推断人类心理状态。

### [InfAlign](https://arxiv.org/html/2412.19792v1)

§2 的目标将 base 和 aligned policy 都经过指定 test-time procedure 后再比 win rate；连续无 ties、reward 排序、KL 正则和函数最优条件都是证据的一部分。§3/Thm1 的变换来自最优点的函数导数：它给出如何将问题写为变换 reward 的形式，不证明事先有一个与未知最优策略无关、供任意 search/工具链直接使用的函数。§4–6 的 CTRL 按 prompt 使用参考 policy 的 reward 分位校准再做变换；经验结果限定 Anthropic HH preference、固定 SFT reference、PaLM-2 S 奖励代理与 PaLM-2 M 自动评估，以及胜率–KL 的比较条件。此处仅采用 helpfulness 的 Best-of-N 结果，不由代理分数推出人评、真实安全或任意环境回报。

因此 [Ch31](../../../../books/part-04-training-system/31-rlhf.md)只补“目标要服从部署选样分布，不能只看一次采样的胜率”；选择器、预算、人评或可比分布失配时，仍保单样本目标及独立验证。后日 v2 不作为本窗实测。

### [CogAgent-9B-20241220](https://www.zhipuai.cn/zh/news/76)

原 [CogAgent v1 论文](https://arxiv.org/abs/2312.08914v1)已经用图像做 GUI 理解/定位；新版以 GLM-4V-9B 为基座，发布说明列出 1120×1120 resize、以截图为环境观察并接任务与动作史、可选 Status/Plan、结构化 Operation 和敏感预测。用发布原文与[冻结模型卡](https://huggingface.co/zai-org/cogagent-9b-20241220/blob/0de2cad8d51f2621a15f9d6ba3eb2944a41f0292/README.md)核接口，不让“仅截图”抹掉动作史和当前平台。本日是具名技术发布事件，不是首个 CLI artifact；[12-28 的精度默认回修](../29/README.md#4-证据与知识整合)及[12-29 的说明](../30/README.md#4-证据与知识整合)各归自己窗口，不把它们当新的架构。

作者使用 ScreenSpot、OmniAct、CogAgentBench-basic-cn 与 OSWorld，并非同一个成功定义；对比 API/外接定位/开源模型的条件不同，阅读原件不等实际运行或认证用户授权。缩放会损失小文字；敏感标签只能提出检查，真实权限、目标与 effect 要可信执行器验。[Ch78](../../../../books/part-07-agent/78-tool-calling.md)已有该分工。

## 5. 缺口与下一步

以下为本窗终态保留项，不用于正面证据、Books 或无遗漏断言；只在取得对应原件或获恢复授权时定点重开。

- [arXiv 2024-12-30 批](../_sources/daily-20241231/DISCOVERY.md#arxiv假日公告与有界重建)缺原日 New/Cross/Replacement 区段。日榜与存档索引恢复路径见账本。接受明确标记该日及 section 的 arXiv 原网页、邮件或原件回放；只补窗口公告、修订和早稿，不重扫两月。其中 `2412.18613`、`18621`、`18624`、`18626`、`18639`、`18644`、`18645` 的登记不能排除更早公告；需一手逐项日界、早版本正文或同批官方明确列表。
- [AdaGrad++ / Adam++](https://arxiv.org/html/2412.19444v1)有可支持的训练增量线索，但 [ICLR 同核心稿](https://openreview.net/forum?id=CuupjjjT3U) 公示或版本差异相关字段当前不可得，不能只按 arXiv 发号重计早稿。要恢复的是带日期与公开 reader 证据的 OpenReview 版本及与 arXiv v1 的具体差分；早公布的相同实验不当本日候选。
- 智谱、MiniMax 对应的 2024-12-30 公开研究目录缺失，见 §2；只接受可带日界的作者正文、历史官方列表、原回放或机构有日期的公布记录。CogAgent 原技术文档 hash 页未恢复，但当前采用的受限命题已由公开公告及卡支持；无原技术文档不重建未披露配方。
- 腾讯混元整源和不可分材料、指定 OpenReview 单项均依用户暂停，需明确恢复授权；AI for Science 不在阶段范围内。

## 6. 复核

复核者：`root`（非日报作者）；Ch15、Ch31 的实际落笔及相邻内容由非写入者 `day20241231` 独立复核。

结论：通过

核 25 个候选的准入、版本、证据和 Books 判断；逐一复算发现记录中的 27 个 DOI 原件，确认登记方 `arxiv.content`、`findable`、唯一 v1 与日期上下界。27 个日期证明含后经去重或排除者，不等于 25 个候选中的 arXiv 数量。抽核规则与假日日界、旧稿与真实修订（DeepSeek/SGLang、RTime、CogAgent）、模型与系统证据（AdaEAGLE、Dovetail、MBQ）、已知反证及无独立控制增量的排除样本；定点恢复 OpenReview 具名非暂停前稿及原日榜未果，保留 §5。Dovetail 以 v1 正文的人口而非现行登记摘要处置，DeepSeek 文档引用的既有支持不重收。Ch15、Ch31 复核原稿、数学/评价边界及实际写入；更正 InfAlign 训练奖励和自动评估的角色区分。未重扫全学科登记、访问暂停项或生成 Weekly。V3、链接和空白检查通过。
