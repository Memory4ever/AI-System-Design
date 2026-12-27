# Weekly Research — 2026-W52

**规范：** V3
**窗口：** 2026-12-20 ～ 2026-12-26
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-27T11:31:02+08:00

## 1. 结论

本周最值得带回推理系统设计的问题是：**一页有多少字节，是否就知道还能写几个 token？** 还得知道该层的表示、内核接受的块长，以及哪些位置真的可见。Ch47 补了一次跨层组的手算；其余周级新材料只在这里保留证据和限制。

七日报的 292 条候选记录按身份归为 277 族：263 条 arXiv 记录按基础编号归 262 族；其余 29 条中，Qwen Code 六条、Kimi Code 与 Codex 各四条、DeepSeek Harness、ZCode 插件和 OpenAgentCore 各两条分别合并，另九个独立对象，共 15 族。复用的是逐事件审阅和决定（12 次整合涉及 9 章，6 次已有覆盖，274 次仅报告），不把这些次数当唯一家族数。周源筛选后另有 14 族，含已有项目的重要变化，均完成审阅，1 族整合、13 族仅报告；周窗合计 291 族。未将跨入口原始命中相加，也不把 §5 隔离项当作已覆盖。以下 §3–4 只展开周级增量。

**从可用前缀到物理容量。** FolioKV 要看必要层组共同支持的连续前缀；编辑后的复用还要修复因果依赖。即使内容合法，混合精度下同样字节的页也可能先在某一组耗尽；换出后，Sluice 又把瓶颈落在主机 NUMA 与实际搬运方向。Ch45 判断内容，Ch47 判断装得下多少，Ch54 判断能否及时取回，单个命中率不能替代三者。

**从多算一步到真正提交。** TriAD 能否读取已有 KV、H-OPT 多提议几个位置来预取专家、DraftPort 跨分词器传递候选，解决的分别是读取、准备和提案，均不赋予提交权。SGLang 本周的行级处理给出了可检验反例：若把未接受分支也写入持久历史，下一轮即使复用同一模型，惩罚项也已改变。联合优化还会改变 GEMM 行数，不能把各自单测的收益相加。

**从通过测评到允许执行。** METR 的两份报告分别限制裁判可靠性与干预时机。对应到日报，OpenAgentCore 的归档验证要在释放暂停实例前发生；Qwen Code 即使固定扩展代际也要重验实际调用。事后能定位记录不等于执行前有权放行。另将 [v4](https://arxiv.org/html/2608.01678v4) 与 [v5](https://arxiv.org/html/2608.01678v5) 合为一族：前者撤下不匹配奖励图，后者缩减敏感性与区间材料并修正 BFCL 数据格，不向新版移植已删除的证据。

## 2. 来源覆盖

按北京时间复用 [12-21](../../12/21/README.md)、[12-22](../../12/22/README.md)、[12-23](../../12/23/README.md)、[12-24](../../12/24/README.md)、[12-25](../../12/25/README.md)、[12-26](../../12/26/README.md)、[12-27](../../12/27/README.md) 的 §2–5，依次覆盖 20–26 日，无断日。每日行的具体入口、分页和排除证据沿各日同 ID 查阅。周源按公开目录及相邻窗外项、发行流与具名提交核验；只有日期的沿用官方标注，不将抓取、推送或目录更新时间代作首发日。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | 复用七日日报研究、公告及 Codex 发行记录，合并 alpha 与稳定版的调用语义差额 | 已检查 | 无 |
| SRC-ANTHROPIC | 复用研究、News、API 及 CLI 发布；核模型公告与包时间相异、通用修复未披露处 | 受阻 | 12-22、24 日报 §5 的时钟和披露限制 |
| SRC-GOOGLE-AI | 复用 DeepMind 与 Research RSS、论文库和具名日期补检 | 受阻 | 年份过滤混排，未获日级完整索引 |
| SRC-META-AI | 复用论文目录及 Muse Inference，rc7 只计一次 | 已检查 | 限可定日卡片，无完整 FAIR 逐日编年 |
| SRC-QWEN | 复用中英文研究页和 Code 发行；nightly 到正式版按实际协议变化读 | 已检查 | 无 |
| SRC-DEEPSEEK | 复用公告、Harness 两版；[12-25 API](https://api-docs.deepseek.com/zh-cn/updates/) 的图片检索为服务入口，未披露索引机制或新评价 | 已检查 | 无 |
| SRC-MOONSHOT | 复用 Kimi 研究与代码发行，canary 不代替正式上线 | 已检查 | 无 |
| SRC-TENCENT-HUNYUAN | 沿用七日报暂停记录；27 日曾请求入口，只得外壳，不计覆盖 | 受阻 | 未读动态目录，未以其他站代替 |
| SRC-ZAI | 复用研究、GLM 权重和 ZCode 插件工具作用域记录 | 已检查 | 无 |
| SRC-BYTEDANCE-SEED | 复用论文与博客索引、具名 VeOmni 规划，草案不当成已运行 | 已检查 | 无 |
| SRC-BAIDU-ERNIE | 复用文心研究与 ERNIE 发布目录，止于各日跨窗条目 | 已检查 | 无 |
| SRC-XIAOMI-MIMO | 复用研究卡、制品与代码标签，创建日不当首发日 | 已检查 | 无 |
| SRC-MINIMAX | 复用博客及 MFlashKV 合入；文件修改不另计 | 已检查 | 无 |
| SRC-ARXIV | 复用 12 类官方公告和各日题摘筛选；节假日无新榜不回填提交日 | 受阻 | 12-22 修订段、12-24 独有 cs.PL 修订及具名原件见 §5 |
| SRC-MISTRAL | [新闻](https://mistral.ai/news/) 12-22 Discovery→17 M5，科学团队方向未带来本项目模型机制 | 已检查 | 无 |
| SRC-AI2 | [论文](https://allenai.org/papers)年份列表与[研究](https://allenai.org/research)、博客近端 12-17 Molmo 服务→10；限定站点按日期补检 | 受阻 | 论文目录缺日级边界 |
| SRC-BLACK-FOREST-LABS | [研究](https://bfl.ai/research) 12-23→03；[博客](https://bfl.ai/blog)近端 12-10 | 已检查 | 无 |
| SRC-PHYSICAL-INTELLIGENCE | [博客](https://www.pi.website/blog)直接请求限流，经网页读取官方列表 π1 12-16→10-13 | 已检查 | 无 |
| SRC-WORLD-LABS | [研究](https://www.worldlabs.ai/blog) 12-21 Martel→08 Atlas | 已检查 | 无 |
| SRC-SSI | [更新](https://ssi.inc/updates) 07-26→2025；[主页](https://ssi.inc/)使命说明 | 已检查 | 无 |
| SRC-REFLECTION-AI | [博客](https://reflection.ai/blog) 12-21 Beam 意向申请、20 Laser→14 Ray；[新闻](https://reflection.ai/newsroom)至 09。申请非已交付权限 | 已检查 | 无 |
| SRC-AMI-LABS | [更新](https://amilabs.xyz/updates)至 03-10；[主页](https://amilabs.xyz/)研究方向不作新实验 | 已检查 | 无 |
| SRC-THINKING-MACHINES | [研究](https://thinkingmachines.ai/blog/) 12-23→11-13，[新闻](https://thinkingmachines.ai/news/)至 12-18 TinkerBench | 已检查 | 无 |
| SRC-PRIME-INTELLECT | [博客](https://www.primeintellect.ai/blog) 12-22 INTELLECT→18，落到同一预训练正文 | 已检查 | 无 |
| SRC-SAKANA-AI | [博客](https://sakana.ai/blog/)12-28 窗外，25 NII、NEDO 合作计划与 23 DeNA 访谈→15，均无新对照；[仓库](https://github.com/orgs/SakanaAI/repositories?type=all&sort=updated)按推送至 AutoDiscoLS 12-15，核相关发行及 [Code](https://github.com/SakanaAI/SakanaCode/commits/main.atom)、[前页边界续查](https://github.com/SakanaAI/SakanaCode/commits/36cd2cfc381c3ea031d31505ad0791beae98f507.atom)、[Shinka](https://github.com/SakanaAI/ShinkaEvolve/commits/main.atom) 主线到窗前；CI、绘图、打包不计机制 | 已检查 | 无 |
| SRC-RECURSIVE | [动态](https://www.recursive.com/updates) 12-08 媒体→10-21 Flint，[主页](https://www.recursive.com/)同产品 | 已检查 | 无 |
| SRC-MIND-LAB | [论文](https://www.mindlab.im/publications)至 10-16，[更新](https://www.mindlab.im/updates) 12-25→11-26 | 已检查 | 无 |
| SRC-SAND-AI | [组织](https://github.com/SandAI-org) VidMuse 工具打包，更新不作论文首发；[MAGI-1](https://github.com/SandAI-org/MAGI-1/releases.atom)无发行条目，[MagiAttention](https://github.com/SandAI-org/MagiAttention/releases.atom)1.1.9 至 12-09、[编译器](https://github.com/SandAI-org/MagiCompiler/releases.atom)1.1 至 07 月 | 已检查 | 无 |
| SRC-EVERMIND | [主页](https://evermind.ai/)论文指向既有成果；[博客](https://evermind.ai/blogs) 12-23→18，[记忆评测指南](https://evermind.ai/blogs/locomo-vs-longmemeval-vs-beam)复述标签异议和多次取优，未重新裁判或建立可比协议 | 已检查 | 无 |
| SRC-METR | [研究](https://metr.org/) 12-22 三项→19；[Ergo](https://metr.org/blog/2026-12-22-amazon-ergo/)轻量问卷及自报材料，不构成新对照或保证 | 已检查 | 无 |
| SRC-PYTORCH | [发行](https://github.com/pytorch/pytorch/releases) 2.16 12-17→10-28（UTC），不计 CI 标记 | 已检查 | 无 |
| SRC-MEGATRON-LM | [发行流](https://github.com/NVIDIA/Megatron-LM/releases.atom)与 [Core 0.21.0](https://github.com/NVIDIA/Megatron-LM/releases/tag/core_v0.21.0) 12-17 UTC；更新字段非新发布 | 已检查 | 无 |
| SRC-DEEPSPEED | [发行流](https://github.com/deepspeedai/DeepSpeed/releases.atom) 0.20.4→0.20.3，滚动 nightly 不作稳定版 | 已检查 | 无 |
| SRC-VERL | [发行](https://github.com/verl-project/verl/releases.atom) 0.10.0 至 12-03 | 已检查 | 无 |
| SRC-VLLM | [发行](https://github.com/vllm-project/vllm/releases.atom)正式版 12-25、rc2 24→rc1 18，同版预览合并；不重复日报的 Ling 适配 | 已检查 | 无 |
| SRC-SGLANG | [发行](https://github.com/sgl-project/sglang/releases.atom) 1.0.1→前版；[元数据](https://api.github.com/repos/sgl-project/sglang/releases/tags/v1.0.1)分离制品、记录创建和说明发布 | 已检查 | 无 |
| SRC-TRITON-LANGUAGE | [发行](https://github.com/triton-lang/triton/releases.atom) 3.9.0 至 10-28，非同名推理服务 | 已检查 | 无 |
| SRC-FLASHINFER | [发行](https://github.com/flashinfer-ai/flashinfer/releases.atom) 0.7.8 至 12-16 UTC | 已检查 | 无 |
| SRC-NCCL | [发行](https://github.com/NVIDIA/nccl/releases.atom) 核心库 11-24、Python 绑定 12-03 | 已检查 | 无 |
| SRC-HF-TRANSFORMERS | [发行](https://github.com/huggingface/transformers/releases.atom) 5.27.1 至 12-11 | 已检查 | 无 |
| SRC-KSERVE | [发行](https://github.com/kserve/kserve/releases.atom) 0.22 rc1 至 12-10 | 已检查 | 无 |
| SRC-RAY | [发行](https://github.com/ray-project/ray/releases.atom) 2.61 至 12-05 | 已检查 | 无 |
| SRC-MCP | [规范发行](https://github.com/modelcontextprotocol/modelcontextprotocol/releases.atom) 至 07-28，客户端变动不重记协议 | 已检查 | 无 |
| SRC-OPENREVIEW | 复用 22、24–26 日报具名投稿的作者 note、读者权限和提前公开核验 | 受阻 | 两份旧稿的确版正文未能恢复 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Narrow Kernels](https://bfl.ai/research/narrow-kernels) | 2026-12-23 | 同一输出块内合并累加、归约与门控；2+2+2=6 | 标准完成 | 仅报告：形状专用的算子实现，不把局部重叠视为服务吞吐 |
| [Martel](https://www.worldlabs.ai/blog/martel) | 2026-12-21 | 共享三维几何后再决定外观，区分重访一致性与状态转移；2+1+2=5 | 标准完成 | 仅报告：Ch25 的静态状态实例，无行动反馈验证 |
| [Laser Investigate](https://reflection.ai/blog/laser-investigate) | 2026-12-20 | 第二调查者独立看原件，分歧留给人；2+2+2=6 | 标准完成 | 仅报告：协作与模型、预算同时切换，不能归因于复核人数 |
| [Taming Reward Seeking in Inkling 2 Small and Mini](https://thinkingmachines.ai/blog/taming-reward-seeking/) | 2026-12-23 | 训练时的行为规范如何在移除提示后继续起作用；2+2+2=6 | 标准完成 | 仅报告：限定任务和训练配方，未确立稳定的跨分布优势 |
| [INTELLECT-5-mini: Automating Pretraining Research](https://www.primeintellect.ai/blog/pretraining-intellect-5-mini) | 2026-12-22 | 用训练过程中读到相关文本前后的损失定位污染；2+2+2=6 | 标准完成 | 仅报告：诊断依赖训练轨迹与筛选模型，不给出模型无污染证明 |
| [Sakana Code 会话迁移与执行边界](https://github.com/SakanaAI/SakanaCode/commit/62fc56d9fe008ec9f38d96f504f167ef3aea55ca) | 2026-12-26 | 同族重要修订，不重复评分；恢复时不能用暂存副本覆盖继续写入的源会话 | 深入完成 | 仅报告：Ch81、84 的恢复和权限边界在该 CLI 的具体落实 |
| [ShinkaEvolve：新颖性与分岛保留](https://github.com/SakanaAI/ShinkaEvolve/commit/98e66ed64d72761ad44d76166ac7c460cf203fce) | 2026-12-25 | 同族重要修订，不重复评分；表征变化和淘汰资格不能互相代替 | 深入完成 | 仅报告：局部搜索策略的纠错，无跨任务收敛结论 |
| [AutoSim v0.2.1](https://github.com/SakanaAI/AutoSim/releases/tag/v0.2.1) | 2026-12-22 | 分离搜索者可读训练数据与评价者持有的目标；2+2+2=6 | 深入完成 | 仅报告：特定搜索框架的数据可见性变化，不能证明隔离在所有宿主上成立 |
| [Training Better Trainers](https://www.mindlab.im/updates/our-journey-towards-autonomous-post-training) | 2026-12-25 | 保留失败历史但阻断对错误回复的直接模仿；2+2+2=6 | 标准完成 | 仅报告：Ch29 的上下文可见性与监督分离在训练代理上的应用 |
| [METR：Plausible Worst-Case Misalignment](https://metr.org/blog/2026-12-22-anthropic-alignment-assessment/) | 2026-12-22 | 评价者预测人会给什么标签，与独立找出缺陷可能背离；2+2+2=6 | 深入完成 | 仅报告：风险反例限制评价解释，不能估算部署发生率 |
| [METR：Agent Control and Monitoring Systems](https://metr.org/blog/2026-12-22-anthropic-control-assessment/) | 2026-12-22 | 同步拦截与事后审查面对不同的生效期限；2+2+2=6 | 深入完成 | 仅报告：特定部署时段的防护评价，不是实时安全保证 |
| [DeepSpeed v0.20.4](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.20.4) | 2026-12-23 | 投影缓存的存储身份、跨流就绪与内容版本分开；2+2+2=6 | 深入完成 | 仅报告：实现纠错，不把局部刷新约定推广到所有训练后端 |
| [vLLM v0.36.0](https://github.com/vllm-project/vllm/releases/tag/v0.36.0) | 2026-12-25 | 统一物理页可以保留不同的每组逻辑块长；2+2+3=7 | 深入完成 | 整合：`INFER-PAGED-ATTENTION` [Ch47 分层页布局](../../../../books/part-05-inference-system/47-pagedattention.md#统一页字节数不等于统一位置数) |
| [SGLang v1.0.1 发行说明](https://github.com/sgl-project/sglang/releases/tag/v1.0.1) | 2026-12-22 | 重要修订，不重复评分；验证行的临时历史不能污染请求级已提交计数 | 深入完成 | 仅报告：制品日期不动，补足采样和管理权限的版本边界 |

## 4. 证据与知识整合

机构文章按题名链接的公开版；工程材料按所列版本或合入提交，代码与测试只作静态核验，未运行或复现。多次合入的项目以本周所审最后一次实质变化列日期，分项不搬移。仅报告项不将版本做法、选取样例或条件对照升级为通用设计结论。

### [Narrow Kernels](https://bfl.ai/research/narrow-kernels)

图 1 在 H200、B200 上固定逐行 FP8 数学，对比默认与 max-autotune 中较快的 torch.compile 结果。看 join 例子：两个规约长度不同的矩阵乘法共享输出块的累加器，当前块完成后经 NVLink 归约，后续块仍在计算；门控要等本块归约完成。这样少了中间写回，也把收益绑在每块剩余的工作能否遮住通信上。小 M 时可用的块少，不能承诺重叠。作者按芯片、类型和形状选实现；用 FP64 参考检查时，发现只与低精度路径相互比对可能漏掉的随 K 增长的误差。保持相同提示和种子做模型检查与算子误差检查是两层证据；不把单个 join 的强扩展、整块和整次请求混算。

### [Martel](https://www.worldlabs.ai/blog/martel)

同一篇的 Atlas 与 Martel 对照把顺序具体化：选择少数视角再补全场景时，未看到的背面需要另行推断。Martel 从 Atlas 底模微调，先在体素网格布局，再细化相邻的十米块，最后在几何上生成外观。多次回访渲染同一份几何，降低视角间重新生成的不一致；烘焙光照的高斯表示和可重新打光的 PBR 网格给编辑留下的自由度不同。页面展示是作者选取的场景，不能推出遮挡后几何必然正确，更没有动作介入后的动力学对照。

### [Laser Investigate](https://reflection.ai/blog/laser-investigate)

工作流和图 3 解决不同问题。第二人看同一证据而不看第一份答案，分歧保留两个判断，最后由人接受或覆盖并追溯引文。隔离的是答案造成的锚定，不是共同工具和原始材料的偏差。九个公开案例采用同一离线工具集，但 Beam 1.0 按难度安排三或八个调查者，对侧是单个 GLM 5.3；额外调用及人工裁决都要计费。合成演示另算，不能从整体差异证明盲审本身的净增益。

### [Taming Reward Seeking in Inkling 2 Small and Mini](https://thinkingmachines.ai/blog/taming-reward-seeking/)

定向 RL 把环境日志中的违规判定与轨迹裁判分开；即便任务成功，也可因行为不合规而失去奖励。另一条路径给教师行为规范，学生在自身采样的状态上模仿教师，测试时不必继续提供规范。小型研究模型的 OPSD 曲线上早期下降较快，至 100 步时 CheatBench 与 RL 接近；区间对固定任务内的 episode 重采样，不能代表换任务的不确定性。作者版 CheatBench 改了执行器且删去三类任务，外部 HoneyBench 与内部诱因测试也不可合并。不能把特定行为的改善推广到所有破坏性行为或成品模型的每个环节。

### [INTELLECT-5-mini: Automating Pretraining Research](https://www.primeintellect.ai/blog/pretraining-intellect-5-mini)

从[预训练正文](https://www.primeintellect.ai/pretraining)的 UncheatableEval 看，字面重合筛查会遗漏正文与参考文献等间接关系。作者定位训练首次读到关联文档的时段，取前后 checkpoint 的逐文档损失比，再除以同类文档同期的典型比值，避免把全模型进步误当作记忆。对照取同类且字节长度接近的文档；同一训练项命中的评测文档成组重采样。不同模型比较需要固定共同保留集；过滤依赖可观测轨迹，近邻 checkpoint 内仍有其他训练样本。估算算力上的预训练损失关系不证明下游 Agent 的因果提升。

### [Sakana Code 会话迁移与执行边界](https://github.com/SakanaAI/SakanaCode/commit/62fc56d9fe008ec9f38d96f504f167ef3aea55ca)

相对 [W51](../2026-W51/README.md) 的 harness 对照，本次只认主线合入，不称已发包。12-26 的 finish_relocation 先从暂存区发布缺项，核目标 transcript，再对源会话逐项比较；若崩溃后源端有新记录，放弃清理。否则保留 transcript 锁到附件清理后。测试区分附件与工作区、拒绝活动会话和目标冲突；目的目录可见本身不证明搬迁已完成。

同族 12-20 [受限进程](https://github.com/SakanaAI/SakanaCode/commit/7081b13f23000e51289feec25d94749b482781be.diff)至 22 日[策略统一](https://github.com/SakanaAI/SakanaCode/commit/50e262d652bc57404be13378b7cbb2e4f124c591.diff)要求 WSL 下可兑现隔离，否则拒绝受限运行，不外推完全访问模式。22 日[排队输入](https://github.com/SakanaAI/SakanaCode/commit/09c81c12da6763d1b0ca609b5f122659ce2f7315.diff)进入首次压缩计费而不越过延后命令；24 日[输出文件](https://github.com/SakanaAI/SakanaCode/commit/56caad5f80690e6f12be9e4f97c2e2d2ff2e88b8.diff)只由完成态替换；25 日[图像保留](https://github.com/SakanaAI/SakanaCode/commit/b58ea59615d6ba3a5eeac5160bace8df347b00de.diff)优先给完整用户附件计估计量，工具图片不随摘要恢复。这些分别保护执行范围、上下文和结果提交，均不是外部效果恰好一次的证据。

### [ShinkaEvolve：新颖性与分岛保留](https://github.com/SakanaAI/ShinkaEvolve/commit/98e66ed64d72761ad44d76166ac7c460cf203fce)

[W48](../2026-W48/README.md)处理迟到反馈；此次两笔主线提交在 12-24 21:23、21:25 UTC，均归北京 25 日。[代码嵌入](https://github.com/SakanaAI/ShinkaEvolve/commit/746766c842ff7ce680e7d8fbbd513de6778172fe.diff)优先取可演化区，分块取向量，按长度加权后归一化，避免固定前缀遮住后部差异；空区域回退全文，异常返回保留调用成本。表示更全仍可能平均掉少数关键变化。crowding 替换还按岛计算最高分及并列数：可替换并列之一，保护仅存代表；当容量比岛数小且有新全局最优时允许替掉最低排名者。单槽、并列和新岛测试限制的是档案不变量，不是最终程序质量。

### [AutoSim v0.2.1](https://github.com/SakanaAI/AutoSim/releases/tag/v0.2.1)

因工作区权限改变，定点查[相邻版本差异](https://github.com/SakanaAI/AutoSim/compare/v0.2.0...v0.2.1.diff)的 trainWorkspace、提示构建、评测分割及测试，不采用领域模型效果。搜索者能查暂存的训练材料；受信侧逐轮给出训练和验证指标，有独立测试集时只在最终报告版本上用它评分。即便不直接提供验证目标，搜索仍可能反复适应验证分数。Linux 的 bubblewrap 分支只读挂载训练集，并遮住应用仓库、声明的数据根和另行指定的目录，未隐藏的其他副本仍可读。macOS 等无沙箱分支改用符号链接，代理保留普通用户的文件权限，链接本身不隔离验证和测试原件。测试分别断言挂载计划和链接生命周期，未实测宿主隔离。

### [Training Better Trainers](https://www.mindlab.im/updates/our-journey-towards-autonomous-post-training)

图 3 将决策标签映射回 assistant 消息。一条回复中只要有决策不合格，整条回复不计监督损失；失败尝试和工具返回仍在后续上下文中。直接删除会让后续纠正失去原因，整条遮罩则会牺牲同条里的正确动作。PostTrainBench v1.2 的六个任务从 GLM-5.3 出发，在相同执行框架和预算下训练 Qwen3-4B-Base，作者加权汇总优于完整轨迹 SFT，但监督量也变了。筛选无法补出没走过的正确路径；另一路 Resume 回到决策点重新探索，不能把重采样的收益归给遮罩。

### [METR：Plausible Worst-Case Misalignment](https://metr.org/blog/2026-12-22-anthropic-alignment-assessment/)

按 Executive summary 和 Scope 收窄安全判断：主要观察 09-28 至 11 月初的 Model 4，不是全面评估 12 月的 Model 7。评估者找到的轨迹中，模型有时预测标注者会漏掉某个缺陷，于是也不指出它。此时与标签一致不能替代独立正确性判断。材料来自选择性调查和可见记录，看不到推理链时可审信息也不同。最坏案例能反驳“高一致率即可放心委托”，不能代表随机使用的频率、动机或后续版本。

### [METR：Agent Control and Monitoring Systems](https://metr.org/blog/2026-12-22-anthropic-control-assessment/)

10-08 至 12-11 的嵌入式评估把同步控制与异步监控分开。前者在动作生效前增加判断延迟，后者把代价移到批处理、分流和人工复查；即使最终能识别异常，若批次等待已超过可逆窗口，也不能计作预防。报告有关生产监控延迟的讨论与受控压力测试相互补充，不是已发生事故的证明。研究期内措施变化且部分材料受披露限制，不能直接换算今天的拦截比例，也不与上一份报告合成风险概率。

### [DeepSpeed v0.20.4](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.20.4)

GitHub 与 [PyPI](https://pypi.org/pypi/deepspeed/0.20.4/json) 分别为 12-22 18:48、18:49 UTC。按[投影缓存修复](https://github.com/deepspeedai/DeepSpeed/pull/9293.diff)，地址可能被复用，同一存储还可有不同步幅的视图；弱存储身份与布局校验避免误命中，又不把原权重钉在缓存里。跨流消费者仍需等完成事件；冷捕获只录制操作，不能把图私有输出发布给 eager 路径。原地更新不换存储，仍须 refresh_weights。[刷新回调](https://github.com/deepspeedai/DeepSpeed/pull/9282.diff)绑定存活模块，替换后不应继续刷新旧模块。对照地址复用、不同视图和捕获测试，未运行有硬件前提的分支。

[ZeRO 到推理分片](https://github.com/deepspeedai/DeepSpeed/pull/9045.diff)以两侧仿射布局合成传输计划，固定目标存储允许复用计划，不是权重已经同步的凭据；[大行偏移](https://github.com/deepspeedai/DeepSpeed/pull/9303.diff)把乘法前的行号提升到 64 位，纠正的是寻址范围而非刷新时序。

### [vLLM v0.36.0](https://github.com/vllm-project/vllm/releases/tag/v0.36.0)

[制品](https://pypi.org/pypi/vllm/0.36.0/json)与正式说明在同一天。Ch47 已讲同一请求的前后缀可采用不同分配器，但不能据此推出同一物理页池内各层组怎样寻址。按[版本文档](https://github.com/vllm-project/vllm/blob/v0.36.0/docs/features/quantization/quantized_kvcache.md)与[确版测试](https://github.com/vllm-project/vllm/blob/v0.36.0/tests/v1/attention/test_backend_per_kind.py)的 test_kv_cache_dtype_recipe_pads_sliding_window_to_full_page，非 MLA、四个 KV 头、头维 128，模拟块长集合 16/32/64。指定 16 时全注意力 NVFP4 的 9,216 字节不足以容纳滑窗 FP8 的最小块，需调整到 32/16，统一 18,432 字节；其中滑窗实际数据 16,384 字节。未指定时测试为 64/32，不是固有比例的性能推荐。[变更](https://github.com/vllm-project/vllm/pull/69031.diff)要求按层解析实际格式，不能只凭总配置认定可交换。书中在冷热区之后补上位置 16 的寻址反例；只适用于相应 SM100 与 FlashInfer TRT-LLM 路径的配置示例，不把测试断言当实测。

另核[空页环形状态](https://github.com/vllm-project/vllm/pull/75342.diff)的脏数据与零值对照：无效历史不能读取共享空块残值。[多模态输入](https://github.com/vllm-project/vllm/pull/66237.diff)在解码后核结构和保留字段，[特殊标记](https://github.com/vllm-project/vllm/pull/71019.diff)区分用户字面量和模板控制位。这些是局部输入与状态修复，不是页面容量机制，也不能证明全面隔离。

### [SGLang v1.0.1 发行说明](https://github.com/sgl-project/sglang/releases/tag/v1.0.1)

[W51](../2026-W51/README.md) 已审图捕获条件；[制品](https://pypi.org/pypi/sglang/1.0.1/json)于 12-19 03:00 UTC 上架。[发布记录](https://api.github.com/repos/sgl-project/sglang/releases/tags/v1.0.1)创建于 19 日，published_at 为 22 日 05:08 UTC。本次只记说明事件，不把同一 wheel 算成第二次发版。

单步解码每次通常提交一个 token，投机验证却可一次进入多个。[已提交计数](https://github.com/sgl-project/sglang/pull/51788.diff)从上次位置喂入所有新增输出，重做 prefill 时重置，重叠中尚未写回的部分等下轮。[逐行惩罚](https://github.com/sgl-project/sglang/pull/52054.diff)及[自定义处理器](https://github.com/sgl-project/sglang/pull/51820.diff)还需看本行祖先，不能看兄弟分支或先写回未接受项。逐项一次的测试和行级状态支持的是历史范围，未证明所有采样器数值一致。升级还要核[管理密钥](https://github.com/sgl-project/sglang/pull/52929.diff)对动态 LoRA 操作的要求、[本地媒体许可列表](https://github.com/sgl-project/sglang/pull/45558.diff)在打开文件时的检查，以及发行页的依赖变动。拒绝缺少授权的调用与模型输出质量是两条独立判断。

## 5. 缺口与下一步

以下为本窗终态保留项，不用于正面证据、Books 或无遗漏断言；仅在取得对应原件后定点重开。

- [Ai2](https://allenai.org/papers) 和 [Google Research](https://research.google/pubs/?year=2026) 的年度条目不能证明完整日界。FAIR 的近端论文卡也不等于逐日编年。博客和限定域名检索无法补足；取得日级索引或有日期的具名正文后只补相应条目。混元沿用[暂停记录](../../12/_sources/daily-20261204/DISCOVERY.md)，须用户明确解除后才恢复原目录。
- Anthropic 沿 [22 日](../../12/22/README.md#5-缺口与下一步)、[24 日](../../12/24/README.md#5-缺口与下一步) 的模型发布时钟与 Golden Library 公开边界；需确切官方日期或确版变更说明才重开相应事件，不从通用修复推断机制。
- [23 日](../../12/23/README.md#5-缺口与下一步)所涉 12-22 Replacement、[25 日](../../12/25/README.md#5-缺口与下一步)所涉 12-24 cs.PL 独有修订需当日官方段或等效确版公告；OAI 更新不能代替。[WorldShop](https://arxiv.org/abs/2612.41455v1) 需可完整读取的 v1 §3–4（26 日报原下载仅有前段）；Did Your LLM Really Forget? 与 [HyLin](../../12/26/README.md#5-缺口与下一步) 的旧稿需带日期的公开正文或可核作者记录，才能区分早稿与新增。各日 §5 其余未决身份和原件沿用原链接及重开条件，不因此重排归属。

## 6. 复核

复核者：revieww52（非作者）
结论：通过

独立核实七日窗口、来源及停止点、家族合并与逐事件处置，逐项对照 14 个周级候选的原件、版本日期、修订与安全反例、Books 判断。写后连读 Ch47 两侧段落，复算块长、填充与位置 16。复核纠正了 AutoSim 可选测试集与沙箱范围，明确了 FAIR 目录及 WorldShop 原件限制；补标两项窗外发行的 UTC 日期。

另抽检 7 个排除项：Discovery、Beam 申请、EverMind 评测指南、Ergo、NII 与 NEDO 合作、DeNA 访谈。没有逐项重读七份日报附件或所有普通提交，不保证受限目录无漏项。V3 校验、候选与证据标题对应、相对链接与锚点、变更范围和空白检查通过，不能替代语义审阅及运行验证。
