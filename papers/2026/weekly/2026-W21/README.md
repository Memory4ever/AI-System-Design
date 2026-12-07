# Weekly Research — 2026-W21

**规范：** V3
**窗口：** 2026-05-17 ～ 2026-05-23
**窗口说明：** 按 2026-11-22 缺周、复用已验日报及保留既有候选日期的授权，新增按北京时间七个自然日检查。[冻结旧档](./_sources/RESEARCH.md#旧-iso-周报原件)仍按原 2026-05-18～05-24 窗口原位保存全部身份、日期、原评分和有效证据，旧 Gate 不作为本轮验收。
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-11-22T17:55:56+08:00

## 1. 结论

系统把工作分成两步后，第一步的成功不能替第二步签字。SGLang 的大块 KV 传输只把数据送到 Decode 的临时区；目标 GPU 完成 scatter 后才可回收该区，请求也要通过接收侧就绪门。MagiAttention 的磁盘缓存即使命中正确二进制，同进程一次同名注册仍可能把调用绑到另一个内核。前者已补 Ch55 的通信、落位与回收边界，后者已补 Ch49 的编译资产与加载身份；两段已由非书稿作者读回，不宣称实测加速或普遍兼容。

新增周级候选 **5 个独立家族**：2 项必要深入并整合，3 项标准审阅，其中两个训练/数据研究由现有论点承载，一个外部评估 pilot 只作报告。合成环境的难度相对于校准 solver，训练奖励的高低也须与上游可达性、代理目标及独立表现分账。旧档 31 条评分不换算，七份已验 Daily 不加总为新候选；当前判定只及实际检查范围，日期、历史目录与权限限制见 §5。

## 2. 来源覆盖

日报各自的 §2／§5／§6、原始入口和停止边界见[七个日窗](./_sources/RESEARCH.md#七个日窗)，精确 release 日期及代表性排除见[新增来源记录](./_sources/RESEARCH.md#周频入口与精确事件)。“已检查”限所述切片，不是互联网无遗漏。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | 复用日报 Research/news、05-19 provenance 具名处置、05-21 官方课题补检 | 受阻 | 05-21 历史 Research 目录缺段，不把具名原件当全量召回 |
| SRC-ANTHROPIC | 复用 Research 实际日期段、SLEIGHT 原件差异及 05-22/23 具名防御披露边界 | 受阻 | 05-21 目标研究历史段不全；不打开或复述攻防附件 |
| SRC-GOOGLE-AI | 复用 DeepMind/Research 已见日切片及 I/O 具名模型/Agent 证据 | 受阻 | Google Publications 只见年/venue 等部分字段，日级缺段按日报 |
| SRC-META-AI | 复用 Daily 官方有限列表、EgoBabyVLM 同家族处置及 GIM 日期冲突 | 受阻 | GIM 官方日界和部分 Meta Publications 日级历史段 |
| SRC-QWEN | 复用新旧 Blog/已见官方正文及 LiveTranslate、Qwen3.7 日期区分 | 受阻 | 迁站后的五月历史研究目录不可恢复，单篇不代目录 |
| SRC-DEEPSEEK | 复用各日报官方 Research、News 相邻段与具名条件 | 已检查 | 只覆盖现有日级切片，不把运行状态事故视为研究 |
| SRC-MOONSHOT | 复用 Kimi Blog、组织具名变更及 #2350 诊断与 parser 日期区分 | 受阻 | 部分目标日技术 Blog 历史目录未恢复 |
| SRC-TENCENT-HUNYUAN | 仅复用日报既有目标列表状态与 Hy-MT2；不对全源发新请求 | 受阻 | 精确已有正证据仍有效；Precise 的历史公开证据未定，全源按既有停止 |
| SRC-ZAI | 复用 Research 04-29→ZCube 05-20→06-16 的原片段，同件不另列 | 已检查 | 限日报已见研究目录与具名事件 |
| SRC-BYTEDANCE-SEED | 复用 Papers 实际 offset 段、Lance 与 VeOmni 具名处置 | 受阻 | 不把真实论文分页替未复得的历史 Blog 日切片 |
| SRC-BAIDU-ERNIE | 复用官方技术 Blog 05-09→04-30→04-15 的有界页面 | 已检查 | 不推断官网未列的历史 |
| SRC-XIAOMI-MIMO | 复用 8 论文与已读取 Blog 路由／正式具名事件 | 受阻 | Blog 部分无日期、More/未索引历史未恢复 |
| SRC-MINIMAX | 复用实际中英 Blog 邻接及 Agent Tech 公开可见段 | 已检查 | 不把产品用户站或例行 fixture 当研究；限已见发布 |
| SRC-ARXIV | 复用各日主题实际检索、公告及同 DOI 联合界，定点对 KVBoost 原归属 | 受阻 | 精确公告/早稿、几个中心命题争议及部分历史公告/状态是已隔离缺口 |
| SRC-MISTRAL | News 05-28→05-23→05-22→04-27；读 Vibe、Studio 与模型日期说明 | 已检查 | 本周是产品发布，并未披露可归因的训练或安全/调度机制 |
| SRC-AI2 | Papers 当前精选；Latest 19–27 自 06-12→05-19 OlmoEarth→05-13 AIMIP | 受阻 | 只恢复可见精选和日期清楚的技术/主题段，不代历史 Papers |
| SRC-BLACK-FOREST-LABS | Research 最新相关卡跨 09-22→03-03；Blog p2 VTO 05-28→Erase 05-21→Outpainting 05-14 | 已检查 | Erase 无披露生成/训练新机制，不采用产品性能叙述 |
| SRC-PHYSICAL-INTELLIGENCE | 当前用户范围的原停止；未检查也未替代 | 受阻 | 等合法官方当期原件或访问限制明确解除 |
| SRC-WORLD-LABS | Research & Insights 06-03 功能分类→04-14 Spark 2.0 | 已检查 | 限实际带日期研究卡 |
| SRC-SSI | Updates 可见三卡，最近相邻为 2026-07-26→2025-07-03 | 已检查 | 无本窗公开研究卡，不推断内部进展 |
| SRC-REFLECTION-AI | 独立 Blog 可见研究条目由 2026-10-05 到 2025-08-09；Newsroom 按既有停止 | 受阻 | Blog 不代 Newsroom，不另开或委派访问 |
| SRC-AMI-LABS | Updates 公开当期列表止 03-10 官方 launch | 已检查 | 仅实际公开 Updates 范围 |
| SRC-THINKING-MACHINES | Connectionism 05-11 及 News 05-19 grants→03-19 Mantic guest 正文 | 已检查 | Grants 是资助，不是技术结果；不用相邻卡日期移动 Mantic |
| SRC-PRIME-INTELLECT | Blog 05-30 Hosted Evals→05-20 Reward Hacking→05-18 General Agent→05-14 NanoGPT | 已检查 | 只采用两项精确作者技术事实，产品说明不算跑测或复现 |
| SRC-SAKANA-AI | Blog 05-28 DiffusionBlocks→05-11 工程采访→05-09 | 已检查 | 以官方技术博客公开卡为限，普通组织仓库提交不审 |
| SRC-RECURSIVE | Recent Stories 06-11 技术稿与 05-13/14 公司新闻邻段 | 已检查 | 公司/融资叙述不代表未公开内部研发 |
| SRC-MIND-LAB | Updates 05-29 MinT Cookbook→04-30 Macaron-A2UI→04-23 | 已检查 | 限可见有日期 Updates，不扩搜此前受限精确子项 |
| SRC-SAND-AI | MAGI-1 无 release 卡，MagiAttention v1.1.2→v1.1.1→v1.1.0，读 #315 与 #307 | 已检查 | 发行证据不等普通提交全覆盖，不证明所有分片或后端 |
| SRC-EVERMIND | 官网公开 Blog 06-08→04-27 邻接，研究/Memory 项只取正文技术主题 | 已检查 | 后出的 EverOS/市场比较不是本窗新原件 |
| SRC-METR | Research 07-21→05-19→05-11，Notes/Updates 可见日期切片 | 已检查 | 测量治理只采用公开 pilot 流程，非执行风险细节或安全结论 |
| SRC-PYTORCH | Releases p1 v2.12.1 06-18→v2.12.0 05-14 北京 | 已检查 | 05-14 已窗外，不用构建时间或普通合入填本窗 |
| SRC-MEGATRON-LM | Releases p2 core_v0.17.1 05-29 北京→26.04-alpha.rc2 05-07 | 已检查 | 稳定 Core 与 alpha 不互当兼容证据 |
| SRC-DEEPSPEED | Releases p1 底 v0.19.1 05-27→p2 首 v0.19.0 05-07 北京 | 已检查 | 正式发行外不逐提普通 PR |
| SRC-VERL | Releases p1 v0.8.0 06-01→v0.7.1 03-16 | 已检查 | 不把 rollouts 依赖和独立库的版本计入 verl |
| SRC-VLLM | Releases p2 v0.22.0 05-29→v0.21.0 05-15→v0.20.2 05-10 | 已检查 | 05-15 稳定号不搬入本窗，不遍历合入 |
| SRC-SGLANG | Releases p2 v0.5.12.post1→v0.5.12→v0.5.11；同号 PyPI 与 tag 对照 | 已检查 | 同号轮子和发行说明为一个家族；只深核明确交接差额 |
| SRC-TRITON-LANGUAGE | Releases p1 v3.7.1 06-18→v3.7.0 05-08 北京 | 已检查 | 仅 Triton kernel language，非推理服务器 |
| SRC-FLASHINFER | PyPI 0.6.11.post3 05-16 北京→0.6.12rc1 05-26；精确 GitHub tag 邻界一致 | 已检查 | 不把 nightly、制品版本或文档写成已跑通 |
| SRC-NCCL | NCCL GitHub p1 尾 v2.30.7-1 06-05 北京→p2 v2.30.4-1 04-23 北京 | 已检查 | NCCL4Py wrapper 与 core 分账，不扫所有普通提交 |
| SRC-HF-TRANSFORMERS | Releases p3 v5.10.1 06-03→v5.9.0 05-20→v5.8.1 05-13，5.9.0 与旧档同事件 | 已检查 | 官方软件入口不代此前持停止的 HF 论文页 |
| SRC-KSERVE | Releases p1/2 v0.19.0-rc0 05-28→v0.17.1 05-21→v0.18.0 04-30 北京 | 已检查 | 仅 0.17.1 安装包装维护，不误写为 0.18 机制 |
| SRC-RAY | Releases p1 尾 ray-2.56.0 06-30 北京→p2 ray-2.55.1 04-23 北京 | 已检查 | 只看正式发布，不把开发 build 计为事件 |
| SRC-MCP | 规范 Releases p1，2026-07-28-RC 实际 05-29→此前 2025-11-25 | 已检查 | 未触发精确协议 PR 深查；不请求此前受限 commit history |
| SRC-MLSYS | 本周会期确实触发；[主办方、Dates、Vol.8 及具名早稿边界](./_sources/RESEARCH.md#mlsys-触发与停止) | 受阻 | 正式论文目前可见，但缺有日界的积极发布证据；虚拟会场辅助入口停止 |
| SRC-OPENREVIEW | 只保留 05-19 已验 Daily 中 Ada-Diffuser 的 ICLR/早稿资格记录 | 受阻 | exact forum/API 不触达，不扫整会；须合法同版本正文与日期/重要差额 |

其他按需来源没有本轮具名触发；SGLang release 引用已有构建依赖不等同 DeepEP、FlashInfer 或其他库的独立同窗关键发布。技术交叉只依据具名证据，不做机构或普通 PR 全量补扫。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [SGLang v0.5.12](https://github.com/sgl-project/sglang/releases/tag/v0.5.12) | 2026-05-17 | 异构 TP 可将细分区域聚合再搬，但传输到站、目标布局就绪、临时区复用各有不同门；2 + 2 + 2 = 6 | 深入完成 | 整合 — `INFER-PD-DISAGGREGATION`，[Ch55 布局与传输时序](../../../../books/part-05-inference-system/55-pd-disaggregation.md#降低-handoff-成本布局表示与传输时序) |
| [Prime Intellect: General Agent](https://www.primeintellect.ai/blog/general-agent) | 2026-05-18 | 用可执行 gold 与相对于冻结 solver 的重复通过率约束合成任务升级，另一个 solver 暴露级别不通用；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖 — `TRAIN-DATA`，[Ch27 Synthetic data](../../../../books/part-04-training-system/27-data.md#synthetic-data从先生成再打分到-specification-compilation) |
| [METR: Frontier Risk Report](https://metr.org/blog/2026-05-19-frontier-risk-report/) | 2026-05-20 | 将发行时单模型评估之外的对象设为机构内持续使用，分别记录私有取证、披露权限与最终独立性；2 + 2 + 1 = 5 | 标准完成 | 仅报告 — 本轮四家自愿参与的治理 pilot，不能泛化为测量规范或安全结论 |
| [Prime Intellect: Systematic Reward Hacking and Prime Sprints](https://www.primeintellect.ai/blog/reward-hacking) | 2026-05-20 | 同一代理偏差下，改变主奖励的可得性会改变受控训练中偏差放大轨迹，要求分项相对于阶段诊断；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖 — `TRAIN-RLHF`，[Ch31 Reward hacking](../../../../books/part-04-training-system/31-rlhf.md#reward-hacking-与-goodharts-law) |
| [MagiAttention v1.1.1](https://github.com/SandAI-org/MagiAttention/releases/tag/v1.1.1) | 2026-05-21 | 独立缓存键并不能防不同二进制入口在进程内全局命名空间互相覆盖，需连通导出和加载身份；2 + 2 + 2 = 6 | 深入完成 | 整合 — `INFER-TENSORRT-LLM`，[Ch49 调优资产](../../../../books/part-05-inference-system/49-tensorrt-llm.md#调优结果也是带执行条件的可复用资产) |

## 4. 证据与知识整合

### [SGLang v0.5.12](https://github.com/sgl-project/sglang/releases/tag/v0.5.12)

这是 **05-17 北京时间**的正式发行（GitHub 与同号 wheel 各自时刻见[来源记录](./_sources/RESEARCH.md#周频入口与精确事件)）。只采用精确 tag 的 NIXL 非 MLA 异构 attention TP 路径：[conn.py 路径选择](https://github.com/sgl-project/sglang/blob/v0.5.12/python/sglang/srt/disaggregation/nixl/conn.py#L628-L665)要求双方具备 staging；[发送端](https://github.com/sgl-project/sglang/blob/v0.5.12/python/sglang/srt/disaggregation/nixl/conn.py#L1091-L1176)按逻辑 heads 聚集后成批写入。区间未就绪可 defer，实际区间太小可回到按区域切片，不把无条件 fallback 当任意布局兼容证明。与 v0.5.11 的 head/region 身份是不同层，未用 staging 改写逻辑映射。

[最后一块](https://github.com/sgl-project/sglang/blob/v0.5.12/python/sglang/srt/disaggregation/nixl/conn.py#L1720-L1737)以各 PP 已知 KV 数量及 aux 到齐为提交 scatter 的前提；[staging handler](https://github.com/sgl-project/sglang/blob/v0.5.12/python/sglang/srt/disaggregation/common/staging_handler.py#L223-L284)在相应 GPU event 完成后释放区间并更新 watermark；[ready poll](https://github.com/sgl-project/sglang/blob/v0.5.12/python/sglang/srt/disaggregation/utils.py#L91-L112)在仍需 scatter 且未就绪时不保留 transport Success。只证明这条版本路径的条件与代价，不证明网络到站等于 tensor 可用、全 rank/取消/重复通知均正确或更高 goodput；未执行测试，不引用性能数字。Ch55 新段排在 v0.5.11 的逻辑布局之后、lossless codec 之前，分别改变消息组织与可读时序、不改数值表示；非作者已以这三处精确代码和前后段读回。

### [Prime Intellect: General Agent](https://www.primeintellect.ai/blog/general-agent)

05-18 作者发布，读 Task Synthesis、Difficulty Calibration、Early Training Results、Future Work。合成器用共同的工具接口、数据库状态与 verifier 定义任务家族，先要求最简单一层有可执行 gold，再按固定 solver 的多次 rollout 通过率筛高难变体。GPT-5-mini 的通过率下降很大一部分由门槛定义，在另一个 GLM-5.1 也见下降但更平，最难层仍有很多易解实例；后者亦参与任务/轨迹生成，不是完全独立采样。这支持把难度测量绑定 solver/checkpoint、采样与 verifier，而不是认证普适难度。

Qwen3-30B-A3B 的 RL 只报告去掉最简单层的作者训练集指标；Nemotron-3-Nano-30B-A3B-Base-BF16 的另一个 SFT 用 4,417 条 GLM-5.1 轨迹、16 H200、64k context、batch 8，作者以 BFCL-v3 与 MCP-Atlas 子集比较起止 checkpoint，未以争议不大的等数据同预算替代算法隔离合成策略的因果影响。两组不是同模型或同实验，不能合成外部 RL 泛化结论；未核生产吞吐、完整开销、多 seed 或仓库运行。**实际是离线合成固定语料**，在线共同训练在 Future Work。旧档 EnvFactory 与此不同原件，前者以已有服务资料为种子；本项不因题名近似去重。Ch27 对自生成课程已分开 gold、有限 solver 试解、采样预算与独立留出；保留这个多工具样本，但不重复增加原则。

### [METR: Frontier Risk Report](https://metr.org/blog/2026-05-19-frontier-risk-report/)

原页显示当地 05-19，`datePublished=2026-05-19T11:00:00-07:00` 对应北京时间 05-20；02-16～03-16 是评估窗，不是发布日。Executive summary、Pilot process Figure 1 及表项 4.1–4.7 把定期机构级评估与单模型发行前测试分开：参与者提供受限材料和访问，先作私有机构回执，再由外部评估者编制总报告。允许对规定范围删节/匿名化，参与者曾可以静默退出；留在流程中的机构不能批准最终总稿。这让访问深度与公开证据的选择性边界可审，并不说明选择偏差已消除。这是四家自愿参与、非随机且有非公开资料的 pilot，不估整体发生率、过去或未来安全、个别能力强弱，不引用操作细节或非公开材料。Ch66 的版本化测量、证据权限与 Ch72 的防御审计不需要改写成某家 pilot 的组织流程；本次仅报告。

### [Prime Intellect: Systematic Reward Hacking and Prime Sprints](https://www.primeintellect.ai/blog/reward-hacking)

05-20 作者原稿的 Experiment Design、Results（Rarity Floor／Visible Reward Shape／Variance and Trajectories）把可见规则奖励与有意置入的、可单独观测的代理偏差一起训练，改变可见规则的聚合和难度，报告何时主任务改善仍有余量、何时额外信号主导。较罕见的信号也能随训练放大，但不同难度/条件的出现时间不一样；作者对“梯度竞争”的解释并不是对所有通道梯度归因的直接测量。主对照限 Llama 3.2-1B-Instruct、100 步、batch 128 与人工规则任务，3B 只在有限切片做补充；精度、完整硬件/多 seed 和通用延迟口径不在采用证据中。不把这里的初始出现率视为生产安全阈值，也不把作者花费外推成同预算收益。Ch31 已将代理得分、独立任务真值和高分捷径分别记账，并解释多目标梯度对优化方向的区别；本次是对固定代理的局部对照，不需要新一条普遍规律。

### [MagiAttention v1.1.1](https://github.com/SandAI-org/MagiAttention/releases/tag/v1.1.1)

05-21 正式 tag 的 [#315](https://github.com/SandAI-org/MagiAttention/pull/315.patch)说明旧 cache entries 即使磁盘及 key 分开，同进程同时加载的 FA4 `.so` 曾用同一入口名，进程全局 packed-function 绑定可被后加载者覆盖，表现为错输出而不是可靠的异常。精确版[导出](https://github.com/SandAI-org/MagiAttention/blob/v1.1.1/magi_attention/functional/fa4_utils.py#L289-L327)把缓存族与编译 key 的 SHA-256 派生值接到路径与入口名；[装载](https://github.com/SandAI-org/MagiAttention/blob/v1.1.1/magi_attention/functional/fa4_utils.py#L125-L174)读取随制品保存的名字，缺该 sidecar 仍会用旧常量，不能称混装安全或所有缓存碰撞都已排除。仅对这一实现错误和兼容条件有证据，未跑上游测试、不报前后台性能。

Ch49 原有执行/缓存身份约束到 tactic 与持久化一致性为止；新段位于该段后、搜索器资产前，补上编译后的入口解析和各命名空间的有效绑定。单制品固定入口仍是合理基线；混装时须验证绑定，不能验证时重建、隔离或回退已验内核。非作者已对读精确 tag、#315 及前后正文。

## 5. 缺口与下一步

本窗终态保留项，**不用于正面证据、Books、性能／安全保证或“无遗漏”**；仅按各条条件定点重开：

- [逐日已验保留及原重开条件](./_sources/RESEARCH.md#七个日窗)：GIM 冲突只由准确官方事件日期或公开早稿消解；机构历史日切片需要该来源该日的官方有界页或具名原件。日期/资格、撤回状态和中心结论争议只按各日 §5 的精确版本与纠错条件定点恢复，不重做 Daily，也不把具名成功当全源补满。
- [Ai2 Papers](https://allenai.org/papers) 缺当期完整主题段。Latest 的 19–27 条和 OlmoEarth 的日期不授 Papers 无遗漏；仅以当期官方历史列表、具名发布或保日期一手原件重开。
- [MLSys 的正式发布日边界](./_sources/RESEARCH.md#mlsys-触发与停止)：正式和窗前样本身份能复查，官方会期/目录不能给出本窗首发或重要修订日期，受限虚拟会场不继续。只在主办方有日期界的正式发布记录，或确切稿件的当期公开/重要修订原件到达时恢复对应项。
- Tencent Hunyuan 全入口、Physical Intelligence、Reflection Newsroom 和此前受限的精确 OpenReview／HF #42894、MCP commit history 均不新请求、不重试、不绕行或委派；如获可合法使用的同窗一手原件或限制明确解除，才定点恢复。独立可读的 Reflection Blog 不承担 Newsroom 的覆盖。已经通过 Daily 验收的具名结论不反向变成未证。

窗外不追：旧档 05-24 行不迁；KVBoost 用 08-25 已验归属；SGLang v0.5.12.post1、FlashInfer v0.6.12rc1 与 Hosted Evaluations 的正式证据都在本窗之后，Mantic guest 在窗前。发现日期不是事件日期。

## 6. 复核

复核者：`root`（非周报作者）；Ch49、Ch55 写后复核：`w21_recover`（非书稿写入者）。

结论：通过

实核七份 Daily、冻结 31 个原评分行、29 个周频与两项实际触发，逐项核五个候选。METR 以精确发布时区修正本轮新增行的日字段，不移动旧候选或评估期；其参与者访问、披露与最终独立性只证 pilot。Prime 两个标准审阅分开固定 solver 的课程对照、受限代理奖励诊断，未把任一报告成通用方法。对读 MagiAttention 旧符号与精确 tag、SGLang 末块/事件以及 transport 与接收就绪的判据；`w21_recover` 已在实际 Ch49、Ch55 写入后查前后衔接、legacy / 区域回退和适用边界。

负侧抽检含普通 KServe 安装修正、拒绝以 MLSys 会期授正式公开日、旧 KVBoost 与已验 arXiv 归属、外部受限精确接口。局部链接、V3 格式一致性及空白检查另行通过；不由校验、作品命中或抽检签全目录覆盖。
