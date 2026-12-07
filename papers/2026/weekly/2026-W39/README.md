# Weekly Research — 2026-W39

**规范：** V3
**窗口：** 2026-09-20T09:00:00+08:00 ～ 2026-09-27T09:00:00+08:00
**窗口说明：** 按 2026-11-22 年度来源补查授权保留原归档窗口与既有候选日期；新增来源以当前 2026-09-20～09-26 七个北京时间自然日核对，边界差异单列，不搬动旧候选。
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-11-22T14:42:27+08:00

## 1. 结论

原周按周日 09:00 截点。09 月首次补齐 09/26、09/27 两份 Daily 时没有确认新事件；现有自然日补查已另验收，当前记录以其完整六部分为准，不把首次结论沿用至今。

29个每周来源的新增检查已结束在具名停止位置或隔离限制。有限来源审阅从五个提议收窄为四个贡献候选：verl的IPC释放回执、FlashInfer的调优资产身份、nccl4py的同步会话/调用身份、KServe的独立退出清理；METR评估经原文与具体现有命题对照后在分母前关闭，不因机构或模型名强留。四项必要增量已写进Ch36、Ch49、Ch61的原论证，实际写后验收汇总见§6。它们不是四种取代旧方案的新框架，而是不同边界上的资源复用与控制责任。

11 月补查复用 09/21～27 七份已验收 Daily，不以旧版 113 行衡量当前覆盖。现有 393 个事件表行合并成 391 个精确键（不是周级新增分母）；同题的发表、修订、相同 PDF/abs 链接及运行版本不重记机制。新增三项精确周内证据：Opus 系统卡的缺文件任务与完整任务对照、Astra 系统卡的评估更正、EverOS 发布的单写者和重试边界；Google 具名白皮书复用已有的精确 PDF 与日级写后证据，不二次整合。三项已独立复核，均仅报告。[补查证据](./_sources/SUPPLEMENT_20261122.md)另记录 Ai2 和 Qwen 目录仍不足以证明的范围。

## 2. 来源覆盖

### 每日来源：复用既有结果，具名缺口定点恢复

七份固定Daily窗口相接，覆盖本周：
[09/21](../../09/21/README.md)、[09/22](../../09/22/README.md)、[09/23](../../09/23/README.md)、
[09/24](../../09/24/README.md)、[09/25](../../09/25/README.md)、[09/26](../../09/26/README.md)、[09/27](../../09/27/README.md)。
09/20日报不在本周七份之内。复用证据不等于复用旧完成标签；本轮没有重抓整个每日来源组。下表前14行为每日来源复用，后29行为每周来源新增扫描，依据[每周发现记录](../../09/_sources/weekly-2026-W39/weekly-source-discovery.md)。`100+next`表示第一页100项后止于远早于窗口的历史段，不表示读完所有历史页。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | 七日官方目录/RSS与报告所列实际停点；周末最新八项核日期 | 已检查 | 09/26业务案例关闭；各日受限声明不外推零遗漏 |
| SRC-ANTHROPIC | 七日 Research 和具名公告；本轮定点核 09/22 厂商原卡 §6.2.2 / §6.4 | 已检查 | 09/22 官方日期落在周窗；不挪入任一旧日报 |
| SRC-GOOGLE-AI | 复用 DeepMind/Research 及 09/24 日报已恢复的 Private AI Compute 白皮书和 Ch72 写后复核 | 受阻 | 具名白皮书已闭；仅标年份的 Publications 未证逐日完整 |
| SRC-META-AI | 复用日级目录；定点核 MaD-RL 机构页显示 09/24 | 受阻 | 页面日期不证明绑定同核心 v1 正文；尚缺本周可核同核心原件 |
| SRC-QWEN | 七日官方目录/artifact及09/27恢复的60/40条列表；本轮具名核对空壳条目与09/22有界性 | 受阻 | 09/24空壳无正文，09/22缺带日期历史目录；可见卡片及已验版本不证明完整目录 |
| SRC-DEEPSEEK | 各日报News、研究索引与周末可见十项 | 受阻 | 查看全部/API Docs入口未恢复范围被隔离 |
| SRC-MOONSHOT | 七日平台博客、明确发布与具名artifact | 已检查 | 仅覆盖记录所列仓库/版本，不外推全部branch |
| SRC-TENCENT-HUNYUAN | 保留旧 publicList、UniRL 等已验收原始事件；本轮全源停止，无请求、重试或委派 | 受阻 | 旧证据保留，不授本轮增量覆盖 |
| SRC-ZAI | 复用Research/notes/release；周末15项完整目录 | 已检查 | 既有ZCode日级事件在周窗定点对齐，不重新扫描全站 |
| SRC-BYTEDANCE-SEED | 复用论文/Blog目录，周末官方API返回数量与publish字段 | 已检查 | 只用PublishDate，不用UpdateTime冒充首发 |
| SRC-BAIDU-ERNIE | 复用Blog窗口停止点与明确release | 已检查 | 不扫描普通Paddle活动 |
| SRC-XIAOMI-MIMO | 七日 Paper/Blog 与协议事件；复用已经验收的晚发现 V2.6 具名证据与 10/10 机制记录 | 已检查 | 分开报告披露和已采用机制，不调整原材料归属 |
| SRC-MINIMAX | 复用Blog/明确release，Agent壳目录已由llms.txt恢复 | 已检查 | 只恢复实际关联入口，不全面审所有commit |
| SRC-ARXIV | 复用 09/21～27 当前日报及其补查证据，包括旧时段的 09/21～23 定点恢复 | 已检查 | 晚恢复材料按原候选不改期；周级家族归并不等于再抓日频分类，见 §5 |
| SRC-MISTRAL | News可见顶部日期段，最新09/16，停于09/10～08 | 已检查 | 未逐按钮遍历87篇历史正文 |
| SRC-AI2 | Papers 年度页与 [Latest research 第二页](https://allenai.org/research?o=9) 的带日期列表（10/01→09/01） | 已检查 | 该带日期列表跨越窗口，无本周条目；不把部分出版物索引外推为机构全量 |
| SRC-BLACK-FOREST-LABS | Research三张卡至尾，最新03/03 | 已检查 | 限该公开入口 |
| SRC-PHYSICAL-INTELLIGENCE | 主页/Blog/Research/裸域及官方域名补检 | 受阻 | 403或抓取失败，未恢复可采用本窗原文 |
| SRC-WORLD-LABS | Blog研究与News可见卡至尾，最新09/01 | 已检查 | 旧Atlas不重入选 |
| SRC-SSI | Updates三项至Back，最新07/26 | 已检查 | 主页方向不是公开算法 |
| SRC-REFLECTION-AI | Blog两篇与News十项至尾，最新07/14 | 已检查 | 组织采购/融资不作机制 |
| SRC-AMI-LABS | Updates唯一03/10与主页方向 | 已检查 | 不将成员旧成果冒作机构当窗成果 |
| SRC-THINKING-MACHINES | Connectionism七项至尾，最新07/31 | 已检查 | 产品导航不当研究 |
| SRC-PRIME-INTELLECT | Blog09/23→09/17→08/28段与Sandboxes核心 | 已检查 | 组合成熟隔离/调度原则，前分母关闭 |
| SRC-SAKANA-AI | Blog09/25奖项、09/24advisor至09/18段 | 已检查 | 两组织事件关闭，不读旧论文重计 |
| SRC-RECURSIVE | Recent Stories与具名置顶研究日期06/11 | 已检查 | 窗外研究未全文重审 |
| SRC-MIND-LAB | 重定向后的Publications六项、Updates09/22→09/02与V1.1核心 | 已检查 | 局部产品迭代未分离替代解释，关闭 |
| SRC-SAND-AI | 组织11仓到尾、三相关release/News，MAGI-2核08/05 | 已检查 | 普通push不是新研究 |
| SRC-EVERMIND | EverCore 两卡窗外；补查 [EverOS 官方 Releases](https://github.com/EverMind-AI/EverOS/releases) 及 09/24 的 v1.4.0／v1.4.1 正文 | 已检查 | 新增一项发行事件家族；依赖修版不重复评分及不冒充新内存机制 |
| SRC-METR | Research/Risk Assessment与Opus5.5原文核心 | 已检查 | 具体已有评价合同，无独立长期增量；私有生产率不采用 |
| SRC-PYTORCH | releases69项到尾，最新09/02 | 已检查 | 不扫描普通PR |
| SRC-MEGATRON-LM | releases46项到尾，最新09/18；README顶部News | 已检查 | README月级旧条目不重计 |
| SRC-DEEPSPEED | releases100+next，最新09/16，停2021年历史段 | 已检查 | 未遍历next历史页 |
| SRC-VERL | releases16项到尾，v0.9.1及必要#7873/精确版本代码 | 已检查 | 采用发布中的保护变化，不冒充机制首次披露 |
| SRC-VLLM | releases100+next，v0.30核心与旧PR日期 | 已检查 | 已知FastStart/scale-out首次机制窗前；未审762个普通commit |
| SRC-SGLANG | releases61项到尾，最新09/18 | 已检查 | 不由其他项目引用扩大PR队列 |
| SRC-TRITON-LANGUAGE | releases7项到尾，最新08/28 | 已检查 | kernel language，不是推理服务器 |
| SRC-FLASHINFER | releases100+next，0.7.0/rc4归一；Autotuner v2 §1～5 | 已检查 | 默认/experimental/已知错误均限定，不采用宣传倍数 |
| SRC-NCCL | releases17项到尾，页内nccl4py0.6及pinned调用合同 | 已检查 | 不是新C++ NCCL发布，device API experimental |
| SRC-HF-TRANSFORMERS | releases100+next，最新09/09，停2024年段 | 已检查 | 未遍历next历史页 |
| SRC-KSERVE | releases63项到尾，0.21/rc1归一，必要#6156与版本代码 | 已检查 | user-authored route重渲染反例仍未解决 |
| SRC-RAY | releases100+next，最新08/23，停2020年段 | 已检查 | 未遍历next历史页 |
| SRC-MCP | releases9项到尾，最新07/28 | 已检查 | 未全扫所有议案、SDK与普通PR |

没有确认需要全站扫描的按需触发；为上述候选打开必要官方代码/原文是证据审阅，不是将该机构整个网站升为每日来源。

## 3. 候选与判断

下表保留四项原有周级证据和原公开时间，并增列两项评价证据和一项 EverOS 发布。本周只增列新的发布事件与实质修订；PR 的更早机制日期保留，不把迟到发现写成新算法。七份 Daily 候选仍按各自已验收原记录复用，不将表行与周新增机械相加为最终家族数。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [verl v0.9.1：final ACK / IPC cleanup](https://github.com/verl-project/verl/releases/tag/v0.9.1) | 2026-09-20T15:24:43+08:00 | 数据处理完成与共享映射释放回执分开，GC延时不是协议正确性。3 + 2 + 2 = 7 | 深入完成 | 整合：`TRAIN-DISTRIBUTED-TRAINING` [Ch36](../../../../books/part-04-training-system/36-distributed-training.md#数据可用存储可回收与同步会话可复用不是同一种完成) |
| [FlashInfer v0.7.0：Autotuner v2](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.7.0) | 2026-09-22T09:15:03+08:00 | winner复用绑定测量路径、执行身份与rank一致性。2 + 2 + 3 = 7 | 深入完成 | 整合：`INFER-TENSORRT-LLM` [Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md#调优结果也是带执行条件的可复用资产) |
| [nccl4py v0.6.0：session / artifact / event合同](https://github.com/NVIDIA/nccl/releases/tag/nccl4py-v0.6.0) | 2026-09-24T01:51:45+08:00 | 显式全组收尾防静默失同步，成套artifact与有类型event限定复用。2 + 2 + 2 = 6 | 深入完成 | 整合：`TRAIN-DISTRIBUTED-TRAINING` [Ch36](../../../../books/part-04-training-system/36-distributed-training.md#数据可用存储可回收与同步会话可复用不是同一种完成) |
| [KServe v0.21.0：group member cleanup](https://github.com/kserve/kserve/releases/tag/v0.21.0) | 2026-09-26T01:04:20+08:00 | 退出清理不能被无关peer terminal配置错误压掉retry。2 + 2 + 2 = 6 | 深入完成 | 整合：`PLATFORM-KSERVE` [Ch61](../../../../books/part-06-ai-infrastructure/61-kserve.md#desiredapplied-与-observed-不能压成一个-ready) |
| [Claude Opus 5.5 System Card](https://assets.claude.com/fc1b44717c85dc068bc6ba5024219938094694bd.pdf) | 2026-09-22 | 同一环境内缺必要文件与完整任务的受限对照，提醒先验题目可解性。2 + 1 + 2 = 5 | 标准完成 | 仅报告：评价组成与限制，不改变书稿已解释的评价边界 |
| [GPT-6 Astra 系统卡 09/22 修订](https://deploymentsafety.openai.com/gpt-6-astra/protocolqa-open-ended) | 2026-09-22 | 更正 HealthBench 原误配置结果，重要修订，不重复评分 | 深入完成 | 仅报告：更正版本和适用协议，不增加一般系统结论 |
| [EverOS v1.4.0](https://github.com/EverMind-AI/EverOS/releases/tag/v1.4.0) | 2026-09-24 | 同路径异步事件有序提交，派生索引由明确写者更新，迟到 modified 不重新投影已删除文件。2 + 2 + 2 = 6 | 深入完成 | 仅报告：限定到实际错误纠正和发布边界，v1.4.1 不另计 |

原有两个 6 分工程家族因真实保护／兼容调用条件变化深入审阅；本轮新增 5 分厂商评价保持标准审阅。METR、Prime、Mind、Sakana 及 vLLM 已关闭的具名主张不进入此表；理由见发现记录和源级审阅。

## 4. 证据与知识整合

### [verl v0.9.1：final ACK / IPC cleanup](https://github.com/verl-project/verl/releases/tag/v0.9.1)

`SF-2026-VERL-0-9-1-WEIGHT-REFIT`；release commit `1876b06d0a3e4e71e06230be10af14492ca8a75b`与必要[#7873](https://github.com/verl-project/verl/pull/7873)，后者09/15已公开。pinned receiver cleanup先等待最后device引用、删除buffer/共享view，再发最终ACK；早发ACK可能令sender回收时consumer引用仍存活。作者单节点Qwen3-0.6B、VeOmni/FSDP2、vLLM TP2、GSM8K、2048MiB bucket三组allocator对照支持次序解释，不证明端到端吞吐、任意callback、direct大tensor、其他后端或多节点。GPU、precision、长度、并发、SLO为Not Disclosed。Ch36新增的是数据ready/producer-reclaim边界，不改Checkpoint或policy原子commit。具体审阅与对照见[verl/NCCL笔记](../../09/_sources/weekly-2026-W39/verl-nccl-review.md)。

### [FlashInfer v0.7.0：Autotuner v2](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.7.0)

`SF-2026-FLASHINFER-AUTOTUNER-V2`；§1～3/§5及release commit `4d75a33f19aaf48b44d5b1c5dbca33bc1eca5c58`支持测量路径改变排序、环境/operation identity和共享发布后的rank convergence。Ch49现有真实shape/kernal-vs-layer比较没有说明winner资产的复用条件，因此正文在比较之后补三段。validation hook可选，atomic rename只防半写，barrier/reload依赖同构rank与共享存储；一致性不等于全局最优，默认兼容策略不等于自动启用新策略。未复现、不采用宣传倍率。独立写后审阅纠正了“稳定摊销”不足以证明排序，以及Graph必须测captured replay两句，见[实际写后复核](../../09/_sources/weekly-2026-W39/kserve-metr-review.md#3-flashinfer-ch49-有限写后核查)。

### [nccl4py v0.6.0：session / artifact / event合同](https://github.com/NVIDIA/nccl/releases/tag/nccl4py-v0.6.0)

`SF-2026-NCCL4PY-0-6-0`；release/pinned commit `893470119efc83fb6ecd4f9240efcf60c0aef6a3`的barrier模块说明、communicator字段和matching header/IR合同支持采用。全组uniform teardown缺失可使后续barrier不再同步而不挂起；launch event不能抹去类型/rank/group/lifetime及CUDA版本语义。Ch36在IPC之后自然进入session reuse，保留成熟collective分支，不把API文档当性能实验或生产保证。未执行GPU/JIT，必要上下文及反证见上述verl/NCCL笔记。

### [KServe v0.21.0：group member cleanup](https://github.com/kserve/kserve/releases/tag/v0.21.0)

`SF-2026-KSERVE-V0-21-0`；commit `d1482554fc4f66dd41aee70e01f5174e24f265bd`的Reconcile与group cleanup，以及09/08先公开的[#6156](https://github.com/kserve/kserve/pull/6156)。cleanup先于normal reconcile，日志可合并错误，但返回清理错误保持独立retry classification。Ch61已有desired/applied/observed，没有说明删除等待无关peer配置可造成无限终止依赖，故在该段与发布之间补生命周期分支。只限controller-owned route；user-authored规则可能从spec重加peer，权限拒绝不是资源absence。作者manager/envtest与fault injection未由本任务执行，详见[KServe/METR审阅](../../09/_sources/weekly-2026-W39/kserve-metr-review.md)。

### [Claude Opus 5.5 System Card](https://assets.claude.com/fc1b44717c85dc068bc6ba5024219938094694bd.pdf)

发布日期见官方发布页和 PDF 封面。§6.2.2（印刷页 100～101）报告两个环境中发现夹具缺少部分任务所需文件，分别把这些任务与同一环境的完整任务比较，沿用同一分类器及不请求澄清的设置。三个已测模型在缺文件任务上所测异常率更高；这是修复前的自然分组，不是同题受控干预，任务构成仍可能不同，不能从相关推出缺文件的独立因果效应。更不能当线上失败率，或外推到可求助、长轨迹、多代理等设置（§6.4.11）。机构自己的结果与独立评价分开；Ch66 已区分完整基线、输出状态与结论，本条仅报告。

### [GPT-6 Astra 系统卡 09/22 修订](https://deploymentsafety.openai.com/gpt-6-astra/protocolqa-open-ended)

官方修订记录与 §6.1／附录 §11.4.1 区分误配置的早期 HealthBench 输出与当前纠正后的运行；正文与附录对同一 Astra 更正结果一致。采用的是“旧结果不应作为本协议结果引用”的版本更正；不把同一修订页中另列的对齐评价变化混作 HealthBench 变动。仅报告，不把纠正配置写成模型性能跃升。

### [EverOS v1.4.0](https://github.com/EverMind-AI/EverOS/releases/tag/v1.4.0)

发布 `1fd0db1` 的 Added／Changed／Fixed：原文件仍权威；server 运行时，外部 CLI 不得变更同一个数据根。并发 watcher 的旧问题是先取事件并不保证后一提交看见正确的原始版本，现按文件顺序提交；对已不存在的文件，较迟的 modified 通知不能把它重新写回。这条投影路径将瞬时 Lance spill 改判为可重试，而非永久失败；ANN 构建留给 server worker。不能把新 Windows 运行支持推成所有系统、负载可同样正确或更快。[v1.4.1](https://github.com/EverMind-AI/EverOS/releases/tag/v1.4.1) 同日只修 SDK 依赖决议导致的干净安装失败，以安装兼容事实记在同族。W37 的相似度／后端合同、W42 的项目主键及读写预算不是同一个问题；本版只是对单产品投影与事件顺序的具名实装，Ch77 已区分原记录、派生提交及恢复，不另写。

四项工程变化是**边界复用**：先区分通信资源的使用／回收／复用，再把计算选择变成有条件的资产，最后在平台退出时保持清理所有权与错误重试权。不是四个项目的取代史。旧串行同步、固定 tactic 与简单服务拓扑仍在低复用、条件不匹配或协调成本高时成立。两项评价材料则从不同方向约束结论：先确认测试任务具备必要输入，再确认引述的数值来自正确配置。它们不改变训练、通信或服务设计。

## 5. 缺口与下一步

11 月补查已经核对 09/20、09/27 的不重合边界、已知身份重复与版本差异，未搬动原周或日报候选日期；三项新增证据已独立验收，本窗普通待办为零。见[补查证据](./_sources/SUPPLEMENT_20261122.md)。

**本窗终态保留项**不支持候选正面证据、Books 或无遗漏断言。PI 原具名官方入口曾 403；既见主页 04/16→10/13 不替代历史目录，须有可读当窗官方目录或具名作者原文。Google Publications 与 Ai2 Papers 缺带日期切片、Meta MaD-RL 缺当窗同核心原文、DeepSeek 的“查看全部”／API Docs 未恢复、[Qwen 空壳条目](https://qwen.ai/blog?id=4074cca0c5319702ac6cab7b8eec6537)缺有日期的可读正文；只有取得各自具体原件才定点重开。腾讯混元全源停止，须用户解除且有合规官方证据才定点重开。五个 release 长列表的有界历史停点不外推全部普通 PR 或历史段。

09/21～23 的旧日级普通工作已由当前各日最终验收及独立证据取代，不重启旧日报队列。历史定点核对入口：[09/21](../../09/_sources/daily-20260921/arxiv-recovery-20260927.md)、[09/22](../../09/_sources/daily-20260922/arxiv-recovery-20260927.md)、[09/23](../../09/_sources/daily-20260923/date-recovery-review.md)；均不能单独证明本周新来源通过。

## 6. 复核

复核者：`/root/w42_rebuild`（非增量作者）；原工程来源及 Books 写后 `apr01`、`apr02`。

结论：通过

独立核对旧四行原文不变、七 Daily 的自然日补窗、393 行→391 个精确身份及两处版本碰撞。读回 PDF 同版散列和 §6.2.2 后要求撤销“同题配对”的因果措辞；OpenAI 原件核准的是同一 HealthBench 的配置更正；EverOS 核到了迟到投影、同根写入及瞬态重试的实际范围。修订文字已回读，按 Ch66/77 的具体覆盖保留为仅报告。没有用已隔离目录证明全周无遗漏，也没有新 Books 改动。

09/26～27的独立日级验收通过，零候选/具体关闭及无必要Books修改成立。每周五项原始提议经实际原文与现有命题对照收窄为四项，root另核具名版本代码与日期/采用命题；FlashInfer Ch49、verl/NCCL Ch36、KServe Ch61的实际写后均分别由未参与Books写入的apr01/apr02验收通过，详见对应笔记§3/§5/§6。09/27又确认旧09/22的67个v1实际属09/21、旧09/23的38个身份实际属09/22，受影响两个旧Complete已定点重开，未删除有效机制或冒充全周验收。不据局部结果宣称全部Daily身份或全周已经完成。机器格式、链接和scoped diff检查不替代来源/准入/证据与真实写入的语义复核；未运行GPU、集群或作者实验。
