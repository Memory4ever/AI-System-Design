# 2026-11-25 Daily：发现、日期与排除依据

执行于 2026-11-25（Asia/Shanghai），只处理 11-24 自然日。不移动已有候选日期，不扫描 Weekly 来源。arXiv 按公开榜单而非 `Submitted` 字段；较早作者正文、撤回及中心性修订另行定点处理。

校验日榜标签：按 [arXiv 公告日程](https://info.arxiv.org/help/availability.html#announcement-schedule)，两份周一截止前送交稿 [2611.30027v1](https://arxiv.org/abs/2611.30027v1)、[2611.31166v1](https://arxiv.org/abs/2611.31166v1)最早都在 11-23 20:00 ET、即 11-24 09:00 北京时间公告；同 DOI 的 [30027 登记](https://api.datacite.org/dois/10.48550/arxiv.2611.30027)、[31166 登记](https://api.datacite.org/dois/10.48550/arxiv.2611.31166)分别为 11-24 09:12:52Z 和 09:41:32Z（均 `arxiv.content`、`findable`）。这两个界均落在 11-24 北京自然日，与 11-24 官方日榜相符；不是把 New 中每项提交时刻当公告时刻。独立多模态对照另核 11-23 榜的 FORTH、MomentMem 与 latent SMC 登记在 11-23，不能把整个前一标签当本窗。

| 官方日榜 | New / Cross / Replacement | 本轮切片 |
| --- | --- | --- |
| [cs.CL](https://arxiv.org/catchup/cs.CL/2026-11-24) | 131 / 73 / 130 | 结构化生成、draft 与验证、蒸馏、上下文排序、重要版本；核重复后的相关完整题摘。 |
| [cs.LG](https://arxiv.org/catchup/cs.LG/2026-11-24) | 220 / 213 / 277 | 异构 rollout、优化精度、谱系明确的缓存/选择器、模型蒸馏、长序列与工具预算；不全类审读。 |
| [cs.AI](https://arxiv.org/catchup/cs.AI/2026-11-24) | 172 / 315 / 288 | Agent 记忆接口与校准、长文档、推理状态和可核训练，技术领域使用案例不入主线。 |
| [cs.IR](https://arxiv.org/catchup/cs.IR/2026-11-24) | 17 / 19 / 21 | 读检索索引、评价对照与 RAG 机制相关标题并定点核摘要，普通共享任务参赛结果不拟入。 |
| [cs.MA](https://arxiv.org/catchup/cs.MA/2026-11-24) | 17 / 11 / 16 | 定点看有新状态/协作机制的模型驱动论文，不扩大到控制、市场和一般博弈式多智能体。 |
| [cs.CV](https://arxiv.org/catchup/cs.CV/2026-11-24) | 407 / 88 / 210 | 生成基础模型、共享视觉编码、world-model action probe、语义条件与评测。 |
| [cs.RO](https://arxiv.org/catchup/cs.RO/2026-11-24) | 161 / 30 / 85 | VLA 闭环、条件后继与动作选择、量化后校准；不扩至普通机器人控制。 |
| [cs.DC](https://arxiv.org/catchup/cs.DC/2026-11-24) | 21 / 14 / 19 | 训练同步、PD 拓扑、设备并行、集体通信和 stage ownership。 |
| [cs.AR](https://arxiv.org/catchup/cs.AR/2026-11-24) | 19 / 12 / 11 | 亲设备数据处理、kernel 排布、低位执行；非一般电路全扫。 |
| [cs.PL](https://arxiv.org/catchup/cs.PL/2026-11-24) | 6 / 6 / 13 | LLM 运行时和执行界面，检查对模型状态或工具解释的直接差额。 |
| [cs.OS](https://arxiv.org/catchup/cs.OS/2026-11-24) | 2 / 1 / 2 | GPU/工具运行态、调度与资源观测；不扩至普通 OS 或攻击复现。 |
| [cs.PF](https://arxiv.org/catchup/cs.PF/2026-11-24) | 3 / 7 / 3 | 读写、缓存、服务和测量口径；交叉源仅合入一个家族。 |

12 页三栏均显示完整，没有后续同日页。前五页面合计 1,920 行，按 `/abs/` 基础 ID 计 1,454 个身份（含修订）；五个系统页面合计 139 行、124 个基础 ID；后者与前者及 CV/RO 交叉，不能相加作家族数。只核限定主题的完整题摘及版本，非全榜逐项审查。主题线索包含 KV cache、speculative/parallel drafts、rollout/backfill、distillation、learned sparse retrieval、token budget、cache maintenance、LoRA/version，并从主题浏览补有新命名的工作。候选精确版本和处置在[日报 §3/4](../../25/README.md#3-候选与判断)。

## 本轮代表性处理边界

- [English–Swedish medical QA](https://arxiv.org/abs/2611.28050v1)的语言/领域评估不支持通用系统设计变化；[Flow in porous media](https://arxiv.org/abs/2611.29731v1)为渗透率预测研究，不是 foundation model 或系统机制。领域材料不上升为普遍规律。
- [TREC RAG team submission](https://arxiv.org/abs/2611.28233v1)在共享任务组合查询、判分和证据汇总；不以组合本身补写 Ch76。[STMemoLLM](https://arxiv.org/abs/2611.30148v1)的传感器压缩与残差路由只在交通预测中验证，并不因此成为 Agent 记忆或大模型部署证据。
- [Multimodal MoE emotion classification](https://arxiv.org/abs/2611.28725v1)的负例保留边界：IEMOCAP 的分类头在更高使用熵下无显著精度差别；不能把七专家分类头当成本项目基础模型的路由容量、通信或质量反证。
- [SkillBuffBench v2](https://arxiv.org/abs/2611.22017v2)：作者明示只更新作者名单，基准正文仍说明结果有待加入；[Post-training is (Massive) Supervised Learning v2](https://arxiv.org/abs/2606.07527v2)的 EACL 状态不自动成为新机制；[Expert Deactivation v2](https://arxiv.org/abs/2611.05804v2)对应[此前已选家族](../../06/README.md)，作者目前仅显见通信作者注记，不重复写原有语义。
- [Harness 可组合泛化](https://arxiv.org/abs/2611.28298v1)在 CL 新榜，但[作者 07-20 技术正文](https://alexzhang13.github.io/blog/2026/harness/)已公开长度/策略泛化核心；其扩展的 surrogate harness 及 held-out 证据也已在 11-20 具名公开。[GitHub public PushEvent](https://api.github.com/repos/alexzhang13/harness-cg/events?per_page=50)在 11-20 02:57:45Z 发布了 [b68ae70 的实验说明](https://github.com/alexzhang13/harness-cg/tree/b68ae70c32314e78abd26ff4f217493573ee154a/experiments/sec4.2_synthetic_environments)，[作者留出结果](https://huggingface.co/datasets/a1zhang/harness_compgen_exp_logs/blob/46ccf17a42c5f8f25721351b0f13f03e21d4d1a0/sec4-evals/qwen38-27b/rlm_sft_synth/RESULTS.md)也有 11-20 的公开制品。旧机制与证据扩展均不移入本窗；不是将 Submitted 或平台索引用作正式日期。
- 日期闭合：[DisSparse 公开评审根帖](https://openreview.net/forum?id=zcxTKrFsxv)的大家均可见同核心稿及附件在本窗前；[MemVanta 作者历史版本](https://api.github.com/repos/sauravsingla/MemVanta/releases?per_page=12)九月已有该机制与同模型 RSS/吞吐权衡；[GenPA](https://arxiv.org/abs/2611.27446v1) 11-24 是交叉列，11-23 主类和 DOI 登记更早。未将旧来源重新评分。Gossamer 程序身份与公布正文日分开，见日报 §5。
- 新旧条件排除：[Food World Model](https://arxiv.org/abs/2611.28319v1)是封闭任务控制，未证通用后继或规划；[marine world model survey](https://arxiv.org/abs/2611.28978v1)是场景映射与未来提案；[OpenFaaS warm-state](https://arxiv.org/abs/2611.28306v1)并无模型加载、KV 或典型大模型负载条件；[通用 RL eligibility trace](https://arxiv.org/abs/2611.29178v1)没建立 LLM 训练机制的新条件。临床成像、材料和同类领域应用保持范围外。
- 重要信号分流：作者明确撤回且称评估设置错误的条目只作排除，不留候选或评分；[TripleKV v2](https://arxiv.org/abs/2611.25112v2)的归一化 HTML 内容点对点比较没有实质变化，复用[此前审阅](../../21/README.md)，不凭版本号重列。[Tenon v2](https://arxiv.org/abs/2611.25636v2)、[Hypnos v2](https://arxiv.org/abs/2611.24637v2)的定点对照未发现新的有效负载结论。[Mosaic v3](https://arxiv.org/abs/2605.07719v3)与已发表版本保留同机制和关键对照；[Purlin v3](https://arxiv.org/html/2609.36954v3)补展示既有条件下的通信局部量，不把它当一个新的端到端设计差额。
