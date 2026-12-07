# Daily Research — 2025-04-08

**规范：** V3

**窗口：** 2025-04-07 ～ 2025-04-07

**状态：** 完成

**Books：** 纳入本次

**检查时间：** 2026-12-02T16:59:00+08:00

## 1. 结论

北京时间 2025-04-07 窗口的 16 项候选及处置已通过独立日级验收。日级抽查追加的三项仅报告，两条贡献澄清均确认不入选。Books 唯一实写是 APIGen-MT 在 Ch27 的一段，独立写后复核已通过。§5 仅保留外部来源边界。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-ARXIV | [原榜、系统/多模态补检及日级抽查](../_sources/daily-20250408/DISCOVERY.md#日级抽查补检与停止点) | 已检查 | 同页定点；日级抽查止于 Cross #424，补三项正式证据、两条贡献澄清和两条代表范围排除；不代全榜 |
| SRC-OPENAI | [04-13 Research 九卡与 News RSS 本窗两条及其原页](../_sources/daily-20250408/SOURCES.md) | 已检查 | 04-10 / 04-02 夹窗；同窗政策建议及企业访谈排除，限该切片 |
| SRC-ANTHROPIC | [04-08 Research 与 04-07Z News 历史实页](../_sources/daily-20250408/SOURCES.md) | 已检查 | 仅核 Research/News 可见发布字段，不外推其他入口 |
| SRC-GOOGLE-AI | [Blog、Google Research Publications 两侧实档与 DeepMind Publications](../_sources/daily-20250408/SOURCES.md#google-publications-与-meta-fair-定点补检) | 受阻 | Blog 和 DeepMind 的已读切片不推全渠道；Google Research Publications 卡片无可靠逐卡公开日期，保该历史日期缺口 |
| SRC-META-AI | [当日 FAIR 实页和官方 Publications p8/p9](../_sources/daily-20250408/SOURCES.md#google-publications-与-meta-fair-定点补检)，及 Blog p5 与 Llama 4 卡勘误 | 已检查 | p9 04-14 / 04-04 邻接；历史 FAIR 实页不是完整出版目录，不以勘误重报模型 |
| SRC-QWEN | [官方 Blog p2 / p3](../_sources/daily-20250408/SOURCES.md) | 已检查 | 04-29 / 03-28 夹窗，限这两页 |
| SRC-DEEPSEEK | [Change Log 与 DeepEP 定点检查](../_sources/daily-20250408/SOURCES.md) | 已检查 | 限 03-24 / 05-28 夹窗与具名回指；代码事件日期缺口另列 |
| SRC-MOONSHOT | [Kimi Blog、产品日志及具名原件](../_sources/daily-20250408/SOURCES.md) | 已检查 | 04-07 调价和产品维护无研究增量，限实际入口 |
| SRC-TENCENT-HUNYUAN | 用户暂停，未访问 | 受阻 | 不作零命中判断；只在用户恢复授权后重开 |
| SRC-ZAI | [现 Research、CDX、GLM-4-32B Base/Chat 当日初始树](../_sources/daily-20250408/SOURCES.md) | 受阻 | 初始树只含 `.gitattributes`，不是模型发版；当期 Research 未恢复 |
| SRC-BYTEDANCE-SEED | [04-27 Research 历史页、论文 offset=200 及 LLaVA-Critic](../_sources/daily-20250408/SOURCES.md) | 已检查 | Research 04-10 / 04-03 夹窗；LLaVA-Critic 官卡和已见版本链无本窗修订 |
| SRC-BAIDU-ERNIE | [06-30 历史实页和 03-16 / 04-25 原发布](../_sources/daily-20250408/SOURCES.md) | 受阻 | 两次具名发布在窗外；当期技术目录未恢复 |
| SRC-XIAOMI-MIMO | [第一代官方仓、官方模型卡字段及精确技术报告](../_sources/daily-20250408/SOURCES.md) | 已检查 | 具名原件均晚于本窗；不把建档当公开时间 |
| SRC-MINIMAX | [04-04 历史 News、MiniMax-01/Speech 02 与 Agent 跳转](../_sources/daily-20250408/SOURCES.md) | 受阻 | News 不替当期技术目录；旧域 Agent 切片未恢复 |
| SRC-SGLANG | [相邻正式包、精确 tag 和具名 delta](../_sources/daily-20250408/EVIDENCE.md#sglang-v045正式包差额不是亮点首次交付) | 已检查 | 限具名 release 检查，不跑每周扫描；无运行时组合或性能保证 |
| SRC-DEEPEP | [具名 low-latency combine 布局差额](../_sources/daily-20250408/SOURCES.md#deepep-具名事件的日期缺口) | 受阻 | 实读原 patch，缺同 SHA 的公开推送或定时原件，不入窗 |

arXiv 补检限定同窗 CS 原榜一页。系统词组含 KV/prefix cache、speculative、LLM serving/inference、GPU/attention kernel、并行 prefill/decode、paged attention、expert/pipeline parallel、inference latency 与 quantized LLM，命中 3 条；多模态含 VLM/VLA、视觉与多模态推理、语言条件机器人、world model、视频/扩散生成，命中 15 条。标题定位后按题摘与具名版本核到 [实际停止范围](../_sources/daily-20250408/DISCOVERY.md#系统与多模态有界补检)，不逐项处理全榜 644 条原始条目。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [SGLang v0.4.5](https://github.com/sgl-project/sglang/releases/tag/v0.4.5) | 2025-04-07 | 前包对照分开历史亮点和本版 Llama 4 局部执行/ROCm FP8 签名差额；2 + 2 + 2 = 6 | 深入完成 | 仅报告：精确发布和适配边界；既有 DeepEP/PD 路径不作为新机制 |
| [Funnel Transformers v1](https://arxiv.org/abs/2504.02877v1) | 2025-04-07 | 两规模的池化位置、感知训练和恢复消融对照显示下游质量边界；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受限 Gemma2 分类/NER 证据不改 Ch22 的压缩适用原则 |
| [HyperRAG v1](https://arxiv.org/abs/2504.02921v1) | 2025-04-07 | doc-first 训练使独立文档 KV 可跨 query 用于配对重排；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`AGENT-RAG` [Ch76 §预计算能复用哪一端](../../../../books/part-07-agent/76-rag.md#预计算能复用哪一端由信息可见性决定)和 `INFER-KV-CACHE` [Ch45 §非 Prefix 复用](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#非-prefix-复用先修位置再核上下文依赖)已分信息可见性与缓存身份 |
| [Online Difficulty Filtering v1](https://arxiv.org/abs/2504.03380v1) | 2025-04-07 | 当前策略测难度并保持接受 batch，但生成分母改变，二阶 KL 论证需收窄；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`TRAIN-GRPO` [Ch33 §DAPO](../../../../books/part-04-training-system/33-grpo.md#dapo-把朴素-grpo-的运行失败拆成四处修补)已分生成、保留、有效 token 和更新分母；精确反例仅报告 |
| [Post-Training Reshapes LLMs v1](https://arxiv.org/abs/2504.02904v1) | 2025-04-07 | 同谱系的真假探针与拒答相关测量呈不同的 checkpoint 迁移边界；2 + 2 + 2 = 6 | 深入完成 | 仅报告：局部迁移与防守回归，不采干预配方或安全保证 |
| [APIGen-MT v1](https://arxiv.org/abs/2504.03601v1) | 2025-04-07 | 任务蓝图的状态意图对齐和多轮轨迹的终态/答复双验收分开；2 + 2 + 2 = 6 | 深入完成 | 整合：`TRAIN-DATA` [Ch27 §Synthetic data](../../../../books/part-04-training-system/27-data.md#synthetic-data从先生成再打分到-specification-compilation)，单段区分任务入池与轨迹入训；实际 POST 通过 |
| [Reasoning Scaling v1](https://arxiv.org/abs/2504.03635v1) | 2025-04-07 | 固定步数下图补边 test loss 非单调，与训练损失单调下降分离；2 + 2 + 2 = 6 | 标准完成 | 仅报告：构造图受限反例，不写通用规模公式 |
| [RMB v2](https://arxiv.org/abs/2410.09893v2) | 2025-04-07 | 重要修订：新增 BoN 与 pairwise 的分组降幅及跨 RM 区分度对照，不重复评分 | 深入完成 | 仅报告：观测分散度不等对齐训练验证，不复用已有 v1 命题 |
| [ProfilingDiT v1](https://arxiv.org/abs/2504.03140v1) | 2025-04-07 | 用语义探测和去噪时钟分配残差复用；具名消融文字与表行冲突；2 + 2 + 2 = 6 | 深入完成 | 仅报告：冲突及有限质量/费用证据不支持新的通用选择规则 |
| [Sustainable LLM Inference v1](https://arxiv.org/abs/2504.03360v1) | 2025-04-07 | 板级闲置扣除后分别量每 token 与每响应能耗，旋钮要绑定质量与长度；1 + 2 + 2 = 5 | 标准完成 | 已有覆盖：`PLATFORM-COST` [Ch70 能耗分母](../../../../books/part-06-ai-infrastructure/70-cost.md#agent-能耗的分母应是-successful-goal) |
| [Verbalized Uncertainty v1](https://arxiv.org/abs/2504.03440v1) | 2025-04-07 | 图像损坏的校准反侧需与拒答覆盖分账；1 + 2 + 2 = 5 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66 语言置信度](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#verbalized-confidence-必须与答案生成解耦并校准相对顺序) |
| [Decentralized Collective World Model v1](https://arxiv.org/abs/2504.03353v1) | 2025-04-07 | 局部观测交换消息时，状态表征与协调得分并非同一排名；2 + 2 + 2 = 6 | 标准完成 | 仅报告：双 agent 模仿绘轨的有限对照，不改消息与状态约束 |
| [NuScenes-SpatialQA v1](https://arxiv.org/abs/2504.03164v1) | 2025-04-07 | 同一数据上定性、数字容差命中、MAE 出现反向排名；1 + 2 + 2 = 5 | 标准完成 | 仅报告：保评价三口径的反例，不增加驾驶方案 |
| [自然语言约束学习 v1](https://arxiv.org/abs/2504.03185v1) | 2025-04-07 | 把示范中学来的违规 cost 从任务 reward 分出，独立看安全成功与违规；2 + 2 + 2 = 6 | 标准完成 | 仅报告：重训过的文本网格对照和指标反侧，不认证真实安全 |
| [RANa v1](https://arxiv.org/abs/2504.03524v1) | 2025-04-07 | 同场景旧观测可作为策略上下文或替代输入目标；2 + 2 + 2 = 6 | 标准完成 | 仅报告：有限的模拟迁移、检索开销与错检，未形成通用记忆策略 |
| [Crosslingual RAG v1](https://arxiv.org/abs/2504.03616v1) | 2025-04-07 | 分开检索前译问与多语检索后译证据，后者保留多语取证范围；1 + 2 + 2 = 5 | 标准完成 | 仅报告：有限语种、模型和译器结果，没有通用翻译路由或等成本结论 |

## 4. 证据与知识整合

### [SGLang v0.4.5](https://github.com/sgl-project/sglang/releases/tag/v0.4.5)

[相邻正式 tag 和两个 wheel](../_sources/daily-20250408/EVIDENCE.md#sglang-v045正式包差额不是亮点首次交付)证实 `v0.4.4.post4` 已有同字节 DeepEP dispatcher、PD 原型、EAGLE worker 及启动配置。本版相差四提交，主要机制差额是 #5092 的 Llama 4 局部块虚拟批和 #5106 的 ROCm/FP8 权重处理签名修复。#4737 新增 CI 已被 #4751 回退；DeepEP `auto` 不与 DP Attention 共用，PD 仅原型，不能由 release 共列推生产组合。独立确认仅报告，不将正式包的局部差额重复写入框架主线。

### [Funnel Transformers v1](https://arxiv.org/abs/2504.02877v1)

[§§3–6、Table 1、Figs 2–5](../_sources/daily-20250408/EVIDENCE.md#funnel-transformers-v1压缩位置比模型大小更可操作)表明两 token max-pool 的插入位置、是否在预训练见过压缩和末端恢复不是同一变量；早期层通常节计算更多也更易损失信息。图 4 只计 2B 句级基准墙钟，NER 恢复另测，7B 搜参预算与 2B 不同。独立确认仅报告；Ch22 已保压缩的信息、执行与适配取舍，不把该工作点写成通用加速。

### [HyperRAG v1](https://arxiv.org/abs/2504.02921v1)

[§3.3、§4、Table 1 与附录](../_sources/daily-20250408/EVIDENCE.md#hyperrag-v1把重复文档-prefill-变为可计价的状态读取)支持 doc→query 的因果顺序和固定布局，与生成器多文档前缀复用不同。8×A100 在预置测试所需热 KV 后，top-20 的同表 Gemma/H-Gemma 为 passage 13.3→28.9、document 7.5→21.1 req/s，QA EM 相同；不将含执行布局和资源分配的合计收益归于单一机制，也不声称量化、冷 miss 或尾延迟已经验证。Ch76 已区分文档不更新但 query 仍读文档、doc-first 跨 query 复用与 query-first 请求内复用；Ch45 已区分 exact prefix 与不同条件历史下的近似组合。独立确认已有覆盖，不重复写章。

### [Online Difficulty Filtering v1](https://arxiv.org/abs/2504.03380v1)

[算法、公式验算与费用](../_sources/daily-20250408/EVIDENCE_BATCH2.md#online-difficulty-filtering-v1信号密度不等最优难度)：Qwen2.5-3B 的受测平衡组优于 plain GRPO，但过严区间多花 rollout 填满更新 batch。作者用精确式核得 `p=0.8, β=1` 时 KL 为 `0.06484`，低于文中声称的二阶下界 `0.08`。这不推翻局部实证，也不批准通用阈值。Ch33 已有生成、筛留和更新分母的约束；只在日报保留局部反例和严阈值反退。

### [Post-Training Reshapes LLMs v1](https://arxiv.org/abs/2504.02904v1)

[Llama/Mistral 同谱系对照](../_sources/daily-20250408/EVIDENCE_BATCH2.md#post-training-reshapes-llms-v1探针迁移分能力验证)中，真假探针有限迁移，归一化 patching 图相似不证明知识存放不变；拒答测量呈不同的前向迁移，关键词分数不认证安全。只作防守评价边界，拒答不等校准，不能合成一个能力迁移分数。

### [APIGen-MT v1](https://arxiv.org/abs/2504.03601v1)

[蓝图、轨迹与评测](../_sources/daily-20250408/EVIDENCE_BATCH2.md#apigen-mt-v1先验收任务蓝图再采样成功轨迹)：工具环境执行及用户意图审查不是同一验证；只保通过最终状态与期望答复检查的轨迹。默认用户模拟的 70B τ-bench 是 56.2% 对基座 38.2%，训练另混其他数据，且 BoN 用户模拟改变评价方差，不归给单一训练策略或真实线上可靠性。Ch27 已保环境、意图与 SOP 的角色和可执行验证；[Ch27 实稿](../../../../books/part-04-training-system/27-data.md#synthetic-data从先生成再打分到-specification-compilation)已在原 mock 限制与工具依赖链之间加入单段：任务入池核参考动作的效果与意图，轨迹入训分别核终态与答复；模型裁判不授真实权限。实际 POST 已过，不改 Ch78。

### [Reasoning Scaling v1](https://arxiv.org/abs/2504.03635v1)

[原图与合成图](../_sources/daily-20250408/EVIDENCE_BATCH2.md#reasoning-scaling-v1图补边的训练损失与推理留出分离)明确 §3/Fig. 1 先在 FB15K-237 给出相同步数下 train loss 降而留出损失反升的工作点；§4–5 另构造合成图，10k 步拟合图熵得 `R²=0.85` 后再用同一 FB15K-237 交叉，不是第二个独立现实图，也不是自然语料或固定 FLOPs 规模律。

### [RMB v2](https://arxiv.org/abs/2410.09893v2)

[v1/v2 定点差分](../_sources/daily-20250408/EVIDENCE_BATCH2.md#rmb-v2bon-区分度是新增证据不是-ppo-验证)：BoN 与 pairwise 本是 v1 设计；v2 追加跨 RM 分散度与分组对照，helpfulness 为 `0.121 / 0.076`，harmlessness 为 `0.132 / 0.069`。样本区分度不是人类一致性或训练收益；下游仅外部 BoN，不是 PPO 验证。只记录修订实际增量。

### [ProfilingDiT v1](https://arxiv.org/abs/2504.03140v1)

[§§3–4 与 Tables 1–4](../_sources/daily-20250408/EVIDENCE_BATCH3.md#profilingdit-v1语义块与去噪时钟)区分语义 block 复用与阶段刷新。Wan2.1 表列 497→247 ms，不是服务延迟；720P 对照中，本法比完整基线的 VBench 低，也比 TeaCache-fast 慢。Table 3 行名与 §4.4 文字对调，不能由表的局部数值批准通用前景/背景规则，探测净成本未单列。仅报告。

### [Sustainable LLM Inference v1](https://arxiv.org/abs/2504.03360v1)

[RPi 4 实测](../_sources/daily-20250408/EVIDENCE_BATCH3.md#sustainable-llm-inference-v1每-token-与每响应能耗)从板级功耗扣 idle 后，分别按生成 token 与 response 分账；HumanEval 更低的 J/token 和更长输出共存，不能推出每响应或成功任务更省。有限可装载变体/提示/质量，不归因到某 bit 格式。Ch70 已有该计量约束。

### [Verbalized Uncertainty v1](https://arxiv.org/abs/2504.03440v1)

[三个 VLM 与分级图像损坏](../_sources/daily-20250408/EVIDENCE_BATCH3.md#verbalized-uncertainty-v1观察退化与报告覆盖率)中，Gaussian noise 对校准的反侧较强；无答被剔除、低置信分箱稀疏，故不能把 ECE 当全请求风险。计数区间覆盖另算。Ch66 已保置信度分布切片、coverage 和独立正确性验证。

### [Decentralized Collective World Model v1](https://arxiv.org/abs/2504.03353v1)

[双 agent 模拟绘轨](../_sources/daily-20250408/EVIDENCE_BATCH3.md#decentralized-collective-world-model-v1表征不等协调)里，有限观测下 BC 协调优于 EC，EC 优于无通信；EC 的消息表征相似性却可更高。固定 EC 开关多数档位方差重叠，最少观测档受益更明显。专家模仿及模拟成本/失效限制，不外推机器人或多方可靠性。仅报告。

### [NuScenes-SpatialQA v1](https://arxiv.org/abs/2504.03164v1)

[§4 和 Table 2](../_sources/daily-20250408/EVIDENCE_BATCH3.md#nuscenes-spatialqa-v1容差命中不等误差小)中，SpatialRGPT 定性平均 59.79%，但数值容差均值 14.6%，低于 LLaVA-v1.6 的 35.5%。同一距离项 LLaVA 容差命中 13.0% 高于 7.5%，MAE 却是 30.1 对 14.7。只证明分开验收关系、容差和误差幅度的必要性，不把不同单位的平均值当物理保证或驾驶结论。

### [自然语言约束学习 v1](https://arxiv.org/abs/2504.03185v1)

[§§3–4 与 Table 2](../_sources/daily-20250408/EVIDENCE_BATCH4.md#186-自然语言约束学习-v1)的实际网格实验用固定违规惩罚，换危险区后继续用新示范训练；不是无更新的约束迁移。DistilBERT 习得约束组虽表列零违规，安全成功为 0.20，手写组为 0.90；§4.3 与 §4.5 对违规分母的说法不一致，不把表值换为百分比。不把此反例写成部署安全保证。

### [RANa v1](https://arxiv.org/abs/2504.03524v1)

[§§3–5 Tables 6/8](../_sources/daily-20250408/EVIDENCE_BATCH4.md#324-rana-v1)区分逐回合可复用的场景库、策略上下文和替代目标。两项零样本迁移仍需该场景 50,000 图；Gibson ObjectNav RANa-b/DEBiT-b 均使用检出目标，成功率 36.6/31.9。T4 的动态检索比静态检索更慢，Table 8 未计采集、建库与更新；用真实目标图时仍在模拟重建中导航。

### [Crosslingual RAG v1](https://arxiv.org/abs/2504.03616v1)

[§§2–4、Tables 2/3](../_sources/daily-20250408/EVIDENCE_BATCH4.md#355-crosslingual-rag-v1)：tRAG 译问后只搜英语，CrossRAG 沿用多语检索再译 top-5 证据，最终仍答问题语言。相对同检索的 MultiRAG，三受测模型的低资源组均值增 `3.7/5.0/4.1` 分。语种占比不等唯一证据覆盖；未验证等预算延迟或跨语言内容去重，先译问也有错译专名导致错检的例子。

## 5. 缺口与下一步

- **外部终态保留项：** [机构来源停点](../_sources/daily-20250408/SOURCES.md)所列智谱、百度、MiniMax 的当期技术目录及 Google Research Publications 的逐卡历史日期，仅取得可定时同源目录或具名同窗公开原件时定点重开。混元只在用户恢复授权后重开。[DeepEP 具名 patch](../_sources/daily-20250408/SOURCES.md#deepep-具名事件的日期缺口)只在取得含同 SHA 的定时公开原件后再核。受阻范围不用于正面证据、Books 或无遗漏断言，也不作零命中判断。

## 6. 复核

复核者：主会话 Codex（非本日报作者）。

结论：通过

[日级独立验收](../_sources/daily-20250408/INDEPENDENT.md#日级独立验收)覆盖 16 项候选的证据与处置、14 个固定来源与两个具名技术入口，以及代表排除和已列外部保留。原十三项沿用[首批](../_sources/daily-20250408/INDEPENDENT.md#首批三项正式证据回读)、[第二批](../_sources/daily-20250408/INDEPENDENT.md#第二批五项正式证据回读)和[末轮五项](../_sources/daily-20250408/INDEPENDENT.md#末轮五项正式证据回读)的已签回执；[新增三项与两条贡献澄清](../_sources/daily-20250408/INDEPENDENT.md#追加三项正式回读与两条贡献澄清)确认 #186/#324/#355 仅报告，#60/#170 不入选。[原榜补检](../_sources/daily-20250408/DISCOVERY.md#日级抽查补检与停止点)止于同页 Cross #424，不签全榜逐条审阅或全渠道无遗漏。[APIGen-MT 实际写后](../_sources/daily-20250408/INDEPENDENT.md#apigen-mt-的实际-books-写后复核)确认 Ch27 唯一新增一段和原两肩不变。

作者校验：本日报 V3 格式与一致性校验通过；单文件差分检查仅变更状态、§1、§5、§6，§2–4 未改。机械校验不替代上面的独立语义签收。
