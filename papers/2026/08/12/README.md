# Daily Research — 2026-08-12

**规范：** V3
**窗口：** 2026-08-11T09:00:00+08:00 ～ 2026-08-12T09:00:00+08:00
**窗口说明：** 依用户 2026-11-21 恢复既有日报增量补查，只补遗漏，保留上列原窗口及其候选日期、评分、链接与有效证据。
**补充窗口：** 2026-08-11 ～ 2026-08-11
**冻结候选日期：** [原日报](../_sources/daily-20260812/baseline-before-supplement-20261121.md)
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-11-21T19:06:50+08:00

## 1. 结论

北京时间 08-11 的补查新增 29 个此前未列的候选家族（终审前 22 个，经两条既有主题页定点补入 7 个），28 个完成必要证据审阅，1 个指标争议；与冻结原窗 32 个家族分开计。最值得保留的差异是：RAG 的失败表象不能单独指定修复动作；工具协议的表面成本会被运行框架和真实调用路径混淆；共享权重循环模型的早退需要重新选择批处理粒度。SAGE 的延迟分位和达标率互相矛盾，本文不采用。已在四个 owner 章节写入窄增量（四处写后均已独立复核）；PCD 由现有书稿覆盖；来源限制见 §2、§5。

以下两段保留原滚动窗口及旧验收结论，不代表补窗已验收。

本窗 14 个每日来源均已检查。arXiv 官方公告批次跨分类去重后有 516 个身份，逐项完成标题语义判断，并对模糊或高信号条目读取完整摘要；独立复核重开高信号题摘范围后，将候选分母由 18 修正为 32 项。候选集中在表示的可干预性、长上下文架构、Agentic RL 与混合 rollout 调度、KV 传输、训练故障定位、量化与 MoE、World Model / VLA、Agent 身份委托及供应链故障。

30 项完成当前 v1 HTML 深入审阅，2 项完成标准审阅，全部检查 withdrawn；7 项已有 Books 覆盖，22 项长期增量已写入对应 owner，3 项因证据不足以形成稳定长期机制而仅保留日报。独立写后审计确认 22 个 marker 唯一、语义绑定和 canonical owner 正确，正文均位于 Review notes 之前；其中 SALT 的表述已收紧为“语言重建约束 action token 的语义对齐”，不把单个 token 外推为天然人类可读动作。

## 2. 来源覆盖

以下逐行说明补窗。原滚动窗口的覆盖表保存在[冻结原日报](../_sources/daily-20260812/baseline-before-supplement-20261121.md#2-来源覆盖)。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/)与[官方 RSS](https://openai.com/news/rss.xml)的 1,421 条按 `pubDate` 换算，08-11 三条；[Daybreak 经 AWS 发布](https://openai.com/index/daybreak-models-are-now-available-on-aws)是既有受限产品扩大承载渠道，其余为使用案例和广告。 | 已检查 | 无 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)日期切片，核到 08-10 数学研究、08-12 劳动力研究；08-11 未见相关项。 | 已检查 | 显示日为目录原口径 |
| SRC-GOOGLE-AI | [DeepMind RSS](https://deepmind.google/blog/rss.xml) 100 条按日期核 08-06 至 08-12 边界；[Google Research Blog](https://research.google/blog/?page=3) 命中 08-11 AMIE，对应一份论文；08-12 factuality 博文不进补窗。 | 已检查 | [论文目录](https://research.google/pubs/)只可靠定位年份，不作单日全覆盖断言 |
| SRC-META-AI | [FAIR Research](https://ai.meta.com/research/)、[官方 Blog](https://ai.meta.com/blog/)和日期/主题定向检索。 | 受阻 | 发布目录未恢复可验证的单日切片，未见可定案的新增项 |
| SRC-QWEN | [旧 Blog](https://qwenlm.github.io/blog/)指向[官方 Research](https://qwen.ai/research)，定向查模型、训练和系统报告。 | 受阻 | 当前 Research 未读出历史日列表；不把重定向或索引空结果当零命中 |
| SRC-DEEPSEEK | [官网](https://www.deepseek.com/)与[官方技术更新入口](https://api-docs.deepseek.com/news)按目标日和模型/效率主题补查。 | 受阻 | 当前目录无可证实的目标日切片；未见可定案项 |
| SRC-MOONSHOT | [Blog](https://platform.kimi.com/blog)可读目录、[MoonshotAI](https://github.com/MoonshotAI)官方项目与 `kimi-cli` Releases 定向；K3 仓库创建元数据不当技术正文首发。 | 受阻 | Blog 与发布分页不足以认证全部历史项目的 08-11 日级覆盖 |
| SRC-TENCENT-HUNYUAN | 原窗 ELR 日期冲突；补窗只复查已合法保存的 [ELR 冲突线索](../_sources/daily-20260812/SUPPLEMENT_20261121.md#机构来源与限制)，未重试原动态目录。 | 受阻 | 同一 ELR 日期请求及补窗目录未恢复，见 §5 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)可读 08-14、08-26 日期节点；[官方发布说明](https://docs.z.ai/release-notes/new-released)可读 08-18、08-26；定向检索历史技术更新。 | 受阻 | 只确认可见条目，未见 08-11 新增；精确全历史切片未恢复 |
| SRC-BYTEDANCE-SEED | [Research](https://seed.bytedance.com/en/research)与[正式论文目录](https://seed.bytedance.com/en/public_papers)可见 08-05、06、12 边界，官方仓库按主题定向。 | 已检查 | 论文目录按展示日期，08-12 条目未搬入补窗 |
| SRC-BAIDU-ERNIE | [文心研究](https://ernie.baidu.com/research/)与 [ERNIE 发布记录](https://github.com/PaddlePaddle/ERNIE/releases)；官网有 05 月与 11 月的可见邻界，未见目标日技术条目。 | 受阻 | 可见目录不证明覆盖历史删除或未索引项 |
| SRC-XIAOMI-MIMO | [Paper / Blog](https://mimo.xiaomi.com/)及 [MiMo 仓库](https://github.com/XiaomiMiMo/MiMo)技术发布定向。 | 受阻 | 官网动态目录未恢复当日历史切片；用户 issue 非研发发布证据 |
| SRC-MINIMAX | [英文](https://www.minimax.io/blog)、[中文技术 Blog](https://www.minimaxi.com/blog)、[Agent Tech Blog](https://agent.minimax.io/docs/techblog)及选定官方仓库；音乐模型官方时间为 08-13T13:33:59Z。 | 受阻 | 可见日期不支持所有 Agent/仓库版本历史都已读到 |
| SRC-ARXIV | 原窗冻结 32 项；补窗按训练、推理、架构、多模态、Agent 与评价等七个题名／分类查询，首 100 响应均收完；终审重开既有 Agent 与 Systems 两页的八个具名条目；日期按精确 v1/DOI 复算，代表性排除见[补查记录](../_sources/daily-20260812/SUPPLEMENT_20261121.md)。 | 已检查 | 查询日期为提交切片，仅作发现；不涵盖无主题命中、未知延期稿或未索引的修订，月榜不作全量队列 |

没有其他按需来源被触发。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Decodable But Not Detachable](https://arxiv.org/html/2608.10214v1) | 2026-08-12T08:00:00+08:00 | 区分表示可解码与参数子集可因果拆卸，并把模块性绑定到训练数据粒度；3 + 2 + 3 = 8 | 深入完成 | 整合：`WORLDVIEW-REPRESENTATION`，[Ch5](../../../../books/part-01-worldview/05-what-neural-networks-learn.md) |
| [Similarity Gates Approve Reversals](https://arxiv.org/html/2608.10216v1) | 2026-08-12T08:00:00+08:00 | 用匹配反事实证明余弦相似度不能单独承担语义等价 release gate；3 + 3 + 3 = 9 | 深入完成 | 整合：`PLATFORM-EVALUATION-SYSTEM`，[Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) |
| [Cracks in the Foundation](https://arxiv.org/html/2608.10296v1) | 2026-08-12T08:00:00+08:00 | 控制变量说明长上下文能力是多项架构选择复合后的系统属性；3 + 2 + 3 = 8 | 深入完成 | 整合：`MODEL-LONG-CONTEXT`，[Ch22](../../../../books/part-02-model/22-long-context.md) |
| [MemSpec](https://arxiv.org/html/2608.10362v1) | 2026-08-12T08:00:00+08:00 | 将 draft 选择与可驻留 working set 分离；3 + 2 + 3 = 8 | 深入完成 | 已有覆盖：`INFER-SPECULATIVE-DECODING`，[Ch48](../../../../books/part-05-inference-system/48-speculative-decoding.md) |
| [TideRL](https://arxiv.org/html/2608.10402v1) | 2026-08-12T08:00:00+08:00 | 用 rollout readiness、可恢复状态与弹性 rank 调度改善 agentic RL goodput；3 + 3 + 3 = 9 | 深入完成 | 整合：`TRAIN-DISTRIBUTED-TRAINING`，[Ch36](../../../../books/part-04-training-system/36-distributed-training.md) |
| [Continuous Interaction Diffusion](https://arxiv.org/html/2608.10438v1) | 2026-08-12T08:00:00+08:00 | 提出 denoising 内的异步只读工具通道与 typed thought state；3 + 2 + 2 = 7 | 深入完成 | 仅报告：无实证 performance claim，暂不沉淀为稳定机制 |
| [Dependency-Guided Rollback Repair](https://arxiv.org/html/2608.10502v1) | 2026-08-12T08:00:00+08:00 | 沿 memory→claim→action dependency 失活污染状态并选择性重放；3 + 3 + 3 = 9 | 深入完成 | 已有覆盖：`AGENT-MEMORY`，[Ch77](../../../../books/part-07-agent/77-memory.md) |
| [MAP-Graph](https://arxiv.org/html/2608.10509v1) | 2026-08-12T08:00:00+08:00 | 把 provenance、permission、path trust 与 action risk 变为共享记忆控制信号；3 + 3 + 3 = 9 | 深入完成 | 已有覆盖：`AGENT-MEMORY`，[Ch77](../../../../books/part-07-agent/77-memory.md) |
| [ImpactHO](https://arxiv.org/html/2608.10545v1) | 2026-08-12T08:00:00+08:00 | 将多用户部分 KV 传输表述为有最低效用锚点的准入与带宽分配；3 + 3 + 2 = 8 | 深入完成 | 整合：`INFER-SCHEDULING`，[Ch56](../../../../books/part-05-inference-system/56-inference-scheduling.md) |
| [MOSAIC](https://arxiv.org/html/2608.10605v1) | 2026-08-12T08:00:00+08:00 | 将 scaling law 与 MFU、通信、内存和并行布局联合求解；3 + 3 + 3 = 9 | 深入完成 | 整合：`TRAIN-DISTRIBUTED-TRAINING`，[Ch36](../../../../books/part-04-training-system/36-distributed-training.md) |
| [Load Hijack](https://arxiv.org/html/2608.10614v1) | 2026-08-12T08:00:00+08:00 | router checkpoint 可被触发成设备级 straggler 调度器；3 + 3 + 3 = 9 | 深入完成 | 整合：`PLATFORM-SECURITY`，[Ch72](../../../../books/part-06-ai-infrastructure/72-security.md) |
| [Decomposition-Induced Context-Memory Conflict](https://arxiv.org/html/2608.10627v1) | 2026-08-12T08:00:00+08:00 | 证明任务分解本身可能把来源事实替换成稳定的参数记忆；3 + 2 + 3 = 8 | 深入完成 | 整合：`PLATFORM-EVALUATION-SYSTEM`，[Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) |
| [REDAgentBench](https://arxiv.org/html/2608.10669v1) | 2026-08-12T08:00:00+08:00 | 用 service receipt 与最终状态区分暴露、执行、观察和裁决；3 + 3 + 3 = 9 | 深入完成 | 整合：`PLATFORM-EVALUATION-SYSTEM`，[Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) |
| [Enterprise MCP Authorization Gateway](https://arxiv.org/html/2608.10760v1) | 2026-08-12T08:00:00+08:00 | 将 user/service persona、credential ownership 与 OAuth delegation 明确成 MCP policy boundary；3 + 3 + 3 = 9 | 深入完成 | 整合：`AGENT-MCP`，[Ch83](../../../../books/part-07-agent/83-mcp.md) |
| [MoE Proxy Models](https://arxiv.org/html/2608.10823v1) | 2026-08-12T08:00:00+08:00 | 用结构保持的 expert pruning 低成本复现 RL post-training 故障；3 + 2 + 2 = 7 | 深入完成 | 整合：`PLATFORM-EVALUATION-SYSTEM`，[Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) |
| [SCOUT](https://arxiv.org/html/2608.11034v1) | 2026-08-12T08:00:00+08:00 | 用副本等价性、带外观察与原位 replay 定位分布式预训练故障；3 + 3 + 3 = 9 | 深入完成 | 整合：`PLATFORM-MONITORING`，[Ch67](../../../../books/part-06-ai-infrastructure/67-monitoring.md) |
| [Catastrophic Remembering](https://arxiv.org/html/2608.11095v1) | 2026-08-12T08:00:00+08:00 | 指令缺少 rationale 时删除验证成本爆炸，导致 prompt 单向膨胀；3 + 2 + 3 = 8 | 深入完成 | 已有覆盖：`AGENT-PROMPT`，[Ch74](../../../../books/part-07-agent/74-prompt.md) |
| [Workload-Aware Mixed RL Rollout Scheduling](https://arxiv.org/html/2608.11152v1) | 2026-08-12T08:00:00+08:00 | 将 session admission 视为 KV 容量承诺，以 footprint×residency 管理混合 rollout；3 + 3 + 3 = 9 | 深入完成 | 整合：`INFER-SCHEDULING`，[Ch56](../../../../books/part-05-inference-system/56-inference-scheduling.md)；handoff：Ch36 |
| [The Multilingual Quantization Tax](https://arxiv.org/html/2608.09941v1) | 2026-08-12T08:00:00+08:00 | 证明量化 release gate 必须按语言与 typology 切片，而不能由总体平均替代；3 + 2 + 2 = 7 | 深入完成 | 整合：`INFER-TENSORRT-LLM`，[Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md) |
| [4D-WAM](https://arxiv.org/html/2608.10107v1) | 2026-08-12T08:00:00+08:00 | 用几何 teacher 约束预测视频的深度与时序世界状态；3 + 2 + 3 = 8 | 深入完成 | 已有覆盖：`MULTIMODAL-WORLD-MODELS`，[Ch25](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md) |
| [Procedural Fairness in RLHF](https://arxiv.org/html/2608.10126v1) | 2026-08-12T08:00:00+08:00 | 将偏好聚合的群体身份、过程公平与结果效用分开验收；3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：`TRAIN-RLHF`，[Ch31](../../../../books/part-04-training-system/31-rlhf.md) |
| [Reproducing LeWorldModel](https://arxiv.org/html/2608.10145v1) | 2026-08-12T08:00:00+08:00 | 暴露未发布 protocol、配置与 artifact 缺失会改变 world-model 复现实验结论；3 + 3 + 3 = 9 | 深入完成 | 整合：`PLATFORM-EVALUATION-SYSTEM`，[Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) |
| [ECT](https://arxiv.org/html/2608.10209v1) | 2026-08-12T08:00:00+08:00 | 用小型合成实验探索 episode-level credit transfer；2 + 2 + 2 = 6 | 标准完成 | 仅报告：proof-of-concept 尚未建立可迁移的生产训练机制 |
| [FACT](https://arxiv.org/html/2608.10232v1) | 2026-08-12T08:00:00+08:00 | 将失败动作及其后果作为 action-conditioned world-model 训练信号；3 + 2 + 3 = 8 | 深入完成 | 整合：`MULTIMODAL-WORLD-MODELS`，[Ch25](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md) |
| [SINKFLEX-RL](https://arxiv.org/html/2608.10357v1) | 2026-08-12T08:00:00+08:00 | 组合已有内存优化模块以降低 agentic RL 峰值显存；2 + 2 + 2 = 6 | 标准完成 | 仅报告：只有单次初步运行且缺少组件消融、吞吐与延迟证据 |
| [UniF-MoE](https://arxiv.org/html/2608.10392v1) | 2026-08-12T08:00:00+08:00 | 先共享公共变换、再路由 residual，重画 shared/specialized capacity 边界；3 + 2 + 3 = 8 | 深入完成 | 整合：`MODEL-MOE`，[Ch21](../../../../books/part-02-model/21-moe.md) |
| [DURA](https://arxiv.org/html/2608.10393v1) | 2026-08-12T08:00:00+08:00 | 以 action-output 与 latent patch 反馈驱动黑盒 VLA 攻击，暴露物理闭环的 query budget；3 + 3 + 2 = 8 | 深入完成 | 整合：`PLATFORM-SECURITY`，[Ch72](../../../../books/part-06-ai-infrastructure/72-security.md) |
| [A Reward-SNR Floor for RL](https://arxiv.org/html/2608.10441v1) | 2026-08-12T08:00:00+08:00 | 用 matched-moment noise placebo 判断 reward signal 是否高于可学习噪声底；3 + 3 + 3 = 9 | 深入完成 | 整合：`PLATFORM-EVALUATION-SYSTEM`，[Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) |
| [SALT](https://arxiv.org/html/2608.10484v1) | 2026-08-12T08:00:00+08:00 | 用冻结 VLM 的指令重建约束 action token 表示的语义可读性；3 + 2 + 3 = 8 | 深入完成 | 整合：`MULTIMODAL-EMBODIED-VLA`，[Ch26](../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md) |
| [Certify or Refuse](https://arxiv.org/html/2608.10893v1) | 2026-08-12T08:00:00+08:00 | 将 shift-aware risk certificate 与拒绝输出绑定；3 + 2 + 3 = 8 | 深入完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM`，[Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) |
| [ReRound](https://arxiv.org/html/2608.11045v1) | 2026-08-12T08:00:00+08:00 | 用离线 diffusion weight reconstruction 引导 rounding，而不改变部署 runtime；3 + 2 + 2 = 7 | 深入完成 | 整合：`INFER-TENSORRT-LLM`，[Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md) |
| [VIScore](https://arxiv.org/html/2608.11174v1) | 2026-08-12T08:00:00+08:00 | 分离 world model 的 veracity、influence 与 sobriety，避免视频质量代替控制价值；3 + 2 + 3 = 8 | 深入完成 | 整合：`MULTIMODAL-WORLD-MODELS`，[Ch25](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md) |
| [Commitment Before Realization](https://arxiv.org/html/2608.08082v1) | 2026-08-11 | 用同一中间态的成对续写量化 CFG 剩余价值，区分约束已稳定与 token 已写完；3 + 1 + 3 = 7 | 深入完成 | 仅报告：受限的诊断，不采通用 gating 规则 |
| [LatticeMind](https://arxiv.org/html/2608.08236v1) | 2026-08-11 | 把冲突写入状态，而不是只在投票时选答案；机械冲突与语义冲突分别仲裁；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`AGENT-MEMORY`，[Ch77](../../../../books/part-07-agent/77-memory.md) |
| [SAGE](https://arxiv.org/html/2608.08237v1) | 2026-08-11 | 用预算—质量 sweep 监督每请求 top-k 选择，但尾分位与达标率不自洽；2 + 2 + 2 = 6 | 争议 | 暂缓：待核同人口延迟分布与纠正指标 |
| [Stress-Testing RPC and LCF](https://arxiv.org/html/2608.08514v1) | 2026-08-11 | 独立复现将受控路径聚合收益和特定模型的表征干预与跨域鲁棒性分开；3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM`，[Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) |
| [Vid2WAM](https://arxiv.org/html/2608.08558v1) | 2026-08-11 | 视觉 teacher 和逆动力学只负责离线伪监督，按数据来源隔离动作适配；2 + 2 + 2 = 6 | 标准完成 | 仅报告：伪动作信任边界是局部设计，不认定为实机普适机制 |
| [The Scaffolding Matters More Than the Interface](https://arxiv.org/pdf/2608.08654v1) | 2026-08-11 | 协议对照须绑定实际工具路径、可验证完成与失败成本，框架差异不是协议成本；3 + 2 + 3 = 8 | 深入完成 | 整合：`AGENT-MCP` [Ch83](../../../../books/part-07-agent/83-mcp.md)（已写、独立写后通过） |
| [LibraSpec](https://arxiv.org/html/2608.08721v1) | 2026-08-11 | 并行 draft 已产出后按新增验证成本与预期可接受 token 的边际价值截断；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`INFER-SPECULATIVE-DECODING`，[Ch48](../../../../books/part-05-inference-system/48-speculative-decoding.md) |
| [OmnilingualGAIA2](https://arxiv.org/html/2608.08775v1) | 2026-08-11 | 跨语言执行评价须同时本地化环境、事件标签与裁判，再分离翻译和模型失效；3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM`，[Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) |
| [Pair-ID: What Would Fix This RAG Failure?](https://arxiv.org/html/2608.08944v1) | 2026-08-11 | 固定同一次失败交叉增删证据，反证从单条失败轨迹即可确定修复动作；3 + 2 + 3 = 8 | 深入完成 | 整合：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)（已写、独立写后通过） |
| [Twin Rollouts](https://arxiv.org/html/2608.08982v1) | 2026-08-11 | 同一生成轨迹中共享噪声，以模拟器分叉掩膜评估动作干预的逐样本局部性；2 + 1 + 2 = 5 | 标准完成 | 仅报告：仅形式设计与玩具示例，不证明规模行为 |
| [TrajVal: Beyond Solvability](https://arxiv.org/html/2608.09217v1) | 2026-08-11 | 以短 probe 的学习响应和提升空间共同给训练任务加权，而非只按当前 pass rate；2 + 2 + 2 = 6 | 标准完成 | 仅报告：短 probe 成本与任务 regime 变化下的有效性仍需单独测 |
| [Privileged Likelihood Is Not Automatically Value](https://arxiv.org/html/2608.09263v1) | 2026-08-11 | 特权反馈引起的 likelihood 差值须分验效度、自指反馈与实际梯度行为；3 + 2 + 3 = 8 | 深入完成 | 整合：`TRAIN-GRPO` [Ch33](../../../../books/part-04-training-system/33-grpo.md)（已写、独立写后通过） |
| [UnionSparse](https://arxiv.org/html/2608.09291v1) | 2026-08-11 | W4A4 压缩后稀疏索引占比升高，bitmap 共用与解包代价改变有效计算强度；2 + 2 + 2 = 6 | 标准完成 | 仅报告：指定格式、设备和形状的实现证据 |
| [WorldSimProbe](https://arxiv.org/html/2608.09298v1) | 2026-08-11 | 将 world model rollout 验收拆为动作实现、交互归因与动力学，而非看图像或最终任务分；3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：`MULTIMODAL-WORLD-MODELS`，[Ch25](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md) |
| [JEPA-WAM](https://arxiv.org/html/2608.09381v1) | 2026-08-11 | 共享 predictor 让空间化 current–future latent 监督参与动作策略学习，不在部署解码未来帧；2 + 2 + 2 = 6 | 标准完成 | 仅报告：V-JEPA 空间表征与受测 VLA 的实现路线 |
| [Temporal Misgrounding in RAG](https://arxiv.org/html/2608.09393v1) | 2026-08-11 | 将同文档不同生效版本、正确条目召回和最终答对分别验收；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`AGENT-RAG`，[Ch76](../../../../books/part-07-agent/76-rag.md) |
| [Prefix-Conditioned Diffusion](https://arxiv.org/html/2608.09424v1) | 2026-08-11 | 把干净前缀作为 dLLM 生成契约，在继续预训练中改变注意力、腐蚀与标签而非添加推理模块；3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：`MULTIMODAL-GENERATIVE-PARADIGMS`，[Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md) |
| [Continuous Depth Batching](https://arxiv.org/html/2608.09444v1) | 2026-08-11 | 同权循环模型以 loop-step 而非整个 token forward 调度，拆分固定入口/出口并跨深度 refill；3 + 2 + 3 = 8 | 深入完成 | 整合：`INFER-CONTINUOUS-BATCHING` [Ch46](../../../../books/part-05-inference-system/46-continuous-batching.md)（已写、独立写后通过） |
| [VANE](https://arxiv.org/html/2608.09448v1) | 2026-08-11 | 闭环推理时将候选适配与 live policy 隔离，后续预测损失通过后才原子替换；2 + 2 + 2 = 6 | 标准完成 | 仅报告：模拟多工况中 surrogate 提案，不赋实体执行安全 |
| [Sekai2](https://arxiv.org/html/2608.09449v1) | 2026-08-11 | 为长时世界模型把回访轨迹、相机位姿与语义对齐变成显式数据支持；2 + 1 + 2 = 5 | 标准完成 | 仅报告：数据/标注设计，不把覆盖统计当训练效果 |
| [TIDE: Mismatch Matters](https://arxiv.org/html/2608.09836v1) | 2026-08-11 | OPD 中阻止已采样过量 token 与恢复未采样的 teacher 支持，是不同修正问题；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Qwen 系列数学对照的 particular loss，不替通用 OPD |
| [AMIE (Video): asynchronous agent design](https://arxiv.org/html/2608.09861v1) | 2026-08-11 | 把低延迟对话状态、累计视听观察和慢规划分责，避免前台等待完整推理；2 + 2 + 2 = 6 | 标准完成 | 仅报告：单一领域系统，跨场景时效与仲裁不确定 |
| [Fed-SRC: Private Anytime Selective-Risk Certification](https://arxiv.org/html/2608.07913v1) | 2026-08-11 | 分离隐私下可持续检查的风险有效性、能否出证及可接受份额；严格目标实际可全不触发；2 + 2 + 2 = 6 | 标准完成 | 仅报告：局部失效边界，不能把事件级保证扩大成人群或用户级保证 |
| [EvoTrustRAG](https://arxiv.org/html/2608.07933v1) | 2026-08-11 | 将时间版本共存、可疑内容隔离和未决冲突分别交给生成前证据处置，而非按可信分淘汰一条；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`AGENT-RAG`，[Ch76](../../../../books/part-07-agent/76-rag.md) |
| [Calibration and Truncation Error Propagation](https://arxiv.org/html/2608.08506v1) | 2026-08-11 | 逐层使用已压缩上游更新校准分布，并在重算敏感度后重分配低秩预算；2 + 2 + 2 = 6 | 标准完成 | 仅报告：所测分解栈的两项校正，不声明普适收益 |
| [OpenVisTool](https://arxiv.org/html/2608.08557v1) | 2026-08-11 | 同时筛教师答对与工具结果被控制 probe 实际利用，不让正确演示自动取得监督资格；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`AGENT-TOOL-CALLING`，[Ch78](../../../../books/part-07-agent/78-tool-calling.md) |
| [ForestBench](https://arxiv.org/html/2608.08605v1) | 2026-08-11 | 以多个已验证成功的 DAG 作流程参照，使异构执行轨迹能在同一角色/边合同下比较；2 + 2 + 2 = 6 | 标准完成 | 仅报告：专用流程评估器，参考森林不是可执行权威 |
| [AkasicDB](https://arxiv.org/html/2608.09214v1) | 2026-08-11 | 把近邻搜索作为统一执行计划的可组合迭代算子，使向量、图和关系过滤共享查询语义；2 + 2 + 2 = 6 | 标准完成 | 仅报告：原型的规划与接口证据，未核生产运行 |
| [FSGen](https://arxiv.org/html/2608.09252v1) | 2026-08-11 | 联合枚举算子融合、稀疏映射与布线，用早期功耗估计快速缩小硬件候选空间；2 + 2 + 2 = 6 | 标准完成 | 仅报告：特定工艺工具与估计模型内的设计空间证据 |

## 4. 证据与知识整合

### [Decodable But Not Detachable](https://arxiv.org/html/2608.10214v1)

v1 在 1.5B～7B 的三个模型家族、八个领域上统一比较 probe decodability 与参数遮蔽造成的因果损伤。受试模型里，subject-level 表示虽可高精度解码，却没有形成可独立拆卸的局部参数模块；语言与模态这种 token-level 数据边界则出现更明显的对角因果损伤。它支持在 Ch5 补充“可读出不等于可控制、可迁移或可删除”，并把训练数据粒度写成参数模块性的条件，而不是把结果外推到所有模型或规模。

### [Similarity Gates Approve Reversals](https://arxiv.org/html/2608.10216v1)

作者构造词汇重叠匹配的等价/反转对，显示固定 cosine threshold 可以在保持高字面相似度时批准结论反转；受测 production-style drift gate 在 56 个反转样本上均未拦截。drop-in encoder 与 NLI 替换也没有消除测量失配。该小型人工语料不能证明所有 embedding 监控无效，但足以要求 Ch66 将 release gate 的测量对象写清：语义决策不能由单一相似度代理拥有，至少需要 matched counterfactual 与任务结论检查。

### [Cracks in the Foundation](https://arxiv.org/html/2608.10296v1)

v1 在 26 个 7B 模型上固定数据、tokenizer 与 context-extension recipe，分别改变 normalization、GQA、预训练上下文和 sliding-window 配置。结果表明若干短上下文损失难以暴露的小选择会在扩展时复合成显著差异，且早期延长上下文实验具有预测价值。证据只覆盖作者的架构与训练组合；拟在 Ch22 加入“长上下文 readiness 是联合架构属性”，要求在长序列阶段尽早验证，而不能用短上下文 loss 代替。

### [MemSpec](https://arxiv.org/html/2608.10362v1)

v1 将 predictor 给出的 draft effectiveness 与 runtime 的 resident working set 分开，scheduler 先安排可用 draft，避免 edge device 上频繁换模型抵消接受率收益；证据绑定 Jetson Orin Nano。Ch48 已明确 draft proposal 必须与加载成本、resident state 和 end-to-end throughput 联合判断，已有覆盖。

### [TideRL](https://arxiv.org/html/2608.10402v1)

Agentic rollout 会因工具等待、增长上下文和不同 episode 时长停顿，单看 GPU 占用会奖励错误的调度。TideRL 保存可恢复 rollout state，在 decoupled streaming 与 colocated aggregation 间按 readiness 选择，并把 ranks 移给当前可推进的阶段。作者在文本与多模态 workload 上给出端到端结果，但不能外推到未测试的工具和集群。拟在 Ch36 将 rollout readiness 写成资源所有权信号，以 goodput 而非瞬时利用率闭环，并保留 on-policy/staleness 约束。

### [Continuous Interaction Diffusion](https://arxiv.org/html/2608.10438v1)

正文提出 fact/thought/display 三通道、read-only perceptual binding 与 denoising-overlap runtime，并明确首篇没有实证性能主张。它是有价值的 alternative branch，但当前没有结果证明 typed latent state 能保持工具语义、幂等性或安全边界，因此仅在日报保留，不进入 Books。

### [Dependency-Guided Rollback Repair](https://arxiv.org/html/2608.10502v1)

方法从诊断出的 faulty memory 沿 typed dependency graph 传播 invalidation，保留有独立可信支持的分支，再选择性重放；受控 benchmark 支持 recovery/cost trade-off，不证明开放工具环境的 provenance 完整。Ch77 已承载 derived memory rollback 与 authoritative lineage，已有覆盖。

### [MAP-Graph](https://arxiv.org/html/2608.10509v1)

论文先做 hard permission filter，再用 multiplicative path trust 排序，最后按 action risk gate 决定执行；provenance 不再只是事后审计。Ch77 已有相同机制及 synthetic benchmark 边界，已有覆盖。

### [ImpactHO](https://arxiv.org/html/2608.10545v1)

v1 不把 KV offload 当成“能传多少就传多少”，而是先从各用户的质量—传输曲线找到最低效用锚点，再在 admission 后对剩余带宽做加权分配。其 RULER、Qwen3/Llama 与网络仿真实验依赖 Fast KVzip 的 importance signal，并非生产多租户证据。拟在 Ch56 把部分状态迁移写成 utility-bounded admission：若用户无法达到可用锚点应拒绝或降级，而不是公平地分到无效碎片。

### [MOSAIC](https://arxiv.org/html/2608.10605v1)

v1 把 MoE sparsity、loss scaling、MFU、communication、memory 和 parallel layout 放入一个受校准 cluster constraint 的优化，而不是先求 compute-optimal 模型再交给系统补救。拟在 Ch36 的“算法 shape 决定系统可行域”之后补入 cluster-optimal frontier，同时保留 scaling fit 范围外不可外推的限制。

### [Load Hijack](https://arxiv.org/html/2608.10614v1)

攻击只修改 checkpoint router weights，用私有 trigger 将 token 集中到共址 experts，使目标 GPU 成为 straggler；普通输入仍接近干净 routing。拟在 Ch72 的 model artifact supply-chain 段加入 router-as-scheduler threat，要求签名之外还审计触发 routing distribution、per-device load 与 runtime anomaly。

### [Decomposition-Induced Context-Memory Conflict](https://arxiv.org/html/2608.10627v1)

作者显示，把一个本可由上下文回答的任务拆成中间步骤，会让模型在某一步稳定回退到参数记忆，即使原始来源仍在上下文中；SelfCheck 式重复一致性无法发现这种稳定错误。context-aware decoding 能缓解但增加解析成本，且自然样本率与模型尺度仍有限。拟在 Ch66 将 decomposition 本身视为需要验证的 transformation，要求每个中间 claim 保留 source entailment/provenance，而不能把 self-consistency 当成事实置信度。

### [REDAgentBench](https://arxiv.org/html/2608.10669v1)

v1 从显式 safety constraint 生成攻击，在隔离 service sandbox 执行，并用 service receipt/final-state 验证真实 harmful effect；单一 ASR 会混淆可见性与实际执行。拟在 Ch66 的 Agent evaluation 中加入 exposure→execution→observation→adjudication 分层，最终状态拥有裁决权。

### [Enterprise MCP Authorization Gateway](https://arxiv.org/html/2608.10760v1)

论文把 MCP tool access 的两条轴分开：调用者是 end user 还是 non-user service，以及 credential 由谁持有；据此实现 BYOT、gateway-owned token 与 RFC 8693 delegated OAuth 三类 flow。部署覆盖数十个 MCP servers，但为作者自述，没有受控安全实验。拟在 Ch83 补充 gateway 作为 policy enforcement point 的身份委托 contract：persona、credential ownership、delegation scope、审计和 offboarding 必须显式绑定。

### [MoE Proxy Models](https://arxiv.org/html/2608.10823v1)

作者用结构保持、cluster-based expert pruning 保留 backbone 与 routing，以较小代理复现 Ascend 上的 overflow/divergence；这是故障诊断 surrogate，不是训练质量替代物。拟在 Ch66 的 failure reproduction 中加入“保留触发故障的结构因子”验收，并明确 proxy 一致不证明全模型收敛。

### [SCOUT](https://arxiv.org/html/2608.11034v1)

SCOUT 利用数据并行副本在同一步应呈现相近 progress、timing 与 numerical signature 的不变量做 strict-majority 定位；带外 CPU observer 在训练进程 hang 时仍可采集证据，并在原位环境 replay 可疑 collective 或 checkpoint。公开实现适配多个训练栈，但作者实验不能保证覆盖所有网络与 silent corruption。拟在 Ch67 加入“观察路径必须独立于被观察进程”和“副本等价性先定位、原位 replay 再归因”的演进链。

### [Catastrophic Remembering](https://arxiv.org/html/2608.11095v1)

大规模仓库历史说明 agent instruction 追加容易、删除因 rationale 丢失而昂贵；受控 inversion 实验显示保留注释可压缩冗余，但不证明任意 prompt rewrite 等价。Ch74 已把 rationale、稀有 guard、regression 与 canary 纳入 prompt lifecycle，已有覆盖。

### [Workload-Aware Mixed RL Rollout Scheduling](https://arxiv.org/html/2608.11152v1)

不同 rollout class 共用推理池时，prefix-aware routing 只优化复用，无法约束被长会话和工具空档占住的 KV 容量。v1 将 trainer 的目标 mixture/staleness 与 router 的 admission/placement 分责，并用 footprint×residency 估算 block-time；session admission 因而是一项容量承诺。拟由 Ch56 承载 workload quota、驻留时间和 admission，Ch36 只 handoff 训练侧 mixture 与 freshness contract；结果仍限于作者配置。

### [The Multilingual Quantization Tax](https://arxiv.org/html/2608.09941v1)

v1 在 Gemma 4 / Qwen 3.5 的 2B、4B 模型上，用 NF4 比较八种语言的 classification 任务，显示总体均值会掩盖不同语言与 typology 的非对称退化。论文关于 outlier 与跨语言 routing 的解释仍是机制假说，且没有生成、工具调用或生产延迟证据。拟在 Ch49 的量化验收中增加 language/task slice，结论仅限“release contract 必须逐切片验证”，不写成已证明的内部因果机制。

### [4D-WAM](https://arxiv.org/html/2608.10107v1)

方法用冻结几何 teacher 同时约束预测帧的 feature 与 depth，使视频生成不只追求像素相似，还保持驾驶环境的时空结构。证据只覆盖驾驶数据和作者 world-model pipeline，不能证明几何 teacher 对任意 embodiment 有效。Ch25 已把 action-conditioned transition、持久 4D state 与 observation correction 串成同一责任链，判定已有覆盖。

### [Procedural Fairness in RLHF](https://arxiv.org/html/2608.10126v1)

v1 用 971 个比较、60 个模拟 rater 和 20 个 prompts，将偏好聚合结果与“谁被代表、如何聚合”的过程公平分开。受控模拟不能代表真实社会偏好，也不证明某一 aggregation rule 普遍优越。Ch31 已明确偏好不是单一客观标量，并要求群体 identity、aggregation policy 与冲突保留进入 reward provenance，判定已有覆盖。

### [Reproducing LeWorldModel](https://arxiv.org/html/2608.10145v1)

复现实验在 TwoRoom、18.03M frames 和单 seed 上重建原方法，发现未公开 protocol、配置细节和 artifact 选择会显著改变 success。它不能裁决原模型在更多环境中的能力，却直接证明“论文描述可读”不等于可复现 evaluation contract。拟在 Ch66 的 world-model evaluation 中要求 environment revision、data generation、checkpoint、rollout protocol、seed 与成功判据共同版本化；缺任一项时只可声明局部复现。

### [ECT](https://arxiv.org/html/2608.10209v1)

论文在两个小型合成问题上探索 episode-level credit transfer，证明构造在作者 toy setting 中可以运行，但没有真实 LLM/Agent workload、规模行为或与成熟 estimator 的充分比较。它暂时不足以改变训练系统的稳定设计判断，故仅报告，等待更大规模独立复现或明确 failure regime。

### [FACT](https://arxiv.org/html/2608.10232v1)

v1 先执行 action，再用失败后的 observation 训练 action-conditioned world model；teacher-forcing mask 允许未来/value 头看到真实执行动作，使模型学习“错误动作造成什么后果”，而不是把失败轨迹当噪声丢弃。best-of-N 增加采样成本，证据限于仿真与双臂实机任务。拟在 Ch25 的 imagined rollout 主线补入 failure-conditioned transition，并明确执行动作是环境状态更新的权威输入。

### [SINKFLEX-RL](https://arxiv.org/html/2608.10357v1)

正文组合 activation checkpoint、offload 等既有模块，Tau2 retail 只给出初步单次运行和峰值显存；缺少逐组件消融、吞吐、延迟与训练质量的闭环。它能作为实现线索，但尚未形成超出现有训练内存路线的稳定机制，因此仅报告，不以组件拼装产生 Books 增量。

### [UniF-MoE](https://arxiv.org/html/2608.10392v1)

方法先让所有 token 经过共享变换，再只把 residual 路由给 experts；这把“公共能力全部复制到每个 expert”的旧方案改成 shared-first / specialize-after。GLUE 与 DomainBed 结果只支持小规模表示任务，不能外推到大模型训练吞吐或通信。拟在 Ch21 将它作为 shared/specialized capacity 的 alternative branch，保留新增共享瓶颈和 residual routing collapse 风险。

### [DURA](https://arxiv.org/html/2608.10393v1)

v1 只观察 VLA action output，用 diffusion latent patch 迭代提出扰动；在 OpenVLA、π0-FAST、LIBERO 和有限 Franka 实验中，需要每次更新 128～2,048 次 queries。证据说明黑盒 action feedback 也能形成物理攻击面，但不证明开放世界通用性。拟在 Ch72 把 VLA threat model 从视觉输入扩展到 action-output feedback loop，并绑定 query budget、safety controller 与实机 effect receipt。

### [A Reward-SNR Floor for RL](https://arxiv.org/html/2608.10441v1)

论文构造与真实 reward 一阶/二阶矩匹配的 noise placebo：如果 learner 无法稳定优于 placebo，reward signal 尚未越过可学习检测底线。三项公开推荐数据集只支持必要条件诊断，这不是 policy regret bound 或充分成功证明。拟在 Ch66 加入 design-time reward regime gate，先证明 signal 超越匹配噪声，再比较 optimizer 或扩大训练。

### [SALT](https://arxiv.org/html/2608.10484v1)

SALT 用冻结 VLM 从 action token 重建语言指令，迫使 action representation 保留可读的任务语义；证据来自 0.5B 模型、BridgeV2 的 17 个 verbs 与 SimplerEnv，并不证明语言可读性因果带来控制鲁棒性。拟在 Ch26 的 action representation 中加入语义对齐作为 experimental auxiliary objective，同时保留 control-frequency、low-level safety 与真实闭环验收。

### [Certify or Refuse](https://arxiv.org/html/2608.10893v1)

正文在预注册、exact shift 与 bounded-density-ratio 假设下给出 selective-risk certificate；SQuAD 到 NewsQA 的单个示例最终选择拒绝，而非证明更高任务能力。Ch66 已承载 shift-aware coverage/risk、拒绝输出和假设公开的机制，判定已有覆盖；该理论细节作为证据边界，不重复扩写正文。

### [ReRound](https://arxiv.org/html/2608.11045v1)

v1 用离线 diffusion 模型重建权重分布，指导 midpoint rounding，并按谱性质选择适用层；部署后仍是普通量化权重，不改变 runtime。证据只覆盖较小 LLM，训练 diffusion 的离线成本、跨模型迁移和端到端 serving 均未充分评估。拟在 Ch49 将它作为 activation/text calibration 之外的 weight-reconstruction 分支，并要求离线成本、层选择、质量回归与相同 runtime format 一起验收。

### [VIScore](https://arxiv.org/html/2608.11174v1)

VIScore 将 world model 分为 veracity、对 downstream policy 的 influence 与不夸大无效改进的 sobriety，避免生成视频的视觉质量代替控制价值；受测模型/任务的 Spearman 相关达到作者报告水平，但相关性不是因果保证。拟在 Ch25 的 evaluation contract 中分别验收 prediction fidelity、policy sensitivity 与 calibrated abstention，防止单一视频指标成为发布 authority。

### [Commitment Before Realization](https://arxiv.org/html/2608.08082v1)

v1 §3.3、§5.2–5.4、§6：同一部分输出续以完整 CFG 或 base 对照，找到后续约束成功率损失低于容差的时点。13 个受测子任务在预定边界内支持“可提前退出”这一局部事实。它不是承诺已不可逆：过强 guidance 在部分提示反而有害；更宽并行仍可能损伤流畅性；低成本 gate 跨任务族预测失败，不能据此省掉后续校验或换用通用阈值。

### [LatticeMind](https://arxiv.org/html/2608.08236v1)

v1 §3.2、§4.1–4.4：存储胜出、争议和替代状态，先查循环依赖等机械错误，再由模型解释剩余冲突。抹掉来源角色标签的 ConflictBank 对照及关掉两组件的消融支持该受控构造，真实任务多样性和普通规划收益不稳定。Ch77 已让争议写入、可信证据和行动权限分责；此单一模型结果不替代其仲裁边界。

### [SAGE](https://arxiv.org/html/2608.08237v1)

v1 §III-B 定义 compliance 为请求端到端延迟不超过 5 秒的比例；§IV-C 用离线扫不同 k 的质量、延迟、成本标签训练轻量选择器。§VI Table I 的静态两行分别给 3.2 秒 P95 与 85% 达标、4.8 秒 P95 与 45% 达标，若与 §III-B 同样本、同口径，两组均不可能。因此不采用 SLO、成本或优越性比较；需澄清分母、测量窗口和逐请求延迟。

### [Stress-Testing RPC and LCF](https://arxiv.org/html/2608.08514v1)

v1 §4、§5.1–5.4 与 Limitations：重用原作者推理路径复现 RPC 结果，但对四个新领域没有稳定胜过自一致性，BIRD 小样本正增益放大样本后反转。LCF 的探针可分性不能保证跨模型有利干预；若干模型退步。已有 Ch66 的同预算、独立干预、切片反退和迁移验收容纳结论；小样本的非显著不证明零效应。

### [Vid2WAM](https://arxiv.org/html/2608.08558v1)

v1 Method、Experimental Setup、Ablation Studies、Inference Latency Analysis（Table 5–6）：真实示范固定，视频 teacher 从额外起始态生成预测，逆动力学恢复伪动作；共享策略加真/伪两套残差 adapter。LIBERO 低数据下混合无 adapter、拆分动作主干及不同监督的对照支持适配取舍。RTX 4090 的动作 chunk 延迟不计冷启和离线生成，不表示伪动作真实或全系统成本更低。

### [The Scaffolding Matters More Than the Interface](https://arxiv.org/pdf/2608.08654v1)

v1 PDF §2、§4、§7–8：一项固定软件任务，七种 scaffold、五个模型，以仓库最终状态判完成；严格配对比值既低于 1 也高于 1，接口指派不等于实际调用。重复仅覆盖本地模型配置，典型同配置波动约 1.5 倍；同成功频率也可有不等失败成本。已在 Ch83“协议比较必须拆开五类契约”下区分协议迁移验收与 host 运行账本；未写成通用协议排名。

### [LibraSpec](https://arxiv.org/html/2608.08721v1)

v1 §3.2–3.4、§4.1–4.3：区分已付 draft 成本与随验证宽度增加的延迟，按校准后的置信和验证代价选择前缀；FastdLLM、DFlash、DDTree 受测结果不把更多接受 token 等同吞吐。Ch48 已要求每次目标验证的增量成本、接受长度和 serving budget 联算。理论条件下的全局最优不扩到任意置信误差、并发和动态 batch。

### [OmnilingualGAIA2](https://arxiv.org/html/2608.08775v1)

v1 §3、§5.2、§5.4、§6.2：匹配场景翻译任务、环境和 oracle，将文本裁判控制与工具选择/状态失败分开，分层复查显示多数抽样差来自模型，但翻译、裁判与超时仍有贡献。结论限作者七个 Agent、十种目标语言及其分层抽样。Ch66 已要求按人群/语言和 evaluator 版本切片，再区分结果与归因。v2 当日 UTC 提交不能当作同一北京时间公开；本项仅核 v1。

### [Pair-ID: What Would Fix This RAG Failure?](https://arxiv.org/html/2608.08944v1)

v1 §2.1、§3.1–3.4、§4 与 §6：保持 query/retrieval/reader 不变，交叉补实证与删已知非支持材料，独立 sham 样本的长度/位置匹配仍留语义效应。固定哈希抽取的 1,190 个可再生失败中支持补回与移除干扰均可能修复；观察侧的完整响应向量准确率 0.637，低于多数向量基线 0.646，多个 reader 的个体响应有差异。只支持离线 matched intervention，不证明信息论不可识别、读者无关分类或未经验证的在线修复器。 已补 Ch66“RAG 端到端评估必须保留阶段级归因”，不与推理期修复器混写。

### [Twin Rollouts](https://arxiv.org/html/2608.08982v1)

v1 §2–3 Fig. 1、§5：从同一个前缀分叉，只换动作，模型重用已知外生噪声，模拟器分叉提供受影响区域；因此可将掩膜外漂移与独立采样随机性区分。新增是 per-sample 检验构造，不是共享扰动原则本身；全幅视角变化可使掩膜外无定义，尚无大规模交互视频或后训练收益，Ch25 不新增。

### [TrajVal: Beyond Solvability](https://arxiv.org/html/2608.09217v1)

v1 §3.2、§4.1–4.2、§5.1、§5.3–5.4：固定 RL 条件短跑两端估计同任务进步，并在初始得分相近的分桶中观察学习响应差异。分数消融显示只看端点或差分会损失部分收益；论文限 8B 以内文本数学/逻辑和二值奖励，不保证跨策略、跨预算或开放式判分迁移。

### [Privileged Likelihood Is Not Automatically Value](https://arxiv.org/html/2608.09263v1)

v1 §3.1–3.5、§4.3–4.6、§5.1–5.3：同一 rollout 同时生成 token 和它自己的反馈上下文，改变的是比较对象；改用同题另一 rollout 可移除这条直接依赖，不自动获得 token value。AIME 2025、gpt-oss-20b 的已实现分数 AUC≈0.505，配对试验的五种 token-score 目标均落后 outcome-only。已在 Ch33 特权评分段补三项验收与独立结果监督。配对使用共同 checkpoint 的单 seed，不把局部反证扩大为 OPD 无效。

### [UnionSparse](https://arxiv.org/html/2608.09291v1)

v1 §III、§V、§VII：payload 缩小而索引流量不等比缩小，以 bitmap 在若干低比特子区域摊销、解包与 fragment 拼装协同。形状、稀疏率、量化、设备相同的 kernel 消融和 Jetson AGX Orin 64GB 上的 W4A4 OPT-13B/50% 稀疏整模试验支持此局部路径，不证明任意设备、稀疏形态和量化准确率。

### [WorldSimProbe](https://arxiv.org/html/2608.09298v1)

v1 §3–5：控制供给动作及场景，单独测真实 agent 运动与环境响应；no-contact 对照揭示外观相似却错误生成交互。六个模型在三套模拟环境中各切片表现不同，同一架构不决定排名，验收探针不授真实控制或安全保证。Ch25 已区分条件 action、可读出 transition 和真实交互反馈，不另建评价 owner。

### [JEPA-WAM](https://arxiv.org/html/2608.09381v1)

v1 §3.1–3.4、§4.3–4.4：用冻结 V-JEPA 同时编码当前和未来以提供训练目标，预测与动作共享主干；推理卸掉训练目标支路。future-only 和中间层监督的消融方向不同支持受限耦合，仿真及有限实机由任务、起始状态、机器人与视觉分布限定，不证明所学表示等价可控物理状态。

### [Temporal Misgrounding in RAG](https://arxiv.org/html/2608.09393v1)

v1 §3.1、§5–7：gold 条目 ID 不变时比较现行快照和问题日期的生效版本，再用端到端非 oracle 组区分召回与版本选择。证据仅为作者特意选的 209 个模型困难题，原文分数不外推到自然流量、时间缺省询问或其他领域。Ch76 已要求硬时间谓词及原时间/版本来源、目标知识回读。

### [Prefix-Conditioned Diffusion](https://arxiv.org/html/2608.09424v1)

v1 §3.2–3.5、§4.1/4.4、Limitations：同样本前部因果 AR loss，后部保持无移位的同位去噪，训练边界抽样，推理不换引擎。同家族初始化、数据、预算和评测受控；Qwen1.7B 的跨样本混合也有接近收益，不能将两者小差异当统计定论。证据只到续训和受试 no-shift 模式，多数大规模配置单跑，不证明从头训练通用优胜。 Ch24 的[训练分工](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#L2217)已承载 clean causal 前缀与 noisy 续段分工；[同位置监督](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#L2834)也已有对照。本文的边界抽样及 no-shift 续训是同一机制的局部验证，不另加正文。

### [Continuous Depth Batching](https://arxiv.org/html/2608.09444v1)

v1 §4.1–4.3、§6–7：共享循环权重使不同循环深度 token 同批；入口、核心、出口分别排队，提前一轮做退出。共享 KV 覆盖与复制 last-exited 状态并不等价。单 H100 80GB、Ouro 1.4B/Huginn 3.5B、Alpaca/ShareGPT 用同代码、内核、admission、输出长度与复用 exit 轨迹测 refill 与不 refill；重边界阶段或低载时补位不总有利。相对全深度 CB 的性能结果不证明等输出质量、通用 SLO 或上游引擎当前支持。 已补 Ch46“合批资格还取决于计算深度与状态效果”。

### [VANE](https://arxiv.org/html/2608.09448v1)

v1 §3.4、§4.2.2–4.2.3：shadow update 用事后视觉对比做局部/全局验收，未通过不提交；作者用等输入/噪声比较旧、新 prompts，分开切换条件与表征。WidowX 表现的局部增益在 Google Robot 和单任务不一致；预测损失下降不认证物理效果、临床或其它生产环境安全。

### [Sekai2](https://arxiv.org/html/2608.09449v1)

v1 §3.2、§3.4–3.6、§4.2、§5.4：非直线全景、自回访序列可与估计相机路径及层级语义条件共同使用。片段覆盖、交叉管线时窗检验与视觉统计支持所给数据的性质；不证明真实时间标定无误或闭环持久状态从这个 corpus 就能学成。

### [TIDE: Mismatch Matters](https://arxiv.org/html/2608.09836v1)

v1 §2.2–2.3、§3.1–3.3、§4.1/4.3：对 excess 做有界 Hellinger 修正；对未采样 deficit 另引入教师 top-k 概率质量。只做 mismatch 选择虽可能改善准确，却增加输出长度；按不同方向修正才形成本文局部取舍。不能把数学基准与两组有限的 teacher–student 配对外推到开放 Agent，top-k 截断也不补全 teacher 分布。

### [AMIE (Video): asynchronous agent design](https://arxiv.org/html/2608.09861v1)

v1 §2.1、架构消融与 [Google 正式发布](https://research.google/blog/advancing-amie-towards-expert-level-audio-visual-clinical-consultations/)：Talker 取后台最新已产状态而不等待全推理；Perception 累积观察，Planner 持续改目标和摘要。作者组件与端到端对照仅支持受测模拟会话，不把联合改变环境/模态的对照当同预算内部归因，亦不采用临床推断或实时性承诺。正文与官方介绍为同一技术家族，不重复计数。

### [Fed-SRC: Private Anytime Selective-Risk Certification](https://arxiv.org/html/2608.07913v1)

v1 §3.2、§4.1–4.3、§6–7 与 Limitations：客户只交固定分箱的加噪统计，服务端分别界定风险与接受份额，在已预注册阈值族与可预测招募下允许随时检查；目标混合总体须先声明。HaluEval / RAGTruth 的受控比较中，主要风险目标 0.10 未出证；RAGTruth 次级 0.20 仍不出证。未出证不是错误风险已超标，“无观测越界”不等实际场景有执行力；重复的人或来源槽位不继承单事件的隐私保证，启发式对照也未证统计有效。

### [EvoTrustRAG](https://arxiv.org/html/2608.07933v1)

v1 摘要、§5.1 的分轨设计、§5.2 归因和 Limitations：以带来源片段的图保留日期支持和冲突；可解释为时间演化时保留两版，无法归因时显式保留分歧。原基准冲突上下文的答题与构造型诊断是两组不同人群；同序同证据支持有界比较，但诊断构造可能留线索，不能从结果恢复真实来源史，而且处理有覆盖与延迟代价。Ch76 的时间条件、来源保留与冲突可见/Unknown 已负责这一决策边界；不采用任何攻击实施或效能结论。

### [Calibration and Truncation Error Propagation](https://arxiv.org/html/2608.08506v1)

v1 §3.1–3.2、§4.1、§4.3–4.5 与 §6：在 UniQL 上逐层压缩并回放下游激活以缓解推理期分布失配，外层再调 rank。Llama / Qwen、BF16、48GB RTX 6000 Ada 的同栈比较中单项校正因家族变化；单卡 Blackwell 的 Qwen2.5-32B 结果中只做校准未解释收益，小模型三次种子补验不等全规模稳定。校准样本、再分解和端到端质量/时延需另计，不从局部压参推出线上加速。

### [OpenVisTool](https://arxiv.org/html/2608.08557v1)

v1 §3.2、§3.4、§4.2/4.5–4.6：同 probe 比较无工具与提供操作和观察的重答，遮掉 teacher 解法和最终答案；交叉两种过滤比单用一种效果更好。这个实验证据仅覆盖其 probe、视觉任务和配对方式，动作壳与真实结果并未完全拆开，且 VisualSearch 单域迁移到 Web2HTML 反退。Ch78 已要求分别核无工具、只留调用壳、真实返回，本文是训练数据筛选的受限实例而非逐样本因果证明。

### [ForestBench](https://arxiv.org/html/2608.08605v1)

v1 §3.1–3.3、§4.3、§5.3–5.4：原生轨迹映射为动作与信息流 DAG；同题多条通过结果验证的参考图避免唯一正确过程假设。按构造方式与图扰动对照，结构项对重接边等敏感，但重复内容需要另计，参考图生成多以已知答案为条件，无答案对照只做了 30 题子集。相似度和低打分时间不拥有正确性、因果协作质量或参考覆盖权，离线制备参考的费用不忽略。

### [AkasicDB](https://arxiv.org/html/2608.09214v1)

v1 §3.2–3.3、§4.3、§5：在 Chimera 的 Traversal-Join 执行框架接入可逐条产生候选的原生 ANN 算子，最终排序与 top-k 在上游，三类存储共享事务管理器。四个 UltraDomain 派生库和日期过滤选取率展示分开记录检索与生成；与固定检索顺序或插件方案的差别混有计划能力及系统实现，不能单归原生索引、证明普适全局最优或任何延迟 SLO。

### [FSGen](https://arxiv.org/html/2608.09252v1)

v1 §3–4、§6、§7.1–7.5：同一个映射表示压入融合循环、tile 和若干稀疏策略；用周期模拟器统计原语状态和切换，再由综合后的原语数据估功耗。TSMC 40nm、指定模型/序列长度的近似 Pareto 差额还同时改变可达设计空间；模拟与综合验证不等流片、热/面积收敛或部署吞吐，比较数字不进入 Books。

## 5. 缺口与下一步

- **终态保留项：** Hunyuan [From LR to ELR](https://hunyuan.tencent.com/research) 与上一日报是同一去重材料请求；当前公开记录不足以确定真实 owner 日，因此不支持正面证据、Books 写回或本窗无遗漏断言。**定点重开条件：** 取得带时区的首次公开记录、事件时网页存档或官方说明；届时只重开真实 owner Daily，不在本日报重复计分。

除该外部日期身份缺口外，以上原滚动窗口的候选、证据与 Books 写回维持原验收状态。

- **补窗外部保留项：** [SAGE](https://arxiv.org/html/2608.08237v1#S6.SS1) 需要 Table I 同一请求人口和统计定义、逐请求延迟或作者正式纠正后才定点重开，不用于正面证据或 Books。[Hunyuan Research](https://hunyuan.tencent.com/research) 的动态目录保留原平台停止，不走替代路径；同一 ELR 日期请求不重发。只在已有合法、带来源时间的 08-11 原始目录切片/官方公开日期证据可用时复核受影响项；缺段不支持无遗漏断言。其他目录限制见 §2，不当零命中。
- **公开日期待核：** [PACE v1](https://arxiv.org/abs/2608.07631v1) 的最早可能公告与 DOI 登记上界跨 08-10/11，第三方日期不足以闭合；仅保留播放边界相关线索。不入候选或 Books，取得官方日公告或可核首次公开后只重开真实归属日。
- **同一跨日边界的另两条：** [FlowScout v1](https://arxiv.org/abs/2608.10039v1) 与 [UserToolBench v1](https://arxiv.org/abs/2608.10042v1) 的最早公告界为 08-11，登记上界为 08-12（北京时间）。可定位确切 ID/v1 的官方公告或首次公开记录才可重开真实归属日；未定日期不计候选或 Books。

- **定点重开条件：** 按各项列出的同人口原始延迟、官方公告或有日期的原目录切片再只核对应材料。终态保留项不用于正面证据、Books 或无遗漏断言。无尚可执行的当窗普通待办。

## 6. 复核

复核者：`/root`（补窗独立复核，非作者）

结论：通过

保留原小时窗、32 条原候选和原证据块，检查补窗实际执行的 14 个来源义务、有界主题查询和缺段。重放 Agent 与 Systems 的两条现有查询（分别为 37、13 条返回），只定点加审八个高信号边界，确认七项标准审阅准入、一项无新检索合约排除。核对新增 29 行与精确 v1 日期、机制证据和处置；七项后补和两条跨界线索另核 DOI 原字段。没有重扫已验邻日报或把全部查询结果当候选。SAGE 的两对 P95/达标率数值不相容，继续隔离；AMIE 的厂商正文与 v1 只计一个家族。

Ch83、Ch66、Ch33、Ch46 的实际章节、相邻衔接及来源标记独立读回通过；不把同框架工具对照一般化为协议排名，不把 RAG 局部诊断当线上修复，不把特权评分读作已证信用，也不把循环补位的受限重放当等质量证据。PCD 归已有覆盖，未重复写 Ch24。V3、引用与限定差异检查通过；详见[独立终审](../_sources/daily-20260812/SUPPLEMENT_20261121.md#独立终审)。

以下为冻结原窗的独立复核结论。

复核者：独立 fresh-context reviewer（2026-09-08）

结论：通过

独立复核重开 516 个官方公告身份中的高信号题摘范围，确认原稿存在 14 个 false negative，将候选分母由 18 修正为 32；抽查原 18 项未发现需要移出分母的 false positive。32 项均核对 exact-v1 HTML 与 withdrawn 页面状态；3 项新增材料由现有具体命题承载，9 项形成新的长期机制提案，2 项因证据不足降为仅报告。写后逐项检查 22 个 source-family marker、canonical owner、相邻段落和 Review notes 边界，确认采用命题均已进入机制正文；仅对 SALT 的措辞做语义收紧。Coverage、Candidate、Evidence、Books 与独立复核 Gate 均已闭合。Cross-model skipped: 本轮为父任务分派的非交互独立复核。
