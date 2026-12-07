# Daily Research — 2025-07-24

**规范：** V3
**窗口：** 2025-07-23 ～ 2025-07-23
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-11-23T15:43:15+08:00

## 1. 结论

本窗收 23 个材料家族（21 个 arXiv、2 个机构）：首批 8 项、后批 11 个新家族、1 次比较补正和 3 条非操作性评价；19 项标准、4 项深入，两次既有家族的重要修订不重复评分。局部语法开销不等整请求倍率，最终输出合格也不替其他可见通道通过。Books 两处实写，STWeaver 和 SpeLLM 均已独立通过 POST；WGRAMMAR 在 Ch51 已有覆盖，其余 20 项仅报告。整日报独立验收通过；原榜计数和历史覆盖缺片不充候选分母。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research Index 20:06 BJT](https://web.archive.org/web/20250723120604id_/https://openai.com/research/index/)与 20:04 BJT 精选页；另核 DevDay 和产品 Release Notes。 | 受阻 | Index 可见 9 个时间字段，最新 07-22；DevDay 为预告，Research 窗口尾端/子目录未恢复。 |
| SRC-ANTHROPIC | [本窗 Research 定位](https://web.archive.org/web/20250723044156id_/https://www.anthropic.com/research)正常读取超时；实读原标 07-23 的 BFI 合作及政策回应。 | 受阻 | 两处不改变技术设计，历史 Research 列表未恢复。 |
| SRC-GOOGLE-AI | [Research 月档](https://research.google/blog/2025/07/) 07-22/24 夹点，另查 DeepMind Blog 与 Publications。 | 受阻 | 关闭可见 Blog，不能代未恢复的学术历史流。 |
| SRC-META-AI | [Engineering 硬件可靠性](https://engineering.fb.com/2025/07/22/data-infrastructure/how-meta-keeps-its-ai-hardware-reliable/)的发布字段折算为 07-23 BJT。 | 受阻 | 具名稿入首批；独立 FAIR 历史目录未恢复。 |
| SRC-QWEN | [Blog](https://qwenlm.github.io/blog/page/2/)和[固定 HF 制品差额](../_sources/daily-20250724/SOURCES.md#已读取的本窗锚点)。 | 已检查 | Blog 与初制品不重收；仅窄取接入差额，不签宿主消费。 |
| SRC-DEEPSEEK | [API 变更](https://api-docs.deepseek.com/updates/)05-28 后至 08-21，补原域本窗主题检索。 | 已检查 | 所列 API 无本日变更，不证论文流无遗漏。 |
| SRC-MOONSHOT | [Kimi Blog](https://platform.kimi.com/blog)及本窗主题点查，历史定位只得 2026-03-30。 | 受阻 | K2 具名报告在前窗；本日历史 Blog 目录未恢复，不报零。 |
| SRC-TENCENT-HUNYUAN | 按用户要求完全停查，无请求。 | 受阻 | 不计覆盖，不安排替代入口。 |
| SRC-ZAI | [Research 可见目录第 2 页](https://www.zhipuai.cn/zh/research?page=2)结束，共 18 个累计日期卡；补[上新记录](https://docs.z.ai/release-notes/new-released)。 | 受阻 | 目录最早只到 12-07，不能覆盖 07-23；历史定日研究流及代码流原件未恢复。 |
| SRC-BYTEDANCE-SEED | [英文论文与 Blog API 两条切片](../_sources/daily-20250724/SOURCES.md#机构发现与截止口径)各见 18 条。 | 已检查 | 论文切片无本日条；有 07-23 IMO 成绩公告，不据此建立新机制、也不声称全量。 |
| SRC-BAIDU-ERNIE | [中英文 Research 目录](../_sources/daily-20250724/SOURCES.md#最新实际目录裁切)各 19 条、06-30/08-14 相邻；官方代码时间切片。 | 受阻 | 可见研究目录无本日条；代码 API 限流且公开时间页未恢复，不能报 0 条。 |
| SRC-XIAOMI-MIMO | [论文目录](https://mimo.xiaomi.com/papers/)有 8 个文件名；官方 MiMo-VL 代码时间切片。 | 受阻 | 目录没有日期，代码 API 限流且公开时间页未恢复。 |
| SRC-MINIMAX | [M1 on Together AI](https://www.minimax.io/news/minimax-m1-now-available-on-together-ai)本窗托管发布；窗后 News 仅恢复目录壳。 | 受阻 | 托管事件不重收模型，无可定窗的历史技术列表。 |
| SRC-ARXIV | [官方 CS 总榜归档 20250723123529](https://web.archive.org/web/20250723123529id_/https://arxiv.org/list/cs/new)，403 New/54 Cross/310 Replacement；原榜标题主题点查和[四组高级补检](../_sources/daily-20250724/SOURCES.md#主题补检的实际停止位置)，高级查询均到页末。 | 已检查 | 具名修订、撤回、反证与普通样本分账；普通抽检为后批 8 项加首批 4 项，不是 767 项逐一关闭，也不代表原类或全学科完整覆盖。#134 只证本窗 New 公告，早期正文日期另列。 |
| SRC-OPENREVIEW | #134 [具名 Forum](https://openreview.net/forum?id=3C1s1aEICC)、[同核心 ICML poster](https://icml.cc/virtual/2025/poster/46544)和 [PMLR](https://proceedings.mlr.press/v267/yu25g.html)。 | 受阻 | Forum 遇浏览验证即停；poster 与论文集不能定较早正文的公开日，不以会期替代。只在正常取得可定日的早期公开正文或论坛记录时重开。 |

实际入口、范围与日期分账见[来源记录](../_sources/daily-20250724/SOURCES.md)。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Document Haystack v1](https://arxiv.org/html/2507.15882v1) | 2025-07-23 | 位置、页数、图文输入及容量分验；2 + 1 + 2 = 5 | 标准完成 | 仅报告：合成针检出边界 |
| [Efficient Compositional Multi-tasking v1](https://arxiv.org/html/2507.16083v1) | 2025-07-23 | 单任务 adapter 合并后按组合目标校准；2 + 1 + 2 = 5 | 标准完成 | 仅报告：受测调用/存储/质量取舍 |
| [STWeaver v1](https://arxiv.org/html/2507.16274v1) | 2025-07-23 | 训练地址计划与动态分配回退分责；2 + 2 + 2 = 6 | 深入完成 | 整合：`TRAIN-DISTRIBUTED-TRAINING`，[Ch36 训练内存合同](../../../../books/part-04-training-system/36-distributed-training.md#training-memory-contract-必须覆盖组合峰值)，实际写后通过 |
| [RAVine v1](https://arxiv.org/html/2507.16725v1) | 2025-07-23 | 参考信息单元可归属，内容与引用及过程分验；2 + 1 + 2 = 5 | 标准完成 | 仅报告：固定语料和过程评价切片 |
| [SOPHIA v1](https://arxiv.org/html/2507.16814v1) | 2025-07-23 | 目标端描述与外部推理分责；2 + 2 + 2 = 6 | 标准完成 | 仅报告：行为支持及预算受限 |
| [ThinkAct v1](https://arxiv.org/html/2507.16815v1) | 2025-07-23 | 视觉高层计划给低层动作模型消费；2 + 2 + 2 = 6 | 标准完成 | 仅报告：模拟策略与答题反侧 |
| [How Meta keeps its AI hardware reliable](https://engineering.fb.com/2025/07/22/data-infrastructure/how-meta-keeps-its-ai-hardware-reliable/) | 2025-07-23 | AI 训练的有限值污染检测与恢复分责；2 + 2 + 2 = 6 | 标准完成 | 仅报告：不重收旧机群机制，不采无实测防护结论 |
| [Qwen3-Coder HF 服务适配差额 `de5f0dd4…`](https://huggingface.co/Qwen/Qwen3-Coder-480B-A35B-Instruct/commit/de5f0dd4579a4745aede110c41a4c329a2c00933) | 2025-07-23 | 同家族配置与 parser 重要修订，不重复评分 | 深入完成 | 仅报告：静态制品差异，不证宿主启用 |
| [RealBench v1](https://arxiv.org/html/2507.16200v1) | 2025-07-23 | 系统级任务、testbench 与形式等价分验；2 + 1 + 2 = 5 | 标准完成 | 仅报告：开源 IP 的验证与分母边界 |
| [ToFe v1](https://arxiv.org/html/2507.16260v1) | 2025-07-23 | 冻结 token 后按阶段近似恢复；2 + 1 + 2 = 5 | 标准完成 | 仅报告：ViT 质量与吞吐反侧 |
| [ICR Probe v1](https://arxiv.org/html/2507.16488v1) | 2025-07-23 | 跨层残差更新特征作为诊断；2 + 1 + 2 = 5 | 标准完成 | 仅报告：内部特征权限和告警阈值受限 |
| [RTL 时序变形对照 v1](https://arxiv.org/html/2507.16808v1) | 2025-07-23 | 在变体对照中分验延时、面积、功率；2 + 1 + 2 = 5 | 标准完成 | 仅报告：固定综合对照，不代实硅或普遍正确 |
| [Cooling Matters v1](https://arxiv.org/html/2507.16781v1) | 2025-07-23 | 同训练任务拆 GPU 功率、节点功率与墙钟；2 + 1 + 2 = 5 | 标准完成 | 仅报告：两节点测量反证，非冷却因果 |
| [SpeLLM v1](https://arxiv.org/html/2507.16323v1) | 2025-07-23 | 输入词表与并行字符输出头分离；2 + 2 + 2 = 6 | 深入完成 | 整合：`MODEL-TOKENIZER` [Ch11 输出粒度](../../../../books/part-02-model/11-tokenizer.md#输出粒度改变的是预测问题不只是长度)，[独立 POST 通过](../_sources/daily-20250724/SPELLM_POST_20261123.md) |
| [公司策略 guard v1](https://arxiv.org/html/2507.16459v1) | 2025-07-23 | 工具执行前的独立规则裁决；2 + 1 + 2 = 5 | 标准完成 | 仅报告：规则覆盖与误拒无完整证据 |
| [WGRAMMAR v1](https://arxiv.org/html/2507.16768v1) | 2025-07-23 | 稳定约束模板预编译与请求变参分离；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`INFER-SGLANG` [Ch51 固定模板与动态检查](../../../../books/part-05-inference-system/51-sglang.md#偏好探索与约束执行开销) |
| [任务校准 QAT v1](https://arxiv.org/html/2507.16782v1) | 2025-07-23 | 面向检测对象合成校准人口与任务蒸馏恢复分责；2 + 1 + 2 = 5 | 标准完成 | 仅报告：同位宽检测器反侧 |
| [视觉鲁棒监督 v1](https://arxiv.org/html/2507.16257v1) | 2025-07-23 | 比较类名与描述监督的源域/零样本防护；2 + 1 + 2 = 5 | 标准完成 | 仅报告：CLIP 与所测数据分母 |
| [ARC-AGI 组合留出 v1](https://arxiv.org/html/2507.15877v1) | 2025-07-23 | 同原语未见组合与策略反馈/预算分验；2 + 1 + 2 = 5 | 标准完成 | 仅报告：专用 DSL 与测试总体 |
| [GUI-G² v2 比较补正](https://arxiv.org/html/2507.15846v2) | 2025-07-23 | 重要修订：同家族 Table 1 补既有基线三格，不重复评分 | 深入完成 | 仅报告：分栏补正，不是新实验 |
| [HalMit v1](https://arxiv.org/html/2507.15903v1) | 2025-07-23 | 黑盒监测须按 Agent 与目标域校准，并保域外反侧；2 + 1 + 2 = 5 | 标准完成 | 仅报告：词面代理与预警边界 |
| [推理预算与鲁棒性 v1](https://arxiv.org/html/2507.15974v1) | 2025-07-23 | 最终输出与可见中间状态的风险评价分开；2 + 1 + 2 = 5 | 标准完成 | 仅报告：评价事件不同，不求统一预算 |
| [CAFT v1](https://arxiv.org/html/2507.16795v1) | 2025-07-23 | 良性任务中，同分布正确不能替去伪相关后的 OOD 验收；2 + 1 + 2 = 5 | 标准完成 | 仅报告：所测良性选择题反证 |

## 4. 证据与知识整合

### [Document Haystack v1](https://arxiv.org/html/2507.15882v1)

实际原件将图像页、抽取文本及可消费页数分开；表内 GPT-4o-mini 没有图像 200 页的实测行，不采用正文 token 推算充数据。[证据与 Books 比较](../_sources/daily-20250724/EVIDENCE.md#15882--document-haystack)。

### [Efficient Compositional Multi-tasking v1](https://arxiv.org/html/2507.16083v1)

已有单任务 LoRA 可以作为组合校准起点，低额外存储和一次前向仍可能输给两步的某项质量；不作实机加速保证。[证据与 Books 比较](../_sources/daily-20250724/EVIDENCE.md#16083--组合-lora)。

### [STWeaver v1](https://arxiv.org/html/2507.16274v1)

在训练 trace 所约束的生存期内规划同池地址，动态请求不适配时走在线回退；预留峰值降低不等于活对象降低。v1 Table 1 的 16 GPU 原配置脱离 OOM，对比的是可运行替代配置；§8.3 才是固定训练配置的 allocator 对比，不能拼为纯 allocator 提速。[证据](../_sources/daily-20250724/EVIDENCE.md#16274--stweaver)及 [Ch36 实际写后](../_sources/daily-20250724/BOOKS_POST_20261123.md)。

### [RAVine v1](https://arxiv.org/html/2507.16725v1)

同任务响应可以更完整、引用召回却退。可归属参考与工具日志仍只绑定所测快照与判分规则。[证据与 Books 比较](../_sources/daily-20250724/EVIDENCE.md#16725--ravine)。

### [SOPHIA v1](https://arxiv.org/html/2507.16814v1)

把目标模型的视觉描述作为外部文本推理的唯一视觉代理；低容量及特定任务可反退，分布近似和采样成本仍约束采用。[证据与 Books 比较](../_sources/daily-20250724/EVIDENCE.md#16814--sophia)。

### [ThinkAct v1](https://arxiv.org/html/2507.16815v1)

视觉规划 latent 需要目标域动作模型实际消费；视觉奖励、问答和模拟任务成功不替实机闭环。[证据与 Books 比较](../_sources/daily-20250724/EVIDENCE.md#16815--thinkact)。

### [How Meta keeps its AI hardware reliable](https://engineering.fb.com/2025/07/22/data-infrastructure/how-meta-keeps-its-ai-hardware-reliable/)

有限值污染不一定触发 NaN；重放、隔离、checkpoint 回退各自有前置条件及成本，训练中断统计不充 SDC 概率。[旧原件及训练差额](../_sources/daily-20250724/EVIDENCE.md#meta-engineering--训练-sdc-的检测与恢复)。

### [Qwen3-Coder HF 服务适配差额 `de5f0dd4…`](https://huggingface.co/Qwen/Qwen3-Coder-480B-A35B-Instruct/commit/de5f0dd4579a4745aede110c41a4c329a2c00933)

固定权重对象 ID 相同，新的是加载声明、生成配置及 parser 资产，后续改名不改 blob。宿主能否加载和正确解析未验证。[固定树与消费边界](../_sources/daily-20250724/EVIDENCE.md#qwen-hf--适配差额)。

### [RealBench v1](https://arxiv.org/html/2507.16200v1)

参考实现的行覆盖与生成结果的形式等价是不同闸门。44.2% 指旧 RTLLMV2 已过测试的 GPT-4-Turbo 输出中被形式检查否决的比例，不是本 benchmark 总失败率。[原件和 Books 边界](../_sources/daily-20250724/TAIL_EVIDENCE.md#145--realbench)。

### [ToFe v1](https://arxiv.org/html/2507.16260v1)

跳过中间 ViT block 后可近似恢复冻结 token，但联合训练和运行重排有成本。Table I 同 3.3 GFLOPs 的 ToFe 质量高于 IdleViT、吞吐更低，不类比 LLM KV。[必要对照](../_sources/daily-20250724/TAIL_EVIDENCE.md#178--tofe)。

### [ICR Probe v1](https://arxiv.org/html/2507.16488v1)

跨层监督探针不等单层 AUROC；Qwen2.5/TriviaQA 上低于 SAPLMA。识别信号不能替发布阈值或事实裁决。[同模型反侧](../_sources/daily-20250724/TAIL_EVIDENCE.md#276--icr-probe)。

### [RTL 时序变形对照 v1](https://arxiv.org/html/2507.16808v1)

等价检查针对于原始测试输入和构造变体。Table I 某优化延时较低但面积、功耗显著增加，按同一综合基准并报，不当实硅验收。[验证和成本分母](../_sources/daily-20250724/TAIL_EVIDENCE.md#397--rtl-时序变形对照)。

### [Cooling Matters v1](https://arxiv.org/html/2507.16781v1)

Mistral 同任务的节点功率差大于 GPU 功率差，时长却近似；GPU Burn 的峰值算力不充训练吞吐。两节点 CPU/平台也不同，不归因于冷却单项。[测量边界](../_sources/daily-20250724/TAIL_EVIDENCE.md#385--cooling-matters)。

### [SpeLLM v1](https://arxiv.org/html/2507.16323v1)

保留输入词表但把下一输出改成并行字符头，有限候选评分、重新编码与完整原头回退分账；99-token 解码计时不是同文本、同质量的端到端提速。[Ch11 实写](../_sources/daily-20250724/TAIL_EVIDENCE.md#204--spellm)及其两侧已通过[主会话独立 POST](../_sources/daily-20250724/SPELLM_POST_20261123.md)，只签该段，不代整日验收。

### [公司策略 guard v1](https://arxiv.org/html/2507.16459v1)

工具动作前的守卫与反思建议不是同一种执行权限。作者只统计了告警和被 flag 的实例，不能从次数形成完整覆盖或误拒率。[防御侧证据](../_sources/daily-20250724/TAIL_EVIDENCE.md#264--策略-guard)。

### [WGRAMMAR v1](https://arxiv.org/html/2507.16768v1)

可支持的结构预编译与运行期变参分开；局部额外 TTFT 的倍率不等整请求倍率，Reference-Lookup 也有在线更低的切片。[Ch51 现有段](../../../../books/part-05-inference-system/51-sglang.md#偏好探索与约束执行开销)已写固定结构、动态 span、实际 token 边界和失配回退，不新增 Books 段，也不称为 SGLang 实现。[证据与比较](../_sources/daily-20250724/TAIL_EVIDENCE.md#381--wgrammar)。

### [任务校准 QAT v1](https://arxiv.org/html/2507.16782v1)

类别与框约束合成输入，检测损失与教师指导随后恢复模型。Table 12 同 W4A8 的 PTQ 无优势，QAT 才见差异，不把增益单归校准或外推 LLM。[条件与消融](../_sources/daily-20250724/TAIL_EVIDENCE.md#386--任务校准-qat)。

### [视觉鲁棒监督 v1](https://arxiv.org/html/2507.16257v1)

只收防护结果：描述监督改善所测零样本平均，源训练域的 clean/robust 结果却均低于标签监督。同一研究不证明普遍防护。[正反分母](../_sources/daily-20250724/TAIL_EVIDENCE.md#176--视觉鲁棒监督)。

### [ARC-AGI 组合留出 v1](https://arxiv.org/html/2507.15877v1)

能复用原语不等做过新组合；刻意留出组合有诊断价值。但同名义时限下的各策略训练数据、预训练、模型和搜索不同，不能否定所有测试时微调的分布外作用。[必要对照](../_sources/daily-20250724/TAIL_EVIDENCE.md#14--arc-agi-组合留出)。

### [GUI-G² v2 比较补正](https://arxiv.org/html/2507.15846v2)

Table 1 补录 [GUI-G1 早版](https://arxiv.org/html/2505.15810v1)的 ScreenSpot v1 三格，改变两处分栏领先、不改总体平均；SSv2 仍缺基线。未发现本次新增实验。[精确版本差分](../_sources/daily-20250724/TAIL_EVIDENCE.md#730--gui-g2-重要比较补正)。

### [HalMit v1](https://arxiv.org/html/2507.15903v1)

§4.4 Tables 1–2 只支持按 Agent 和领域分别评价外部预警；特定域内由 SelfCheckGPT 领先。词面标签不是事实金标，也不能推出上线误报率。仅报告这一评价边界。[独立证据与采用范围](../_sources/daily-20250724/TAIL_EVIDENCE.md#三条狭义评价)。

### [推理预算与鲁棒性 v1](https://arxiv.org/html/2507.15974v1)

Figs. 3–4 对最终输出和可见中间状态定义了不同的评价事件；随预算的变化方向可异，最终输出的部分切片无显著变化。仅报告通道验收须分开，不认定统一阈值或同一终点的因果反转。[独立证据与采用范围](../_sources/daily-20250724/TAIL_EVIDENCE.md#三条狭义评价)。

### [CAFT v1](https://arxiv.org/html/2507.16795v1)

Fig. 7 的 Gemma-2-2B 良性双选题中，独立同分布留出均至少 97%；在去掉伪相关的 OOD 测试中，两种受测条件下分别只有 10/16、5/16 种任务准确率超过 50%。仅报告同分布准确率不替该 OOD 验收，不推广到一般效用或安全。[独立证据与采用范围](../_sources/daily-20250724/TAIL_EVIDENCE.md#三条狭义评价)。

## 5. 缺口与下一步

- **本窗终态保留项。** 两处 Books POST 和整日复核均已通过，无剩余可执行本窗工作。以下缺片不用于正面证据、不进入 Books、不支持无遗漏断言；只按对应的定点重开条件处理。
- **机构历史缺口：** OpenAI Research Index 仅到 20:06 BJT 首页，缺窗口尾端及子目录；Anthropic 本日 Research 归档超时；Google Publications 和 Meta FAIR 的定位落在窗外；Kimi 只定位到 2026-03-30，MiniMax 窗后 News 归档仅为目录壳；MiMo 无定日论文索引、Z.ai Research 可见目录未到目标日。只在有覆盖对应缺段的可读官方历史目录或具名可定日正文时重开。ERNIE／MiMo-VL／Z.ai 三条精确代码查询受限，只有正常的官方当窗记录或具名固定制品可补，不据研究目录或 API 403 判零。各流实际停点见[外部保留](../_sources/daily-20250724/SOURCES.md#日级外部保留)。
- **#134 与用户限制：** #134 只证本窗 arXiv 公告与 ICML/PMLR 同核心，未证较早公开，不计候选或普通排除；仅据正常可读且可定日的早期公开正文或论坛原档重开。混元完全停查；#196 停在公告身份，不取受限机制，也不充普通样本。所有隔离缺口不支持采用、Books 或无遗漏断言。

## 6. 复核

复核者：主会话非作者（首批、后批准入、STWeaver 与 SpeLLM 写后）；Hume（后批必要证据、Books PRE、来源与排除独核）。
结论：通过

已核：[首批八项](../_sources/daily-20250724/INDEPENDENT_EVIDENCE_20261123.md)、[后批 11 项与 #730](../_sources/daily-20250724/REVIEW_HUME.md)、[三条狭义评价的必要证据](../_sources/daily-20250724/REVIEW_HUME.md#三条可独立采用的狭义评价信号待作者准入处置)。Books 为 2 项整合（[STWeaver POST](../_sources/daily-20250724/BOOKS_POST_20261123.md)、[SpeLLM POST](../_sources/daily-20250724/SPELLM_POST_20261123.md)）、1 项已有覆盖、20 项仅报告。源账已独复核 14 个日频槽及 #134 按需触发。排除分账：普通抽检 8＋4 项；非技术或出范围修订 #663/#696，纠错 #521/#637/#741/#746，撤回 #655/#681；#196 按安全范围停查，不把 767 条称为逐项独审。

已通过[整日报独立验收](../_sources/daily-20250724/INDEPENDENT_DAY_20261123.md)：23 项的实际日期、处置和证据一一相合，三条狭义评价未扩大为操作或安全保证，外部保留不计正选。

机械检查：V3 校验通过；23 个候选与证据标题一一对应，均为 2025-07-23；本地链接、锚点和空白检查通过。不替代独立复核。
