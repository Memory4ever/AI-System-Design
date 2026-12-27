# Daily Research — 2026-12-25

**规范：** V3
**窗口：** 2026-12-24 ～ 2026-12-24
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-25T21:42:32+08:00

## 1. 结论

表中 41 个唯一候选家族，21 个深入完成、20 个标准完成；其中 11 个为当窗重要修订或发布。异步 RL 的系统信号：在固定 GPU 总量下，trainer 与 rollout 的供需瓶颈决定 staleness 上限是否有收益；放宽上限不保证吞吐，过紧则可能丢掉已完成的 rollout。推理材料分别讨论 burst 后持续冷态、已读入但未消耗的 SSD KV，以及位置校正后仍陈旧的下游 KV；三者不能用一个 cache hit rate 解释。三处 Books 整合（Ch36 供需平衡、Ch45 按因果顺序修复 KV、Ch48 迁移 drafter 与目标验证）实际落盘并经非书稿作者局部核对。另有撤回的 MoE 调度旧稿已定点解除既有采用。独立复核校正了 In-gram、WebsiteBench、Did Your LLM Really Forget?、Short Prompts 与 TensorBridge 的早期证据及归属，不把新检索、新 arXiv 记录或迟到版次当作新贡献。Books 另 1 项已有覆盖、37 项仅报告。已通过独立验收，无待处理的本窗普通工作；外部保留见 §5。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research Index](https://openai.com/research/index/) 最上方 Dec23 `Animating worlds` 到 Dec21；[官方 News RSS](https://openai.com/news/rss.xml) 的 build 到 Dec25，但首两条发布都是 Dec23 00:00Z；[EIM-1](https://openai.com/index/surprising-agent-behavior-in-eim1/)为官方 Dec23；`?page=2` 回同一首屏 | 已检查 | 无确定当窗同题原文；结论限官方近端目录和具名源 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)／[News](https://www.anthropic.com/news) 最近研究卡、[Alignment](https://alignment.anthropic.com/)；Lean formalization 目录卡 Dec23，后端 `_updatedAt` 跨北京窗口不作发布，且属暂缓领域；[Alignment 报告](https://alignment.anthropic.com/reports/working-around-safety-measures/) Dec22 | 已检查 | 无确定当窗候选；不将今日 News 页头日期当条目日期 |
| SRC-GOOGLE-AI | [DeepMind Publications](https://deepmind.google/research/publications/) 日期降序首为 Dec04，后为 Nov29/15/10；[DeepMind RSS](https://deepmind.google/blog/rss.xml) 顶条 Dec22 14:02Z；[Google Research RSS](https://research.google/blog/rss/) 顶条 Dec23 15:21Z，均早于北京本窗；[Google Research Pubs](https://research.google/pubs/)实际有出版卡片 | 受阻 | 仅 Google Research Pubs 提供年份和 796 页、缺日过滤；有限首屏与具名 Code Churn、Depth/CoT 原件未证日期，不以 RSS 或 15 首屏卡断言整目录零命中 |
| SRC-META-AI | [Research](https://ai.meta.com/research/)／[Blog](https://ai.meta.com/blog/)及[官方出版物结果目录](https://ai.meta.com/results/?content_types%5B0%5D=publication)，日期最靠近 Dec18，随后 Nov12、Nov04、Oct20、Oct19、Oct14，排序在窗口前达到停止点 | 已检查 | 旧 Publications URL 不可用，由同站官方日期目录恢复；结论限其实际条目 |
| SRC-QWEN | [官站英文目录](https://qwen.ai/api/v2/article/retrieval?type=qwen_ai&language=en-US)与[中文目录](https://qwen.ai/api/v2/article/retrieval?type=qwen_ai&language=zh-CN)，各 42 项 `extra.date` 最接近 Dec10／Nov16；[Research RSS](https://qwen.ai/research/rss?language=en-US)及 [Qwen Code Releases Atom](https://github.com/QwenLM/qwen-code/releases.atom)对当日窗口回读精确发布 | 已检查 | 1 稳定 CLI 发布；SDK/desktop 包与晚间 nightly 不独立计入。网页壳和 model repo 更新时间均未作为日期证据 |
| SRC-DEEPSEEK | [官方 News/研究索引](https://www.deepseek.com/news/)及 [API changelog](https://api-docs.deepseek.com/updates)，按日期近端到 12-14、11-13、10-17 更新；当窗 arXiv 有该模型的第三方研究，独立归 arXiv | 已检查 | 未见该厂商本窗新论文、技术报告或有日期明确的系统发布 |
| SRC-MOONSHOT | [平台博客](https://platform.kimi.com/blog)及[研究博客](https://www.kimi.com/blog/)首为 12-22 K3.2 Flash；[代码 Releases](https://github.com/MoonshotAI/kimi-code/releases)从北京 12-25 到 12-22，窗内 2 desktop＋1 CLI canary | 已检查 | CLI 采 1 个家族；两个 desktop 条目仅指构建版本、原始源树和 CDN，不重复算技术贡献 |
| SRC-TENCENT-HUNYUAN | 用户暂停官方入口；本次不访问、不以替代入口恢复扫描 | 受阻 | 仅用户解除暂停后，重开混元本窗来源 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)、[发布说明](https://docs.z.ai/release-notes/new-released)最新可核时间早于本窗；[ZCode Releases](https://github.com/zai-org/ZCode/releases)上界 11-23；[zcode-plugins 当窗 commits](https://api.github.com/repos/zai-org/zcode-plugins/commits?since=2026-12-23T16%3A00%3A00Z&until=2026-12-24T15%3A59%3A59Z&per_page=30)共 3 | 已检查 | 两个 MCP scope diff 同一 family；另一项是 Zotero 对话错误展示／重试，不改 agent/协议机制 |
| SRC-BYTEDANCE-SEED | [发布目录](https://seed.bytedance.com/en/public_papers)Newest → oldest 首 Nov14，后 Nov08/05/04；[Blog API](https://seed.bytedance.com/api/get_article_list_v2?article_type=2&publish_year=2026&page_token=0&count=20&order_desc=true)2026 年 17 行、无下一页，顶部 Seed3D 3.0 Dec13 16:00Z（北京时间 12-14）；[官方仓库](https://api.github.com/orgs/ByteDance-Seed/repos?sort=created&direction=desc&per_page=15)及 EdgeBench [Releases](https://github.com/ByteDance-Seed/EdgeBench/releases)补检 | 已检查 | 未见已核定本窗的相关独立早稿或版本；repo 更新时间不是发布 |
| SRC-BAIDU-ERNIE | [技术博客](https://ernie.baidu.com/blog/zh/)／[研究目录](https://ernie.baidu.com/zh/research/)自顶部 11-11 Flash Preview、11-09 Evolve 到 11-05 Base；[GitHub Releases](https://github.com/PaddlePaddle/ERNIE/releases)近端为旧 ERNIE 4.5；英中原页核搜索误报 | 已检查 | 未见本窗相关发布 |
| SRC-XIAOMI-MIMO | [MiMo 官网 Paper](https://mimo.xiaomi.com/)可见近端从 06-29 MOPD 至旧条目；[模型 artifacts](https://huggingface.co/api/models?author=XiaomiMiMo&sort=createdAt&direction=-1&limit=20)首为 09-27；[MiMo-Code Releases](https://github.com/XiaomiMiMo/MiMo-Code/releases)首为 11-27 | 已检查 | 组织 `updated` 不算新可部署版本，未据此纳入 |
| SRC-MINIMAX | [中文](https://www.minimaxi.com/blog)及[英文](https://www.minimax.io/blog)前沿技术卡到 12-22 与上旬模型、[Agent Tech Blog](https://agent.minimax.io/docs/techblog)顶部 11-17；[MFlashKV](https://github.com/MiniMax-AI/MFlashKV/pull/27)主要机制变更合入本窗 | 已检查 | 1 确版 merge 家族，非新 tag 或原论文首次公开 |
| SRC-ARXIV | 11 类 New/Cross/Replacement 的官方 Thursday 公告，另有 cs.PL Thursday New/Cross 5 条与 [cs.PL OAI 原始版本](https://oaipmh.arxiv.org/oai?verb=ListRecords&from=2026-12-24&until=2026-12-24&set=cs:cs:PL&metadataPrefix=arXivRaw) 小范围交叉恢复；[列表与主题停止点](../_sources/daily-20261225/DISCOVERY.md#arxiv-官方公告原件) | 受阻 | cs.PL 的独有 Replacement 日公告未获；其它 11 类已作本窗主题筛选。唯一具名早稿保留在 SRC-OPENREVIEW / §5 |
| SRC-OPENREVIEW | 因两个作者 ICLR 附注定点查 CDUP／Did Your LLM Really Forget?；定位后者[官方 forum kbMlZBRXVn](https://openreview.net/forum?id=kbMlZBRXVn)，早期评审记录已讨论本文核心统计命题 | 受阻 | 后者直接 PDF/API HTTP 403，forum 仅挑战页；保留旧原件版本或作者公开日期证据的定点恢复。CDUP 无具名早稿证据，不把审稿状态改作已公开时间 |

按需组仅查实际触发项，不扩扫会议或把会议信号当公开日期。未扫描每周来源。辅助 HF Papers 只作同窗线索，未把精选日期认作首发。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Asynchronous RL Done Right](https://arxiv.org/html/2612.39594v1) | 2026-12-24 | 固定 GPU 预算下训练／rollout 平衡先于陈旧度上限；3 + 3 + 2 = 8 | 深入完成 | 整合：`TRAIN-DISTRIBUTED-TRAINING`，[异步吞吐与新鲜度](../../../../books/part-04-training-system/36-distributed-training.md#异步训练必须分开-throughputfreshness-与-objective-ownership) |
| [Marlin: Recurrent KV Memory for Looped Language Models](https://arxiv.org/html/2612.39723v1) | 2026-12-24 | 连续嵌入映射与独立 KV 槽改变受限 looped LM 的两跳推理及 prompt reuse；2 + 2 + 2 = 6 | 标准完成 | 仅报告：机制依赖实验模型、定长槽与训练；不改通用 decoder/KV 语义 |
| [WebsiteBench](https://arxiv.org/html/2612.39766v1) | 2026-12-24 | 同族重要修订，不重复评分；仅采用新增公开论文的状态流程分析，基准 artifact 已早发 | 深入完成 | 仅报告：补充 benchmark 限定案例，不以局部任务改写既有状态验收原则 |
| [Environment-Free Learning from Agent Trajectories with Bottleneck Upsampling](https://arxiv.org/html/2612.38896v1) | 2026-12-24 | 同量轨迹、同教师和训练量下，优先采已有的低覆盖后继阶段；2 + 2 + 2 = 6 | 标准完成 | 仅报告：特定 stage reach 人口及实验模型；无样本阶段仍需采集或交互 |
| [Understanding and Preventing KV Capacity Driven Metastability](https://arxiv.org/html/2612.38927v1) | 2026-12-24 | 在热前缀逐出之前用活跃 session 未来 KV 需求做准入，而非看池总占用；3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：`INFER-SCHEDULING`，[Session Admission](../../../../books/part-05-inference-system/56-inference-scheduling.md#session-admission-是驻留时间上的容量承诺) 的首轮需求预测、保续轮及准入／恢复分离；RampMeter 具体拟合仅本报告 |
| [SluiceKV](https://arxiv.org/html/2612.39579v1) | 2026-12-24 | 读完未插入与插入后未消费分别归因，决定停止读还是优先调度 ready；3 + 2 + 2 = 7 | 深入完成 | 仅报告：两 workload 未隔离 stage-loss 的因果效应，Ch54 现有真实消费成本判断不变 |
| [Edit-Path Cache Repair for Long-Context Editing](https://arxiv.org/html/2612.38268v1) | 2026-12-24 | 修位置不等于修内容，沿 edit→consumer→question 因果方向回放才恢复更多受影响结果；3 + 2 + 2 = 7 | 深入完成 | 整合：`INFER-KV-CACHE`，[非 Prefix 复用](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#非-prefix-复用先修位置再核上下文依赖) |
| [Reusing Parallel Drafters Across Models and Tokenizers](https://arxiv.org/html/2612.39087v1) | 2026-12-24 | 跨 target 迁移 DFlash 把 feature 对齐和 target token 验证分开；2 + 3 + 2 = 7 | 深入完成 | 整合：`INFER-SPECULATIVE-DECODING`，[Lossless 边界](../../../../books/part-05-inference-system/48-speculative-decoding.md#lossless-要区分分布有限精度轨迹与任务结果) |
| [Self-Sampling Guess-Verify-Refine](https://arxiv.org/html/2612.38217v1) | 2026-12-24 | 采样只猜 top-k 门，计数/暂存检查后精化，失败退回 exact 重选；2 + 2 + 2 = 6 | 标准完成 | 仅报告：具体 DSA 选择器的实现和条件，不给通用稀疏 attention 或缓存收益 |
| [Skipped Tokens Are Not a Random Sample](https://arxiv.org/html/2612.38347v1) | 2026-12-24 | 为 top-k 之外的截断尾部估权重和值，同时暴露强 token 漏召不能被尾部补偿；2 + 2 + 2 = 6 | 标准完成 | 仅报告：限定分布近似和少量单序列实验，不能代替索引召回/长程准确率回归 |
| [FlashAdapter-KV](https://arxiv.org/html/2612.39343v1) | 2026-12-24 | 平均 attention mass 与稀有 spike-head 查针失败不同，用保 head 的提前索引寻找 SSD I/O 遮蔽；2 + 2 + 2 = 6 | 标准完成 | 仅报告：frozen 主干与作者 SSD 实验的组合，未证其他 backbone／控制器同等有效 |
| [Two Missing Facts v2](https://arxiv.org/html/2609.22259v2) | 2026-12-24 | 同族重要修订，不重复评分；新对照推翻 v1 的同知识 lookup 优势判定，分离内容与交付 route | 深入完成 | 仅报告：数据代理的单协议反证，不外推至所有上下文管理和 RAG |
| [ZipSRAdamW v2](https://arxiv.org/html/2612.32866v2) | 2026-12-24 | 同族重要修订，不重复评分；发布固定持久字节的三随机种子对照，Wave64 修复早已单独发布 | 深入完成 | 仅报告：后端优化及对照范围，未普遍验证优化器或训练质量 |
| [Roll-JEPA v2](https://arxiv.org/html/2612.37438v2) | 2026-12-24 | 同族重要修订，不重复评分；纠正 RoboTwin 2.0 随机场景摘要值，以正文表为准 | 深入完成 | 仅报告：勘误不是新增动作／世界机制，不挪动 v1 首发日 |
| [Progressive Agent Skill Generation via Reinforcement Learning v5](https://arxiv.org/html/2608.01678v5) | 2026-12-24 | 同族重要修订，不重复评分；v5 缩减 v4 的敏感性、配对区间证据并修正 BFCL 数据格 | 深入完成 | 仅报告：不能把 v4 证据当成 v5 也支持；未发现旧 Books 采用 |
| [MFlashKV Shared Local NVMe 合入](https://github.com/MiniMax-AI/MFlashKV/pull/27) | 2026-12-24 | 由接管设备扩为可选 Linux poll 队列借用，权属及故障回收条件改变；2 + 2 + 1 = 5 | 深入完成 | 仅报告：实验接口和内核布局绑定，未证租户隔离、恢复或稳定性能 |
| [ZCode sources MCP 的全局进程与请求作用域隔离](https://github.com/zai-org/zcode-plugins/commit/e976eff307e4a45884848d16f6ad0c42000d898d) | 2026-12-24 | 共享 server 不再取 process CWD 作为唯一身份，每次请求由宿主元数据定位项目与会话；2 + 2 + 2 = 6 | 标准完成 | 仅报告：应用宿主兼容案例，不等 MCP 对任意代理的身份／授权保证 |
| [Kimi Code CLI 2.12.0-canary.20261224025742-024c2ec](https://github.com/MoonshotAI/kimi-code/releases/tag/%40moonshot-ai/kimi-code%402.12.0-canary.20261224025742-024c2ec) | 2026-12-24 | 发布了 hook 注册层／执行层隔离、转普通 turn 与 schema 适配的可复查纠错；2 + 2 + 1 = 5 | 深入完成 | 仅报告：预览版发行说明与作者测试边界，不签线上安全或模型实际兼容 |
| [Characterizing and Optimizing LLM Serving on Chiplet GPUs](https://arxiv.org/html/2612.39729v1) | 2026-12-24 | 计算和通信在 chiplet 同跑受实体路径与调度资源约束，不由独立带宽排名决定；3 + 2 + 2 = 7 | 深入完成 | 仅报告：MI300X 对照局部补证，未经测试的其它 chiplet、driver 与拓扑不移植 |
| [PASTree](https://arxiv.org/html/2612.38485v1) | 2026-12-24 | 借双 token 评分选树，另测 GDN/attention 树验证代价；2 + 2 + 2 = 6 | 标准完成 | 仅报告：专用 block drafter 的树预算和版本相关 kernel 实验 |
| [Agentic Sandboxes in the Wild](https://arxiv.org/html/2612.38219v1) | 2026-12-24 | 有状态沙箱的负载长尾和共享 host-state 事故改变隔离、配额和生命周期取舍；2 + 3 + 2 = 7 | 深入完成 | 仅报告：带运行环境的生产案例，不等架构全面隔离或跨集群验收 |
| [Atrium](https://arxiv.org/html/2612.38356v1) | 2026-12-24 | PD 分离时保留 handoff 后的主副本，再按压力迁移；相对 oracle 区分命中与零开销；2 + 2 + 2 = 6 | 标准完成 | 仅报告：集中目录和专有 trace 赋予特定成本条件，不替代通用 KV 归属判断 |
| [Locating the Errors That Matter in a Quantized KV Cache](https://arxiv.org/html/2612.38796v1) | 2026-12-24 | KV 误差范数近等仍可引起语义差异；同开销对不同层做功能回归；3 + 2 + 2 = 7 | 深入完成 | 仅报告：模型和精度档相关；不把首层保高精度固定为通用 policy |
| [Linear Indexer](https://arxiv.org/html/2612.38694v1) | 2026-12-24 | 线性分数先缩候选，再按原 score 精核候选；Indexer FLOPs 不等 decode 搬运；2 + 2 + 2 = 6 | 标准完成 | 仅报告：已训练 DeepSeek 条件下的选择折中，不改 exact 或 fallback 合同 |
| [Polyphase Looped Language Models](https://arxiv.org/html/2612.39608v1) | 2026-12-24 | 同一 loop state 上并行构造多个局部态，均合 token 分布而不是再独跑 K 次；2 + 2 + 2 = 6 | 标准完成 | 仅报告：小规模特定 loop 家族，局部读出不能证模型形成真实后验 |
| [Gated and Higher-Rank Delta Learning](https://arxiv.org/html/2612.38228v1) | 2026-12-24 | 残差 state 衰减与每层修正 rank 可以独立控制；2 + 2 + 2 = 6 | 标准完成 | 仅报告：给定预算、下游和训练模型的实验，不批准任意大规模架构替代 |
| [Skill Lock-In](https://arxiv.org/html/2612.38463v1) | 2026-12-24 | 自动 skill 退役须看相同任务人口中的相对边际，而非绝对成功计数；2 + 2 + 2 = 6 | 标准完成 | 仅报告：合成 harm 和特定 judge 反馈信号，未证自演进生产安全 |
| [Multilingual LLM Judges Reward Agreement with the Prompt's Language](https://arxiv.org/html/2612.39126v1) | 2026-12-24 | 固定候选只换 judge prompt 语言，偏好反转；拆开固定英语偏好与 prompt-language agreement；2 + 2 + 2 = 6 | 标准完成 | 仅报告：跨语言 judge 控制设计的受限实证，不将翻译任务结果外推到所有评分 |
| [Answer Graders in LLM Math Reasoning Repositories](https://arxiv.org/html/2612.39009v1) | 2026-12-24 | fork/复制的 answer grader 会在边界输入上反向改变判分，评价需绑定实现身份；2 + 2 + 2 = 6 | 标准完成 | 仅报告：不从代码存在或样例差异判定既有论文成绩无效 |
| [Imagining](https://arxiv.org/html/2612.38500v1) | 2026-12-24 | 训练用文字的流式 response/silence 契约，推理保留真实跨模态编码，拆开何时答和感知输入；2 + 2 + 2 = 6 | 标准完成 | 仅报告：既有对齐 backbone、作答协议及 benchmark 局部迁移 |
| [WorldRUA](https://arxiv.org/html/2612.38306v1) | 2026-12-24 | 操作需要的信息量由下一动作的核验缺口决定，保留场景状态并触发主动观察；2 + 2 + 2 = 6 | 标准完成 | 仅报告：具限机器人/仿真条件，不能把 rehearsal 认证为物理安全 |
| [MV-JEPA](https://arxiv.org/html/2612.39254v1) | 2026-12-24 | 同状态不同视角分别训练还未必能跨视角规划，加入同步目标的动态对齐；2 + 2 + 2 = 6 | 标准完成 | 仅报告：真实相机同步与跨域遮挡未验，不写成通用世界模型接口 |
| [The Geometry of Action-Induced Change in World Models](https://arxiv.org/html/2612.39633v1) | 2026-12-24 | 高维持久状态与每步动作诱发的局部低秩变化不必共用秩；2 + 2 + 2 = 6 | 标准完成 | 仅报告：仿真中局部低秩配置实验，不作为世界状态全局压缩定律 |
| [Control Delayed, Not Denied](https://arxiv.org/html/2612.38546v1) | 2026-12-24 | 预测镜头可提前去噪，但控制迟到需纠正视野与新暴露区域；2 + 2 + 2 = 6 | 标准完成 | 仅报告：交互视频延迟对照，不把近似镜头预测当作控制已提交 |
| [BatonKV](https://arxiv.org/html/2612.39449v1) | 2026-12-24 | 在 query 尚未知时保留覆盖全视野的少量 KV head groups，与先看后压缩或空间裁块不同；2 + 2 + 2 = 6 | 标准完成 | 仅报告：模型相关校准和细粒度空间题，不能保证 hybrid、OCR 与远期任意查询 |
| [AGENTDIVER v2](https://arxiv.org/html/2612.28485v2) | 2026-12-24 | 同族重要修订，不重复评分；新增复杂 directive 及更改 ACFG 人工／自动判分对照 | 深入完成 | 仅报告：防御审计效力绑定 IR、标注和 benchmark，不作实际系统安全认证 |
| [Interpretable Security Analysis of Agent Skills v2](https://arxiv.org/html/2605.00314v2) | 2026-12-24 | 同族重要修订，不重复评分；camera-ready 改持有来源、专家样本及检测证据的表述 | 深入完成 | 仅报告：防御源证据解释，受原标签和定位权限限制，不提供漏洞复现或工具规避 |
| [FARM v2](https://arxiv.org/html/2612.37731v2) | 2026-12-24 | 同族重要修订，不重复评分；新增配对有效性审计与物理资源比较，改变原结论范围 | 深入完成 | 仅报告：只保留评价与资源核算反证，不复刻自动找漏洞流程 |
| [Qwen Code v0.31.1](https://github.com/QwenLM/qwen-code/releases/tag/v0.31.1) | 2026-12-24 | 同族重要修订，不重复评分；稳定版本区分子 agent 首次工具声明与主会话 refresh 的模型/上下文归属 | 深入完成 | 仅报告：现有模型/工具 schema 与效果时授权边界不变；具体修复不等于生产 cache hit 保证 |
| [Adding Tasks to Distilled LLM Workflows v2](https://arxiv.org/html/2611.19299v2) | 2026-12-24 | 同族重要修订，不重复评分；新增跨语迁移及固定旧任务 logits 的读出干预 | 深入完成 | 仅报告：行为分责受训练空间、标签集与固定 reader 限制，不认证复杂工作流的中间状态可交换 |
| [Learned Restraint v2](https://arxiv.org/html/2608.18351v2) | 2026-12-24 | 同族重要修订，不重复评分；新增 privilege reward 消融，外部基准沿用 v1 | 深入完成 | 仅报告：实验模型与合成任务；权限执行和检测不能外包给训练策略 |

## 4. 证据与知识整合

### [Asynchronous RL Done Right](https://arxiv.org/html/2612.39594v1)

v1 §§3.1–3.2 Eq. 2–3、§4.1、§5.1–5.2：每步有效时间由训练与生成（均含不可重叠开销）之较慢侧决定。staleness 是 group 从首次 prefill 到消费的权重版本差：以在途数与等待队列长度除以每步 dequeue 数，另加框架采样偏移；上限触发重采时 dequeue 多于有效 batch。作者固定总 8 个 GB300 节点切出 1:7、2:6、3:5 三种比例；DAPO-Math 上用 Qwen3 4B／30B-A3B SFT，BF16 GRPO/TIS，固定 192 组/步、16 回复/组、C=256、队列容量 5,760；每 25 步评 AIME24/25 avg@32。以 2:6 为例，`Wmax=2` 降低版本差，却让 17% 的已完成组重采，平均步时上升 28% 至 201s；超过满足供给的上限后未见步时收益。§6.3 的八例 collapse 与 train-bound、高 staleness 和归一化 logprob mismatch 有关联，不是阈值定理。§7 多轮 Agent rollout 的在途并发随节点配置变化，只跑 60 步并未测下游准确率；§9 的输出长度漂移、权重和队列迁移是另一层成本。[TRAIN-DISTRIBUTED-TRAINING](../../../../books/part-04-training-system/36-distributed-training.md#异步训练必须分开-throughputfreshness-与-objective-ownership) 仅纳入有充足有效 batch 且 trainer-bound 不加速、超供积压可能使更旧样本被消费、过紧带来重采三点；实际正文及邻接已由非写作者读回。

### [Marlin: Recurrent KV Memory for Looped Language Models](https://arxiv.org/html/2612.39723v1)

v1 §2.1–2.2 先以 soft decoding 将中间态投回输入 embedding manifold，再将软槽写入 BOS 后的虚前缀，让后续 phase 读取；非固定文本 rationale，也不是冻权重零样本。§4.2 表 2 在 Ouro-1.4B 的固定四轮消融中保留槽但写 raw hidden 时两跳测试仍为 0%，同预算下槽的表示与位置要分验；前缀与后缀的小准确差异不能强解释。§4.5 表 5 的 H100 PCIe eager SDPA 短 Balesni prompts 对照固定 24-token CoT；四槽 6.3–7.0× 不外推到服务 TTFT、长输入或者同等可伸缩推理预算。前缀重做 phase-2 prompt KV，后缀可复用；§4.6 在 GSM8K/CRUXEval 显示定长槽截断和退化，不能成为普遍替代 CoT 的设计结论。

### [WebsiteBench](https://arxiv.org/html/2612.39766v1)

作者的 [PyPI 0.0.1](https://pypi.org/pypi/websitebench/0.0.1/json) 公开 wheel 上传 `2026-11-05T22:41:57.853460Z`，落北京时间 11-06。包描述已给 70 个 benchmark tasks、Harbor 0.25.0 与项目 leaderboard，但未含本文的流程表现/轨迹分析。因此本窗是同族论文证据事件，不是 dataset／benchmark 首发。v1 §3.3 的测试分请求级、浏览器工作流和系统级；§4.1 使用 16 小时探索／重建预算，§5.1 单页面响应与交互流程不是配对因果；§6.1 Fig. 5 在 6,723 个已交互的 stateful workflows 子集中，6,028 个仍未复现。§7 仅观察合成、固定的可发现行为，环境为本地 stub，输入界面剥离部分前端信息；轨迹只能指示探索与实现失败位置，不能从分数拆出因果贡献。这里仅采用评估案例，不把结果当通用网页复制或生产成功率。

### [Environment-Free Learning from Agent Trajectories with Bottleneck Upsampling](https://arxiv.org/html/2612.38896v1)

v1 §2.3、§2.5 算法 1：由轨迹的任务阶段到达率找第一瓶颈，对该阶段及后继中实际存在的状态过采样，不创造缺失状态。§3.3 与表 2 使用同数据、同教师响应、同更新次数，与均匀 CD 对照；384 个留出 episode／格， WebShop 的 Llama-3.2-3B 受益更明显，Qwen2.5-3B 主要改善任务得分不能当同等成功率提升。§4.2 同预算随机上采样不能复现收益；证据限两种主任务、确定的 stage 标签分割和作者设置，训练目标成功不能代替 held-out 环境运行或补齐从未到达的状态。

### [Understanding and Preventing KV Capacity Driven Metastability](https://arxiv.org/html/2612.38927v1)

v1 §§3、5–6：作者基于 vLLM 0.24.0 在 8×H200 上测 BF16 Llama-70B／Qwen3-30B-A3B／235B-A22B 的 kernel，并用于校准模拟。近满的 KV pool 可能主要驻有近期用不到的前缀；若 burst 驱逐仍会回来的 session 前缀，重算增多、留存延长，再提高后续需求。图 13 的占用在稳态和失败都接近满，hit rate 变差则已发生淘汰；RampMeter 在估计 live sessions 的 re-use demand 超过池前延迟新会话。两个 trace 的 goodput 是作者 5× unloaded TTFT/TBT 规则下的回放结果；延迟新 session 是代价，未保证不误拒／公平／长期容量预测，也不是 H200 实端部署验收。

### [SluiceKV](https://arxiv.org/html/2612.39579v1)

v1 §2.2 用每 rank 的 page 生命周期记录把 SSD 已读但未推入 DRAM 与推入后尚未消费即被淘汰分开；§3.2 在两个 Mooncake workload、24 次运行、固定 4GB L2／FIFO 的独立控制中发现止读 vs ready promotion 排序逆转，但 X/E 的 arrival rate、前缀长度与 amplification 并不匹配，不能把差额完全因果归于 loss stage。§4 让各 TP rank 保留共同证实的连续前缀，慢读 deadline 不合时转重算；后台写切分给前台读让出机会。§5 的 Llama-3.1 8B/SATA SSD 下 TTFT 达标 91.46%→94.38%、读取下降 37.4%，同时增加写量并恶化每请求最长 token gap 的 p95；不是统一 I/O 或尾延迟净收益。

### [Edit-Path Cache Repair for Long-Context Editing](https://arxiv.org/html/2612.38268v1)

v1 §§3.2–3.3、§4.1–4.3：按位置修 KV 仍可能保留旧 prefix 对后续状态的作用。EPCR 先回放紧邻 edit 的入口，再根据 reach/read 选择后继窗口并正序重算。表 6 固定选中窗口改为由右至左回放或彼此独立，会读到旧状态，match-full 明显回退。MQuAKE 663、RippleEdits 861；约 5.8k prompts 的典型点，4.8% token 回放预算下 MQuAKE 的三个编辑类型在 Qwen2.5-7B、Llama-3.1-8B 平均约 .97、.92。match-full 指输出与全重算相同的比例，不是缓存按位一致、任务真值或完整正确性定理；附录的较长序列和 code edit 不能消除数据/选择偏差。模型是逐 token KV 的 full attention，Mamba／线性/hybrid recurrent state 未证；不满足等价与回归门时全 prefill 保留。Ch45 只纳入“修复集合与执行顺序分别验收”，放在原文档原位编辑的本地重算段后；非写入者读回新旧邻接。

### [Reusing Parallel Drafters Across Models and Tokenizers](https://arxiv.org/html/2612.39087v1)

v1 §§3.2–3.4：按相对深度挑新 target 层，用两个模型的校准轨迹拟合 affine feature bridge；tokenizer 不同则按同一消息的字符结束位置对齐。draft 时在源词表做确定性 greedy proposal，重 tokenize 到 target 词表，以 one-hot proposal 做 target 概率验收／拒后残差采样，未拿源词表 logits 当 target proposal probability。接受的文本再重 tokenize 对齐供下轮，并丢弃不配对的源位置；不重用旧 target KV，也不是换 target 无校准。§4 用 1,024 校准样本、block 16、RTX A6000；主要 Transformers 后端，混合 Qwen 在 SGLang 测 state rollback。Ministral-3-14B 上的 2.3–2.6× 与从零训练比较绑定 target、数据、温度、校准外计算口径；目标模型/量化/并发/运行时变化仍须核同步与有效净收益。理论分布保证是确定性 draft 加正确 target verifier 的条件项，不是服务生产兼容认证。Ch48 在跨词表的路径边际化分支后补充这个确定性替代，区分迁移特征与 target 校验、前缀稳定和退路；非写入者实际读回。

### [Self-Sampling Guess-Verify-Refine](https://arxiv.org/html/2612.38217v1)

v1 §§3.3–3.5、§4.5、§5.1 与 §5.4 表 6：按当行样本猜 rank bracket，完整扫一遍把满足条件的候选 count 和 stage，再只精化跨 K 的 bin。欠量改低阈值、溢出而可能漏赢家则回全行；有限分数含 ties 可检查，NaN 未定义。TensorRT-LLM adapter 为 prefill、decode 分别给合法行范围并在图内取实际长度，不依赖旧行分布。算子网格是 FP32 已捕获分数行、重复到多种 batch，cold 调用与实服务分别量，不把 operator 4.98–6.10× radix 对照当 decode 全程收益。Top-k exact 只对应评分后的索引，不改变打分器质量。

### [Skipped Tokens Are Not a Random Sample](https://arxiv.org/html/2612.38347v1)

v1 §§3.2–3.5、§4.2、§4.4：对 score 建 Gaussian 假设、value 条件均值对 score 线性，按实际 cutoff 对低分尾估计 softmax 权重和 value，作为额外一项；附录 A Lemma 1 的形式条件还包括独立 token 对和连续分数。逐层误差及作者长书 KL 消融说明改进 index 与补 tail 不等价；若稀疏索引漏掉 cutoff 以上的强 token，tail 公式不能补救。结论绑定所测 Qwen 小模型和长书/单序列，代码和科学文本对 Quest 差异缩小、索引占内存，不能用局部头误差替代任务级/多并发的端到端验收。

### [FlashAdapter-KV](https://arxiv.org/html/2612.39343v1)

v1 §§2.1–2.2、§3.1、§5.1–5.5 用冻结 Qwen3-8B 的 head-preserving group INT4 索引，跨层提早触发稀疏页读取；将 head 压成一个共享向量时，平均质量不能推断稀有 needle recall，§5 消融保留 per-head 的动机。选择计算、SSD 单次读、对齐（4 KiB）、真实可并行程度以及运行训练/低比特索引都是分立成本。作者的 NVMe batch 32 128K 结果绑定所测 backbone／比较路径／任务，不能因仍有高 mean mass 或有异步 API 就批准所有负载的准确率与低时延。

### [Two Missing Facts v2](https://arxiv.org/html/2609.22259v2)

[官方同族 v1](https://arxiv.org/abs/2609.22259v1) 的同知识 lookup 优势不再成立。v2 §§3.2、5.3、6 表 7 将空知识合同、补入规则文档与等措辞 lookup/paste 分支分开；在 DABStep 部分已预定的 rule-matching 对照无法支持 ≥5pp lookup 优势，其他切片及评分口径方向不同。§7.2 LiveSQLBench 对 302 道题/22 database cluster 未检出 route 领先，不把未显著当证明完全等价。§8.1 大合同复制在多数据库测试更昂贵，但一库可缓存且没有同样劣势；route 组更换工具/验证器/说明，paste 还含注释。应公平对齐知识后分别量交付成本；不据某一数据代理人工控制推断所有 RAG 或废弃 lookup。未定位既有 Books 直接采用 v1。

### [ZipSRAdamW v2](https://arxiv.org/html/2612.32866v2)

v2 §6.1 表 8 的 ROCm Wave64 spill 修复与两个 `opt.step()` 数字在 [PyPI 0.2.7](https://pypi.org/pypi/zipsr-adamw/0.2.7/json) 已公开（22 日 19:45:18Z → 北京 23 日），不是当窗新增。§6.2 表 9 才是 v2 的当窗控制证据；匹配口径也见 [PyPI 0.2.8.1](https://pypi.org/pypi/zipsr-adamw/0.2.8.1/json)（23 日 19:39:23Z → 北京 24 日），同家族只计一次。A100-80GB 固定 3.6991 B/param、1,000 步×65,536 tokens、3 seeds 的 GPT-2 124M，no-cautious 比 torchao byte-matched 的 in-loop optimizer phase 2.24×，但 loss 高 0.032 nat；加 cautious 的结果另列，不能配到更快的 no-cautious 行。孤立 microbenchmark 17.8× 受 CPU 调度混杂，§6.3 不同模型/任务确有失败边界（如小模型 BF16 Conv1d 工况更慢）。不能凭单短训练发布数据当普遍质量或更低显存的生产保证。

### [Roll-JEPA v2](https://arxiv.org/html/2612.37438v2)

v1 不在本日新稿；[v2 Replacement](https://export.arxiv.org/list/cs.RO/new?show=2000#item141) 的修改说明只更正摘要里 RoboTwin 2.0 的随机设置：v1 摘要 83.2%，v2 83.7%，对应正文 §5.2 的表 3 与附录分项，clean 为 86.3%。这对 26M policy 与作者两种场景比较的数字改动不等于新训练、不同 control objective 或跨场景泛化：两种 scene 均出现于训练，模型合并后训练用 27,500 demonstrations、单 RTX 5090 约 23h。§4.1 的不坍塌条件另受 action utility 与 future-prediction 权衡；这条机制不能被当成本日新增。保留作者范围，未改 Books。

### [Progressive Agent Skill Generation via Reinforcement Learning v5](https://arxiv.org/html/2608.01678v5)

对照 [v4](https://arxiv.org/html/2608.01678v4) 与 v5：Figure 2(a) 数据错配及替换不是 v5 首个修复，前一日已对 v4 处理。v5 的表 4 小幅更正数格 BFCL baseline（如 GPT-4o 的 Anthropic Skill-Creator 车辆格 57→58），并从附录移除 v4 的 D.4 sensitivity 段、配对 bootstrap 表及部分鲁棒性分析；保留作者 anchored rollback 的主要方法和正文偏好比较。不得把旧附录的已删区间写成 v5 仍提供；也不将删表读成方法被完全推翻。该稿版本不是 datasets／实验日志的独立验证；不重评分、不改 Books。

### [MFlashKV Shared Local NVMe 合入](https://github.com/MiniMax-AI/MFlashKV/pull/27)

这是 merge 事件，不是 PR 首开或论文首发：官方 `merged_at=2026-12-24T07:22:24Z`，确版 [`dd5f953`](https://github.com/MiniMax-AI/MFlashKV/commit/dd5f95365746e640d414a53e303b31dc27c28cdf)。检查同一 diff 的 `target/shared_nvme.h`、`src/cuda/local_host.cc`、`target/README.md` 与 `API_IOLINK.md`：Exclusive 仍默认；Shared 是 CUDA Local 使用 DRAM slots、Linux 保有 controller/IRQ 队列，另一侧仅借用 poll 队列并在正常 close 后回交其进度。专用未挂载分区的软件范围检查不等于设备级多租户权限；文档限定可信参与方、x86-64 Linux 5.15/6.8 与匹配版私有驱动布局，明确未实现 reset/遗弃队列的自动恢复。变更是作者公开合入的实验接口，不把首发论文性能数字或其他 RoCE 路径继承到 Shared，未运行真设备或重置测试。

### [ZCode sources MCP 的全局进程与请求作用域隔离](https://github.com/zai-org/zcode-plugins/commit/e976eff307e4a45884848d16f6ad0c42000d898d)

同仓库两个同日 `Source-Commit` 案例作为一个 family：金融 sources `e976eff` 07:53:37Z、[法律文件 `c2ffcf3`](https://github.com/zai-org/zcode-plugins/commit/c2ffcf3c1b9c8e82debe58fe8138b7d44ff58e3f) 05:41:51Z。Finance PR diff 源代码、README 和 `tests/finance-sources.test.mjs` 指出 Node 常驻 MCP 全局复用时按宿主每次调用的项目目录与 session 覆盖环境的默认目录，旧宿主有回退；测试在同一个 server 中给同 session ID 不同 workspace，验证各自能读本地 artifact、异 scope 返回 unavailable。Legal 在 `legal-sources.cjs`/`mcp-runtime.cjs` 及测试中同样按请求的本地 scope 隔离文件落点。元数据是宿主信任边界，不是调用者自报即可授权；不外推到网络/多租户身份认证，未运行作者测试。

### [Kimi Code CLI 2.12.0-canary.20261224025742-024c2ec](https://github.com/MoonshotAI/kimi-code/releases/tag/%40moonshot-ai/kimi-code%402.12.0-canary.20261224025742-024c2ec)

GitHub `published_at=2026-12-24T03:23:16Z` 的 CLI canary 是确版发行，PR 本身早已合并不挪为当日首创。[#6844](https://github.com/MoonshotAI/kimi-code/pull/6844) 让 `/init` 进入主 agent 普通 turn，复用进展、完成、取消和 replay/undo，不再合成无对应工具调用的子代理事件；[#6851](https://github.com/MoonshotAI/kimi-code/pull/6851) 修复用户配置适用的工具拦截 hook 被静默漏跑，保留插件注册检查，作者做了差分测试但没有安装该预览版实测；[#6858](https://github.com/MoonshotAI/kimi-code/pull/6858) 修正模型请求中的布尔属性 schema 转换，范围仅已知 properties 位置、mock Kimi 测试而非线上资格；将任意值属性适配为字符串也不是无损 schema identity。保留单版本的协议边界，不提供复现失效的具体配置，不推出通用安全证明。

### [Characterizing and Optimizing LLM Serving on Chiplet GPUs](https://arxiv.org/html/2612.39729v1)

v1 §3.1 在 8×MI300X、ROCm 7.2.4 下让 GEMM、MoE、paged decode 与 SDMA／CU P2P 共跑，通过干预物理 path 与并行边界分别识别跨 XCD 同步、共享 IOD 和 link 方向。§§4–5 在 vLLM 0.28.1、HIP Graph、禁用 prefix cache 上测试 dense/FP8 MoE/MLA 及多种 PD，表内同一 4 GPU 30B 8K→64/c24 对照存在吞吐改善而 TTFT p50 变差的配置。不能按单算子 bandwidth 给所有 co-run 排序；拓扑、方向与明确 SLO 同时入决策，但实验不认证其它机型、驱动或任意 SLO。

### [PASTree](https://arxiv.org/html/2612.38485v1)

v1 §§3.2–3.4、4.1–4.2：块并行预测的 marginals 与相邻 token 对分数的近似条件不同，后者改变 child 排名，但不赋予 draft 提交；树形 attention／GDN 路径另付验证开销。§5.1–5.3 用 SGLang 0.5.18、H100 FP8 及 DGX Spark NVFP4，模型有 MUSE-Glimmer、Qwen3.8 GDN 与 Qwen3 MoE/自训 drafter 条件；表 3 固定树规模 48 下 mask kernel 从 2K 的 2% 到 32K 的 13% 验证时延改善，和主表平均净收益不是同一指标。接受长度和多层实现均是该工作点，不能给任意推测树收益。

### [Agentic Sandboxes in the Wild](https://arxiv.org/html/2612.38219v1)

v1 §3.2–3.4 区分运行 sandbox identity 与操作，其中创建状态可跨 turn，执行资源与宿主控制平面有独立边界。§4.1–4.2 含三生产 cluster，2026-06-01 至 08-31，约 18M sandbox、8.4M sandbox-hours；监测 15min 聚合，不能读作瞬时尖峰。§6.1 表 4 的原部署宿主共享状态受租户操作影响，证据支持最小运行权限、默认更强隔离及恢复探测的设计动机；不能仅凭部署路径或新台账认定所有逃逸已解决。GPU/GUI workloads、复用与隔离净费仍须环境分开验。此处只记录防御与运行观测，不复现故障。

### [Atrium](https://arxiv.org/html/2612.38356v1)

v1 §§2.4、3–4：一份目录只持引、目标是避免重复 KV，Decode handoff 后作为主副本，在有内存压力才移动，使用空闲 Prefill HBM、Decode 与 host 三类容量。§6.3 在作者 10 秒 P90 TTFT 目标下比较保留 handoff、分层与 eviction，固定部署的受支持会话数提高，但并非宽泛的客户负载 SLO。§6.5 的 oracle 是特定会话 trace、缓存容量与 eviction 规则下的 benchmark 上界，不是所有 serving 调度可证明的最优；同节 prefill 算力仍限制吞吐，§6.6 目录 CPU 和读延迟并非零。该论文不豁免物理副本、恢复或实际公平性检查。

### [Locating the Errors That Matter in a Quantized KV Cache](https://arxiv.org/html/2612.38796v1)

v1 §§2–4 把 FP8 舍入限制到第一层 keys、把该层计算提高精度来区分误差来源：相同重构误差规模不意味同一 attention/logit 改变，层保留要按真实 query 的作用验证。§5.3 的 Qwen2.5-7B 同预算 layer0 对 layer27 明显上升，但 Phi 的配对区间跨零；§7 对 Llama 的原量化不失效时没有保 L0 收益，而 Mistral token-wise 2-bit 的误差分散到更多层。页尺寸、BF16 窗口与 admission 另付成本，不利用模型个案定默认层。

### [Linear Indexer](https://arxiv.org/html/2612.38694v1)

v1 §§3–4 折合已训练 heads 的近似线性 score，允许先取候选再回原非线性 selector 验候选；跟基于已给分数行的 exact top-k kernel 不是同一个优化点。§5.1、5.4–5.5 在 DeepSeek-V4-Flash/V3.2 将单 H20 indexer 比较和单请求 8×H20/FP8 KV TP8 服务分开；缩短算子时间只带来较小幅的实际 TTFT 改善，质量仍需看预算和任务切片。§6 后验结构解释不是训练起因，在所测 decode 读量不变时也不加速；候选漏召不能靠准确排名修复。

### [Polyphase Looped Language Models](https://arxiv.org/html/2612.39608v1)

v1 §§3.2–3.3 用相位嵌入在共同 loop state 周围并行读 K 个状态，然后对下一个 token 概率取平均并以混合概率做训练；不等 K 次完整 looping 或 token 级多数表决。§4–5 140M–1.3B 从同 family Parcae 和单状态版本查证，同参数和 token 条件结果支持额外读出有用，而实测层深、K 和后训预算仍制约速度及质量。作者将其解释为近似隐状态期望；不能据测试分数推定得到了真实 posterior 或一般 reasoning 收敛。

### [Gated and Higher-Rank Delta Learning](https://arxiv.org/html/2612.38228v1)

v1 §§3–4 从带权 ridge 推出两个轴：gate 涉及进入 residual state 的保持率，而高 rank 允许用多组 key/value 同时校正，不把已有 state 所有方向绑到同一秩。§6.1、6.6–6.7 以受测语言预训练模型比较写入保留和投影；固定 norm 的降秩与 next-token loss 消融支持多方向不是纯范数假象，但所测深度／窗宽／layer 次序与成本共同改变结果。不能把分析认成所有深层 Transformer 的可逆或状态不丢失保证。

### [Skill Lock-In](https://arxiv.org/html/2612.38463v1)

v1 §§3–4 指顶层成功计数可掩盖个别 skill 的负边际，低质量触发和低曝光也会混淆退役依据。§6.1 Fig. 2 的模拟偏差下，用匹配 reference task 比较的策略比阈值计数退役更多作者植入的 harmful cases；§6.2 的 live judge 还有可执行反馈辅助并有错误近零的漏项。§7 判断保证受配对人口、公平 judge channel 和漂移约束，持久审阅偏移仍能误退役，不能跨宿主地认证自动技能库的安全。

### [Multilingual LLM Judges Reward Agreement with the Prompt's Language](https://arxiv.org/html/2612.39126v1)

v1 §3 构造内容同源的译写对和顺序控制，§4.2 固定候选答案仅改判断 prompt 的语言会反转偏好；§4.4 实际结果中 round-trip 语言不变也能引入性能落差，说明将同语对与跨语对直接比会混入翻译质量。如果不同语言和正确性本相关，评测应固定 prompt、候选事实与翻译流程。作者覆盖的混语形态、译者/标注者和任务约束使绝对百分比不可推广到全部模型和自然语言混用。

### [Answer Graders in LLM Math Reasoning Repositories](https://arxiv.org/html/2612.39009v1)

v1 §§IV–V 以流行数学仓库查找 scorer 文件，对同输入测不同等价判定；57 仓库有 25 个实际找到 grader，13 个至少有一项不同判决。§V-C 在 220 个 numeric responses 中，parser 或等值定义不同令两个常用 grader 分歧 109 项；这是 VerifierBench 的诊断采样，非一般数学任务自然错判率。§VII 没重跑各原 pipeline，不使用其代码静态存在、第三方 benchmark 或单例差异推翻此前成绩；grader 版本、抽答案与表示约束需原样保留。

### [Imagining](https://arxiv.org/html/2612.38500v1)

v1 §§3–4 用 72 种任务卡合成 36,000 次文字流，把每秒输入标为答或静默；预测目标是 response timing，不是用文字替掉模型的真实视觉/音频。§5 用 Qwen3-Omni-30B-A3B-Instruct 只调语言模块，推理撤掉文字辅助提示并用冻结 encoders 输入真实流；作者五个 benchmark 领先受比较任务、解释和编码预对齐限制。测试得分不证 sensor drift、连续物理交互、真实输入漏帧或任何全双工延时保证。

### [WorldRUA](https://arxiv.org/html/2612.38306v1)

v1 §§3.2–3.5 让同一阶段计划先过稀疏几何/局部置信度的 rehearsal，缺信息才用主动观察补场景，并跨任务记住 scene model。§4 两种仿真与单双臂实机对照的 12 trial；失败后一部分子任务会重置用于分项，不能把 43/48 subtask 当整套无干预成功。需要每项实测允许误差以及动作/环境边界，低可见、不稳定物体或未覆盖接触模型都可能使局部检查失效；只记观察/计划/执行分工，不把软件仿真授权物理运行或操作安全。

### [MV-JEPA](https://arxiv.org/html/2612.39254v1)

v1 §§4–5 在同 simulator 状态、动作和时间戳重渲染多个条件视图，用跨视角目标迫使动力学预测对齐。§6 表 2 同视角与交叉目标分别测，每格 50 episode、三 seed；单独把两个视角练好或把自预测 loss 加倍，没有取得同样的 mismatched planning 成功；显式 Align 基线已经恢复部分，方法的额外收益随模型容量与环境变化。§7 条件有限且严格同步，仿真中压缩视角差异不证真实传感器遮挡、不同 exposure time 或跨场景通行。

### [The Geometry of Action-Induced Change in World Models](https://arxiv.org/html/2612.39633v1)

v1 §2.1 同一 reset state 下分叉 256 组五控制动作，在四任务的 96 个起点／任务拆分基底估计与回查，不把无动作的共同变化当动作条件信息。§3.1 以局部 state/history 依赖的读写因子控制增量 rank，§4.2 冻结 encoder、独立改 latent width 和 update rank，并设窄状态的计算匹配对照，说明仅看每步低秩不足以给远期规划裁状态。仿真、选定 encoder/控制跨度和状态分布定界，不是全局低秩定理或真实机器人安全性结论。

### [Control Delayed, Not Denied](https://arxiv.org/html/2612.38546v1)

v1 §3 在真 camera input 到来前预测控制并开始去噪，发现位姿不同时对旧可见内容 warping、对新显露区域扩大重噪分量。§4 在 SolarWM 近邻基准和实验场景分别检查摄像路径与视频质量；生成处理量、GPU 时间与交互输入等待分开，预测偏差与 view 新出现物体仍增加重作。此处比较视频控制事件处理，不把投机结果当用户最终的动作提交，不外推到任意模型或未知视野的物理场景。

### [BatonKV](https://arxiv.org/html/2612.39449v1)

v1 §3.1 固定首问答，压缩发生在看到后续 query 之前，不能回灌原图重编码；§4.1–4.3 在筛过的跨图部分 KV 交换和 disjoint pages 上用同预算 masks 诊断可读出细粒度区域。§6 8 个 3–32B VLM、给定证据切片和固定 calibration 能改善跨象限细读，§8 混合 Qwen3.5-9B、窄 head 预算、密 OCR/非 Qwen 有反例，粗语义也未必需要 full-FOV groups。被换头有条件转移不认证每个 head 的必要性；存读 KV、校准和实际 serving 未由准确率代替。

### [AGENTDIVER v2](https://arxiv.org/html/2612.28485v2)

12-24 cs.AI Replacement #433。[v1](https://arxiv.org/html/2612.28485v1) 只从 243 directives 取人工校验样本；v2 §§3、5.1–5.2 额外加入 211 更复杂 directive，共 454，图 4 的 48 ACFG 样本评语义一致性改用自动 judge，且新任务的评测案例由作者构造。样本扩大与人工/自动标签变化一起变，不能把 v1/v2 的分数当同量表性能进步；形式检查仅对已抽到且正确编码的图，不认证自然语言任务没有漏状态或真实工具 runtime 授权。仅记录防御审计证据变化。

### [Interpretable Security Analysis of Agent Skills v2](https://arxiv.org/html/2605.00314v2)

12-24 cs.AI Replacement #361。对比 [v1](https://arxiv.org/html/2605.00314v1) 和 v2 §§III、V–VII，camera-ready 不把自动试遍大目录当风险真值；区分社区 issue 用于构造 taxonomy、较窄人工标注集，以及有具体 fact provenance 的 findings。静态行为图与确定性检查器仍受语言抽取、权限 scope 和标注覆盖限制，541 项分层样本的 P/R 不是全目录流行率、也不能验证生产环境。只保留事前审计证据须能定位的机制及样本边界，未复现检测器或攻击示例。

### [FARM v2](https://arxiv.org/html/2612.37731v2)

12-24 cs.AI Replacement #453。[v1](https://arxiv.org/html/2612.37731v1) 到 v2 §§5、7 的评估把原协程数量描述改按物理 core/控制配比，配对双评审从 28 增至 53 轮，另增离线 replay。生成次数、人工核定之后的有效去重、空等待与端到端成本明确分账，消除“廉价侧产量大就是效果好”的误读；作者的报告／确认／修复数量还涉及该项目更早实验，不是全部 v2 机制的归因。这里仅保留质量与资源核算差异，不复刻自动化搜索方法。

### [Qwen Code v0.31.1](https://github.com/QwenLM/qwen-code/releases/tag/v0.31.1)

同 [12 月 23 日 v0.31.0](../23/README.md) 家族，GitHub 精确时间 `2026-12-24T08:30:07Z`，npm CLI 包 `09:25:02.335Z`，两者均落本窗，不用 Atom 更新时间充当发布钟。[#22137 精确 diff](https://github.com/QwenLM/qwen-code/pull/22137.diff) 的 `client.ts`、`agent-core.ts` 和 `client.tool-context.test.ts` 将子 agent 的首次声明绑定自己的模型；主会话刷新按主模型重建声明，并退出触发者的 teammate 上下文。主模型本身切换仍可改变 schema。作者回归分别覆盖三个边界，未独立跑该版本或验证部署 cache hit；schema 可见并非执行授权。现有 Ch78 与 Ch82 已把声明、模型上下文与拥有者权限分开，因此仅报告此版本修正。

### [Adding Tasks to Distilled LLM Workflows v2](https://arxiv.org/html/2611.19299v2)

cs.CL Replacement #201 的官方说明标明同族大幅改稿，新增跨语迁移与保持旧 score 的干预；次一版不代本窗 v2。§§2.1、3.1 冻结原 encoder/writer/router，在 MASSIVE 合成 handoff 的共享表征中预测中间向量，再用独立英语 MTOP 档案训练固定 readout，施用于多个语言 student；验证用互斥 source IDs，配对区间按 ID 重采。§5.1–5.2 固定 18 个旧 routing logits 仍可改变附加 intent/slot 效果；若同时固定旧 intent logits，改善更小；在只换旧 router 不可见方向的 handoff 对应时新 reader 反退。支持“旧任务输出一致未保全剩余可用信息”的局部反证，不认证隐藏状态可以自然-language 互换，也不批准未测任务或访问权限。

### [Learned Restraint v2](https://arxiv.org/html/2608.18351v2)

cs.LG Replacement #398 的官方说明标明增加 reward ablation。§III-B 描述宿主 broker 分开审计行动意图和执行后实际效果，训练不代授权；§IV-C Table IV 在同一 500 训练任务与无重复模板的 50 验证任务、400 步、三 seeds 下只改 privilege penalty。去完全 penalty 的 safe-success 低于 full；去 task envelope 的汇总看似更高，去掉两类格式任务后不再显示相同收益。消融差异主要反映任务完成率，不能据此声称越权率下降。§IV-D 的外部基准和 shared-parse 比较分母均沿用 v1，不是本次增量；§V 限于一个 4B 模型、合成动作环境及手工 sufficient envelope。作者分数不证线上安全或所有任务已最小授权，不复刻越权路径。

## 5. 缺口与下一步

cs.PL 的原始 Replacement 段、Google Research 的按日目录、下述精确 OpenReview 早稿和混元暂停是本窗终态保留项，不用于正面证据、Books 或无遗漏断言。

- cs.PL 12-24 原始 Replacement 段：官方镜像及 CDX 均未恢复这类的原始日公告；[OAI exact 分类](../_sources/daily-20261225/DISCOVERY.md#arxiv-官方公告原件)只核到了 10 个元数据身份，从 cs.AI/LG 原批次交叉验证 4 个相关修订。只接受归档当日 cs.PL 原稿、证实额外具名事件的分类／版本原件，不用其他类新稿或 OAI 修改时间补作全覆盖。
- Google Research Pubs 当窗主题子路由终态保留：RSS 与 DeepMind 目录日期已核，但 Google Research Pubs 正式出版列表只有年份；首屏的具名 Code Churn、Depth/CoT 条目页无公开自然日，定点 arXiv 同题未恢复。只需其日期化官方索引或相同稿的正规日期原件，不重扫年度目录；不入候选或宣称排尽。
- [Did Your LLM Really Forget?](https://arxiv.org/html/2612.38888v1)：早期评审已包含原拟采用命题，但 [早期同稿版号与原件](https://openreview.net/forum?id=kbMlZBRXVn) HTTP 403／挑战页，精确 v1 相比旧稿的贡献未核。需要有日期的该 OpenReview 论文或作者同稿原件和改动说明；限本家族恢复。已退回当日审议中的 Ch66 两段，不动原有章节论点。
- 窗外线索：`2612.39155` In-gram 由 [作者 v1.0.0](https://github.com/no-way-labs/in-gram/releases/tag/v1.0.0) 和[同版数据存档](https://api.datacite.org/dois/10.5281/zenodo.24123056)定位北京时间 11-11，固定 README 已引用同核心论文与具体对照。当日本刊归档未增加已确认机制，不纳本窗；可只到 11-12 日报核对是否有相同首发事件，本任务不移归属或改旧日。
- 已核实的纠错：[来源记录](../_sources/daily-20261225/DISCOVERY.md#重要修订与撤回信号)记载逐项修订与撤回判断。[2602.21626v3](https://arxiv.org/abs/2602.21626v3) 是撤回而非不可读，[旧日报处置](../../02/27/README.md#5-缺口与下一步)与 Ch21／Ch56 的采用链已定点清理，非写入者核对实际 diff 与邻接；不对 2606.15177 新评分、移日期或继承撤回版证据。
- 混元为用户暂停，不属于本轮可执行补查，当日没有该来源覆盖；如获授权，只重开当日网址入口。

## 6. 复核

复核者：`dec15_repair`、`root`（非本日报作者）；三处 Books 写回另由非写入者复核。

结论：通过

独立复取 11 类官方 New/Cross/Replacement 段的数量与停止位置及 cs.PL 的 5 条 New/Cross；10 条 OAI 记录只用于有界补证。核对全部 37 项 arXiv 和 4 项机构候选的日期、准入、主张与处置。定点校正 WebsiteBench、In-gram、Short Prompts、TensorBridge 与 Forget 的早期公开和本窗增量；Forget 精确早稿不可得，撤回 Ch66 本轮两段且保留原章邻接。对最后两项修订锁定 v2，区分固定旧输出与新读出，收窄 Learned Restraint 的新增证据为消融。普通排除分层检 5 项（医疗分割、CAD 匹配、数据综述、专用系统材料、机构窗外日期）；高信号排除核 8 项（3 条撤回、1 条仅改排版、3 条早版重复、1 条外部保留）。未对所有宽列表身份逐篇做审阅。复核实际三处 Books 正文、已有覆盖、撤回纠错链及 §5 的重开条件，结构另跑机器校验。
