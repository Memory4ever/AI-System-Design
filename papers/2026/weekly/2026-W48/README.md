# Weekly Research — 2026-W48

**规范：** V3
**窗口：** 2026-11-22 ～ 2026-11-28
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-11-29T12:24:49+08:00

## 1. 结论

七份已验收 Daily 的 271 条事件按材料家族归并为 259 个；保留原日证据与 Books 处置，不重新审阅。周频补入 11 个家族，其中 2 个是跨周的重要版本差额、不重复评分；本周合计 270 个家族。周补 8 个对高分证据或实质纠错、兼容与长期缺口加深，3 个标准审阅。METR 对取自同一内部代码库的固定留出集作独立解释，不另计。

本周的三个设计判断：训练可以让低精度权重准备早于高精度状态提交，但下个消费者和 checkpoint 不能共用同一个就绪条件；推理拆分时应问谁真的产生共享状态，不能因 Decode 需要 adapter 而把它复制到所有 Prefill worker；机器人点跟踪在模拟和真实采样中的排名可以反转，离线指标只足以选择后续验收对象。三项已写入 Ch41、Ch55、Ch26。部分机构目录、历史版本和平台停查是覆盖限制，不算无发布。

## 2. 来源覆盖

每日组复用 [11-23～11-29 日报及原始停点](./_sources/DAILY_REUSE.md)，实际覆盖 11-22～11-28；未重扫每日组，也没有重开已验收日报。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | 复用七日 Research、更新记录及具名论文；另按 METR 周频入口回到同一份代码留出集。 | 已检查 | 独立解释不是独立测量。 |
| SRC-ANTHROPIC | 复用 Research 日期与 Messages API 迁移的原日证据。 | 已检查 | 修改时间和首发时间不混用；不扩读攻击材料。 |
| SRC-GOOGLE-AI | 复用日索引与 DeepMind News 可见切片。 | 受阻 | Pubs 论文无法日级枚举；具名停查家族按用户原指令，不换入口。 |
| SRC-META-AI | 复用已读 Meta Research、FAIR 及各日有效片。 | 受阻 | 旧 FAIR 不能按日核完整出版切片，公开新闻不是替代。 |
| SRC-QWEN | 复用每日机构、发布，Code 跨日按实施家族归并，Audio Live 单列。 | 受阻 | 靠近周末恢复了双语研究数据，但无有效旧日目录快照，不能反证 11-23～25 发布切片完整。 |
| SRC-DEEPSEEK | 复用各日 Research、News、官方专题和具名工程原件。 | 已检查 | 不用一般运营动态补研究证据。 |
| SRC-MOONSHOT | 复用 Blog 与精确稳定/canary 发布，归并同工作族。 | 已检查 | 不把预发行称为稳定发布。 |
| SRC-TENCENT-HUNYUAN | 只继承日报的用户停查记录，不访问原网站或替代入口。 | 受阻 | 不作零命中断言。 |
| SRC-ZAI | 复用 Research「全部」、官方变化与模型精确原件。 | 已检查 | 不以仓库更新时间搬移首公开。 |
| SRC-BYTEDANCE-SEED | 复用 Seed 论文目录、Blog 与 VeOmni 精确变更。 | 已检查 | 共享项目仓不等候选事实等价；不扩入暂缓应用。 |
| SRC-BAIDU-ERNIE | 复用 ERNIE 技术博客、官方 release 和各日停止线。 | 已检查 | 不从空模板推断整站零命中。 |
| SRC-XIAOMI-MIMO | 复用 Paper/Blog 所见卡与固定 MiMo-Code 交付。 | 受阻 | 部分旧研究卡缺日期，不影响已核的代码事件。 |
| SRC-MINIMAX | 复用中英目录、Agent Tech Blog 与具名日期事件。 | 已检查 | 内部评估的结论不扩大，不复查操作性材料。 |
| SRC-ARXIV | 复用 7 个日窗口的登记与原件；末两天各 12 个明确零公告，本周 v1/v2 归并按基 ID。 | 受阻 | 多个具名论文尚缺更早公开正文或版本差额，见 §5；不否定已核目录。 |
| SRC-MISTRAL | [News](https://mistral.ai/news/) 11-05 Studio→10-29 Le Chonk，已过下界。 | 已检查 | 无本窗目录项。 |
| SRC-AI2 | [Papers](https://allenai.org/papers)精选首 10 条年份/venue；[Latest](https://allenai.org/research) 11-25 访谈、11-23 RoboTrack→11-13。RoboTrack 原 PDF 直取成功。 | 受阻 | 精选论文无日级切片；科研 Agent 访谈属于暂缓应用，不能替代公开技术对照。 |
| SRC-BLACK-FOREST-LABS | [Research](https://bfl.ai/research) 4 卡首 09-22；[Blog](https://bfl.ai/blog) Featured 截至 10-15、相关下一项 09-23。 | 已检查 | 无本窗目录项。 |
| SRC-PHYSICAL-INTELLIGENCE | [主页](https://www.pi.website/) 10-13 API beta→04-16；[Research](https://www.pi.website/research) 7 篇精选可读。 | 受阻 | 精选不附日期；不能代替 VLA 原始日序。 |
| SRC-WORLD-LABS | [Research & Insights](https://www.worldlabs.ai/blog) Atlas 11-12→Frameboy 11-05。 | 已检查 | 已越下界，旧 Atlas 不重开。 |
| SRC-SSI | [Updates](https://ssi.inc/updates) 全 3 篇最新 07-26；[官网](https://ssi.inc/)无独立有日期材料。 | 已检查 | 算力合作不构成模型或训练实证。 |
| SRC-REFLECTION-AI | [Blog](https://reflection.ai/blog)置顶 Mr. Beam 已是 11-20，[Newsroom](https://reflection.ai/newsroom) 11-20→11-09。 | 已检查 | 未见本窗新机制；不按新抓取时间重数。 |
| SRC-AMI-LABS | [Updates](https://amilabs.xyz/updates) 唯一 03-10；[主页](https://amilabs.xyz/)研究方向。 | 已检查 | 没有另见带日期机制或评价。 |
| SRC-THINKING-MACHINES | [Connectionism](https://thinkingmachines.ai/blog/) 11-13 4-bit；[News](https://thinkingmachines.ai/news/) 11-24 Mantic→11-20 Inkling Mini。 | 已检查 | Mantic 只记当窗增量，不迁移旧 Mini 或早期预测研究。 |
| SRC-PRIME-INTELLECT | [注册 Blog](https://www.primeintellect.ai/blog) 11-19 Residency、11-18 Model Factory→11-03。 | 已检查 | 补充 `/research` 路径不可用；不影响可见编年，不断言站外或全仓覆盖。 |
| SRC-SAKANA-AI | [Blog](https://sakana.ai/blog/) 11-26、11-25、11-24→11-20；[官方组织](https://github.com/orgs/SakanaAI/repositories?type=all)只定位这些主线项目，REST 限流后用官方 Atom/HTML。 | 已检查 | Namazu 无披露机制和部署对照；Marlin 档位扩展非同协议证据；Shinka 修正入选。详见 §4、§5。 |
| SRC-RECURSIVE | [Updates](https://recursive.com/updates) Flint 10-21→06-11。 | 已检查 | 无本窗模型训练/内核机制公告。 |
| SRC-MIND-LAB | 旧域转[官网](https://www.mindlab.im/)；[Publications](https://www.mindlab.im/publications)共 7 条首 10-16；[Updates](https://www.mindlab.im/updates) Multi-LoRA 11-26→旧 MoL2 11-05。 | 已检查 | 只有部署分责增量进候选，非重录共享 KV 原理。 |
| SRC-SAND-AI | [MagiAttention](https://github.com/SandAI-org/MagiAttention/releases.atom) 11-07、[MagiCompiler](https://github.com/SandAI-org/MagiCompiler/releases.atom) 07-01；MAGI-1/2-preview 官方 release Atom 无 entry，点读作者 [MAGI-2 11-24](https://sand.ai/blog/magi-2) §2–4。 | 已检查 | 旧 Preview 的通信拓扑不重列；正式模型的扩展对照是候选。完整技术报告与代码未随公告发布。 |
| SRC-EVERMIND | [主页](https://evermind.ai/)和[博客](https://evermind.ai/blogs)的 `<time>` 卡非日序，逐卡核可见日期，最新 11-19，研究专题 09-04。 | 已检查 | 不延伸到对比厂商站。 |
| SRC-METR | [Research](https://metr.org/research/)首 11-20，[Notes](https://metr.org/notes/)首 11-16，[Updates](https://metr.org/blog/) 11-24→11-05。 | 已检查 | 11-24 对固定代码快照的解释作为同一原家族的补充；不是厂商自证，也非重新测量。 |
| SRC-PYTORCH | [Releases](https://github.com/pytorch/pytorch/releases) p1 10 条，v2.15.0（10-28 UTC）→v2.9.0（2025）。 | 已检查 | 无本窗发行。 |
| SRC-MEGATRON-LM | [Releases](https://github.com/NVIDIA/Megatron-LM/releases) p1 10 条，core_v0.20.1（11-19 UTC）→core_v0.18.2；README News 的 Bridge 迁移查明属 11-12 BJT。 | 已检查 | 无本窗发布，不以 README 月份重算。 |
| SRC-DEEPSPEED | [Releases](https://github.com/deepspeedai/DeepSpeed/releases) p1 10 条至 v0.19.3，v0.20.1 在 11-25；0.20.2 UTC 晚间换算后已是 11-29。 | 已检查 | 新发布里的早稿、主支合入与稳定交付区分。 |
| SRC-VERL | [Releases](https://github.com/verl-project/verl/releases) p1 10 条 v0.9.1→v0.4.0；V0 删除[具名主支事件](https://github.com/verl-project/verl/pull/8625)公开 11-10、合入北京时间 11-16。 | 已检查 | 不把旧月级信号计入本周，不重跑 W47。 |
| SRC-VLLM | [Releases](https://github.com/vllm-project/vllm/releases) p1 10 条 0.34.0（11-16 UTC）→0.26.0，对照 [Atom](https://github.com/vllm-project/vllm/releases.atom) 与 [v0.34.1rc0 精确 tag](https://github.com/vllm-project/vllm/releases/tag/v0.34.1rc0)。 | 已检查 | 11-24 是签名 tag，页面为 `tagged`，无相应 release 卡或核实的 wheel。对应 [#69529](https://github.com/vllm-project/vllm/pull/69529) 只扩现有小 M 的 shape 表，并记录 kernel 快不等整次 forward 快；按贡献关闭。不由其他库版本推支持。 |
| SRC-SGLANG | [Releases](https://github.com/sgl-project/sglang/releases) p1 10 条 0.5.23（11-02 UTC）→0.5.15。 | 已检查 | 无本窗 tag。 |
| SRC-TRITON-LANGUAGE | [Releases](https://github.com/triton-lang/triton/releases) 共 8 条，3.9.0（10-27 UTC）→3.4.0。 | 已检查 | 无本窗编译器发布；不是推理服务器。 |
| SRC-FLASHINFER | [News/Release](https://github.com/flashinfer-ai/flashinfer/releases) p1 10 条至 0.7.4rc2；窗内 RC2 11-24、稳定 0.7.6 11-25。 | 已检查 | RC1 已在 W47，保 RC2 与正式工件差额，不复制既有证据。 |
| SRC-NCCL | [Releases](https://github.com/NVIDIA/nccl/releases) p1 10 条，v2.32.7-1 11-24→v2.30.7-1。 | 已检查 | 环境参数的局部估算不是总资源预算。 |
| SRC-HF-TRANSFORMERS | [Releases](https://github.com/huggingface/transformers/releases) p1 10 条至 5.20.1；窗内 5.24.1 在 11-25。 | 已检查 | 延续 W47 5.24 系列的兼容纠错，不据版本推任意框架联调。 |
| SRC-KSERVE | [Releases](https://github.com/kserve/kserve/releases) p1 10 条 0.22.0-rc0 11-28→0.19.0-rc0。 | 已检查 | RC 仅证选项、迁移和验证边界，非稳定发布。 |
| SRC-RAY | [Releases](https://github.com/ray-project/ray/releases) p1 10 条含 2.60.1/2.59.2（11-24）及 2.57.2（11-25）；旧分支回补导致非日期序，p2 10 条均早于窗口。 | 已检查 | 不把依赖修补重复计数；只审影响数据和凭据范围的差额。 |
| SRC-MCP | [正式 Protocol Releases](https://github.com/modelcontextprotocol/modelcontextprotocol/releases) 共 9 条，最新 2026-07-28→2024-10-07。 | 已检查 | 无协议发行；不默认扩扫厂商 SDK。 |
| SRC-OPENREVIEW | 仅继承周内 Daily 的具名已查历史版本，和 Sakana 旧工件的原稿身份复核。 | 受阻 | 已知正式旧附件或旧稿未返回；不以缓存片段证明逐字同一或最新全文。 |

没有其它周级按需源的独立触发；已经随日报核实的按需入口留在原日记录。源码和发行停止位置按同一公开日期口径使用，不对普通提交做全量队列。

## 3. 候选与判断

本表仅列周频补充。七份 Daily 的完整处置仍由[复用与归并](./_sources/DAILY_REUSE.md)承载。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Ai2 RoboTrack](https://allenai.org/blog/robotrack) | 2026-11-23 | 同一类点跟踪在模拟人口和实拍上可能反向排序；合成监督须选对运动和遮挡样本。3 + 2 + 2 = 7 | 深入完成 | 整合：`MULTIMODAL-EMBODIED-VLA` [Ch26](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md)的观测与真机验收。 |
| [Thinking Machines Mantic](https://thinkingmachines.ai/news/training-a-scalable-forecasting-agent/) | 2026-11-24 | 在时间截断下把外部证据采集和概率输出合入同一 rollout；用教师分布换单结果奖励的低噪声。2 + 2 + 2 = 6 | 标准完成 | 仅报告：未分离奖励、时间索引及推理预算各自的效应。 |
| [Sakana ShinkaEvolve 05aea22](https://github.com/SakanaAI/ShinkaEvolve/commit/05aea22a5da70290a5bd96cea9005835aeda2e22) | 2026-11-28 | 给现存候选的迟到反馈与首次晋级不同；不能共用驱逐事务。3 + 1 + 2 = 6 | 深入完成 | 仅报告：具体实现纠错，保留到 Ch81 的已有加入、反馈与提交分责，不写成通用数据库修法。 |
| [Mind Lab Multi-LoRA Serving](https://www.mindlab.im/updates/toward-zero-cost-scaling-of-multi-lora-serving-on-causal-encoder-decoder-models) | 2026-11-26 | 将只生成共享 KV 的 Prefill 与持适配器、重建局部状态的 Decode 拆开，改变 adapter 分发边界。2 + 2 + 2 = 6 | 深入完成 | 整合：`INFER-PD-DISAGGREGATION` [Ch55 状态交接](../../../../books/part-05-inference-system/55-pd-disaggregation.md#handoff-状态机)。 |
| [Sand.ai MAGI-2](https://sand.ai/blog/magi-2) | 2026-11-24 | 从旧 Preview 放大到正式模型后，报告固定形状 head 交换与本地路由的建模、工程对照。2 + 2 + 2 = 6 | 标准完成 | 仅报告：新证据是放大后的受限对照；Ch36 已承载先按 head 交换、再本地路由的机制。 |
| [DeepSpeed v0.20.1](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.20.1) | 2026-11-25 | ReFlow 让 bucket 的低精度预览、全局资格与 FP32 持久提交有不同截止时间。2 + 2 + 3 = 7 | 深入完成 | 整合：`TRAIN-DEEPSPEED` [Ch41 的 Offload](../../../../books/part-04-training-system/41-deepspeed.md)；别的纠错仅作版本证据。 |
| [FlashInfer v0.7.6](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.7.6) | 2026-11-25 | 重要修订：[W47](../2026-W47/README.md) RC 后的固定行身份、状态槽和异步元数据寿命，不重复评分。 | 深入完成 | 仅报告：支持矩阵、生命周期与稳定工件差额，不将所有 backend 视为等价。 |
| [NCCL v2.32.7-1](https://github.com/NVIDIA/nccl/releases/tag/v2.32.7-1) | 2026-11-24 | 对称 GIN 的单项 staging 估算可限幅，真实分配仍受 chunk 和 block 粒度约束。2 + 1 + 2 = 5 | 标准完成 | 仅报告：参数行为不构成作业总内存上界。 |
| [Transformers v5.24.1](https://github.com/huggingface/transformers/releases/tag/v5.24.1) | 2026-11-25 | 重要修订：修订 [W47](../2026-W47/README.md) 的部分旧签名、输出别名及模块入口兼容；不重复评分。 | 深入完成 | 仅报告：证据限当前相关兼容入口，不改变既有恢复、回滚或跨框架依赖条件。 |
| [KServe v0.22.0-rc0](https://github.com/kserve/kserve/releases/tag/v0.22.0-rc0) | 2026-11-28 | 已拆分的 P/D 需要协调 rollout 又分别判断角色就绪；迁移不等无中断。2 + 2 + 2 = 6 | 深入完成 | 仅报告：RC 的特性选择、旧工作负载迁移版本事实；Ch53/Ch61 的职责不变。 |
| [Ray 2.60.1](https://github.com/ray-project/ray/releases/tag/ray-2.60.1) | 2026-11-24 | 将读表所需短时凭据从共享环境缩到实际执行读写的对象；其他任务不共享该授权。2 + 2 + 2 = 6 | 深入完成 | 仅报告：只核受影响 AWS 的兼容与凭据边界；不把旧版分支认为全 cloud 安全。 |

## 4. 证据与知识整合

### [Ai2 RoboTrack](https://allenai.org/blog/robotrack)

11-23 作者公告同时公布[技术报告](https://allenai.org/papers/robotrack)、真实基准和训练制品。报告 §4、Fig.5 与 Tables 3–4：固定方向的 RGB-Stacking 模拟和真实 RoboTrack-Bench 上，TAPNext 对 BootsTAPNext 的相对 AJ 次序反转。真实集包含点在视角改变和遮挡下的跟踪；但查询、视角、遮挡比例与采样同时改变，不是分离位移的因果实验。同一 AllTracker 起点 10k 步控制中，单加不同现成合成集并不稳定提升；匹配动态点采样的训练集才在自家真实基准增加效果，另一个真实基准仍有反向结果。§5 与 Appendix H 的有限真机任务用视觉反馈做估计/对准，之后有不再读反馈的操作段；不把整段称为已验证的闭环。Ch26 采用“按可观测人口比较，离线不能交付实际控制”，不采用通用安全或旧模型排序必反转。

### [Thinking Machines Mantic](https://thinkingmachines.ai/news/training-a-scalable-forecasting-agent/)

11-24 正文 Figs.2–6、奖励段与[早期 03-19 文章](https://thinkingmachines.ai/news/training-llms-to-predict-world-events/)比较：本地时点索引让 rollout 内搜索与预测共训，减少外部 API 依赖但承担快照、可见日序和索引回归。奖励把实际结果对数分数与参考 ensemble 的期望分数混合；可降低一次结果的噪声，也会写入参考分布偏差。作者用 200 道已完结数值题，预测时点晚于其声明的基座截止日；没有独立奖励因果拆解、完整泄漏审计及对等推理预算，不能采通用准确率或成本宣传。只作具体实验，沿用 Ch27 对资料时点的约束。

### [Sakana ShinkaEvolve 05aea22](https://github.com/SakanaAI/ShinkaEvolve/commit/05aea22a5da70290a5bd96cea9005835aeda2e22)

11-28 主支合入 [#242](https://github.com/SakanaAI/ShinkaEvolve/pull/242)，不是稳定包。满 archive 时，已在其中的候选回报 fitness 误走驱逐再插入；冲突后旧重试可能只留下前半个删除。修订分离现有成员更新与非成员的新晋级，让异步赢家仍有机会进入。作者的数据库回放与受限测试支持受测成员保留，不证明搜索质量、全版本事务或生产并发。相邻 [#240](https://github.com/SakanaAI/ShinkaEvolve/pull/240) 的解析 fixture 说明封装内部有围栏可能造成静默截断，限定 `CODE` 段的新路径，旧 fallback 仍在。两者都是“有返回不等于候选真正提交”的具体纠错，非两个核心家族。

### [Mind Lab Multi-LoRA Serving](https://www.mindlab.im/updates/toward-zero-cost-scaling-of-multi-lora-serving-on-causal-encoder-decoder-models)

11-26 作者文 §Encoder-only Prefill、Fig.2、Tables 1–6：旧 MoL2 已证明在其模型图中，冻结实际生成全局 KV 的路径可以共享，而依赖 adapter 的局部状态仍要重建。新增把 Prefill 限在与 adapter 无关的 encoder 路径，目标 Decode 持局部状态、按实际选择的 adapter 继续；固定槽加索引选择把多 adapter 读入计算路径，不把原部署无条件适配。作者 DeepSeek V4.1 Flash 的 1P:1D、各 4 GPU 成对 replay 实验中，完成吞吐处于同一波动范围，但 TTFT/TPOT 仍有开销，不能把缓存 A/B 的不同负载和该对照相加。并不主要验证冷换入、中途换 adapter 或任意 SLO，省去 Prefill 的 adapter 副本不代表没有 Decode HBM、槽管理和回退成本。Ch55 只补放置和交接，Ch30/45 的共享资格不重复写。

### [Sand.ai MAGI-2](https://sand.ai/blog/magi-2)

11-24 正式模型公告。作者引用的[较早 Head Parallel 论文](https://arxiv.org/abs/2602.04870v1)和 8 月 5 日的 [Preview](https://sand.ai/blog/magi-2-preview)均早于本周；这里只采用 §2、Figs.1–2 的放大证据。通常先路由再跨设备搬运，动态负载直接影响通信形状；这一分支先按 head 拆分激活并按固定归属交换，再在各设备自己的专家池内选 top-k。代价是限制跨 head 的专家共享并要求分片和本地窄专家 kernel 配合；固定形状不表示 GPU 利用率无波动。作者分别给出匹配总 FLOPs、各自优化配置的训练时间，以及匹配总/激活参数的验证损失，不能把两种对照混作同一消融；旗舰还同时改变训练系统、数据和后处理，排行榜不能归因于该结构。未披露足以独立重现的完整配置和工件，不采吞吐百分比；[Ch36 的 Token Dispatch Contract](../../../../books/part-04-training-system/36-distributed-training.md)已解释交换和路由顺序，当前只留规模证据，不重写机制。

### [DeepSpeed v0.20.1](https://github.com/deepspeedai/DeepSpeed/releases/tag/v0.20.1)

11-25 BJT 发布，早期 [#8697 提案](https://github.com/deepspeedai/DeepSpeed/issues/8697) 和合入 [#8719](https://github.com/deepspeedai/DeepSpeed/pull/8719) 不改首公开。[精确标签实现说明](https://github.com/deepspeedai/DeepSpeed/blob/v0.20.1/deepspeed/runtime/reflow/README.md#L29-L78)把梯度 bucket 就绪后的低精度预计算、step 全局梯度检查与 FP32 master/优化器 Persist 分开。低精度预览可先搬运，不等于下一 forward 可提前读取：clipping 后需重算；遇非有限梯度，用不受本次坏步改动的上一已提交 FP32 主权重恢复；最终由传输事件约束消费。保存和高精度访问等 Persist，双梯度槽分开下一 backward 写和上一持久更新读。适用 opt-in ZeRO-3 CPU optimizer offload、相应精度/CPU 内核及优化器，不依据作者示例声称普遍提速或确定性。全局门、重复计算、slot 所有权和 CPU/NUMA 争用仍付费。

同版的 [GA 梯度窗口](https://github.com/deepspeedai/DeepSpeed/pull/8981) 不用陈旧 offload 零片冒充当前贡献，[checkpoint 最新指针](https://github.com/deepspeedai/DeepSpeed/pull/9071)等各 rank 保存结束再发布；后者不授全部文件系统掉电耐久性。这些不另造家族，Books 只吸收 Ch41 的两种提交期限。

### [FlashInfer v0.7.6](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.7.6)

11-24 RC2→11-25 稳定，是此前 RC 的重要后续。精确 [#9365](https://github.com/flashinfer-ai/flashinfer/pull/9365.diff) 在受支持路径固定逻辑输出行的随机身份与归约，不能推出跨 GPU/模型整体确定性；[#9644](https://github.com/flashinfer-ai/flashinfer/pull/9644.diff)的 CAKE Mamba2 将调用者的读、结果和检查点槽位分出；[标签中的 pinned scratch](https://github.com/flashinfer-ai/flashinfer/blob/v0.7.6/flashinfer/prefill.py#L4796-L4851)用异步复制完成事件限制重用/释放，非任意并发 plan 保证。QSA NVFP4 等实验路径仍有明确 backend、硬件和依赖要求；稳定 tag 不证明组合已在别的 serving 框架测试。不重写 Ch48/51/54 的原理。

### [NCCL v2.32.7-1](https://github.com/NVIDIA/nccl/releases/tag/v2.32.7-1)

11-24 固定版。[`sym_kernels.cc`](https://github.com/NVIDIA/nccl/blob/v2.32.7-1/src/sym_kernels.cc#L332-L351)仅在正值设置时限幅对称 GIN 的带宽×延迟暂存估计；默认 0 无显式上限，两个 chunk 的下限及 block 粒度向上取整可能超过配置值。它改变估算/执行路径而非提供作业的总显存上限，无配对生产测量，不声称可任意省内存或保通信性能。按局部运行时机制标准审阅。

### [Transformers v5.24.1](https://github.com/huggingface/transformers/releases/tag/v5.24.1)

11-25 BJT。对照 [#51085](https://github.com/huggingface/transformers/pull/51085.diff)、[#51124](https://github.com/huggingface/transformers/pull/51124) 和 [#51177](https://github.com/huggingface/transformers/pull/51177)，补回指定旧参数签名/输出构造、选定 mask 导入及若干 decoder layer 的 `forward` 签名；兼容面明确，而不是所有旧远端代码都可移植。W47 的 StaticCache 恢复前沿仍按原边界，不因补丁默认重验证 vLLM 或软件栈。

### [KServe v0.22.0-rc0](https://github.com/kserve/kserve/releases/tag/v0.22.0-rc0)

11-28 RC 发布，早期源码另有日期。[#6330](https://github.com/kserve/kserve/pull/6330)用 DisaggregatedSet 协调 rollout，[#6383](https://github.com/kserve/kserve/pull/6383)给角色分别扩缩、以期望数量和状态判就绪；大开关默认关闭，更换旧工作负载不等新目标就绪，不能宣布迁移无停机。同版的[内核缓存使用验证](https://github.com/kserve/kserve/pull/6323.diff)与 [PVC 清理](https://github.com/kserve/kserve/pull/6411.diff)也仅在各自子系统开启和对应卷模式/可写条件下成立。保守路径仍可用，未运行部署回归，不写通用容量或兼容保证。

### [Ray 2.60.1](https://github.com/ray-project/ray/releases/tag/ray-2.60.1)

11-24 BJT，精确 [#68232 backport](https://github.com/ray-project/ray/pull/68232)：Unity Catalog AWS 临时凭据不再写入共享 login/runtime 环境，由实际读写的 S3 filesystem 和 Delta storage options 分别持有；Parquet 需带区域属性。这解决把一次表授权误作其他读写默认身份的问题，代价是各读取/提交路径显式传上下文，Azure SAS 在此支仍走环境，GCS 未改。作者 mocks 不等真实 Databricks 下生产认证；同版新增文件权限不追改旧数据。其他旧分支回补和依赖增量不造第三个家族，最小权限原则不重写。

### 三条跨来源演进

1. **预计算、可读与持久提交分别计时。** ReFlow 的下一 forward 要已通过全局门且传输完成，checkpoint 要后台 FP32 持久态；[Pydantic 的两个历史读口](../../11/28/README.md)和[流终止分责](../../11/29/README.md)是不同层的原理复用，不是同一事务协议。短同步路径在成本/并发可接受时仍更简单。
2. **按真实状态生产者切分异构执行。** Ch45 原来的 adapter 身份约束，和全局 KV 冻结的可证明共享，是不同前提的分支；Mind Lab 利用后者把适配器驻留移到 Decode。FlashInfer pinned 元数据与 Qwen writer 主动交还也都提示：持有对象、能读对象和允许复用对象不是同一证据。不能把它们拼成一个方案或组合性能保证。
3. **评价条件比排名优先。** RoboTrack 的合成/实拍反转、METR 对同一固定代码集的时间斜率解释、openset-llm 的基准进程隔离都属于不同威胁：替换评价人口、混杂和实验进程生命周期。各自验收，不能用一个排行榜或进程回归替代线上质量、真机反馈与隔离合同。

## 5. 缺口与下一步

**本窗终态保留项：不用于正面证据、Books、无遗漏断言或性能、安全保证。仅在下列条件满足后定点重开。**

- 每日来源的腾讯混元与一个已指定 Google/OpenReview 家族按用户停查，不尝试替代。Google 日级论文、FAIR 旧正式目录、早段 Qwen 动态报告、MiMo 无日期旧卡只在出现覆盖真实窗段的官方快照或具名带日期原件时定点重开。相邻日页及固定 release 历史不能证明缺失片完整。
- 候选首公开/修订疑点仍以原日 §5 为准：例如 [Multi-Client VLA / Model Carving](../../11/24/README.md#5-缺口与下一步)、[Gossamer](../../11/25/README.md#5-缺口与下一步)、[G0.7 / Lost on Campus](../../11/26/README.md#5-缺口与下一步) 与 [CogLoadBench / RAP / SparDA](../../11/27/README.md#5-缺口与下一步)。只需有日期的精确旧正文、当期正式稿或可核修订说明中能改变判定的一种；不把平台登录墙、同名摘要与旧索引说成已比较全文。
- Ai2 Papers 和 Physical Intelligence 的精选均没有可枚举当周正式日期；已用官方新闻恢复具名事件，待有按日的正式列表或已定位的带日期原文才重开对应入口。Sakana Plastic RNNs 11-23 是旧论文的初始实验工件，不是新实验；已有缓存只证早稿身份，不声称完整版本历史。只有获取可比较的新增对照或正式版本实质差额才重开该家族。

窗外：DeepSpeed v0.20.2 已落 11-29 BJT；不录入本周。verl V0 移除的确定来源亦在窗前，未改旧周档。当前无历史 Report 续跑游标。

## 6. 复核

复核者：`/root/nov29_audit`

结论：通过

独立复核核对七份日报的实际窗口、独立验收及 271 条事件的归并，逐项审阅 11 个补充家族的日期、证据和处置；按 44 行来源抽查 stopping 边界与代表性排除，没有重扫所有机构旧目录。补入误排的 MAGI-2 规模对照并定回 Ch36 既有机制；核清 vLLM 的签名 tag 并非正式 release，改正 ReFlow、Transformers 和 Mantic 的局部口径。候选为 8 项深入、3 项标准、3 项整合和 8 项仅报告；两条跨周重要修订不沿用新分。

对 Ch26、Ch41、Ch55 实际修改和相邻段落完成独立写后复核，未删除原内容。七份日报和本周 V3 校验、42 项窗口回归、本地链接、Markdown 空白及 `git diff --check` 通过；未自行运行上游、基准或 GPU 测试。定时运行未增加跨模型复核。`LEARNING_STATE` 无未暂停的历史 Report 游标，未续跑历史。
