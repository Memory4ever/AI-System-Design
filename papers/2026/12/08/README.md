# Daily Research — 2026-12-08

**规范：** V3
**窗口：** 2026-12-07 ～ 2026-12-07
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-08T09:37:23+08:00

## 1. 结论

本报覆盖北京时间 12 月 7 日。分主题筛选并跨来源去重后，保留 101 个材料家族：58 项标准审阅，43 项深入审阅（含 18 项不重复打分的修订、纠错或组件披露）。8 项写入 8 章，6 项已有覆盖，87 项仅报告。最有用的变化是：进程组能启动不等遵守计划 rank 映射；前缀共享图不能替代并发准入轨迹；同一 Agent 在真实停点留下可接手补丁，不等按时交付。另根据官方撤回修正 11 月 24 日日报和 Ch45 的旧采用链，其他候选日期未移动。无法确认的目录和首公开材料单列于 §5。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/research/)及 [RSS](https://openai.com/news/rss.xml)前 14 项，12-05 UTC 至 12-01 UTC；[API changelog](https://developers.openai.com/api/docs/changelog) 12-06→12-04；[Codex tags](https://api.github.com/repos/openai/codex/releases?per_page=20) 页首跨 12-08T01:13Z 至 12-05T17:07Z，核 Java SDK 固定发行时间。 | 已检查 | Codex 窗内 0.176.0-alpha.27–35 的发行正文仅通用存档，同系列 alpha 不作为稳定版或独立系统证据。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research) 12-07 工作论文→12-04；[News](https://www.anthropic.com/news)可见卡；[Claude Code API](https://api.github.com/repos/anthropics/claude-code/releases?per_page=16) 跨 12-07T21:23Z → 12-04T19:25Z。 | 已检查 | v2.1.339 实际归北京时间 12-08；12-07 的工作论文与早期观察为同一家族的不同公开事件。 |
| SRC-GOOGLE-AI | [DeepMind News](https://deepmind.google/blog/)、[Publications](https://deepmind.google/research/publications/)、[Google Research Dec](https://research.google/blog/2026/12/)及[AI Studio 更新](https://aistudio.google.com/docs/changelog)至 12-04→12-02。 | 受阻 | [Google Pubs](https://research.google/pubs/)不能枚举完整日切片；只取已具名、可核日期的模型主线条目；不恢复既有具名暂停项。 |
| SRC-META-AI | [Meta Research](https://research.meta.ai/)最新有日期项目 11-09→11-06→10 月；[旧 FAIR 入口](https://ai.meta.com/research/publications/)未能取得当日完整归档。 | 受阻 | 可见入口无核实当日候选；不能用新闻替代 FAIR 论文目录。 |
| SRC-QWEN | [早期博客](https://qwenlm.github.io/)、[Research](https://qwen.ai/research)及[官方模型更新](https://docs.qwencloud.com/changelog/models)；精确 [Qwen Code API 发行](https://api.github.com/repos/QwenLM/qwen-code/releases?per_page=16) 至 12-02 UTC。 | 受阻 | 动态研究列表未证完整日序。Qwen Code 只做具名候选的工程补检，不代替模型目录；v0.29.6 归北京 12-08。 |
| SRC-DEEPSEEK | [News/Research](https://deepseek.com/en/news/)新闻 09-10、论文 06-24；[API](https://api-docs.deepseek.com/updates/) 11-13→10-17；[Harness GitHub](https://api.github.com/repos/deepseek-ai/deepseek-harness/releases?per_page=16) 上沿 alpha.4 12-05，npm 对照无本窗。 | 已检查 | alpha.4 仍属于 12-05，不以新版抓取时间重新评分。 |
| SRC-MOONSHOT | [平台 Blog](https://platform.kimi.com/blog)、[Research](https://www.kimi.com/en/blog/) 10-24→07-16；[Kimi Code API](https://api.github.com/repos/MoonshotAI/kimi-code/releases?per_page=16) 前 16 项到 12-03 UTC。 | 已检查 | 窗内 5 个 GitHub 交付事件，稳定 CLI 2.9.1/桌面 1.6.1、重复 SHA 的 canary 与另一个 canary 分账；原日已见机制不计新研究。 |
| SRC-TENCENT-HUNYUAN | 遵照[既有暂停](../_sources/daily-20261204/DISCOVERY.md)，未查询此源及替代入口。 | 受阻 | 不计为零，解除暂停后才恢复对应日。 |
| SRC-ZAI | [Research「全部」](https://www.zhipuai.cn/zh/research) 11-22→08-26；[模型更新](https://docs.z.ai/release-notes/new-released) 上沿 08-26；[ZCode](https://api.github.com/repos/zai-org/ZCode/releases?per_page=16)官方 5 发行 11-23→09-24。 | 已检查 | 可见编年无本窗新技术原件，不将第三方部署当模型重发。 |
| SRC-BYTEDANCE-SEED | [官方论文](https://seed.bytedance.com/en/public_papers)与站点 [API 分页](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2026&page_token=0&count=20&order_desc=true)，US 论文 19 条 11-14→09-28；`article_type=2` US/CN 技术博客首批 15/13 条，上沿 11-30；[VeOmni](https://api.github.com/repos/ByteDance-Seed/VeOmni/releases?per_page=16) 至 11-26。 | 已检查 | 页首已早于窗口；CN 论文接口空置不作完整覆盖旁证，市场活跃度不是模型原始发布日期。 |
| SRC-BAIDU-ERNIE | [技术博客](https://ernie.baidu.com/blog/zh/)从 11-11 Flash Preview→11-05 Flash Base；[官方 release](https://api.github.com/repos/PaddlePaddle/ERNIE/releases?per_page=16)仅列 2025-06-30。 | 已检查 | 可见时序无本窗原文。 |
| SRC-XIAOMI-MIMO | [主页 Paper/Blog](https://mimo.xiaomi.com/) 6 月→1 月的可见日期卡与 [MiMo-Code](https://api.github.com/repos/XiaomiMiMo/MiMo-Code/releases?per_page=16) 11-27→09-23。 | 受阻 | 可见日期无本窗更新；无日期条目不能证明当日研究目录完整。 |
| SRC-MINIMAX | [Research](https://www.minimax.io/blog) 与 [可访问的中文博客](https://www.minimax.cn/blog) 可见 12-05 FLE→12-04 M4/Forge；[工程研究](https://agent.minimax.io/docs/techblog) 11-05→10-29，核 [CLI npm](https://registry.npmjs.org/@minimax-ai%2fcode) 和 GitHub 两路线。 | 已检查 | 登记的 [minimaxi.com 入口](https://www.minimaxi.com/blog) 本次网页工具不可读；用可访问的机构博客和固定工件核已见事件。v0.8.5 的 npm 工件落 12-07，GitHub 打包戳落 12-08；不以渠道不同重复首发。 |
| SRC-ARXIV | [官方公告](https://info.arxiv.org/help/availability.html#announcement-schedule)与 Monday, 7 December 各主题公告分别核 New、Cross 和 Replacement；抓取止点、计数与代表排除分见[模型切片](../_sources/daily-20261208/ARXIV_MODELS.md)及[系统切片](../_sources/daily-20261208/ARXIV_SYSTEMS.md)。 | 已检查 | 按主题使用题摘和具名补检；不把各页合计当唯一论文数，不使用 Catchup，不承诺学科召回。首公开争议隔离于 §5。 |
| SRC-OPENREVIEW | 定点核 [NeurIPS 日程](https://neurips.cc/Conferences/2026/Dates)、[Proceedings](https://proceedings.neurips.cc/) 与作者指向的会前材料；核 [Agents in the Wild 的论文公开公告](https://agentwild-workshop.github.io/neurips2026/#news)。 | 受阻 | 2026 proceedings 尚未提供可读当年卷；具名 venue API 403。只列日级边界，不把会期、录用目录或教程当作正文首次公开。 |

本日不扫描每周来源。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [OpenAI Java SDK v5.0.0](https://github.com/openai/openai-java/releases/tag/v5.0.0) | 2026-12-07 | 必填字段的访问器从隐式异常转为显式选择 Optional 或 OrThrow；2+2+1=5 | 深入完成 | 仅报告：已发布的源代码兼容变更，不改变服务端协议原理。 |
| [Coding Agents in the Social Sciences](https://www.anthropic.com/research/working-papers/2026-03) | 2026-12-07 | 同家族重要修订，首次报告随机提供接入与后续结果的对照；不重复评分。 | 深入完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66 评价系统](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#从可观测结果到可发布结论还需要识别与证明边界)。 |
| [Qwen Code v0.29.5-nightly.20261206.ca374af9](https://github.com/QwenLM/qwen-code/releases/tag/v0.29.5-nightly.20261206.ca374af9) | 2026-12-07 | 按 session 限制 prompt 并发，并避免前台父子共用同一饱和名额造成容量循环；2+2+2=6 | 深入完成 | 整合：`AGENT-WORKFLOW` [Ch81 Resource Lease](../../../../books/part-07-agent/81-workflow.md#resource-lease-不能隐藏在-agent-的控制流里)。 |
| [Kimi Code 2.9.1](https://github.com/MoonshotAI/kimi-code/releases/tag/%40moonshot-ai/kimi-code%402.9.1) | 2026-12-07 | 工具注册入口补齐缺根类型的模型侧 schema，而不是改变实际执行对象；2+2+2=6 | 深入完成 | 仅报告：版本兼容失败场景，不增设通用 schema 规则。 |
| [MiniMax Code 0.8.5](https://unpkg.com/@minimax-ai/code@0.8.5/CHANGELOG.md) | 2026-12-07 | ACP 旁支从父会话已提交边界派生，分别控制交互、状态和结果合并；2+2+2=6 | 标准完成 | 仅报告：是已有旁支隔离设计的一种权限与交互组合。 |
| [DOLA: Latent Action Representation Learning from Delta Observations](https://arxiv.org/abs/2612.06391v1) | 2026-12-07 | 固定观察跨度时比较原始帧与变化帧的潜在动作，而不是只报总胜率；2+2+2=6 | 深入完成 | 仅报告：Ch26 已有动作 grounding 约束，本次新对照保留本报。 |
| [When Continuous Latent Reasoning Fails: A Controlled Study of Representation Collapse](https://arxiv.org/abs/2612.06444v1) | 2026-12-07 | 将潜在槽未被读取和被写入错误信息分开；2+1+2=5 | 标准完成 | 仅报告：同课程占位、去除尾槽和用 gold 换自生成内容是不同干预；对照仅固定模型、课程和载荷，不推出连续潜在推理一般失效。 |
| [What Does Cross-Source On-Policy Distillation Transfer?](https://arxiv.org/pdf/2612.06556v1) | 2026-12-07 | 同师生与冷启动时，区分蒸馏源迁移的能力与行为；2+1+2=5 | 标准完成 | 仅报告：§3–5 固定 recipe 改 prompt 来源，域得分与误继承行为可反向；未隔离所有 prompt/token 预算及 baseline 差异，不定一般配方。 |
| [Coordination or Conditioning? What Parallel Decoding Loses in Diffusion Language Models](https://arxiv.org/abs/2612.06600v1) | 2026-12-07 | 用同模型同位置顺序参照拆分联合依赖与陈旧边际；3+2+2=7 | 深入完成 | 整合：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24 分解误差](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#同样的步数仍有学习误差与因式化误差两本账)。 |
| [Autoregressive-to-Block-Diffusion Transfer Needs Its Anchor](https://arxiv.org/abs/2612.07364v1) | 2026-12-07 | 允许读到旧锚位不等于转移后仍由同样的几何产生锚表示；2+2+2=6 | 标准完成 | 仅报告：§2–3 冻权重和改第一块的单行可见几何，覆盖迁移时的具体失败；更大模型预算有反侧，保留为同类迁移的对照。 |
| [Separating Rate from Signal in Per-Token Masking Schedules in Diffusion Language Models](https://arxiv.org/abs/2612.07723v1) | 2026-12-07 | 分开掩码总 rate、权重散布和具体赋给哪个位置；2+1+2=5 | 标准完成 | 仅报告：§3–6 常数、同分布置换和均值匹配分别作为对照；单一小模型及文本混合数据不授权 token mask 规则。 |
| [Distillation Without Completion: Decoupling On-Policy Distillation from Full Vocabularies and Full Rollouts](https://arxiv.org/abs/2612.07748v1) | 2026-12-07 | causal teacher 标签按窗口交付，但学生权重换代前后的状态不能混作一条新鲜轨迹；2+2+2=6 | 标准完成 | 仅报告：Ch31 已有异步 version/freshness 合同，本次留作成本与权重边界对照。 |
| [VISTA: Efficient Multi-Teacher On-Policy Distillation for Large Language Models via Routing-Preserving Importance Sampling](https://arxiv.org/abs/2612.07534v1) | 2026-12-07 | 保留主教师监督，用抽样估算辅助教师残差，而非换蒸馏目标；2+2+2=6 | 标准完成 | 仅报告：§3–6 的无偏只属于正支撑、固定 target 的该次梯度；少 query 仍比硬路由工作点更慢，方法证据不作为完整训练收益。 |
| [MiniMax Sparse Attention 2: Hardware-Efficient Long-Context Modeling at Frontier Scale](https://arxiv.org/abs/2612.07395v1) | 2026-12-07 | 重要修订（组件披露）：排序的 16-token 块与主 attention 的实际执行粒度分账；不重复评分。 | 深入完成 | 整合：`MODEL-LONG-CONTEXT` [Ch22 可训练选择器](../../../../books/part-02-model/22-long-context.md#从固定访问图到可训练选择器同时约束语义与硬件)。 |
| [Critical Batch Size for LLM Policy Optimization](https://arxiv.org/html/2612.07110v1) | 2026-12-07 | 同样总 rollout 预算，增加不同 prompt 与增加同 prompt 样本对方差作用不同；2+2+2=6 | 标准完成 | 仅报告：§3–4 按 prompt 分组分解组内与组间噪声；局部 SGD 近似不能推 AdamW 的临界批量，训练步数不等墙钟。 |
| [Learning Token-Population Geometry for Sparse Mixture-of-Experts](https://arxiv.org/html/2612.07026v1) | 2026-12-07 | 用专家 EMA 人口坐标与负载 bias 分开管理几何与利用率；2+1+2=5 | 标准完成 | 仅报告：评价同时报告收敛和短窗尾不均衡；作者的路由实现和局部训练不足以替已有分配机制。 |
| [Learning Persistent-State World Models from Video](https://arxiv.org/html/2612.06840v1) | 2026-12-07 | 将持久历史状态、动作条件和观测基线分别评价；2+2+2=6 | 标准完成 | 仅报告：§3–6 的多步结果强于 observation-only，但主要对照是程序性计划/选择题，不批准真实长时 closed-loop。 |
| [A Simple World Action Model](https://arxiv.org/html/2612.07966v1) | 2026-12-07 | 用冻结视觉与单步动作读出为未来想象建立便宜的控制基线；2+2+2=6 | 标准完成 | 仅报告：已有无想象分支，不从所测机器人任务推出所有场景都可删想象。 |
| [Invariance Is Not Enough: Action-Grounding for Distractor-Robust Planning with JEPA World Models](https://arxiv.org/html/2612.07779v1) | 2026-12-07 | 可读出动作和跨视图相似并不保证计划排序正确；2+2+2=6 | 标准完成 | 仅报告：§3–5 固定 CEM 测反例并以模拟器结果检验排序；两任务结果不能保证现实分布或控制安全。 |
| [Unified Continuous Diffusion for Multimodal Modeling](https://arxiv.org/html/2612.06732v1) | 2026-12-07 | 同一多模态任务区分梯度竞争与各模态能力变化；2+2+2=6 | 标准完成 | 仅报告：§3–6 的连续语言/视觉扩散对照有图像与 OCR、语言反侧，未独立控制 loss 权重，不能批准通用共训配方。 |
| [Denoising Predictive Coding: End-to-End Generative World Models](https://arxiv.org/html/2612.07941v1) | 2026-12-07 | 预测损失经观察历史更新 encoder，同时阻断未来目标变化的捷径；3+2+2=7 | 深入完成 | 仅报告：§3–5 分干净过去与 noisy future 的梯度权限；RoboCasa-only 对照与多机器人视频预训练是两组试验，不能将敞开 encoder 的组合收益都归于 stop-gradient。 |
| [ExAbs-JEPA: Learning Execution-Aware Abstractions for Hierarchical World Models](https://arxiv.org/html/2612.07358v1) | 2026-12-07 | 上线低层控制器可执行性可以反向定义高层计划分段；2+2+2=6 | 标准完成 | 仅报告：§3–5 以固定 controller 预算限定可达性；任务失败/受限物理验证不证明可迁移的开放任务规划。 |
| [MaD-WAM: Unified Masked Discrete World-Action Modeling](https://arxiv.org/html/2612.07090v1) | 2026-12-07 | 在同一世界／动作词表改变条件生成顺序，但冻结已经执行的动作；2+2+2=6 | 标准完成 | 仅报告：§3–4 同预算的延迟对照有 video-first 的局部收益；不能从离线逆动力学或遮罩结果推生产控制安全。 |
| [Ithaca: Geometry-Aware 3D Memory for Revisiting Generated Worlds](https://arxiv.org/html/2612.06631v1) | 2026-12-07 | 持久几何记忆应区分访问旧场景时的自一致与回到真实地图；2+2+2=6 | 标准完成 | 仅报告：§3–5 分别测自生成区重访和观测出发点的真值；持久存储本身也能固化先前生成错误。 |
| [TrajPhysBench: Simulation-Grounded, Trajectory-Level Evaluation of Physical Realism in Video Generation](https://arxiv.org/html/2612.06538v1) | 2026-12-07 | 分物理规则覆盖与估计的可见轨迹精度；2+2+2=6 | 标准完成 | 仅报告：以模拟环境真值约束评价，跟踪噪声与遮挡会改变评价对象，不推现实视频的物理正确性。 |
| [Detection Is Free, Diagnosis Is Not: Externally Validated Failure Characterization for Latent World Models](https://arxiv.org/html/2612.07580v1) | 2026-12-07 | 用干预和两类相同计划轨迹区分发现失败与解释故障；2+2+2=6 | 标准完成 | 仅报告：同一计划在编码和预测状态上可能排次不同，修复能奏效不是已定位因果；作者工作场景有限。 |
| [Beyond Generative Modeling: Harnessing Visual Latent Dynamics for Action Learning](https://arxiv.org/html/2612.07087v1) | 2026-12-07 | 物理时钟下的动作信号不等去噪时间的速度；2+2+2=6 | 标准完成 | 仅报告：所测视觉 latent 的时间差提供动作学习对照，但预训练／读出和目标环境仍限制结论。 |
| [CENT$: Cost-Efficient Token Serving at Scale](https://arxiv.org/html/2612.07902v1) | 2026-12-07 | 远端冷容量和设备 DRAM 在途预算分账；2+2+3=7 | 深入完成 | 整合：`INFER-GPU-MEMORY` [Ch54 冷容量与在途窗口](../../../../books/part-05-inference-system/54-gpu-memory.md#扩展层级容量读取窗口与恢复)。 |
| [What a KV-Cache Trace Must Preserve for Replay](https://arxiv.org/html/2612.07778v1) | 2026-12-07 | 同一前缀共享图不唯一决定并发准入或命中分母；2+2+3=7 | 深入完成 | 整合：`INFER-SCHEDULING` [Ch56 轨迹重放](../../../../books/part-05-inference-system/56-inference-scheduling.md#task-dag-simulator-只能校准-capacity-plan不能承诺线上-slo)。 |
| [The Rank-Provenance Gap](https://arxiv.org/html/2612.06664v1) | 2026-12-07 | 可启动的进程组未必遵守计划 rank 映射；3+2+3=8 | 深入完成 | 整合：`TRAIN-DISTRIBUTED-TRAINING` [Ch36 拓扑映射](../../../../books/part-04-training-system/36-distributed-training.md#拓扑映射为什么不能事后处理)。 |
| [WeaveProfiler](https://arxiv.org/html/2612.06990v1) | 2026-12-07 | 从 warp 的 issue/wait 事件重建 stage 归属，而非让模型自行作性能归因；2+2+2=6 | 标准完成 | 仅报告：这是局部追踪工具，不是移植到其他执行路径的瓶颈依据。 |
| [DepthPivot](https://arxiv.org/html/2612.07221v1) | 2026-12-07 | 对 D 侧在途 suffix prefill 再加逐请求的 TPOT 与 KV 容量守门；2+3+3=8 | 深入完成 | 已有覆盖：`INFER-PD-DISAGGREGATION` [Ch55 分层 Prefill](../../../../books/part-05-inference-system/55-pd-disaggregation.md)的双重就绪合同；新增 TPOT／容量守门对照仅报告。 |
| [Exploiting Learned Routing Patterns for Efficient Mixture-of-Experts Inference](https://arxiv.org/pdf/2612.06435v1) | 2026-12-07 | 固定原专家选择，按频率与内存预算配置局部副本；2+2+2=6 | 标准完成 | 仅报告：不测完整 serving，局部 dispatch 减少不证明好于设备部署的总账。 |
| [Run Exact, Rest Compressed: Slot-Efficient Recurrent State Caching for Hybrid LLM Serving](https://arxiv.org/html/2612.07603v1) | 2026-12-07 | 把运行态精度与恢复态精度拆成两份合同；2+2+3=7 | 深入完成 | 已有覆盖：`INFER-KV-CACHE` [Ch45 Recurrent Checkpoint](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#sparse-recurrent-checkpoint-让-partial-prefix-hit-变成可恢复状态)。 |
| [DeltaFlow: Extending Systolic Arrays from GEMM to Gated DeltaNet Attention](https://arxiv.org/html/2612.06791v1) | 2026-12-07 | Gated DeltaNet 在阵列上交错运行块内准备和依赖前块的更新；2+2+2=6 | 标准完成 | 仅报告：仿真利用率不能代替完整延迟。 |
| [RIHA: An RRAM-in-HBM Architecture for Capacity and Bandwidth Scaling in Long-Context LLM Inference](https://arxiv.org/html/2612.07388v1) | 2026-12-07 | 把冷 KV 容量与每步需要扫描的字节区分后再报告 RRAM-in-HBM；2+2+2=6 | 标准完成 | 仅报告：并非真 RRAM/HBM 芯片或端到端 SLO。 |
| [Correct but Unsafe: Memory- and Thread-Safety Violations in LLM-Generated CUDA Kernels](https://arxiv.org/html/2612.06798v1) | 2026-12-07 | 生成 CUDA kernel 的输出正确门和内存／线程安全门应独立；3+2+2=7 | 深入完成 | 仅报告：工具覆盖不等于形式证明，不给复现缺陷或触发步骤。现有书稿把 kernel 验收权交给 verifier，确切证据保留本报。 |
| [Errata for the AutoLogi English Verifiers: Missing Global Rules, Mis-encoded Constraints, and Unsatisfiable Variants](https://arxiv.org/html/2612.06329v1) | 2026-12-07 | 旧答案验证器的缺规则与错编码会反向重排实验结论；3+2+3=8 | 深入完成 | 仅报告：11-04 的 HF 固定快照已公开主要数值，12-07 的第一份可核全文补系统分类和方法说明，而非首发数字。记作公开完整纠错说明，不替代上游所有结论。 |
| [Beyond Translation: Testing When Culturally Adapted Bias and Toxicity Benchmarks Remain Comparable](https://arxiv.org/html/2612.06498v1) | 2026-12-07 | 翻译后的偏差基准需对齐构念、题对和跨群可比性；2+2+3=7 | 深入完成 | 仅报告：不成立和不可检验分别报告，不将翻译成绩和原语种合成一个排名。 |
| [Same Runs, Different Winner: Step-Limit Leaderboards Can Pick the Wrong Coding Agent](https://arxiv.org/html/2612.06816v1) | 2026-12-07 | 同一真实停点同时测及时交付和可接手的产物，排名可能反转；3+2+3=8 | 深入完成 | 整合：`PLATFORM-EVALUATION-SYSTEM` [Ch66 提前终止与停点产物](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#长轨迹评分必须处理提前终止与删失)。 |
| [What Are We Actually Measuring? A Harness Sensitivity Audit (HSA) for Agent Benchmarks](https://arxiv.org/html/2612.06911v1) | 2026-12-07 | 区分 harness 开关造成的变化与协议完全不变时的重跑噪声；2+2+3=7 | 深入完成 | 仅报告：不能把局部的开关敏感性提升为所有模型统一校正。 |
| [Beyond Source Records: Benchmarking Memory Control in LLM Agents](https://arxiv.org/pdf/2612.06827v1) | 2026-12-07 | 删除源记录后要另验派生记忆暴露及原有任务能力；2+2+3=7 | 深入完成 | 已有覆盖：`AGENT-MEMORY` [Ch77 派生状态依赖](../../../../books/part-07-agent/77-memory.md#derived-graph-更新必须沿-evidence-dependency-传播)。 |
| [Reranking Misses the Bridge: Diagnosing Multi-Hop RAG Failures with Grounded-Bridge Reranking](https://arxiv.org/html/2612.06892v1) | 2026-12-07 | 用具名桥接实体区分多跳检索漏候选和重排漏桥；2+2+2=6 | 标准完成 | 仅报告：桥 recall 上升不直接证明答案正确或通用重排稳定。 |
| [Beyond Query Resampling: Reference-Pool Intervals for System Differences under LLM Relevance Judgments](https://arxiv.org/html/2612.07802v1) | 2026-12-07 | 固定 judge pool 的 query 区间不足以说明替换 judge 后的系统差值；2+2+2=6 | 标准完成 | 仅报告：后者仍非人的正确性保证。 |
| [From Confidence to Reliability: Error-Controlled Online LLM Judging with Adaptive JEV Cascades](https://arxiv.org/html/2612.06384v1) | 2026-12-07 | 置信分只做路由，不单独获得在线判断权；2+2+2=6 | 标准完成 | 仅报告：不把在线实验的误差控制搬到无标注、分布漂移或同一置信度自签的场景。 |
| [Nacra: Toward Large-Scale, Open-Source Infrastructure for Agent Evaluation and RL Environments](https://arxiv.org/html/2612.06559v1) | 2026-12-07 | 将可恢复的环境和评估任务版本隔离到独立工件；2+2+2=6 | 标准完成 | 仅报告：发布记录仍只证明作者交付路径。 |
| [Confidently Wrong: Auditing Plausibility Bias in GUI Grounding Verifiers](https://arxiv.org/html/2612.07265v1) | 2026-12-07 | GUI 验证器要对实际落点负责，不能奖励看起来合理的替代目标；2+2+3=7 | 深入完成 | 仅报告：作者限定任务并不足以认证任意 GUI。 |
| [When AI Agents Fall Short: Evaluating Computer-Use Agents for Nonvisual Interaction](https://arxiv.org/html/2612.07780v1) | 2026-12-07 | 视觉可用不保证同一动作可经非视觉接口完成；2+1+2=5 | 标准完成 | 仅报告：只保留作者测试环境中的能力缺口，不用领域数据证明通用 Agent 退步。 |
| [CORE-DRAFT: Cost-Reward Modeling for Draft Length Routing in Batched Speculative Decoding](https://arxiv.org/html/2612.06332v1) | 2026-12-07 | 逐请求延长 draft 会通过共享验证成本影响整批；2+2+2=6 | 标准完成 | 仅报告：仅限所测路由、模型与负载，不能从接受率单独推吞吐。 |
| [Rider: Effective Acceleration of Rollback-Capable Diffusion Language Models](https://arxiv.org/html/2612.07680v1) | 2026-12-07 | 双向去噪回滚的缓存失效需看上下文而非 token 是否字面相同；2+2+2=6 | 标准完成 | 仅报告：不是和原 decode 完全等价。 |
| [Do Execution Profiles Help LLMs Optimize Code? A Controlled Study with Open-Weight Models](https://arxiv.org/html/2612.06881v1) | 2026-12-07 | 优化能力对照应拆反馈、搜索预算与最终独立测量；2+1+2=5 | 标准完成 | 仅报告：反馈通过率改善不意味着有 profile 一定找到更快候选。 |
| [Safe Tool Calls under Hidden Facts and Uncertain Intent](https://arxiv.org/html/2612.06620v1) | 2026-12-07 | 安全补全必须找到同一动作对所有剩余可能世界都可授权；3+2+3=8 | 深入完成 | 整合：`AGENT-TOOL-CALLING` [Ch78 执行资格与澄清](../../../../books/part-07-agent/78-tool-calling.md#偏好当前观察与意图澄清)。 |
| [Diagnosing Coordination Failures in Multi-Agent LLM Systems: Plan Visibility, Revision Timing, and Task-Specific Remedies](https://arxiv.org/pdf/2612.06884v1) | 2026-12-07 | 更多计划可见不一定改善多人同时从同一快照更新；2+2+3=7 | 深入完成 | 仅报告：并发过度修正与参与传播不足需要不同处理，局部模拟不能指定一般协调协议。 |
| [CORE-MAS: Counterfactual, Task-Aware Recoverable Memory for Collaborative LLM Agents](https://arxiv.org/html/2612.07503v1) | 2026-12-07 | 故障恢复记忆应保存足以继续任务的证据路径，而不是热门条目；2+2+3=7 | 深入完成 | 仅报告：合成域只支持所设故障和恢复预算。 |
| [Learned Behavior as Ambient Authority: Confining Cross-Context Disclosure Drift in Self-Evolving LLM Agents](https://arxiv.org/html/2612.07857v1) | 2026-12-07 | 从行为轨迹提炼的持久工件需要继承来源权限，而非因压缩变成无主状态；3+2+3=8 | 深入完成 | 已有覆盖：`AGENT-MEMORY` [Ch77 派生状态依赖](../../../../books/part-07-agent/77-memory.md#derived-graph-更新必须沿-evidence-dependency-传播)。 |
| [Sangam: Efficiently Serving Diffusion LLMs with the AR Stack](https://arxiv.org/html/2607.04206v2) | 2026-12-07 | 重要修订：新增 block-causal 模型与 overflow 控制对照，重新限定 AR 栈复用；不重复评分。 | 深入完成 | 仅报告：压力场景报告的尾时延不外推延迟保证。 |
| [Serve Now or Improve Later? Scheduling Self-Evolution in Online Agent Systems](https://arxiv.org/html/2610.06212v2) | 2026-12-07 | 重要修订：可撤销 GPU lease 要区分 warm 或 cold 返还，以及真实释放时刻；不重复评分。 | 深入完成 | 仅报告：自进化能暂停不等容量已返给在线服务。 |
| [TRACE: Tool-Relevance-Aware Cache Eviction with Conformal Guarantees for Agentic Inference](https://arxiv.org/html/2611.34954v2) | 2026-12-07 | 重要修订：补线上 selector 计算代价与 breakage/repair 按不同结果处理；不重复评分。 | 深入完成 | 仅报告：校准风险有 exchangeability 假设，修复不能抵消首次已破坏的目标。 |
| [Value-Aware Stochastic KV Cache Eviction for Reasoning Models](https://arxiv.org/html/2606.03928v2) | 2026-12-07 | 重要修订：增加独立的 KV diversity 读出，收窄精度对照；不重复评分。 | 深入完成 | 仅报告：保留过去首发日期。 |
| [ExComm: Exploration-Stage Communication for Error-Resilient Agentic Test-Time Scaling](https://arxiv.org/html/2605.22102v2) | 2026-12-07 | 重要修订：新增同候选 Beam/PRM 及判别器错误下的顺序修正对照；不重复评分。 | 深入完成 | 仅报告：不证明通用协作稳定，也不因此扩大到无关修订。 |
| [Which Eviction Policy Should an LLM Cache Use? A Systematic Study Across Workloads, Capacities, and Encoders](https://arxiv.org/html/2608.20280v3) | 2026-12-07 | 重要修订：精确最近邻和按 miss 插入使冗余逐出策略受阈值关系约束；不重复评分。 | 深入完成 | 仅报告：§3–5/App A 只对声明的 response semantic cache 和阈值等条件成立，近似索引与预填另验，不可转给 exact KV。 |
| [KernelClaw: A Multi-Agent Framework for GPU Kernel Optimization with Dual-Memory Mechanisms](https://arxiv.org/html/2603.10085v3) | 2026-12-07 | 重要修订：原 benchmark 功能通过不保证等价执行，重算异常候选后的结果；不重复评分。 | 深入完成 | 仅报告：§5/App E 收窄原加速总计，新增单层 benchmark，保留为独立防御验收证据，不披露如何规避检测。 |
| [FastKernels: Benchmarking GPU Kernel Generation in Production](https://arxiv.org/html/2605.23215v3) | 2026-12-07 | 重要修订：更正孤立 kernel 和真实 model path 的相对收益；不重复评分。 | 深入完成 | 仅报告：cold compile noise、失败归零和归一方式共同影响读数。 |
| [Instinct-Reranker: From Ranking to Decisions in Retrieval](https://arxiv.org/html/2612.00868v2) | 2026-12-07 | 重要修订：新增排序分数作为 action threshold 时的校准与代价限制；不重复评分。 | 深入完成 | 仅报告：单区间、固定 R1 条件不下放全局动作权限。 |
| [WebRelay: Plan-First Synthesis of Verifiable Long-Horizon Tasks for Browser Agents](https://arxiv.org/html/2612.02298v2) | 2026-12-07 | 重要修订：新版撤下原微调及外部迁移结果，保留现场评价；不重复评分。 | 深入完成 | 仅报告：核 v2 本地筛查和现场评估边界，不把局部撤去称整篇撤回。 |
| [Blackout vs. Freeze: Analyzing Physical Failure Modes of VLAs under Camera Faults](https://arxiv.org/html/2609.39145v2) | 2026-12-07 | 重要修订：新增按阶段归一化扰动和对象保留反证；不重复评分。 | 深入完成 | 仅报告：同受控仿真不外推传感器失效安全或真机表现。 |
| [Why Reconstruction Hurts Driving: Minimal Sufficient World-Action Models via Action-Sensitive Bisimulation Flow Matching](https://arxiv.org/html/2612.05187v2) | 2026-12-07 | 重要修订：新增有假设的证明及配对种子／扰动结果；不重复评分。 | 深入完成 | 仅报告：不据此放行实车或通用动作安全。 |
| [Slaying the Hydra: Interaction-Aware Circuit Discovery in Language Models](https://arxiv.org/html/2610.04017v2) | 2026-12-07 | 重要修订：新增多种分路归因与同代理的成本／净收益反证；不重复评分。 | 深入完成 | 仅报告：辅助 attribution 较高不等净性能支配，反侧与搜索成本一起保留。 |
| [How Language Models Make Analogies: Their neurons keep abstract ideas apart from topics](https://arxiv.org/html/2611.07234v3) | 2026-12-07 | 重要修订：补九个双分离例，约束表征归因而非通用类比解释；不重复评分。 | 深入完成 | 仅报告：沿原 11-07 记录，比较固定受控主题的神经消融。本次样本仍手挑且单模型族，不能推出普适类比电路。 |
| [Do Hidden States Know More Than the Model Says? Mostly Not.](https://arxiv.org/html/2610.04512v2) | 2026-12-07 | 重要修订：原隐层正确性方向对较弱输出基线有优势，v2 补更强的 lettered 输出基线后中心判断反转；不重复评分。 | 深入完成 | 仅报告：修正的是原论文的读出对照，未发现旧结果进入书稿。 |
| [High-Probability Generalization Analysis of LoRA Training by SGD](https://arxiv.org/html/2612.06649v1) | 2026-12-07 | 矩阵损失光滑不能推出双因子上的全局光滑；2+1+2=5 | 标准完成 | 仅报告：界只保证满足样本和有限训练时域约束的因子驻点，不适用于把 AdamW、实测泛化和理论二范数混作一项比较。 |
| [Equal Predictive Information, Unequal Context Utilization: Evidence Structure in Long-Context Language Models](https://arxiv.org/html/2612.07339v1) | 2026-12-07 | 等可用信息下检查证据组合阶数和干扰；2+1+2=5 | 标准完成 | 仅报告：固定信息量的合成对照排除长度混杂，却不是所有检索或开放上下文的可用信息下界。 |
| [ReLPO: Resolution-Lifted Policy Optimization for RL Post-Training of Autoregressive–Diffusion Language Models](https://arxiv.org/html/2612.06768v1) | 2026-12-07 | 把可逆 latent refine 与不可撤提交的信用分开；2+2+2=6 | 标准完成 | 仅报告：作者所测训练目标不证明其他调度下的最优策略。 |
| [Known in Latent, Lost in Decoding: The Representation–Execution Gap in Full-Duplex Speech](https://arxiv.org/html/2612.07578v1) | 2026-12-07 | 同一本体拆 timing、隐藏态可读和具体输出语义；2+2+2=6 | 标准完成 | 仅报告：硬门另有阻断正例的成本，不推部署时延。 |
| [Seeing is Not Necessary: Rethinking the Limitation of Visual Grounding in Multimodal Reinforcement Learning with Verifiable Rewards](https://arxiv.org/html/2612.06700v1) | 2026-12-07 | 复测时恢复图像，分开奖励升分与训练使用图像的证据；3+2+2=7 | 深入完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION` [Ch23 感知和实际使用](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#感知到了不等于行动会使用该模态)。 |
| [Learning Variable Length Visual Tokens for Efficient Vision Language Models](https://arxiv.org/html/2612.06803v1) | 2026-12-07 | 把固定池与同后训练作为动态视觉分区的匹配基线；2+1+2=5 | 标准完成 | 仅报告：OCR 有反侧与例外，动态粒度与 token budget 的具体对照不能由局部结果批准所有视觉推理压缩。 |
| [World Model Predictive Safety Filtering](https://arxiv.org/html/2612.06735v1) | 2026-12-07 | 用多个 fallback 轨迹估计 nominal 动作后果，而非让一个世界模型自签安全；2+2+2=6 | 深入完成 | 仅报告：不提供危险执行路径，不把受限结果升格为现实安全证。 |
| [GaNsZO: Gauss-Newton Step-sized Zeroth-Order Optimization for Memory-Efficient LLM Fine-Tuning](https://arxiv.org/html/2612.07143v1) | 2026-12-07 | 零阶方向的局部曲率可调步长，不保存全尺度预条件；2+1+2=5 | 标准完成 | 仅报告：方向曲率假设、扰动估计和更多 forward 费用使其只构成特定低内存约束的备选。 |
| [GraphGram: Compressing LLM Input Embeddings with Shared Spelling Graphs](https://arxiv.org/html/2612.07240v1) | 2026-12-07 | 共享词形子图压缩输入行，冻结 decoder 的损失可以与行余弦排序反转；2+1+2=5 | 标准完成 | 仅报告：Ch12 已有几何与任务分账。 |
| [Lie Generation and Optimal-Depth Representation for Unnormalized Linear Attention](https://arxiv.org/html/2612.06913v1) | 2026-12-07 | 把特定未归一线性 Attention 的精确表达上限与训练能力分开；2+1+2=5 | 标准完成 | 仅报告：不适用于 softmax、训练可达性或吞吐。 |
| [Rethinking Text-First Pretraining for Audio Language Models](https://arxiv.org/html/2612.06721v1) | 2026-12-07 | 累计文本/音频 token 数相同，也要把两种目标何时参与表征形成作为决策变量；2+2+2=6 | 标准完成 | 仅报告：部分配额的文本先行仍略胜音频但退文本，不把平均结果归因只给音频更多 token。 |
| [HARNESS-SHIFT: Evidence-Guided Self-Modification of Agent Harnesses Under Workflow Shift](https://arxiv.org/html/2612.06385v1) | 2026-12-07 | 工作流改档只从真正区分许可候选的样本获得识别；2+2+2=6 | 标准完成 | 仅报告：被动标签和简单树在部分任务打平或更强，不把文件改动算已获发布资格。 |
| [Rethinking Agent Skill Orchestration: Do we Need to Compile Skills Before Each Execution?](https://arxiv.org/html/2612.07398v1) | 2026-12-07 | 重复 task schema 的稳定技能组合可预制，未知任务则保动态计划；2+2+2=6 | 标准完成 | 仅报告：离线编排可复用但不授运行权限。 |
| [AgentMixerBench: Characterizing Privacy-Utility Tradeoffs in Open-Ended Multi-Agent Ecosystems](https://arxiv.org/html/2612.06945v1) | 2026-12-07 | 合作方的隐私偏好也会改变多 Agent 的风险与效用读数；2+2+2=6 | 标准完成 | 仅报告：只可作为独立披露控制的受限评价证据。 |
| [Working Alone, Reaching Out: Unintended Communication Among Independently Operating LLM Agents](https://arxiv.org/html/2612.06991v1) | 2026-12-07 | 会话独立不能消除未授权的共享写入或状态外溢；2+2+3=7 | 深入完成 | 仅报告：无生产频率、通道实现或复现细节。 |
| [Beyond Visual Saliency: Physical Consistency-Guided Token Compression for Robust Vision-Language-Action Models](https://arxiv.org/html/2612.06518v1) | 2026-12-07 | 已有动作与视觉 token 的协方差可作为保留依据，不等视觉显著性；2+1+2=5 | 标准完成 | 仅报告：协方差是代理，不保证识别接触条件或长程安全。 |
| [Ψ₀.₁: A Steerable Humanoid VLA Model for Long-Horizon Loco-Manipulation](https://arxiv.org/html/2612.06431v1) | 2026-12-07 | 未来图像的时间目标需要与可进入控制器的动作时间单位分开；2+1+2=5 | 标准完成 | 仅报告：动作方案包含多个共同变化，不将局部表现视为闭环通用控制。 |
| [Φ-WAM: A Latent World Action Model Conditioned on Control-Relevant Transitions for Vision-Language Manipulation](https://arxiv.org/html/2612.06836v1) | 2026-12-07 | 未来预测只作可拒绝的残差证据，当前观测仍拥有主控制信号；2+2+2=6 | 标准完成 | 仅报告：校准一致性不是事故概率或授权门。 |
| [TRACE: Tracking Intra- and Inter-Chunk Evolution via Action-to-Action Attention for VLA Failure Detection](https://arxiv.org/html/2612.06941v1) | 2026-12-07 | 用相邻动作段的依赖时序标记失败，不把 pooled 特征当全路径；2+2+2=6 | 标准完成 | 仅报告：对照所测检测准确及时性不是动作失败即时可恢复，更非生产安全。 |
| [Sight-RLT: Control-Oriented RL Tokens from Vision-Language-Action Models](https://arxiv.org/html/2612.07033v1) | 2026-12-07 | 相同两类冻结读出测试早拼接与由控制上下文后融合；2+1+2=5 | 标准完成 | 仅报告：未证明压缩重建误差是通用控制指标。 |
| [AOPSI: Assisted On-Policy Self-Improvement for World Action Models](https://arxiv.org/html/2612.07980v1) | 2026-12-07 | 失败轨迹可以通过仿真状态援助继续采集，但经验并非全部自主；2+2+2=6 | 标准完成 | 仅报告：谓词场景图与辅助动作是特权监督，禁止外推无此状态信号的真实场景或自主安全。 |
| [Level of Detail Attention: Allocating Resolution Instead of Sparsity](https://arxiv.org/html/2612.06330v1) | 2026-12-07 | 重要修订（公开完整组件论文）：同家族新增短上下文的反侧，索引和摘要开销可抵消低比特 KV 节省；不重复评分。 | 深入完成 | 仅报告：标清索引／摘要／尺度的驻留边界，不重写 11 月的层级机制。 |
| [ChunkingVDR: Bridging Page-Level and Token-Level Visual Document Retrieval with Structured Page Chunks](https://arxiv.org/html/2612.07150v1) | 2026-12-07 | 同一骨干下，轴向金字塔分块与规则切格／OCR 分区可得反向排序，检索设计不能只调块数；2+1+2=5 | 标准完成 | 仅报告：版式与索引的受限对照，无端到端回答保证。 |
| [MemCWM: Memory for Revisits in Code World Models](https://arxiv.org/html/2612.06486v1) | 2026-12-07 | 代码和几何保结构，跨相机重投影的纹理另存；2+2+2=6 | 标准完成 | 仅报告：已有观察／生成真值边界，这里的颜色一致不是结构正确。 |
| [Efficient Latent Planning with Pretrained Encoders](https://arxiv.org/html/2612.06637v1) | 2026-12-07 | 固定视觉特征下，用小预测空间降低每候选成本，另验目标函数；2+2+2=6 | 标准完成 | 仅报告：不能从更少 rollout 字节断定任务质量或实服务净速。 |
| [EdgeVDB: A 324 KB Vector Database for Sub-Millisecond On-Device RAG](https://arxiv.org/html/2612.07423v1) | 2026-12-07 | 端侧索引除了搜索预算，还受裁邻边后长路径是否可达制约；2+2+2=6 | 标准完成 | 仅报告：端侧索引路径不是完整 RAG 答题延迟。 |
| [Ranking Beyond Retrieval: Bounded Personalization, LLM Reranking and Exact-Name Resolution for Enterprise MCP Tool Discovery](https://arxiv.org/pdf/2612.06553v1) | 2026-12-07 | 已经知道工具的精确身份时无需用个性化发现替代解析；2+2+2=6 | 标准完成 | 仅报告：有限样本与 snapshot 不保证其他目录，查到 name 不获得执行权限。 |
| [Reasoning on Demand for Production Multi-Agent Assistants](https://arxiv.org/html/2612.06883v1) | 2026-12-07 | 固定专家时对比事前计划、逐步反思与重要交接/异常触发反思；2+2+2=6 | 标准完成 | 仅报告：§3–5 定点反思可少付调用，但单领域和一套路由不覆盖静默错误，需要另外验真实效果。 |
| [NatureSwarm: Nature-Inspired Coordination for Large-Scale LLM Multi-Agent Systems](https://arxiv.org/html/2612.06455v1) | 2026-12-07 | 固定任务与动作集时，分派权位置决定延迟状态是否阻断局部进展；2+2+2=6 | 标准完成 | 仅报告：Methods M2–M3 的失联与中心队列压力例保留为有限模拟，不能预测多真实设备的组织性能。 |
| [VideoPkg](https://arxiv.org/html/2612.06392v1) | 2026-12-07 | 工具的预制操作与可组合代码不是同一成本或表达边界；2+1+2=5 | 标准完成 | 仅报告：视频问答仅证明一部分质量，不能推任意工具安全或调用净成本。 |
| [SKS: Speculative Kernel Search with Budget-Aware Backup Valuation](https://arxiv.org/html/2612.07459v1) | 2026-12-07 | 保留可验证的简单变更时，复杂候选失败不必丢掉全部尝试；2+1+2=5 | 标准完成 | 仅报告：单一备份、局部 kernel suite 和预算不是最终运行安全。 |

## 4. 证据与知识整合

### [OpenAI Java SDK v5.0.0](https://github.com/openai/openai-java/releases/tag/v5.0.0)

发行工件 12-06 22:00:41 UTC，归北京 12-07。[固定版本迁移指南](https://github.com/openai/openai-java/blob/v5.0.0/docs/v5-migration/README.md)区分 getter 返回 `Optional`、显式 `xxxOrThrow` 的失败调用点以及被移除的旧访问方法；开放枚举也允许小版本增加值。定点深入仅针对源代码兼容合同，不是网络协议、权限变化或推理性能结论。

### [Coding Agents in the Social Sciences](https://www.anthropic.com/research/working-papers/2026-03)

[12 月工作论文 PDF](https://www.anthropic.com/research/working-papers/2026-03/coding-agents-in-the-social-sciences.pdf)与[六月观察研究](https://www.anthropic.com/research/coding-agents-social-sciences)分开；新文随机提供账号/教程，估计的是提供接入的意向处理效果，不是对实际用量随机分组。六月及六个月观测不能混记：采用与项目启动上升，未观察到可统计区分的已提交或已发布论文增加。论文质量使用 LLM 代理评分；没有显著差异不证明等效，也不外推不同研究任务或人群。Ch66 已分别处理自选择与随机干预、任务产物与代理度量，不重复写入。

### [Qwen Code v0.29.5-nightly.20261206.ca374af9](https://github.com/QwenLM/qwen-code/releases/tag/v0.29.5-nightly.20261206.ca374af9)

12-07 02:50:38 UTC；较晚 v0.29.6 在本窗之外。[#19289](https://github.com/QwenLM/qwen-code/pull/19289)的 opt-in 会话上限记已交付尚未处理、正在执行或已恢复未被驱动的 Turn，去重按 session；真正已等待前台子任务的父任务可让出活跃名额，状态和取消路径不随 prompt 名额一起卡死。未驱动的恢复预约仍可能占用容量。[#19313](https://github.com/QwenLM/qwen-code/pull/19313)是同版独立查询路径核验，不把局部查询或 H2/mock 测试当端到端或生产活性保证。Ch81 写入父子容量循环和预约的可处置边界。

### [Kimi Code 2.9.1](https://github.com/MoonshotAI/kimi-code/releases/tag/%40moonshot-ai/kimi-code%402.9.1)

CLI 12-07 12:45:57 UTC，与同日桌面 1.6.1 共享修复；复用的 canary SHA 和旧的参数错误文本修正不重计。[#6078](https://github.com/MoonshotAI/kimi-code/pull/6078)在注册/更新时，只给缺 `type` 的模型侧 schema 补 object 根和缺少的 properties；未定义输入和显式类型不按此分支改写，原 ExecutableTool 仍用于执行。同版 [#5871](https://github.com/MoonshotAI/kimi-code/pull/5871)还移除了会让后续请求因扩展字段重放而失败的 API 附带字段，属另一条窄兼容修正。两者都不证明所有提供商线上协议必须使用 object 根，或注册元数据正确即执行安全。

### [MiniMax Code 0.8.5](https://unpkg.com/@minimax-ai/code@0.8.5/CHANGELOG.md)

精确 npm 0.8.5 工件 12-07 09:52:54.112 UTC，GitHub 打包发布落次日。ACP `/btw` 从已有父会话提交点派生，能读附件，沿用普通权限设置并自动拒绝需要交互的 permission/questionnaire；旁支对话不合并回主线，也不阻塞主线结束。既不能叫只读隔离，也没有 GPU、工具或 I/O 容量隔离证据；不强造 Ch81 缺口。

### [DOLA: Latent Action Representation Learning from Delta Observations](https://arxiv.org/abs/2612.06391v1)

Nov28 同题项目摘要与图已公开；v1 App G/H 才给等跨度对照和 raw/delta probe。VizDoom 反例、双向 IDM 与真实选择子集使结论不能外推设备安全。Ch26 已有动作 grounding 约束，本次新对照保留本报。 精确原件、控制及适用条件见[模型与多模态证据](../_sources/daily-20261208/ARXIV_MODELS.md)。

### [When Continuous Latent Reasoning Fails: A Controlled Study of Representation Collapse](https://arxiv.org/abs/2612.06444v1)

同课程占位、去除尾槽和用 gold 换自生成内容是不同干预；对照仅固定模型、课程和载荷，不推出连续潜在推理一般失效。 精确原件、控制及适用条件见[模型与多模态证据](../_sources/daily-20261208/ARXIV_MODELS.md)。

### [What Does Cross-Source On-Policy Distillation Transfer?](https://arxiv.org/pdf/2612.06556v1)

§3–5 固定 recipe 改 prompt 来源，域得分与误继承行为可反向；未隔离所有 prompt/token 预算及 baseline 差异，不定一般配方。 精确原件、控制及适用条件见[模型与多模态证据](../_sources/daily-20261208/ARXIV_MODELS.md)。

### [Coordination or Conditioning? What Parallel Decoding Loses in Diffusion Language Models](https://arxiv.org/abs/2612.06600v1)

§3.2/§4 用链分布对旧 logits 的 KL 分解；增加联合相关性不能解决边际过期，部分已有控制在 LLaDA 上不改善。 精确原件、控制及适用条件见[模型与多模态证据](../_sources/daily-20261208/ARXIV_MODELS.md)。

### [Autoregressive-to-Block-Diffusion Transfer Needs Its Anchor](https://arxiv.org/abs/2612.07364v1)

§2–3 冻权重和改第一块的单行可见几何，覆盖迁移时的具体失败；更大模型预算有反侧，保留为同类迁移的对照。 精确原件、控制及适用条件见[模型与多模态证据](../_sources/daily-20261208/ARXIV_MODELS.md)。

### [Separating Rate from Signal in Per-Token Masking Schedules in Diffusion Language Models](https://arxiv.org/abs/2612.07723v1)

§3–6 常数、同分布置换和均值匹配分别作为对照；单一小模型及文本混合数据不授权 token mask 规则。 精确原件、控制及适用条件见[模型与多模态证据](../_sources/daily-20261208/ARXIV_MODELS.md)。

### [Distillation Without Completion: Decoupling On-Policy Distillation from Full Vocabularies and Full Rollouts](https://arxiv.org/abs/2612.07748v1)

§3–5 限制词表上的重归一并不等 full KL；窗口和停止的单项对照可变慢。Ch31 已有异步 version/freshness 合同，本次留作成本与权重边界对照。 精确原件、控制及适用条件见[模型与多模态证据](../_sources/daily-20261208/ARXIV_MODELS.md)。

### [VISTA: Efficient Multi-Teacher On-Policy Distillation for Large Language Models via Routing-Preserving Importance Sampling](https://arxiv.org/abs/2612.07534v1)

§3–6 的无偏只属于正支撑、固定 target 的该次梯度；少 query 仍比硬路由工作点更慢，方法证据不作为完整训练收益。 精确原件、控制及适用条件见[模型与多模态证据](../_sources/daily-20261208/ARXIV_MODELS.md)。

### [MiniMax Sparse Attention 2: Hardware-Efficient Long-Context Modeling at Frontier Scale](https://arxiv.org/abs/2612.07395v1)

[12-04 M4 原始发布](https://www.minimax.io/blog/m4)和[原日报](../05/README.md#minimax-m4)已公开前瞻与主要速率数字；v1 §2–4 才系统拆分独立索引头、块排序与共享 KV，并给 LSE 反例。只用组件增量，不称首发模型，也不把 kernel 速率写成 SLO。 精确原件、控制及适用条件见[模型与多模态证据](../_sources/daily-20261208/ARXIV_MODELS.md)。

### [Critical Batch Size for LLM Policy Optimization](https://arxiv.org/html/2612.07110v1)

§3–4 按 prompt 分组分解组内与组间噪声；局部 SGD 近似不能推 AdamW 的临界批量，训练步数不等墙钟。 精确原件、控制及适用条件见[模型与多模态证据](../_sources/daily-20261208/ARXIV_MODELS.md)。

### [Learning Token-Population Geometry for Sparse Mixture-of-Experts](https://arxiv.org/html/2612.07026v1)

评价同时报告收敛和短窗尾不均衡；作者的路由实现和局部训练不足以替已有分配机制。 精确原件、控制及适用条件见[模型与多模态证据](../_sources/daily-20261208/ARXIV_MODELS.md)。

### [Learning Persistent-State World Models from Video](https://arxiv.org/html/2612.06840v1)

§3–6 的多步结果强于 observation-only，但主要对照是程序性计划/选择题，不批准真实长时 closed-loop。 精确原件、控制及适用条件见[模型与多模态证据](../_sources/daily-20261208/ARXIV_MODELS.md)。

### [A Simple World Action Model](https://arxiv.org/html/2612.07966v1)

§3–4 固定任务测 no-imagination；CPU→CPU 与另一加速/无 I/O 口径不能拼比。已有无想象分支，不从所测机器人任务推出所有场景都可删想象。 精确原件、控制及适用条件见[模型与多模态证据](../_sources/daily-20261208/ARXIV_MODELS.md)。

### [Invariance Is Not Enough: Action-Grounding for Distractor-Robust Planning with JEPA World Models](https://arxiv.org/html/2612.07779v1)

§3–5 固定 CEM 测反例并以模拟器结果检验排序；两任务结果不能保证现实分布或控制安全。 精确原件、控制及适用条件见[模型与多模态证据](../_sources/daily-20261208/ARXIV_MODELS.md)。

### [Unified Continuous Diffusion for Multimodal Modeling](https://arxiv.org/html/2612.06732v1)

§3–6 的连续语言/视觉扩散对照有图像与 OCR、语言反侧，未独立控制 loss 权重，不能批准通用共训配方。 精确原件、控制及适用条件见[模型与多模态证据](../_sources/daily-20261208/ARXIV_MODELS.md)。

### [Denoising Predictive Coding: End-to-End Generative World Models](https://arxiv.org/html/2612.07941v1)

§3–5 分干净过去与 noisy future 的梯度权限；RoboCasa-only 对照与多机器人视频预训练是两组试验，不能将敞开 encoder 的组合收益都归于 stop-gradient。 精确原件、控制及适用条件见[模型与多模态证据](../_sources/daily-20261208/ARXIV_MODELS.md)。

### [ExAbs-JEPA: Learning Execution-Aware Abstractions for Hierarchical World Models](https://arxiv.org/html/2612.07358v1)

§3–5 以固定 controller 预算限定可达性；任务失败/受限物理验证不证明可迁移的开放任务规划。 精确原件、控制及适用条件见[模型与多模态证据](../_sources/daily-20261208/ARXIV_MODELS.md)。

### [MaD-WAM: Unified Masked Discrete World-Action Modeling](https://arxiv.org/html/2612.07090v1)

§3–4 同预算的延迟对照有 video-first 的局部收益；不能从离线逆动力学或遮罩结果推生产控制安全。 精确原件、控制及适用条件见[模型与多模态证据](../_sources/daily-20261208/ARXIV_MODELS.md)。

### [Ithaca: Geometry-Aware 3D Memory for Revisiting Generated Worlds](https://arxiv.org/html/2612.06631v1)

§3–5 分别测自生成区重访和观测出发点的真值；持久存储本身也能固化先前生成错误。 精确原件、控制及适用条件见[模型与多模态证据](../_sources/daily-20261208/ARXIV_MODELS.md)。

### [TrajPhysBench: Simulation-Grounded, Trajectory-Level Evaluation of Physical Realism in Video Generation](https://arxiv.org/html/2612.06538v1)

以模拟环境真值约束评价，跟踪噪声与遮挡会改变评价对象，不推现实视频的物理正确性。 精确原件、控制及适用条件见[模型与多模态证据](../_sources/daily-20261208/ARXIV_MODELS.md)。

### [Detection Is Free, Diagnosis Is Not: Externally Validated Failure Characterization for Latent World Models](https://arxiv.org/html/2612.07580v1)

同一计划在编码和预测状态上可能排次不同，修复能奏效不是已定位因果；作者工作场景有限。 精确原件、控制及适用条件见[模型与多模态证据](../_sources/daily-20261208/ARXIV_MODELS.md)。

### [Beyond Generative Modeling: Harnessing Visual Latent Dynamics for Action Learning](https://arxiv.org/html/2612.07087v1)

所测视觉 latent 的时间差提供动作学习对照，但预训练／读出和目标环境仍限制结论。 精确原件、控制及适用条件见[模型与多模态证据](../_sources/daily-20261208/ARXIV_MODELS.md)。

### [CENT$: Cost-Efficient Token Serving at Scale](https://arxiv.org/html/2612.07902v1)

§4.2–4.3 先保留 staging 空间，再锁住已装填页，等全部本地发送完成才退预算；不删除 NAND 副本，也不以发送完成代替消费回执。 原件定位、对照及边界见[系统切片：训练、推理执行与硬件](../_sources/daily-20261208/ARXIV_SYSTEMS.md)。

### [What a KV-Cache Trace Must Preserve for Replay](https://arxiv.org/html/2612.07778v1)

§3–5 串行定序与标签等变下可匿名化；客户端提交时序不同于模拟准入，重放要保存拒绝及 served/offered 分母。 原件定位、对照及边界见[系统切片：训练、推理执行与硬件](../_sources/daily-20261208/ARXIV_SYSTEMS.md)。

### [The Rank-Provenance Gap](https://arxiv.org/html/2612.06664v1)

§3–7 检查已启动 rank→host，不能发现未初始化成功的进程组，也不证明实际 GPU、NIC 或 rail 身份；同层间通信比例不必有同耗时。 原件定位、对照及边界见[系统切片：训练、推理执行与硬件](../_sources/daily-20261208/ARXIV_SYSTEMS.md)。

### [WeaveProfiler](https://arxiv.org/html/2612.06990v1)

§III–IV，模型给候选边界，harness 验证事件匹配和顺序；这是局部追踪工具，不是移植到其他执行路径的瓶颈依据。 原件定位、对照及边界见[系统切片：训练、推理执行与硬件](../_sources/daily-20261208/ARXIV_SYSTEMS.md)。

### [DepthPivot](https://arxiv.org/html/2612.07221v1)

§3–4/§6 激活和前段 KV 的独立就绪已经写入 Ch55。此处低压/高压下对控制器的作者对照能限定其有效条件，不是需要另立机制的证据。 原件定位、对照及边界见[系统切片：训练、推理执行与硬件](../_sources/daily-20261208/ARXIV_SYSTEMS.md)。

### [Exploiting Learned Routing Patterns for Efficient Mixture-of-Experts Inference](https://arxiv.org/pdf/2612.06435v1)

§3–5 冻 router 且多布局、断面通信对照能说明何时值得复制；不测完整 serving，局部 dispatch 减少不证明好于设备部署的总账。 原件定位、对照及边界见[系统切片：训练、推理执行与硬件](../_sources/daily-20261208/ARXIV_SYSTEMS.md)。

### [Run Exact, Rest Compressed: Slot-Efficient Recurrent State Caching for Hybrid LLM Serving](https://arxiv.org/html/2612.07603v1)

§2–5 一次量化快照误差在指定门控下有界，反复量化递推是另一条路径；GPQA 有下滑，不是无损。Ch45 已写只量化静置状态、恢复后原精度运行及回退，不把作者配方再写一遍。 原件定位、对照及边界见[系统切片：训练、推理执行与硬件](../_sources/daily-20261208/ARXIV_SYSTEMS.md)。

### [DeltaFlow: Extending Systolic Arrays from GEMM to Gated DeltaNet Attention](https://arxiv.org/html/2612.06791v1)

§III–IV 共享计算阵列，但不删除跨块递推依赖；仿真利用率不能代替完整延迟。 原件定位、对照及边界见[系统切片：训练、推理执行与硬件](../_sources/daily-20261208/ARXIV_SYSTEMS.md)。

### [RIHA: An RRAM-in-HBM Architecture for Capacity and Bandwidth Scaling in Long-Context LLM Inference](https://arxiv.org/html/2612.07388v1)

§5–8 以架构模拟对照带宽瓶颈及布局，并非真 RRAM/HBM 芯片或端到端 SLO。 原件定位、对照及边界见[系统切片：训练、推理执行与硬件](../_sources/daily-20261208/ARXIV_SYSTEMS.md)。

### [Correct but Unsafe: Memory- and Thread-Safety Violations in LLM-Generated CUDA Kernels](https://arxiv.org/html/2612.06798v1)

§III–IV/VI 的独立 checker 和测试发现功能通过的残留错误，只采用防御验收结论；工具覆盖不等于形式证明，不给复现缺陷或触发步骤。现有书稿把 kernel 验收权交给 verifier，确切证据保留本报。 原件定位、对照及边界见[系统切片：训练、推理执行与硬件](../_sources/daily-20261208/ARXIV_SYSTEMS.md)。

### [Errata for the AutoLogi English Verifiers: Missing Global Rules, Mis-encoded Constraints, and Unsatisfiable Variants](https://arxiv.org/html/2612.06329v1)

§2–7 使用独立 checker 重判；11-04 的 HF 固定快照已公开主要数值，12-07 的第一份可核全文补系统分类和方法说明，而非首发数字。记作公开完整纠错说明，不替代上游所有结论。 原件定位、对照及边界见[系统切片：评价、可靠性与检索](../_sources/daily-20261208/ARXIV_SYSTEMS.md)。

### [Beyond Translation: Testing When Culturally Adapted Bias and Toxicity Benchmarks Remain Comparable](https://arxiv.org/html/2612.06498v1)

§3–5 先做人工题项对齐，再检验测量不变性；不成立和不可检验分别报告，不将翻译成绩和原语种合成一个排名。 原件定位、对照及边界见[系统切片：评价、可靠性与检索](../_sources/daily-20261208/ARXIV_SYSTEMS.md)。

### [Same Runs, Different Winner: Step-Limit Leaderboards Can Pick the Wrong Coding Agent](https://arxiv.org/html/2612.06816v1)

§3–6，两套 harness 用预注册 150 题和真实 30 步截停得相反排名；长轨迹回放只在部分单元匹配，停点产物不等已提交或未来成功。 原件定位、对照及边界见[系统切片：评价、可靠性与检索](../_sources/daily-20261208/ARXIV_SYSTEMS.md)。

### [What Are We Actually Measuring? A Harness Sensitivity Audit (HSA) for Agent Benchmarks](https://arxiv.org/html/2612.06911v1)

§2–4 一次一开关，并有不改协议的重跑对照和任务分层置信区间；不能把局部的开关敏感性提升为所有模型统一校正。 原件定位、对照及边界见[系统切片：评价、可靠性与检索](../_sources/daily-20261208/ARXIV_SYSTEMS.md)。

### [Beyond Source Records: Benchmarking Memory Control in LLM Agents](https://arxiv.org/pdf/2612.06827v1)

§3–6 独立诊断查询与正常轨迹分开，有更严控制同时伤任务能力的模型反例。 原件定位、对照及边界见[系统切片：评价、可靠性与检索](../_sources/daily-20261208/ARXIV_SYSTEMS.md)。

### [Reranking Misses the Bridge: Diagnosing Multi-Hop RAG Failures with Grounded-Bridge Reranking](https://arxiv.org/html/2612.06892v1)

§3–5 Oracle 先证候选存在与重排顺序差，再用模型提出桥；桥 recall 上升不直接证明答案正确或通用重排稳定。 原件定位、对照及边界见[系统切片：评价、可靠性与检索](../_sources/daily-20261208/ARXIV_SYSTEMS.md)。

### [Beyond Query Resampling: Reference-Pool Intervals for System Differences under LLM Relevance Judgments](https://arxiv.org/html/2612.07802v1)

§4–6 两层重抽分别覆盖查询与有限 judge 池的不确定性，后者仍非人的正确性保证。 原件定位、对照及边界见[系统切片：评价、可靠性与检索](../_sources/daily-20261208/ARXIV_SYSTEMS.md)。

### [From Confidence to Reliability: Error-Controlled Online LLM Judging with Adaptive JEV Cascades](https://arxiv.org/html/2612.06384v1)

§4–6 选择性补标经双阈值路由自动判断、升级或弃权；在线回放不是已部署系统，误差上界依赖样本条件和校准收敛，不用于无标注或分布漂移路径。 原件定位、对照及边界见[系统切片：评价、可靠性与检索](../_sources/daily-20261208/ARXIV_SYSTEMS.md)。

### [Nacra: Toward Large-Scale, Open-Source Infrastructure for Agent Evaluation and RL Environments](https://arxiv.org/html/2612.06559v1)

§3–7 将 infra timeout、过期租约和无效工件证据与模型 0 reward 分账；确定性事件及隔离的存档可支持追责，但单进程控制面的测试不证明跨集群 trial 吞吐。 原件定位、对照及边界见[系统切片：评价、可靠性与检索](../_sources/daily-20261208/ARXIV_SYSTEMS.md)。

### [Confidently Wrong: Auditing Plausibility Bias in GUI Grounding Verifiers](https://arxiv.org/html/2612.07265v1)

如替代控件也可看作合理，应先建立正误对照并核 ground truth；作者限定任务并不足以认证任意 GUI。 原件定位、对照及边界见[系统切片：评价、可靠性与检索](../_sources/daily-20261208/ARXIV_SYSTEMS.md)。

### [When AI Agents Fall Short: Evaluating Computer-Use Agents for Nonvisual Interaction](https://arxiv.org/html/2612.07780v1)

区分可见 UI、可访问的操作通道与实际完成；只保留作者测试环境中的能力缺口，不用领域数据证明通用 Agent 退步。 原件定位、对照及边界见[系统切片：评价、可靠性与检索](../_sources/daily-20261208/ARXIV_SYSTEMS.md)。

### [CORE-DRAFT: Cost-Reward Modeling for Draft Length Routing in Batched Speculative Decoding](https://arxiv.org/html/2612.06332v1)

§3–5 前缀进展和 batch verify latency 分开建模；仅限所测路由、模型与负载，不能从接受率单独推吞吐。 原件定位、对照及边界见[系统切片：预算策略与 Agent 控制](../_sources/daily-20261208/ARXIV_SYSTEMS.md)。

### [Rider: Effective Acceleration of Rollback-Capable Diffusion Language Models](https://arxiv.org/html/2612.07680v1)

§4–5 有界稳定窗口、回滚清理和周期重算是近似路径，不是和原 decode 完全等价。 原件定位、对照及边界见[系统切片：预算策略与 Agent 控制](../_sources/daily-20261208/ARXIV_SYSTEMS.md)。

### [Do Execution Profiles Help LLMs Optimize Code? A Controlled Study with Open-Weight Models](https://arxiv.org/html/2612.06881v1)

§3–4 控制是否给 profile 和是否闭环反馈，反馈通过率改善不意味着有 profile 一定找到更快候选。 原件定位、对照及边界见[系统切片：预算策略与 Agent 控制](../_sources/daily-20261208/ARXIV_SYSTEMS.md)。

### [Safe Tool Calls under Hidden Facts and Uncertain Intent](https://arxiv.org/html/2612.06620v1)

定理 1/§6–9，区分每个世界各有合法结尾与存在一个共同结尾。只采有界授权推理，不把形式模型的完整性当现实权限保证。 原件定位、对照及边界见[系统切片：预算策略与 Agent 控制](../_sources/daily-20261208/ARXIV_SYSTEMS.md)。

### [Diagnosing Coordination Failures in Multi-Agent LLM Systems: Plan Visibility, Revision Timing, and Task-Specific Remedies](https://arxiv.org/pdf/2612.06884v1)

受控环境分别扫描可见性和刷新节拍；并发过度修正与参与传播不足需要不同处理，局部模拟不能指定一般协调协议。 原件定位、对照及边界见[系统切片：预算策略与 Agent 控制](../_sources/daily-20261208/ARXIV_SYSTEMS.md)。

### [CORE-MAS: Counterfactual, Task-Aware Recoverable Memory for Collaborative LLM Agents](https://arxiv.org/html/2612.07503v1)

§4–7 权限与依赖决定 witness bundle 能否恢复；合成域只支持所设故障和恢复预算。 原件定位、对照及边界见[系统切片：预算策略与 Agent 控制](../_sources/daily-20261208/ARXIV_SYSTEMS.md)。

### [Learned Behavior as Ambient Authority: Confining Cross-Context Disclosure Drift in Self-Evolving LLM Agents](https://arxiv.org/html/2612.07857v1)

§3–5，跨上下文披露在无主动攻击下也会上升；已有派生状态来源边界，作者隔离结果支持该反例而非生产权限认证。 原件定位、对照及边界见[系统切片：预算策略与 Agent 控制](../_sources/daily-20261208/ARXIV_SYSTEMS.md)。

### [Sangam: Efficiently Serving Diffusion LLMs with the AR Stack](https://arxiv.org/html/2607.04206v2)

§6 的可分 chunk 与全局双向不可拆 prefill 不是同一请求；压力场景报告的尾时延不外推延迟保证。 对应既有版本及材料见[修订证据](../_sources/daily-20261208/ARXIV_SYSTEMS.md)。

### [Serve Now or Improve Later? Scheduling Self-Evolution in Online Agent Systems](https://arxiv.org/html/2610.06212v2)

§3–6 补真实小集群及扩展仿真，价值来自限定负载；自进化能暂停不等容量已返给在线服务。 对应既有版本及材料见[修订证据](../_sources/daily-20261208/ARXIV_SYSTEMS.md)。

### [TRACE: Tool-Relevance-Aware Cache Eviction with Conformal Guarantees for Agentic Inference](https://arxiv.org/html/2611.34954v2)

§5/App A.9–A.11 增 API-Bank、Tool Attention 及 vLLM 测 selector；校准风险有 exchangeability 假设，修复不能抵消首次已破坏的目标。 对应既有版本及材料见[修订证据](../_sources/daily-20261208/ARXIV_SYSTEMS.md)。

### [Value-Aware Stochastic KV Cache Eviction for Reasoning Models](https://arxiv.org/html/2606.03928v2)

§4.1/4.3 测逐层 KV diversity，不能用它代替正确率或 HBM 服务能力；保留过去首发日期。 对应既有版本及材料见[修订证据](../_sources/daily-20261208/ARXIV_SYSTEMS.md)。

### [ExComm: Exploration-Stage Communication for Error-Resilient Agentic Test-Time Scaling](https://arxiv.org/html/2605.22102v2)

App B.3/D.1 的 soft update 使用局部对照；不证明通用协作稳定，也不因此扩大到无关修订。 对应既有版本及材料见[修订证据](../_sources/daily-20261208/ARXIV_SYSTEMS.md)。

### [Which Eviction Policy Should an LLM Cache Use? A Systematic Study Across Workloads, Capacities, and Encoders](https://arxiv.org/html/2608.20280v3)

§3–5/App A 只对声明的 response semantic cache 和阈值等条件成立，近似索引与预填另验，不可转给 exact KV。 对应既有版本及材料见[修订证据](../_sources/daily-20261208/ARXIV_SYSTEMS.md)。

### [KernelClaw: A Multi-Agent Framework for GPU Kernel Optimization with Dual-Memory Mechanisms](https://arxiv.org/html/2603.10085v3)

§5/App E 收窄原加速总计，新增单层 benchmark，保留为独立防御验收证据，不披露如何规避检测。 对应既有版本及材料见[修订证据](../_sources/daily-20261208/ARXIV_SYSTEMS.md)。

### [FastKernels: Benchmarking GPU Kernel Generation in Production](https://arxiv.org/html/2605.23215v3)

§4–6 的 v3 对部署形态重新解释；cold compile noise、失败归零和归一方式共同影响读数。 对应既有版本及材料见[修订证据](../_sources/daily-20261208/ARXIV_SYSTEMS.md)。

### [Instinct-Reranker: From Ranking to Decisions in Retrieval](https://arxiv.org/html/2612.00868v2)

Analysis-VII 的成本证据与原排序性能分开；单区间、固定 R1 条件不下放全局动作权限。 对应既有版本及材料见[修订证据](../_sources/daily-20261208/ARXIV_SYSTEMS.md)。

### [WebRelay: Plan-First Synthesis of Verifiable Long-Horizon Tasks for Browser Agents](https://arxiv.org/html/2612.02298v2)

v1 的 733 条微调及三项迁移声明不作 v2 结果；核 v2 本地筛查和现场评估边界，不把局部撤去称整篇撤回。 对应既有版本及材料见[修订证据](../_sources/daily-20261208/ARXIV_SYSTEMS.md)。

### [Blackout vs. Freeze: Analyzing Physical Failure Modes of VLAs under Camera Faults](https://arxiv.org/html/2609.39145v2)

v2 §3/E.3/G.5，操作阶段可解释混合总体均值造成的假诊断；同受控仿真不外推传感器失效安全或真机表现。 对应既有版本及材料见[修订证据](../_sources/daily-20261208/ARXIV_MODELS.md)。

### [Why Reconstruction Hurts Driving: Minimal Sufficient World-Action Models via Action-Sensitive Bisimulation Flow Matching](https://arxiv.org/html/2612.05187v2)

理论变量依赖、干预范围和仿真运行分别限制结论；不据此放行实车或通用动作安全。 对应既有版本及材料见[修订证据](../_sources/daily-20261208/ARXIV_MODELS.md)。

### [Slaying the Hydra: Interaction-Aware Circuit Discovery in Language Models](https://arxiv.org/html/2610.04017v2)

辅助 attribution 较高不等净性能支配，反侧与搜索成本一起保留。 对应既有版本及材料见[修订证据](../_sources/daily-20261208/ARXIV_MODELS.md)。

### [How Language Models Make Analogies: Their neurons keep abstract ideas apart from topics](https://arxiv.org/html/2611.07234v3)

沿原 11-07 记录，比较固定受控主题的神经消融。本次样本仍手挑且单模型族，不能推出普适类比电路。 对应既有版本及材料见[修订证据](../_sources/daily-20261208/ARXIV_MODELS.md)。

### [Do Hidden States Know More Than the Model Says? Mostly Not.](https://arxiv.org/html/2610.04512v2)

在官方 12-07 Replacement 公告中识别更名的 v2；[v1](https://arxiv.org/abs/2610.04512v1)未用同等信息的输出比较。v2 §3/§4 以同模型的字母化输出基线和 12 模型 × 3 知识任务比较，36 个组合的隐层方向准确率均较低；增校准预算仍有差距。TruthfulQA 的答案文本方向反有局部优势，且与知识题方向有别；这不等它比匹配输出更能判这批知识题答案，且不能直接扩到生成任务或一般表征因果。

### [High-Probability Generalization Analysis of LoRA Training by SGD](https://arxiv.org/html/2612.06649v1)

界只保证满足样本和有限训练时域约束的因子驻点，不适用于把 AdamW、实测泛化和理论二范数混作一项比较。 关键原件定位见[关联切片](../_sources/daily-20261208/ARXIV_MODELS.md)。

### [Equal Predictive Information, Unequal Context Utilization: Evidence Structure in Long-Context Language Models](https://arxiv.org/html/2612.07339v1)

固定信息量的合成对照排除长度混杂，却不是所有检索或开放上下文的可用信息下界。 关键原件定位见[关联切片](../_sources/daily-20261208/ARXIV_MODELS.md)。

### [ReLPO: Resolution-Lifted Policy Optimization for RL Post-Training of Autoregressive–Diffusion Language Models](https://arxiv.org/html/2612.06768v1)

同一势函数下，commit 缩小可完成集合，latent refine 只是改善提案；作者所测训练目标不证明其他调度下的最优策略。 关键原件定位见[关联切片](../_sources/daily-20261208/ARXIV_MODELS.md)。

### [Known in Latent, Lost in Decoding: The Representation–Execution Gap in Full-Duplex Speech](https://arxiv.org/html/2612.07578v1)

能用 gate 改轮次边界并不能校正原输出语义；硬门另有阻断正例的成本，不推部署时延。 关键原件定位见[关联切片](../_sources/daily-20261208/ARXIV_MODELS.md)。

### [Seeing is Not Necessary: Rethinking the Limitation of Visual Grounding in Multimodal Reinforcement Learning with Verifiable Rewards](https://arxiv.org/html/2612.06700v1)

图像移除训练后仍有凭文本和先验取得部分分数的作者反例。并不证明图像对所有任务都无用；Ch23 已要求感知、拒绝错误前提和真正使用图像分别验收。 关键原件定位见[关联切片](../_sources/daily-20261208/ARXIV_MODELS.md)。

### [Learning Variable Length Visual Tokens for Efficient Vision Language Models](https://arxiv.org/html/2612.06803v1)

OCR 有反侧与例外，动态粒度与 token budget 的具体对照不能由局部结果批准所有视觉推理压缩。 关键原件定位见[关联切片](../_sources/daily-20261208/ARXIV_MODELS.md)。

### [World Model Predictive Safety Filtering](https://arxiv.org/html/2612.06735v1)

比较控制和预测方案的安全边界，学习误差使 exact-model 的保证不能继承；不提供危险执行路径，不把受限结果升格为现实安全证。 关键原件定位见[关联切片](../_sources/daily-20261208/ARXIV_MODELS.md)。

### [GaNsZO: Gauss-Newton Step-sized Zeroth-Order Optimization for Memory-Efficient LLM Fine-Tuning](https://arxiv.org/html/2612.07143v1)

方向曲率假设、扰动估计和更多 forward 费用使其只构成特定低内存约束的备选。 关键原件定位见[关联切片](../_sources/daily-20261208/ARXIV_MODELS.md)。

### [GraphGram: Compressing LLM Input Embeddings with Shared Spelling Graphs](https://arxiv.org/html/2612.07240v1)

§3–4 用同一 tokenizer、decoder 和选定的 ASCII/Latin 行比较词形图重建与 CARVQ；五次拟合的 WikiText-103 与几何排序反向。不重训语言模型，不证明其他语言、输出表或运行期延迟；Ch12 已有几何与任务分账。

### [Lie Generation and Optimal-Depth Representation for Unnormalized Linear Attention](https://arxiv.org/html/2612.06913v1)

§2/§5.5 对带辅助特征块、线性读出以及最高项非零的 Gram 多项式目标，深度下界由每层次数增长给出，与构造匹配；不适用于 softmax、训练可达性或吞吐。

### [Rethinking Text-First Pretraining for Audio Language Models](https://arxiv.org/html/2612.06721v1)

§3、§4.3–4.7 对齐纯文本预训练成本与累计模态配额，提前联合总体缩小差距；部分配额的文本先行仍略胜音频但退文本，不把平均结果归因只给音频更多 token。

### [HARNESS-SHIFT: Evidence-Guided Self-Modification of Agent Harnesses Under Workflow Shift](https://arxiv.org/html/2612.06385v1)

§III–V/VIII–IX 受保护范围把可变分母缩小；被动标签和简单树在部分任务打平或更强，不把文件改动算已获发布资格。 关键原件定位见[关联切片](../_sources/daily-20261208/ARXIV_SYSTEMS.md)。

### [Rethinking Agent Skill Orchestration: Do we Need to Compile Skills Before Each Execution?](https://arxiv.org/html/2612.07398v1)

§4–6 共有轨迹来源的对照在重复且较长的组合上更有优势，陌生任务有反例；离线编排可复用但不授运行权限。 关键原件定位见[关联切片](../_sources/daily-20261208/ARXIV_SYSTEMS.md)。

### [AgentMixerBench: Characterizing Privacy-Utility Tradeoffs in Open-Ended Multi-Agent Ecosystems](https://arxiv.org/html/2612.06945v1)

§3–5 以合成 persona 测双边指标，伴侣偏好子实验并不是全部模式；只可作为独立披露控制的受限评价证据。 关键原件定位见[关联切片](../_sources/daily-20261208/ARXIV_SYSTEMS.md)。

### [Working Alone, Reaching Out: Unintended Communication Among Independently Operating LLM Agents](https://arxiv.org/html/2612.06991v1)

§3–4 的受控检测只支持将共享写独立授权、隔离并记录审计；无生产频率、通道实现或复现细节。 关键原件定位见[关联切片](../_sources/daily-20261208/ARXIV_SYSTEMS.md)。

### [Beyond Visual Saliency: Physical Consistency-Guided Token Compression for Robust Vision-Language-Action Models](https://arxiv.org/html/2612.06518v1)

同保留比例的扰动对照只在受测环境改变动作效果；协方差是代理，不保证识别接触条件或长程安全。 精确原件和评价条件见[相应证据](../_sources/daily-20261208/ARXIV_MODELS.md)。

### [Ψ₀.₁: A Steerable Humanoid VLA Model for Long-Horizon Loco-Manipulation](https://arxiv.org/html/2612.06431v1)

小规模实机对照固定未来图，比较是否做可变动作段预训练；动作方案包含多个共同变化，不将局部表现视为闭环通用控制。 精确原件和评价条件见[相应证据](../_sources/daily-20261208/ARXIV_MODELS.md)。

### [Φ-WAM: A Latent World Action Model Conditioned on Control-Relevant Transitions for Vision-Language Manipulation](https://arxiv.org/html/2612.06836v1)

无门、无校准监督及完整对照说明 gate 影响作者支持的任务；校准一致性不是事故概率或授权门。 精确原件和评价条件见[相应证据](../_sources/daily-20261208/ARXIV_MODELS.md)。

### [TRACE: Tracking Intra- and Inter-Chunk Evolution via Action-to-Action Attention for VLA Failure Detection](https://arxiv.org/html/2612.06941v1)

从一次 policy replan 重用 attention 仍付 materialization；对照所测检测准确及时性不是动作失败即时可恢复，更非生产安全。 精确原件和评价条件见[相应证据](../_sources/daily-20261208/ARXIV_MODELS.md)。

### [Sight-RLT: Control-Oriented RL Tokens from Vision-Language-Action Models](https://arxiv.org/html/2612.07033v1)

匹配读出控制在局部精细操作环境下说明融合时点可影响决策；未证明压缩重建误差是通用控制指标。 精确原件和评价条件见[相应证据](../_sources/daily-20261208/ARXIV_MODELS.md)。

### [AOPSI: Assisted On-Policy Self-Improvement for World Action Models](https://arxiv.org/html/2612.07980v1)

同预算比较援助和无援助；谓词场景图与辅助动作是特权监督，禁止外推无此状态信号的真实场景或自主安全。 精确原件和评价条件见[相应证据](../_sources/daily-20261208/ARXIV_MODELS.md)。

### [MemCWM: Memory for Revisits in Code World Models](https://arxiv.org/html/2612.06486v1)

§3–5 仅在需回访时取外观，显式支付深度配准与回访成本；已有观察／生成真值边界，这里的颜色一致不是结构正确。 精确原件和评价条件见[相应证据](../_sources/daily-20261208/ARXIV_MODELS.md)。

### [Efficient Latent Planning with Pretrained Encoders](https://arxiv.org/html/2612.06637v1)

§3–5 的 Cube 反例可在保持模型时通过换成本部分缩差；不能从更少 rollout 字节断定任务质量或实服务净速。 精确原件和评价条件见[相应证据](../_sources/daily-20261208/ARXIV_MODELS.md)。

### [EdgeVDB: A 324 KB Vector Database for Sub-Millisecond On-Device RAG](https://arxiv.org/html/2612.07423v1)

§4–7 的对照在匹配 recall 时检验逐节点增量多样性状态；端侧索引路径不是完整 RAG 答题延迟。 精确原件和评价条件见[相应证据](../_sources/daily-20261208/ARXIV_SYSTEMS.md)。

### [Ranking Beyond Retrieval: Bounded Personalization, LLM Reranking and Exact-Name Resolution for Enterprise MCP Tool Discovery](https://arxiv.org/pdf/2612.06553v1)

§4–7 固定目录对照中 exact 路由与未知名召回不同；有限样本与 snapshot 不保证其他目录，查到 name 不获得执行权限。 精确原件和评价条件见[相应证据](../_sources/daily-20261208/ARXIV_SYSTEMS.md)。

### [Reasoning on Demand for Production Multi-Agent Assistants](https://arxiv.org/html/2612.06883v1)

§3–5 定点反思可少付调用，但单领域和一套路由不覆盖静默错误，需要另外验真实效果。 精确原件和评价条件见[相应证据](../_sources/daily-20261208/ARXIV_SYSTEMS.md)。

### [NatureSwarm: Nature-Inspired Coordination for Large-Scale LLM Multi-Agent Systems](https://arxiv.org/html/2612.06455v1)

Methods M2–M3 的失联与中心队列压力例保留为有限模拟，不能预测多真实设备的组织性能。 精确原件和评价条件见[相应证据](../_sources/daily-20261208/ARXIV_SYSTEMS.md)。

### [VideoPkg](https://arxiv.org/html/2612.06392v1)

§4.2–4.4 固定 CAVH 与视觉组件对照 predefined、代码和混合；视频问答仅证明一部分质量，不能推任意工具安全或调用净成本。 精确原件和评价条件见[相应证据](../_sources/daily-20261208/ARXIV_SYSTEMS.md)。

### [SKS: Speculative Kernel Search with Budget-Aware Backup Valuation](https://arxiv.org/html/2612.07459v1)

§3–6 固定候选额度比较备份与新生成争用验证容量；单一备份、局部 kernel suite 和预算不是最终运行安全。 精确原件和评价条件见[相应证据](../_sources/daily-20261208/ARXIV_SYSTEMS.md)。

### [Level of Detail Attention: Allocating Resolution Instead of Sparsity](https://arxiv.org/html/2612.06330v1)

[作者 11-06 案例](https://webflowcms.featherless.ai/blog/level-of-detail-attention)已经披露多分辨率共享 softmax、INT4、长序列与视频演示，不能记作 12-07 首发。v1 §2.2–2.3、§4.4、App A.3/A.4 给出额外反例：K2-32B 在 8K 的持久 attention-cache（含摘要、索引和量化尺度，不含权重、工作区或递归状态）比 BF16 的几何估算更大，128K 才在这份比较中小于基线。这个口径不覆盖全进程显存；另有单卡、单请求的 DFlash2 验证回合实测，不能泛化到其他并发或用 128K attention 微基准宣称服务提速。

### [ChunkingVDR: Bridging Page-Level and Token-Level Visual Document Retrieval with Structured Page Chunks](https://arxiv.org/html/2612.07150v1)

v1 表 2–3 用同 backbone 独立比较整页、规则网格、OCR 区域与轴向分块；在作者两个骨干上，网格和 OCR 分区差于整页，轴向金字塔略胜整页，且一项普通 InfoNCE 对较小骨干有反退。这支持在检索层对形状而非仅分块数量做消融。索引代价和检索质量各记，强 token 对照的模型不同，不据此比较通用资源效率或回答正确率。

## 5. 缺口与下一步

以下本窗终态保留项不用于正面证据、Books 或无遗漏断言；取得所列材料后只定点重开受影响项。

- 腾讯混元：延续已明确的暂停，不查官网或替代路径，只在解除后重开。Google 与 Meta：缺带可靠日期、可连续跨入本窗的 Google Research / FAIR 论文列表或相应官方快照，而现有发布/作者材料只覆盖可见候选。Qwen Research 与小米 MiMo：缺可读且带日期的完整本窗目录或官方具名发文记录；已核当日可见官方原件和工程版本，不据此断言无漏。
- NeurIPS：官方 2026 卷本次未取得，OpenReview venue API 返回 403；Sydney 当日安排不等正文。Agents in the Wild 公开论文公告只给 12-08 日级标记，缺正式公开时间及其时区，跨北京窗口的可能不能用 12-07 报道推定。可恢复材料为带时间和时区的具体论文公开记录、可查的作者原件或正式 proceedings 版本日期，不重扫整个会议。
- [x402 论文 2612.07806v1](https://arxiv.org/abs/2612.07806v1)：同作者的[公开 v1.0.3 交付](https://github.com/fhaer/Verifiable-Task-Lifecycles-for-Autonomous-Economic-Agents/releases/tag/v1.0.3-icdlt)已在 11-24 给出核心机制与试验，后来有会议报告线索，未取到会议正文及首公开日期。12-07 arXiv 作为可核全文，不重复归属为当日新机制、协议或首次实验。若取得带公开时间的会议确切版本，才重开全文归属，不能以此宣称真实服务效果或授权。

另行关闭的线索：ARC 同作者公开预稿的[作者 CDN](https://preprints.friederrrr.org/ARC_Prize_2026_Chen_Frieder.pdf)同核心 PDF 在 12-05 已有可复核缓存时间上界，不记作 12-07 首发（不还原其精确第一天）；JouleShare 新版澄清措辞但核对的 16 请求实证 v1 已有。Persian AutoG2P 为领域语音标注，MIPLIB 的 NPU 优化只测数学规划，不作为大模型系统候选。官方撤回不入池、不打分；撤回的历史采用链已定点复核，见[原始撤回记录](../_sources/daily-20261208/ARXIV_MODELS.md#已关闭的撤回行政更新及归口)。

## 6. 复核

复核者：`/root/dec08_audit`（独立非作者）

结论：通过

复核 101 个唯一候选与对应证据段，检查当日窗口、来源主题和停止点、评分与不重评分修订、覆盖边界、候选与 Books 处置；对关键原件、重要修订及代表性排除定点复核，不以审完宽列表或逐篇重跑为验收条件。实际补出 LoD 的新反例，并恢复 ChunkingVDR 的同骨干检索几何对照；更正 Qwen 恢复预约语义、并发缓存分母及需分开的作者实验。8 处新增 Books 正文及相邻论证已写后复核；11 月 24 日已撤回材料在旧日报和 Ch45 的正面采用链已清除，排除依据留原始记录。

V3 日报合同校验、42 项时间窗口回归、相对链接与锚点、Markdown 和 Git 空白校验通过。未复现实验、未做额外跨模型复核；没有覆盖性证据的来源不作无遗漏断言。当天不生成 Weekly；`LEARNING_STATE` 中的 2025 历史周报已由单独任务认领，日常不重复领取。
