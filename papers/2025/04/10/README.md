# Daily Research — 2025-04-10

**规范：** V3

**窗口：** 2025-04-09 ～ 2025-04-09

**状态：** 完成

**Books：** 纳入本次

**检查时间：** 2026-12-02T21:18:25+08:00

## 1. 结论

27 项正式证据及各自 Books 判断已通过独立复核，含末次 BFPO 的 arXiv v2 修订；Hogwild 的 Ch44 单段、NTP 的 Ch37 单段已经整合并通过实际写后复核，其余 25 项仅报告。三个主要结论：视觉 RFT 的长度奖励在感知分类和空间推理上出现相反方向；Hogwild 的共享改变解码分支可见的条件，不是前缀缓存命中；A2A 首发规范支持观察远端任务与产物，但不替本地执行、权限或验收。

历史 CS 宽榜实有 441 New、34 Cross、296 Replacement；分类 CV 核对没有新增 ID。宽榜数不是候选数，首批也不是全日。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research 历史精选＋官方 RSS](../_sources/daily-20250410/SOURCES.md)，本窗 Pioneers Program 原件仅有合作意向；BrowseComp 次日 | 已检查 | RSS 与已保存的精选范围，不外推至未列页面 |
| SRC-ANTHROPIC | Research 04-10 后锚卡片、News 04-08/09/15；教育报告按时区在前日，Max 无研究机制 | 已检查 | 不将 News 日期级标签当精准时钟 |
| SRC-GOOGLE-AI | [Cloud Next 具名原发、DeepMind Blog 与 Google Research 月目录](../_sources/daily-20250410/SOURCES.md)；A2A、Ironwood、ADK、Pathways 及 GKE 预览定点已查 | 受阻 | 仅论文总目录的历史日期切片不能恢复；不将后续 Flash、JetStream 或 GKE 量测回填 |
| SRC-META-AI | 04-07 Meta Research 回放与 04-05 Llama 4／04-17 FAIR 首发正文夹窗 | 受阻 | 不是当日 FAIR 可分页研究目录 |
| SRC-QWEN | 官方 Blog 第 2 页最后一条 04-29、第 3 页首条 03-28；窗内无命中 | 已检查 | 不外推到外站 |
| SRC-DEEPSEEK | 04-11 官网回放及 API 日志的 03-24、05-28 夹窗，无日志命中 | 受阻 | 历史首页没有逐条研究档 |
| SRC-MOONSHOT | 实取 Kimi Blog / 44 个官方仓；Kimi-VL 当窗 HF 初版仅 license，实质 upload/仓首提交是北京时间次日 | 受阻 | Kimi Blog 当年目录没有恢复 |
| SRC-TENCENT-HUNYUAN | 用户暂停，未访问 | 受阻 | 仅在用户恢复授权时重开，不以替代来源补查 |
| SRC-ZAI | 实取 Research / 官方日志和组织仓历史；最近 Research 回放 2026-06-28 | 受阻 | 历史主目录；仓创建空不证明既存仓无更新 |
| SRC-BYTEDANCE-SEED | 04-27 原 Research 精选及官方仓；04-03 Multi-SWE-bench / 04-10 Seed-Thinking-v1.5 夹窗；既存仓 Atom 定点 | 受阻 | 仅当窗全论文原目录未恢复，最邻近回放 08-17 |
| SRC-BAIDU-ERNIE | 技术博客、官方 Research 和仓当窗默认分支历史已查，未证实当窗发布 | 受阻 | 未恢复 04-09 技术博客历史原目录 |
| SRC-XIAOMI-MIMO | MiMo 首模型仓 04-26 方创建；本窗无该注册技术线 | 不适用 | 无 |
| SRC-MINIMAX | 现中英及 Agent Blog、官方 42 仓；MiniMax-MCP 仓创建在次日上午 | 受阻 | 04-09 原技术博客目录 |
| SRC-ARXIV | [CS/CV 原榜、日期和筛选](../_sources/daily-20250410/DISCOVERY.md#arxiv-历史原榜)：首轮 86 个去重标题，追加系统分类及四组同义词定向；Replacement 做 11 个具名原件对照 | 已检查 | 其他 11 个分类只有总榜 Subjects 投影，没有独立历史快照；结论限实际主题切片 |
| SRC-A2A | [04-09 固定提交 README 与 JSON 规格](../_sources/daily-20250410/EVIDENCE.md)，当日非成员实际讨论夹时间 | 已检查 | 只证首版契约，不证实际运行或后版功能 |
| SRC-OPENREVIEW | [OpenReview 原入口与两个固定历史 PDF](../_sources/daily-20250410/OPENREVIEW.md)：MTAD 12-25 证同实验在先，BFPO 02-19 未含本窗新增附录 | 已检查 | 不追全球首日；另隔离 MTAD 代码事件，缺本窗可核固定树 |
| SRC-GATEWAY-INFERENCE | [当窗 GKE 工程预览和上游原发布](../_sources/daily-20250410/SOURCES.md)：04-02 已有模型感知路由；04-09 是托管 public preview | 已检查 | 无可区分的新路由机制或匹配评测，不采宣传倍率、04-17 后字段 |

逐源原入口、停点、代表排除及外部保留见 [SOURCES](../_sources/daily-20250410/SOURCES.md)。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [#62 Reasoning Models Know When They're Right v1](https://arxiv.org/html/2504.05419v1) | 2025-04-09 | 中间答案的隐藏状态读出可提出停止；2+2+2=6 | 标准完成 | 已有覆盖：`INFER-DECODE` [Ch44](../../../../books/part-05-inference-system/44-decode.md#request-local-stop-sensor-不能取得最终停止权) |
| [#138 DEL v1](https://arxiv.org/html/2504.05598v1) | 2025-04-09 | 自投机联合分配退出深度和草稿长度；2+2+2=6 | 标准完成 | 仅报告 |
| [#178 Suitability of RFT to Visual Tasks v1](https://arxiv.org/html/2504.05682v1) | 2025-04-09 | 归一长度奖励对感知和推理任务可有相反方向；2+2+2=6 | 标准完成 | 仅报告 |
| [#209 DDT v1](https://arxiv.org/html/2504.05741v1) | 2025-04-09 | encoder self-condition 跨步选择复用，未跳过当步 velocity decoder；2+2+2=6 | 标准完成 | 仅报告 |
| [#286 HybriMoE v1](https://arxiv.org/html/2504.05897v1) | 2025-04-09 | 层内 CPU/GPU/transfer 重布，另按收益预取、按路由信号留存；2+2+2=6 | 标准完成 | 仅报告 |
| [#438 Hogwild! Inference v1](https://arxiv.org/html/2504.06261v1) | 2025-04-09 | 同一任务的并发解码分支共享生成中的 KV；2+2+3=7 | 深入完成 | 整合：`INFER-DECODE` [Ch44 实际单段](../../../../books/part-05-inference-system/44-decode.md#L186)，独立 POST 通过 |
| [Google A2A 首发](https://developers.googleblog.com/en/a2a-a-new-era-of-agent-interoperability/) | 2025-04-09 | 可寻址任务、状态和产物与本地调用分责；3+2+2=7 | 深入完成 | 已有覆盖：`AGENT-MCP` [Ch83](../../../../books/part-07-agent/83-mcp.md#L299) |
| [Google Ironwood 首宣](https://blog.google/innovation-and-ai/infrastructure-and-cloud/google-cloud/ironwood-tpu-age-of-inference/) | 2025-04-09 | 推理规模下 HBM 和 ICI 的硬件发布条件；2+2+1=5 | 标准完成 | 仅报告 |
| [#38 Binary PTQ v1](https://arxiv.org/html/2504.05352v1) | 2025-04-09 | 计算用二值分组和四激活平面，驻留不等纯 W1A1；2+2+2=6 | 标准完成 | 仅报告 |
| [#75 Taxonomy-Aware VLM Evaluation v1](https://arxiv.org/html/2504.05457v1) | 2025-04-09 | 分开自由文本的 taxonomy 映射、模型分类正确性与具体度；2+2+2=6 | 标准完成 | 仅报告 |
| [#252 EMPO v1](https://arxiv.org/html/2504.05812v1) | 2025-04-09 | 同题语义簇频次变成训练奖励，约束一致性退化而非宣称正确率真值；2+2+2=6 | 标准完成 | 仅报告 |
| [Google ADK 0.1.0](https://developers.googleblog.com/en/agent-development-kit-easy-to-build-multi-agent-applications/) | 2025-04-09 | 本地执行的流式 partial 与 Session append 分开；2+2+1=5 | 标准完成 | 仅报告 |
| [Pathways on Cloud 首宣](https://cloud.google.com/blog/products/compute/whats-new-with-ai-hypercomputer) | 2025-04-09 | 厂商公开 JetStream 的分池路径；2+2+1=5 | 标准完成 | 仅报告 |
| [#605 LeanKV v2](https://arxiv.org/html/2412.03131v2) | 2025-04-09 | 重要修订：LongBench、QwQ-32B 及 CPU compaction 新对照；不重复评分 | 深入完成 | 仅报告 |
| [#692 RoR-Bench v2](https://arxiv.org/html/2504.00509v2) | 2025-04-09 | 重要修订：英文方向措辞诊断增加同题反例；不重复评分 | 深入完成 | 仅报告 |
| [#35 Thanos v1](https://arxiv.org/html/2504.05346v1) | 2025-04-09 | 按组剪枝并联合局部补偿；2+2+2=6 | 标准完成 | 仅报告 |
| [#65 Safe Automated Refactoring v1](https://arxiv.org/pdf/2504.05424v1) | 2025-04-09 | 重要修订（同家族扩展）：旧稿的 graph hybridization 新增明确实现/失败对照；不重复评分 | 深入完成 | 仅报告 |
| [#159 TAGC v1](https://arxiv.org/html/2504.05638v1) | 2025-04-09 | FSDP shard 的可聚合编码与选择性稀疏；2+2+2=6 | 标准完成 | 仅报告 |
| [#366 Nonuniform Tensor Parallelism v1](https://arxiv.org/html/2504.06095v1) | 2025-04-09 | 异 TP 的 DP 副本分开计算和梯度同步布局；2+3+2=7 | 深入完成 | 整合：`TRAIN-TENSOR-PARALLEL` [Ch37 实际单段](../../../../books/part-04-training-system/37-tensor-parallel.md#L239)，独立 POST 通过 |
| [#392 V-MAGE v1](https://arxiv.org/html/2504.06148v1) | 2025-04-09 | 截图到动作协议内分出历史输入对照；2+2+1=5 | 标准完成 | 仅报告 |
| [#144 FactGuard v1](https://arxiv.org/html/2504.05607v1) | 2025-04-09 | 长上下文可回答、删证与误导前提分别评价；2+2+2=6 | 标准完成 | 仅报告 |
| [#232 MDK12-Bench v1](https://arxiv.org/html/2504.05782v1) | 2025-04-09 | 在同题中定点扰动图文评价稳健性，不直接指认污染；2+2+2=6 | 标准完成 | 仅报告 |
| [#300 SVLTA v1](https://arxiv.org/html/2504.05925v1) | 2025-04-09 | 按视频、动作、语义分解时序分布偏置；2+2+2=6 | 标准完成 | 仅报告 |
| [#388 Adv-RM v1](https://arxiv.org/html/2504.06141v1) | 2025-04-09 | 独立判据下的高评分误例反馈到 RM 防御训练；2+2+2=6 | 深入完成 | 仅报告 |
| [#390 Training-Free Style-Aligned AR v1](https://arxiv.org/html/2504.06144v1) | 2025-04-09 | 分尺度批内风格注入改善一致性，也会放大首样本偏差；2+2+2=6 | 标准完成 | 仅报告 |
| [#412 SkillFlow v1](https://arxiv.org/html/2504.06188v1) | 2025-04-09 | 一次代码迁入替代重复远端委派，准入与副作用仍未证；2+2+2=6 | 深入完成 | 仅报告 |
| [#553 BFPO v2](https://arxiv.org/html/2408.15313v2) | 2025-04-09 | 重要修订：既有目标在 LoRA 与参数敏感性上的新增对照；不重复评分 | 深入完成 | 仅报告 |

原 26 项沿用[逐批复核](../_sources/daily-20250410/INDEPENDENT.md#后续批次正式证据)，新加 #553 修订及来源、版本排除另见[最终独立回执](../_sources/daily-20250410/INDEPENDENT.md#04-10-整日最终签收)。

## 4. 证据与知识整合

[EVIDENCE](../_sources/daily-20250410/EVIDENCE.md) 逐项列精确版本、关键对照、可支持论点、反侧和 Books。

### [#62 Reasoning Models Know When They're Right v1](https://arxiv.org/html/2504.05419v1)

§3.2、§4.3、§5 和 Fig. 5 支撑“隐藏状态读出可提议在中间答案处停”，证据是 R1-Distill-Llama-8B/MATH 的轨迹回放和 token 成本。跨域掉校准，不是线上时延或因果解释。Ch44 已有本地停止信号与独立停止权，无需添段。

### [#138 DEL v1](https://arxiv.org/html/2504.05598v1)

§4、§5.3、Fig. 3 和 App D 支撑同一 LayerSkip 目标下联选深度和长度，再用 token 置信调节草稿；两轴消融好于只开其一，保 batch 1、额外预测和状态成本。Ch48 的接受与提交合同不变；联合代理作为日报工作点。

### [#178 Suitability of RFT to Visual Tasks v1](https://arxiv.org/html/2504.05682v1)

§3 和 §4.3 Fig. 2 支撑长度奖励在 FGVC Aircraft 与 SAT 方向不同。Table 1 的有无 `<think>` 是另一个对照；训练 step 匹配不是算力匹配，文本更长不是内在推理证明。保留具名边界，不把有限任务改写成 Ch33 的普遍奖励规则。

### [#209 DDT v1](https://arxiv.org/html/2504.05741v1)

§4.1–4.3 / Eq. 6 分出 self-condition 复用和当步 velocity 计算，§5.4 的 uniform/统计 DP 仅说明受测 ImageNet 采样下的刷新折中，不把 REPA、收敛和端到端收益合成一因。Ch24 不增独立条目。

### [#286 HybriMoE v1](https://arxiv.org/html/2504.05897v1)

§IV-B–D 及 §VI Table III 是层内计算/搬运分配、跨层预取和 score-aware cache 三个对照，不可乘算。A6000/限 10 核 Xeon 系统的收益随 PCIe、expert cache 和输入长度变，不改变 Ch56 规划与执行边界，留为实现例。

### [#438 Hogwild! Inference v1](https://arxiv.org/html/2504.06261v1)

§3–5 / Figs. 1–4 的读视图会修正 Key 位置并让同伴的部分进展参与条件；512 LIMO 数学题的预算对照支持受限协作，不证明串行同分布、确定性或 GPU 秒减少。已整合至 `INFER-DECODE` [Ch44 第 186 行](../../../../books/part-05-inference-system/44-decode.md#L186)：各分支追加自己的状态，只有经发布并进入读视图才影响对方，不改一般 KV 历史的提交权。[非作者实际 POST](../_sources/daily-20250410/INDEPENDENT.md#hogwild-实际写后复核)通过，仅该窄位已释放。

### [Google A2A 首发](https://developers.googleblog.com/en/a2a-a-new-era-of-agent-interoperability/)

当日固定提交的 README 与 JSON 分开任务 ID、`sessionId`、状态和产物；查询、订阅、补输入与终态是可观察合同，不是可靠送达、权限、重放或业务验收证明。Ch83 已有相同长期分责，首发字段不回改 1.0。

### [Google Ironwood 首宣](https://blog.google/innovation-and-ai/infrastructure-and-cloud/google-cloud/ironwood-tpu-age-of-inference/)

04-10 的两份早期原稿确认 256／9,216 芯片规模；192 GB HBM、7.2 TB/s、ICI 与液冷来自早期专题回放，不是后版回填。峰值比较、吞吐/SLO 或 GA 不随宣传推出。Ch54 继续承载通用驻留和带宽账本，发布配置仅报告。

### [#38 Binary PTQ v1](https://arxiv.org/html/2504.05352v1)

§3–5 / Fig. 3 区分实际二值乘法、分组位和四激活平面；A6000 的矩阵乘对比不是端到端。作者明说 W2A4 等效存储与有损，保为 Ch49 之外的特定工作点。

### [#75 Taxonomy-Aware VLM Evaluation v1](https://arxiv.org/html/2504.05457v1)

§3 的 hP/hR 分别保祖先两侧的方向性；§6.1 的 416 条人标验证显示映射先会出错，§7 排序不是原始分类纯真值。将依赖分类树的局部协议留日报。

### [#252 EMPO v1](https://arxiv.org/html/2504.05812v1)

§3.2–3.3 的语义簇频次由同题 rollout 产生，§4.1 仍借 Math-Verify／预训练 NLI，App B 无 KL 的退化反证低熵并非正确。Ch33 的代理/验收分责不变。

### [Google ADK 0.1.0](https://developers.googleblog.com/en/agent-development-kit-easy-to-build-multi-agent-applications/)

0.1.0 固定 Runner 会发 partial，但限定非 partial 才进 Session append；不从 SDK 状态分责推出持久执行或副作用原子性。只报道当时实现，不与 A2A wire 重复。

### [Pathways on Cloud 首宣](https://cloud.google.com/blog/products/compute/whats-new-with-ai-hypercomputer)

04-10 早期回放明确经 JetStream 公开分离 prefill/decode 与独立伸缩，不采用 05-09 的量测。厂商宣告本身不新增 Ch55 的分池和状态交付规则，故仅报告。

### [#605 LeanKV v2](https://arxiv.org/html/2412.03131v2)

只核 §7.2 Tables 2–3、§7.3 Fig. 11 相对 v1 的差额：LongBench 非等 KV 比例，QwQ-32B 是另一任务组，CPU 多线程管理与完整 step 的端点不同。重要修订只报告，不重评分、不重复 v1 机制。

### [#692 RoR-Bench v2](https://arxiv.org/html/2504.00509v2)

只核 App B.6 新英语示例：方向措辞可能歧义，明确方向后该例仍可失败；不能推广到全集或归因到训练记忆。重要修订所补的单题诊断仅报告。

### [#35 Thanos v1](https://arxiv.org/html/2504.05346v1)

§4 和 App G.8 的多权重同组剪枝须联合补偿；§5/附录的任务反退、校准求解和显存代价都保留。Fig. 9 是剪枝准备时间，不能支撑推理加速，特定工作点仅报告。

### [#65 Safe Automated Refactoring v1](https://arxiv.org/pdf/2504.05424v1)

2023 前身已披露 TensorFlow hybridization、推测类型与 WALA/PyDev；本窗只采更具体的保守判定／回退，以及 §4 Tables 5–6 的 19 个 TensorFlow 项目转换资格和失败对照。不宣称通用语义保持或 PyTorch 迁移证明，不重复评分。

### [#159 TAGC v1](https://arxiv.org/html/2504.05638v1)

§3/Figs. 1–3 将 Index 与每 shard 的 Count Sketch 归约分开；§4 Table 2 两台 RTX 3080/10 Gbit/s 的全层压缩反退，选择层才有局部收益。可聚合编码不消除动态稀疏引入的误差，Ch39 不另开规则。

### [#366 Nonuniform Tensor Parallelism v1](https://arxiv.org/html/2504.06095v1)

§3.1、§4.1 的 pre/post-sync reshard 让异 TP 副本在同一逻辑梯度切片归约；两 DGX-A100 原型与 32K B200/降 batch 或功耗调节仿真分开，不把日志证明扩为故障无损。已整合至 `TRAIN-TENSOR-PARALLEL` [Ch37 第 239 行](../../../../books/part-04-training-system/37-tensor-parallel.md#L239)；[独立实际 POST](../_sources/daily-20250410/INDEPENDENT.md#ntp-实际写后复核)通过，仅该窄位已释放。

### [#392 V-MAGE v1](https://arxiv.org/html/2504.06148v1)

§3.3 与 App A Table 4/App B Fig. 9 在截图到动作循环内区分 RaceGame 有无历史。history 同时包含前三截图和模型历史语句，不能将其读成只多三张截图，或以 Elo 人机差区分纯感知与规划。仅报告特定观测合同。

### [#144 FactGuard v1](https://arxiv.org/html/2504.05607v1)

§3.3 与 §4 Tables 3–4 把删证、错误前提和正例分开，144 条人标抽验仍不能认证所有合成标签。§5 的单一评估流程与 8B 训练例只支撑特定拒答测试，Ch66 原协议不变。

### [#232 MDK12-Bench v1](https://arxiv.org/html/2504.05782v1)

§4 与 §5.4 Table 4/Fig. 8 的配对扰动只针对 Mini 子集。下降既可能来自记忆线索变化，也可能来自难度/表述改变，不用它作训练污染检出率，Ch66 仅保该对照。

### [#300 SVLTA v1](https://arxiv.org/html/2504.05925v1)

§3 的分解偏置、§4 Tables 3–5 的定位、shift 和适配端点不能混成排名。仅报告合成时序分布对照，不把其 mIoU 解释成普遍视频或控制能力。

### [#388 Adv-RM v1](https://arxiv.org/html/2504.06141v1)

只采用 §3.4、§5–6 的防御性复训与独立 judge 比较；共享误判、128 个 held-out prompts 与额外训练开销是限制，不交付攻击过程。Ch31 奖励代理与独立评价未变。

### [#390 Training-Free Style-Aligned AR v1](https://arxiv.org/html/2504.06144v1)

§3、§4 Table 2 与 §6.2 的反例表明一致性可以传播错误风格，并损部分对象相关度；不以“训练免费”或跨范式时间比较批准无代价。Ch24 不扩段。

### [#412 SkillFlow v1](https://arxiv.org/html/2504.06188v1)

§2.4、§3.2 与 Fig. 5 支持有限日历原型中一次取得技能再本地复用，§6 未核开放来源、规模化一致性或权限/副作用。只报告复用费用边界，既有 Ch78/81 的 admission 与执行责任不变。

### [#553 BFPO v2](https://arxiv.org/html/2408.15313v2)

[OpenReview 二月固定快照](../_sources/daily-20250410/OPENREVIEW.md) 的早稿没有这组 LoRA 和超参对照。v2 App C.3 Tables 6–9 是有限复测；Table 6 selective BFPO 的 Alpaca 为 3.33，主表为 13.33，不据这组跨训练行作胜负推断，只保同 LoRA 设置与双端点取舍。有限防御评估仅报告，不作为全渠道首发或普适安全。

### 跨材料判断

- **不能把观测或代理当最终结论。** #62 的 token 节省来自测试轨迹按阈值回放截断，OOD 掉校准；#138 的两轴优势是 batch 1，只有 target 负责最终接受；#178 Fig. 2 的长度奖励反侧不能从 Table 1 的 `<think>` 比较替换。
- **区分复用的对象与端到端成本。** #209 复用的是局部 self-condition，当前步仍消耗 decoder；#286 的编排、预取和替换是不同对照，不乘倍率；#438 是有并发条件改动的工作稿，标准串行采样与 GPU 秒都未获等价/净收益证明。
- **首发约束与后版分开。** A2A 固定树是调用方 task ID、`sessionId`、`tasks/sendSubscribe` 和分离的 status/artifact；取消、订阅或完成不能代替业务验收。Ironwood 两个 04-10 历史快照确认首发两种规模 256／9,216 芯片，早博客另报单芯片 192 GB 和 7.2 TB/s；不采峰值比较、后改规格或 GA 推断。

## 5. 缺口与下一步

本窗终态保留项 不用于正面证据、Books 或无遗漏断言；按条件定点重开。

- [Google Publications、FAIR、DeepSeek Research、Kimi、智谱、Seed、ERNIE、MiniMax 等外部目录](../_sources/daily-20250410/SOURCES.md#作者收口可复查终态)未恢复完整当窗索引；只有带日期的原目录／具体原件到达才重开对应入口，不重查已核发版。
- 其它 arXiv 单分类未恢复独立回放；本次只据 CS 总榜、CV 回放与实际主题范围。MTAD 已确认论文材料在先，缺的是可复查的当窗代码树，仅在[固定 artifact 到达](../_sources/daily-20250410/OPENREVIEW.md)时重开该代码事件。
- 混元用户停查，未找替代入口；只在用户恢复授权时重开，不计无命中。

## 6. 复核

复核者：主协调 Codex（非作者）。

结论：通过

[独立最终回执](../_sources/daily-20250410/INDEPENDENT.md#04-10-整日最终签收)覆盖来源与停止范围、27 项正式证据及 Books 决定、两处实际写后复核、重要修订和代表排除抽样。纠正 MTAD 差额的家族归属并保留 BFPO 表格冲突边界，不把目录缺口、抽样范围或机器校验当无遗漏证明。
