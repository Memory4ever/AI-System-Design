# Daily Research — 2026-09-12

**规范：** V3

**窗口：** 2026-09-11T09:00:00+08:00 ～ 2026-09-12T09:00:00+08:00

**窗口说明：** 按用户授权保留原滚动窗及既有候选日期、评分、链接和有效证据，只补遗漏。

**补充窗口：** 2026-09-11 ～ 2026-09-11

**冻结候选日期：** [补查前原报告](../_sources/daily-20260912/baseline-before-supplement-20261121.md)

**状态：** 完成

**Books：** 纳入本次

**检查时间：** 2026-11-21T22:16:34+08:00

## 1. 结论

原滚动窗已验收的 Habitat 工程报告和 Ch57 整合保留。09-11 北京自然日把当天早于 09:00 的 arXiv 公告纳入补查；其中 6 个有明确机制增量、未在相邻日报列为候选的论文家族，连同 Qwen Code 同日预发布的 1 个实质版本事件，新增 7 项。合计 8 个家族，均已完成相应证据审阅；原 Ch57 不动，本次新写 Ch49 一处，其余新增只报告受测机制。补查已通过独立终审。

最重要的新增区分是：先约束归约的数值行为，再在能证明与参考一致的 kernel 中调优，不必冻结每个物理 tile。多模态 KV 的短窗 key 定标较有实证，分模态 value 旋转却并非每项指标都改善；OPD 门控的初筛优势在三种子复核中变小，不能用于选择普适默认。两种世界模型工作分别约束新视角中的证据读取和单图重建中子场景的回接；它们没有验证物理世界状态。FARM 的低读出延迟也不等于完整监控或干预链路时延。

## 2. 来源覆盖

只补每日来源和具名预发布；[原发现记录](../_sources/daily-20260912/DISCOVERY_20261121.md)保存分类展示数，[来源与筛选回执](../_sources/daily-20260912/SUPPLEMENT_20261121.md)保存日期、停止位置和抽检依据。原滚动窗的来源结论及 09-12 00:00 客户案例仅保留在原范围，不并入补窗。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [官方 RSS](https://openai.com/news/rss.xml) 用北京时间日过滤 1,421 项的日期字段；Habitat 去重，另一个当日标题为 AI for Science 应用 | 已检查 | 无；不扩研究目录 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research) 的原页日期越过 09-15 → 09-09，未见 09-11 项 | 已检查 | 限原页公开日期字段 |
| SRC-GOOGLE-AI | [DeepMind RSS](https://deepmind.google/blog/rss.xml)及[Google Research RSS](https://research.google/blog/rss/)各 100 条，后者 ToolGrad 为旧论文再公开 | 已检查 | 不以 RSS 否定无日期出版物 |
| SRC-META-AI | [Publications 第 1 页](https://ai.meta.com/results/?content_types%5B0%5D=publication)与[第 2 页](https://ai.meta.com/results/?content_types%5B0%5D=publication&page=2)；第 2 页可核日期跨 09-24 → 09-07 → 09-06，无目标日卡 | 已检查 | 限有日期的公开目录可见结果；不再沿用原首页空壳判断 |
| SRC-QWEN | 双语[官方研究目录数据](https://qwen.ai/api/v2/article/retrieval?type=qwen_ai&language=en-US)跨 09-18 → 09-03；[npm](https://registry.npmjs.org/@qwen-code%2Fqwen-code)命中 1 项，与具名 GitHub tag 同一发布事件 | 已检查 | 仅核该具名预发布及明确基线，不遍历版本 |
| SRC-DEEPSEEK | [更新日志](https://api-docs.deepseek.com/zh-cn/updates/)跨 10-17 → 09-10 V4.1-Flash → 08-21，无目标日发布 | 已检查 | 无 |
| SRC-MOONSHOT | [平台 Blog](https://platform.kimi.com/blog)可见日期回到 2025；[Kimi CLI Releases](https://github.com/MoonshotAI/kimi-cli/releases)跨 09-21 → 09-01；[Kimi Code npm](https://registry.npmjs.org/@moonshot-ai%2Fkimi-code)未命中本日 | 受阻 | 组织仓库 API 限流，不能宣称完整组织 release 为零 |
| SRC-TENCENT-HUNYUAN | 平台已停止本次动态 Research 访问；本轮不检查该站或改用其他入口 | 受阻 | 未取得补窗日级列表；不记为零条目 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)页面未定位 09-11 公开日；目录中 09-10 `updatedAt` 是条目编辑字段。[发布说明](https://docs.z.ai/release-notes/new-released)跨 10-10 → 08-26 | 受阻 | 可见目录无目标日；组织仓库补充入口限流 |
| SRC-BYTEDANCE-SEED | [Research/Blog](https://seed.bytedance.com/en/research)可见日级卡从 08-05 往下；[Publications](https://seed.bytedance.com/en/public_papers)跨 09-19 → 09-01 | 受阻 | 可见目录无目标日；组织仓库补充入口限流 |
| SRC-BAIDU-ERNIE | [官方研究/博客入口](https://ernie.baidu.com/research/)日期卡跨 11 月与 05-09 | 受阻 | 公开页不是完整日级档案，仓库 release API 限流 |
| SRC-XIAOMI-MIMO | [Paper/Blog](https://mimo.xiaomi.com/)延续原 Paper 日期可核至 06-29 的覆盖，当前 Blog 卡未能恢复补窗日级日期 | 受阻 | 组织仓库限流；不可宣称目标日零命中 |
| SRC-MINIMAX | [中](https://www.minimaxi.com/blog)/[英](https://www.minimax.io/blog)研究目录日期 10-19 → 08-13；[Code 技术目录](https://code.minimax.io/docs/techblog.md) 09-22 → 09-19 后结束 | 受阻 | 所列目录无当日项，组织仓库补充入口限流 |
| SRC-ARXIV | [官方 Catchup](https://arxiv.org/catchup?subject=cs.CL&date=2026-09-11) 的 12 个目标类别；只处理补窗主线漏项、跨类合并、与相邻报告定点比对身份 | 已检查 | 六个新增家族均在官方 New 分组；宽列表不计候选，不展开普通修订史 |

## 3. 候选与判断

评分依次为 Design Delta、System Reach、Durability。只有通过项目贡献筛选的材料才进入本表；Cognition 客户案例属于 pre-denominator closure，不以零分伪装成候选。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Rapidly scaling online storage to serve over 1 billion ChatGPT users](https://openai.com/index/scaling-storage-one-billion-users-part-one/) | 2026-09-11T18:00:00+08:00 | 平台控制权从嵌入式 client policy 迁移为集中服务，并揭示集中化后的运行时反馈环；3 + 3 + 3 = 9 | 深入完成 | 整合 — `PLATFORM-FOUNDATIONS` [Ch57](../../../../books/part-06-ai-infrastructure/57-what-is-ai-platform.md) |
| [Taming Bitwise Behavior in GPU Kernels with Tensor Core: Black-Box Reconstruction, Compiler Enforcement, and Static Verification](https://arxiv.org/html/2609.11356v1) | 2026-09-11 | 以固定归约树解开 layout 自由，再用编译后参考签名限制 autotune；2 + 2 + 2 = 6 | 深入完成 | 整合 — `INFER-TENSORRT-LLM` [Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md#容差逐位确定性与依赖隔离是三份合同) |
| [OmniKVQuant: KV Cache Quantization for Omni-LLMs](https://arxiv.org/html/2609.11582v1) | 2026-09-11 | key 时间邻域和 value 模态分组接受不同量化处理；2 + 2 + 2 = 6 | 标准完成 | 仅报告：两个 Omni 型号的 codec 与解码证据 |
| [A Unified Per-Token Gating Family for On-Policy Distillation: FKL/RKL Mixing with Multi-Channel and Bias Coefficients](https://arxiv.org/html/2609.11768v1) | 2026-09-11 | 用训练时门控均值匹配静态 KL 对照，区分动态分配与平均混合比例；2 + 1 + 2 = 5 | 标准完成 | 仅报告：短输出分类的探索性方向，不新增通用门控方案 |
| [World in World: Explore the World with World Models](https://arxiv.org/html/2609.11548v1) | 2026-09-11 | 冻结视频骨干在同次去噪中消费带时空与可见性身份的多源证据；2 + 2 + 2 = 6 | 标准完成 | 仅报告：特定重渲染与历史重访消融，未验完整成本 |
| [Recursive Code World Models: Building Complex Worlds through Recursive Scene Programs](https://arxiv.org/html/2609.11499v1) | 2026-09-11 | 对齐镜头下子程序递归返回后，重新检查父级可渲染组装；2 + 1 + 2 = 5 | 标准完成 | 仅报告：单视图可执行场景重建，不作一般动态世界模型结论 |
| [FARM: Reading Failure Signals from the Internal Predictive States of a Frozen Robotic World Model](https://arxiv.org/html/2609.11445v1) | 2026-09-11 | 用冻结预测状态做在线失效读出，并区分新任务直接复用与有标签适配；2 + 2 + 2 = 6 | 标准完成 | 仅报告：限定状态可读和检测监督，未验证控制干预 |
| [Qwen Code v0.23.3-nightly.20260910.c46cb85cf2](https://github.com/QwenLM/qwen-code/releases/tag/v0.23.3-nightly.20260910.c46cb85cf2) | 2026-09-11 | 原始用户提交与组装后的请求分开，使自动回忆只消费有明确来源的提交；2 + 2 + 2 = 6 | 深入完成 | 仅报告：此制品内显式来源门控的修正，未升格为所有 ACP/记忆权限保证 |

## 4. 证据与知识整合

### [Rapidly scaling online storage to serve over 1 billion ChatGPT users](https://openai.com/index/scaling-storage-one-billion-users-part-one/)

旧方案是共享 Python client library：在产品少、调用方集中且协议稳定时，它避免额外网络 hop，也便于快速扩展。报告描述的约束变化是服务数量和区域策略增长后，路由、shadowing、访问控制与兼容迁移必须随 client 发布；一次无关服务回滚可重新带回有缺陷的旧 client 并造成 outage。Habitat 因而迁移为集中服务，把 deployment、observability、ACL、auditing、data residency、routing 与 rate limit 收到同一控制点，client 退化为薄接入层。这支持的长期判断是：平台边界应随策略和恢复状态的 ownership 迁移，而不能把“已有公共 SDK”误认成控制面已经统一。

集中化并没有消除复杂度。报告给出两条可定位的失败机制：CPU-heavy 或没有 jitter 的周期后台任务会阻塞 Python event loop 并同步制造 tail spike；`aiohttp` 的 LIFO 连接复用会把新工作持续送给刚释放连接的慢后端，形成亚稳态过载，FIFO 或更显式的服务端均衡可以打断反馈，但会保留更多连接和调度状态。多进程扩展还会放大到下游的连接数，因此系统需要 event-loop delay、队列、连接分布和下游饱和度，而不能只看平均 CPU 与吞吐。受限 NoSQL API 保持主路径可预测，复杂查询通过隔离视图处理，是性能边界与 escape hatch 的共存方案。

证据来自厂商对自身生产系统的工程报告，能支持架构、故障与演进事实，但没有独立复现。文中的 `70M+ requests/s`、`1B+ weekly users`、`500PB` 以及 Rust 相对 Python 的 `6x CPU`、`15x memory` 数字缺少完整 hardware、请求长度、batch、concurrency、SLO 与 evaluator 合同，不能外推为通用性能结论，也不能据此断言 Rust 必然优于 Python。正文因此只吸收控制权、反馈环和共存边界，没有吸收 headline benchmark。

对应 Books 写回位于 [Ch57 控制权迁移](../../../../books/part-06-ai-infrastructure/57-what-is-ai-platform.md)：先说明 client library 的合理条件，再写约束变化、服务化机制、收益、集中化代价、新 failure mode 与 client-only fallback；没有另建产品或论文摘要段落。

### [Taming Bitwise Behavior in GPU Kernels with Tensor Core: Black-Box Reconstruction, Compiler Enforcement, and Static Verification](https://arxiv.org/html/2609.11356v1)

exact-v1 §5–7/T3：固定平衡结合树使线程/warp 布局可独立变化；局部重排可避开跨 warp 同步，却要计入 layout 转换、寄存器和实测成本。检查器从可重建的数据流恢复元素、结合和计算语义，只把与参考静态签名同类的候选送入实测；不可重建或复杂循环保守隔离，可能排除实际等价版本。作者在 GB300 的 51,152 个配置及 gfx942 的另 4,500 个配置中以有限输入核验所签集合，未观察到错误合并；这不是任意输入均经过运行验证、任意 ISA 互换或整引擎批不变性。Ch49 原已有冻结和容差两侧，新增的是“保守资格判断先于调优，仍可保留组内物理自由”；已写进上表正文位置并独立读回，未复现。

### [OmniKVQuant: KV Cache Quantization for Omni-LLMs](https://arxiv.org/html/2609.11582v1)

exact-v1 §2.2–3.3/T3–6 把 key 的时间漂移与 value 的模态几何拆开：32-token 连续分组做 key 定标，使用 309 条 VGGSound 校准样本为不同模态拟合 value 旋转；Triton decode 直接消费压缩 cache。T6 同模态内打乱仍不及连续窗口，支持时间邻近而非只看模态；T4 Qwen3-Omni 的选择题加入 value 旋转反降 91.2→90.6（FP16 归一百分比），captioning 则 78.1→83.4。对照是同推理管线的 K2/V2 TurboQuant 和 FP16，受测 Qwen2.5-Omni-3B/A100 与 Qwen3-Omni-30B-A3B/H200，贪婪解码、样本最长一分钟；选择题只解码一 token，三项 captioning 使用作者指定 LLM judge。K2/V2 不是物理准确 2 bit/element，T3 配 MXFP4 metadata 的所报告预算为 2.258；未披露完整的请求并发、服务 SLO 或统一 kernel 时延，亦未核实 artifact 执行。不把该模型特定的校准方式提升为通用 cache 格式。

### [A Unified Per-Token Gating Family for On-Policy Distillation: FKL/RKL Mixing with Multi-Channel and Bias Coefficients](https://arxiv.org/html/2609.11768v1)

只读窗内 exact-v1 §3、§4.5、§5–§7；后续 v2 不并入。Qwen3-32B 教师和 4B 学生在 TweetEval 短输出任务中，把熵、不确定性、偏置和 gap 放到同一门控坐标；同幅度单通道限制不是原方法的完整复现。用训练中动态门控的均值作为静态基线的混合系数，控制“只是 RKL/FKL 平均权重不同”，并未固定每步梯度或所有优化动态。单种子枚举 19/26 偏正且共享数据与配置结构，九组选择性三种子配对变小且不显著。它提供可复用的实验对照思路，不支持长生成、普遍优胜或用这些计数确定生产训练默认值。

### [World in World: Explore the World with World Models](https://arxiv.org/html/2609.11548v1)

exact-v1 §3–§4/T1–2 把源视频、投影、补全几何和窗外历史编为带相机、时间、支持域/开放时段的干净证据；同一去噪前向中按对应关系读原 self-attention，再对各证据的互补响应调权，不额外增加完整去噪网络评估次数。但还要付投影、对应检索、额外 attention 和历史 KV 的费用。DAVIS/OpenVid-1M 对照使用相同源视频和相机路径，但基线各自 checkpoint 和原生帧数并不相同；DAVIS 的移除 warp 影响显著大于移除两个引导插件，旧历史重访主要是定性展示。只支持冻结模型的重渲染证据接口；没有完整硬件、吞吐、服务 SLO 证据，不认证实时或物理一致性。

### [Recursive Code World Models: Building Complex Worlds through Recursive Scene Programs](https://arxiv.org/html/2609.11499v1)

exact-v1 §3、§4.1–4.3/T2、§5 把局部子场景独立细化与父级重新渲染后的错位修正连起来，关键是共享镜头对齐和父级有机会复查回接，不只是加深 agent 递归。四种方法使用同一 gpt-6-astra/high 设置，但 RCWM 每子节点独立会话，未证明与基线计算或调用预算匹配。两场景单次消融中自由深度提升 medieval-village，而 school-block 的固定两层更好；指标多针对参考图/局部裁剪。不可见几何、绝对尺度、交互物理、收敛和完整成本都未闭合，故只记录静态重建分支。

### [FARM: Reading Failure Signals from the Internal Predictive States of a Frozen Robotic World Model](https://arxiv.org/html/2609.11445v1)

exact-v1 §III、§IV-C–IV-E/TIII–IV：冻结 VLA-JEPA 状态接 33,985 参数监督读出，当前及过去的逐步分数取累计最大值，防止把后续帧纳入当时判定。与匹配预算的数个检测基线相比，Seen 有优势；完全排除监督的 Strict-Unseen 上，任务无关的 STAC-Single 零样本更好。目标样本标签可通过只更新 readout 修正部分偏移，不等于策略改进或干预有效。RTX 5090 的 0.2256 ms 是已经驻留的状态、batch 1 下的读出均值，不含预测器、状态抽取、预处理、传输和控制器；依赖内态访问和标注，未授权安全闭环或线上延迟保证。

### [Qwen Code v0.23.3-nightly.20260910.c46cb85cf2](https://github.com/QwenLM/qwen-code/releases/tag/v0.23.3-nightly.20260910.c46cb85cf2)

[稳定版 v0.23.3](https://github.com/QwenLM/qwen-code/releases/tag/v0.23.3)的发布日是北京时间 09-10，且其说明未列该三条补丁；此行处理随后预发布对已公开代码的打包采用，不宣称首次提出机制。[#11455](https://github.com/QwenLM/qwen-code/pull/11455)与其[补丁](https://github.com/QwenLM/qwen-code/pull/11455.patch)显示：原始提交与 host 改写、附件扩展及模型上下文分开，经显式来源声明后才发布给原始输入 hook；普通排队保持该身份，背景任务与工具结果续接不自动触发回忆。作者报告在 macOS 的 daemon 链验证了拒绝未声明调用及同一续接不重复查询；这是 upstream 特定测试，不是我们复现或通用客户端授权审计。[#11472](https://github.com/QwenLM/qwen-code/pull/11472.patch)和[#11145](https://github.com/QwenLM/qwen-code/pull/11145.patch)仅作为同版的有界通道恢复和启动顺序背景，不新增评分项；不采恢复消息副作用、端到端可靠性或攻击相关推论。

## 5. 缺口与下一步

本窗终态保留项不用于正面证据、Books 或无遗漏断言。混元为平台停止，须平台明确允许且原官方补窗列表可用才定点重开；不得绕查。Moonshot、Z.ai、Seed、ERNIE、MiMo、MiniMax 各自补充 release/组织入口限流，MiMo Blog 另缺稳定日级字段。定点重开条件是对应具名的重要发布或可判日级的官方档案到达，只检查北京时间 09-11 的受影响来源。原滚动窗限制另保存在原报告；本次无普通待办。

## 6. 复核

原滚动窗由 `semantic_review_sep_w37` 复核通过，其范围及结论保存在补查前原报告，不作为补窗完成声明。

复核者：独立复核（非作者）
结论：通过

确认六个 arXiv 家族在 09-11 New 分组，Qwen 官方预发行 UTC 09-10 22:00:09 属当日北京时间，原 Habitat 家族与证据不动。同版只是采用已经公开的修复；区分原始提交、背景续接和通用授权。Ch49 经实际读回，约束归约语义后只在同类候选内调优；局部样本和两架构各自验证不代表整引擎批不变。其他研究保留多模态量化反侧、OPD 三种子不确定及世界模型局部对照；未扩大 5～6 分的标准审阅。格式、链接、限定差分通过；日期缺档不当作零事件。
