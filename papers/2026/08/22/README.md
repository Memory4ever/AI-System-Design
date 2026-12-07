# Daily Research — 2026-08-22

**规范：** V3
**窗口：** 2026-08-21T09:00:00+08:00 ～ 2026-08-22T09:00:00+08:00
**窗口说明：** 用户授权保留原滚动窗口及其候选日期和有效证据，只增量补查前一个完整北京时间自然日。
**补充窗口：** 2026-08-21 ～ 2026-08-21
**冻结候选日期：** [补查前原报告](../_sources/daily-20260822/baseline-before-supplement-20261121.md)
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-11-21T20:39:46+08:00

## 1. 结论

[原报告](../_sources/daily-20260822/baseline-before-supplement-20261121.md)在 09:00 滚动窗内无例行 arXiv 新公告，最终候选为零。旧版把 `submittedDate` 聚合成 376 个伪当窗身份，Action-JND 回归 08-24，SAEM 回归 08-25；这个历史结论和原证据不变，也不覆盖补窗 08-21 的完整自然日。

补窗新增 31 个唯一家族（28 个 arXiv v1，3 个产品/接口事件），作者逐项审阅并做 Books 判断：27 项标准、4 项限核心命题深入；2 项已有覆盖，29 项仅报告，无 Books 写入。需要进一步核实公开日的题目隔离在 §5，不计入候选；149 条 DataCite 主题命中、137 个唯一 DOI 仅供发现，不能当当日论文清单。

补窗找到的主要设计边界是：保证取回正确历史仍不等于读到当前有效状态；共享 actor/value 是「独立 critic 或多 rollout」之外的选择；对跨模态系统，得到表征、能替换输入与能预测有序动作是不同的可证能力。官方 API 的请求处理地域选择、影像输入与文件引用也是不同的服务契约，不能据此推定合规、架构或端到端性能。补查已通过独立终审，外部保留见 §5。

## 2. 来源覆盖

以下仅指补窗；[原滚动窗覆盖表](../_sources/daily-20260822/baseline-before-supplement-20261121.md#2-来源覆盖)原样保留。[查询、日期和停点](../_sources/daily-20260822/SUPPLEMENT_20261121.md)。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | Research 索引；News RSS 检查 1,421 条，目标日无 RSS 项；官方 API changelog 08-21 有请求级地域处理条目，单独核正文 | 已检查 | 无 |
| SRC-ANTHROPIC | 官方 Research 可见 Publications 日期跨 08-26、08-18，无 08-21 条目 | 已检查 | 无 |
| SRC-GOOGLE-AI | DeepMind 与 Google Research 各 100 条 RSS；EVE 合作为公告无新机制，ME-POIs 是老论文的领域应用博客；Research Publications 当前 p1–p4 | 受阻 | Publications 目录未提供本窗历史首发日期；博客覆盖不替代论文目录 |
| SRC-META-AI | 官方 Research/Blog 首屏及 Blog p2–p3；动态 publication 列表当次无可用历史日期数据 | 受阻 | 缺直接日期化的目标段 publication 结果 |
| SRC-QWEN | 公开双语文章 API 各 41 条，八月日期 08-03 → 08-26；Qwen Code 稳定版与 nightly 同日，按同家族 | 已检查 | 无 |
| SRC-DEEPSEEK | 官方 08-21 Vision-Exp 公告、Changelog 与两次同日 Harness 制品 | 已检查 | 无 |
| SRC-MOONSHOT | Platform Blog 可见历史停于 2025-11，补 Kimi 研究博客、K3 Releases 及 CLI Releases p1–p2；CLI 官方日期由 09-01 跨到 07-16 | 已检查 | 无 |
| SRC-TENCENT-HUNYUAN | 动态 Research 已有明确访问停止，本次不复访、不绕行 | 受阻 | 缺可合法获取、覆盖目标段的官方目录快照 |
| SRC-ZAI | 官方 Research 08-14/17 → 08-26，发版列表 08-18 → 08-26，组织根仅作具名定位 | 已检查 | 无 |
| SRC-BYTEDANCE-SEED | Research/Blog 首页及 Publications p1 08-18 → 08-26；组织入口未见需追的同日具名技术发版 | 已检查 | 无 |
| SRC-BAIDU-ERNIE | 技术博客切换 Research 公布日期 05-09 → 11-05，官方 ERNIE Releases 无当日发布 | 已检查 | 无 |
| SRC-XIAOMI-MIMO | 官方 Paper/Blog、公开路线索引及具名技术正文，06-10 → 09-27 的相关技术博客跨过目标日 | 受阻 | 部分 Paper 路线不提供可核日期，缺目标段官方索引 |
| SRC-MINIMAX | 英中博客 08-13 至 10-19 日期段，Agent 入口重定向至 Code Tech Blog，后者最早可见 09-19 | 受阻 | 旧 Agent Tech Blog 目标时段未见于新目录，不假定完整迁移 |
| SRC-ARXIV | 七组官方 API 429，转六组 DataCite 主题导航与 12 个官方月表有限题名补检；精确正文和日期逐项核验 | 受阻 | 六个早提交身份联合界跨日；官方历史 catchup 超过 90 天，不能按零命中处理 |
| 补检：[DataCite](https://api.datacite.org/) | 6 个主题各首屏读完，149 行 / 137 唯一题名线索；按单 DOI 读可发现状态与登记时间 | 已检查 | 不替代官方公告或 v1 正文 |
| 表外：[AWS KeysAndValues](https://github.com/awslabs/keys_values) | 由 19920v1 定点核对作者披露的相关制品入口，不查其他版本 | 已检查 | 无 |
| 表外：[Castorini ClimbMix 评测制品](https://github.com/castorini/cmass) | 由 20317v1 定点核制品身份；数据目录创建、代码更新不是论文公开证据 | 已检查 | 无 |

## 3. 候选与判断

原滚动窗无候选；以下材料仅由 08-21 补窗查出。未能限定公开日的拟入选材料留在缺口中。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Can Agent Memory Systems Track Evolving State?](https://arxiv.org/html/2608.19652v1) | 2026-08-21 | 分开测取回证据、当前状态与已废旧状态，并比较显式更新与等长上下文；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：AGENT-MEMORY，[Ch77](../../../../books/part-07-agent/77-memory.md#个性化更新与事实可靠性是两套策略) |
| [SAPO: Single-Rollout Autoregressive Policy Optimization for Agentic Reinforcement Learning](https://arxiv.org/html/2608.19842v1) | 2026-08-21 | 在同一自回归骨干的两种因果边界读出价值，用单轨迹代替组内采样与独立价值网络的折衷；2 + 2 + 2 = 6 | 标准完成 | 仅报告：两任务的小模型对照不确立共享 actor/value 的普遍资源结论 |
| [Beyond Multimodal Alignment: Certifying Physical Language through Response Substitution and Ordered Execution](https://arxiv.org/html/2608.19492v1) | 2026-08-21 | 先分别验传感器替换、证据融合和有序动作，再用精确状态 oracle 定位执行器不足；2 + 2 + 2 = 6 | 标准完成 | 仅报告：该装置与控制实验不建立通用物理表征证书 |
| [Daedalus-150M: A Convolution-Attention Hybrid Designed for CPU Inference](https://arxiv.org/html/2608.20210v1) | 2026-08-21 | 固定 CPU 单用户/4-bit，用等数据 dense twin 验证状态开销随上下文长度的差距；2 + 2 + 2 = 6 | 标准完成 | 仅报告：小模型条件对照，不增写混合结构通则 |
| [Projecting BrowseComp-Plus onto ClimbMix: Toward More Realistic Corpora for Agentic Search](https://arxiv.org/html/2608.20317v1) | 2026-08-21 | 在独立固定语料上重建逐跳证据，将检索压力与最后答对分开量化；2 + 2 + 2 = 6 | 标准完成 | 仅报告：选择后问题子集与 BM25 路径绑定 |
| [What You Can't See Is What You Learn: Restricted Evidence Visibility Favors Compositional Generalization in Shared-Genome Language-Model Societies](https://arxiv.org/html/2608.20054v1) | 2026-08-21 | 仅改变模块可见证据的配对实验，干预消息验证特化 relay 的可替换接口；2 + 2 + 2 = 6 | 标准完成 | 仅报告：总体预注册门槛未通过，不把任务特化变成通用协作建议 |
| [Qwen Code v0.21.15](https://github.com/QwenLM/qwen-code/releases/tag/v0.21.15) | 2026-08-21 | 本地 review 续跑条件与 CI 重新运行分开，区分压缩 UI 标记和实际可回退历史；2 + 2 + 2 = 6 | 深入完成 | 仅报告：版本化实现纠错，不从同 head 推导任意环境可恢复 |
| [DeepSeek-V4-Flash-Vision-Exp Release](https://api-docs.deepseek.com/news/news260821/) | 2026-08-21 | 三 API 入口混合图文与独立 Files 引用，改变传输与重用的接口约束；2 + 2 + 1 = 5 | 深入完成 | 仅报告：历史服务兼容事实，不给新模型机制或可移植缓存承诺 |
| [OpenAI API：请求级区域处理](https://developers.openai.com/api/docs/changelog#august-2026) | 2026-08-21 | 地域处理由固定 project 选择扩至合资格 Global project 的请求级选择；2 + 2 + 1 = 5 | 深入完成 | 仅报告：供应商控制面契约，不外推到跨地域合规或任意模型 |
| [Learning how to Forget: Fine-tuning for Long-Context Sparse Attention](https://arxiv.org/html/2608.19920v1) | 2026-08-21 | 把部署时 KV 淘汰策略放进微调路径，再重放淘汰记录训练梯度；2 + 2 + 2 = 6 | 标准完成 | 仅报告：有限 4B/多策略对照，不给任意策略、模型和系统吞吐保证 |
| [Let's Scale Step by Step: Compute-Efficient Hyperparameter Transfer for Large-Scale Mixture-of-Experts](https://arxiv.org/html/2608.20061v1) | 2026-08-21 | 把 MoE 学习率搜索拆成宽度迁移、token horizon 外推两步；2 + 2 + 2 = 6 | 标准完成 | 仅报告：固定架构/优化器/批次的一次 full-scale 轨迹不证明新普适 scaling law |
| [Discrete Diffusion Inference-Time Control with Nested Sequential Monte Carlo](https://arxiv.org/html/2608.20123v1) | 2026-08-21 | 用 proper weighting 纠正离散扩散嵌套重采样的目标估计；2 + 2 + 2 = 6 | 深入完成 | 仅报告：限定给定的 Feynman–Kac 目标及有限预算；不把局部公式纠错推广到其他 sampler |
| [HiTac-WAM: A Hierarchical Tactile World Action Model for Contact-Rich Robot Manipulation](https://arxiv.org/html/2608.19574v1) | 2026-08-21 | 让候选动作伴随分层触觉预测，同一预测既参与排序又作为执行校验参考；2 + 2 + 2 = 6 | 标准完成 | 仅报告：三项接触任务和同硬件，未确认预测的控制安全或其他机器人兼容 |
| [Where Grounding Accuracy Lives on the IoU Curve: Label-Free Inference-Time Boundary Refinement](https://arxiv.org/html/2608.19553v1) | 2026-08-21 | 把指对对象与边界精度分开验，额外 ROI 观察须经 guard；2 + 2 + 2 = 6 | 标准完成 | 仅报告：冻结模型和多组数据的部分定位增益，非通用视觉能力上升 |
| [Beyond Memory Majority: Latent-Source Reasoning for Multi-Agent Memory Arbitration](https://arxiv.org/html/2608.19701v1) | 2026-08-21 | 按查询相关的上游证据簇而非条数仲裁，缺独立证据才做预算化追溯；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：AGENT-MEMORY，[Ch77](../../../../books/part-07-agent/77-memory.md#个性化更新与事实可靠性是两套策略) |
| [MileGPO: Milestone Inference with Local Evidence for Graph-Based Policy Optimization of Long-Horizon LLM Agents](https://arxiv.org/html/2608.19803v1) | 2026-08-21 | 从同状态已采分支、局部进展和终局证据校准 milestone，而非无条件传播；2 + 2 + 2 = 6 | 标准完成 | 仅报告：现有流程保终局和独立结果验收，不把局部信用统计当因果 |
| [Orthogonal JEPA: Factorized Predictive States for Latent World Models](https://arxiv.org/html/2608.20065v1) | 2026-08-21 | 把同一目标 latent 拆成预测分支再合成，检验减少冗余是否有益；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受控目标及合成方式决定结果，不能为通用物理因子或开放任务背书 |
| [EXIMO: VLM Guided Exploration of VLA Policies](https://arxiv.org/html/2608.19891v1) | 2026-08-21 | 先由高层语义计划产生可模仿的 VLA 轨迹，再让低层 residual RL 接续；2 + 2 + 2 = 6 | 标准完成 | 仅报告：既有 VLA 和 20 项任务的交互样本取舍，非总计算成本或安全保证 |
| [Scaffolding Minds: Optimizing Latent Visual Target Representations for Multimodal Reasoning](https://arxiv.org/html/2608.19669v1) | 2026-08-21 | 分开学习 latent 辅助目标和 policy 的 latent 探索分布；2 + 2 + 2 = 6 | 标准完成 | 仅报告：局部两阶段消融，不证明 latent 具有通用的可解释性或省算力 |
| [Quantization Beyond Uniform Bit Allocation](https://arxiv.org/html/2608.19388v1) | 2026-08-21 | 固定同样码长预算，按 Matryoshka 嵌入维度顺序非均匀分位宽；2 + 1 + 2 = 5 | 标准完成 | 仅报告：索引效果限本嵌入和编码预算，不证明全链成本收益 |
| [Truncate Bad, Upweight Good: BoN-Style Distillation via Rank-Based Classification](https://arxiv.org/html/2608.19748v1) | 2026-08-21 | 将删除低排名支持与给保留项偏重彼此解耦；2 + 2 + 2 = 6 | 标准完成 | 仅报告：只在所采评价代理和候选池内，不能证明真实偏好或通用单次替代 BoN |
| [PEA-DPO: Perception-Enhanced Alignment Direct Preference Optimization for MLLMs Alignment](https://arxiv.org/html/2608.19598v1) | 2026-08-21 | 以图像证据的选择偏好补足仅用同图回答对的盲区；2 + 2 + 2 = 6 | 标准完成 | 仅报告：证据限于所构造视觉差分和有限评测，不改写一般 DPO 目标 |
| [Towards Quantifying Benchmark Optimization in ASR Models](https://arxiv.org/html/2608.19936v1) | 2026-08-21 | 把忠实转写与复刻评测参考的行为分开诊断；2 + 2 + 2 = 6 | 标准完成 | 仅报告：衡量所选语料和模型下的评价混杂，不判断训练污染源或真实部署 WER |
| [ExPhy: A Benchmark for Explicit Physical Property Learning in Multi-Object Trajectory Forecasting](https://arxiv.org/html/2608.20009v1) | 2026-08-21 | 同一基准同时测可观测预测和隐物理参数可辨性，拆分两类 OOD；2 + 2 + 2 = 6 | 标准完成 | 仅报告：模拟任务的参数识别边界不等同真实世界可辨 |
| [Auditing Cross-Lingual Fairness in Language Model Watermarking](https://arxiv.org/html/2608.20047v1) | 2026-08-21 | 把同误报点可比性、阈值无关分离能力和生成质量分开验；2 + 2 + 2 = 6 | 标准完成 | 仅报告：按公开评测范围保语言分层诊断，不对水印普遍可靠或生产安全下结论 |
| [DECOWAM: Decoupled Whole-Body World-Action Model for Legged Mobile Manipulation](https://arxiv.org/html/2608.20114v1) | 2026-08-21 | 把机身、机械臂和相机自运动分别条件化，验冻骨干残差改造的边界；2 + 2 + 2 = 6 | 标准完成 | 仅报告：有限机器人与多任务测试，协调、重放预测和达成任务不能互相转授 |
| [RoMAN-Flow: Taming Autoregressive Normalizing Flows for Offline Reinforcement Learning in Robotic Manipulation](https://arxiv.org/html/2608.20208v1) | 2026-08-21 | 训练保可计算的 AR flow 似然，部署另蒸馏为单步生成器；2 + 2 + 2 = 6 | 标准完成 | 仅报告：分责可解释但样本、多阶段训练及真实控制费用不由单步生成代表 |
| [Inject, Align, Recover: Staged Post-Training for Retrieval-Free Document Knowledge Internalization](https://arxiv.org/html/2608.20281v1) | 2026-08-21 | 将固定文档注入、问答行为对齐和原通用能力回收拆成不同可调阶段；2 + 2 + 2 = 6 | 标准完成 | 仅报告：闭卷固定语料对照，不是替代可更新的 RAG 或未知文档追溯 |
| [Question-Guided Evidence Acquisition for Multimodal Visual Question Answering](https://arxiv.org/html/2608.19739v1) | 2026-08-21 | 同一底模把额外预算放到定向观察而不是更重的多 Agent 规划；2 + 2 + 2 = 6 | 标准完成 | 仅报告：增益绑定文档任务、OCR 和额外工具/观察成本 |
| [LoRA-GA²: Low Rank Adaptation with Multi-step Gradient Adaptive Alignment](https://arxiv.org/html/2608.19800v1) | 2026-08-21 | 在短探查轨迹采集梯度再恢复原权重，用于 LoRA 的分层 rank 和初始化；2 + 1 + 2 = 5 | 标准完成 | 仅报告：低秩配方的局部差异，不能独自归因初始化、探查或 rank 分配 |
| [Measuring What a Specification Determines: A Formal Semantic-Block Model and an Execution-Judged Benchmark](https://arxiv.org/pdf/2608.19475v1) | 2026-08-21 | 区分能加载、执行正确、实现者一致与规范形式确定性，以无规范臂作因果对照；2 + 2 + 2 = 6 | 标准完成 | 仅报告：单迁移案例反证不单列为通用规格设计公式 |

## 4. 证据与知识整合

原滚动窗没有 Books 修改；Action-JND 与 SAEM 仅纠正日期归属，不因移出原窗否定其内容。[旧证据及原复核](../_sources/daily-20260822/baseline-before-supplement-20261121.md#4-证据与知识整合)原样保留。

### [Can Agent Memory Systems Track Evolving State?](https://arxiv.org/html/2608.19652v1)

v1 §3.2、§4.1–4.3、§6 表 3/5/6。LongMemEval oracle 在三类跨 session 题中给全 gold facts，DeepSeek-V4-Flash 的 36 个错误中有 16 个由两族 judge 共同判为 drift；不等于全任务 44.4% 或真实生产普遍发生率。StateMemBench 用符号事件回放构造 current/superseded/off-pool，显式保依赖、替代和重新计算。表 3 中 DeepSeek-V4-Flash 的同骨干 Dense .205 → .363；Qwen-3.5-9B 的 GraphRAG .224 与 StateMem .233 接近，不把摘要中的 .149 当所有 Qwen 通常 baseline 的上限。表 6 的冻结配对每组 60（有一行 ingest 后 n=59），相同预算通用对照有利于分离状态结构，但仍用固定 judge。Ch77 已有 retrieval/adjudication 分离、有效期和显式 unknown-current，不改书。

### [SAPO: Single-Rollout Autoregressive Policy Optimization for Agentic Reinforcement Learning](https://arxiv.org/html/2608.19842v1)

v1 §4.1–4.3、§5 表 1 与图 2。同一模型在动作生成前后不同因果位置读出两个 value，轨迹内用 GAE 和 batch 归一化，另以辅助在策略 SARSA 训练，不是纯 GRPO，也没有消除价值损失。ALFWorld、WebShop、Qwen2.5-1.5B/7B、作者三种子，若干参照数由前作转录。1.5B 的作者单迭代分解同时见轨迹生成成本下降与独立 value inference/优化阶段消失；硬件/精度等计时条件未完整披露，不报倍率，也不能全归因共享 backbone 或比同成功率下的总预算。

### [Beyond Multimodal Alignment: Certifying Physical Language through Response Substitution and Ordered Execution](https://arxiv.org/html/2608.19492v1)

v1 §3–5 图 1/3、§7。19 个整面留出的 Cluster Haptic 表面，在互不重叠证据板得到的音频/加速度表示进入同一冻结响应解码器，再解封实际响应验证不是共同错。另一弹塑受控系统在预注册 1,200 次更新下即使供给精确状态也不通过；同种子和阈值、改为 30,000 次后，封存动作组合 oracle NMSE .184，14/16 检查通过，对角限制没有输给完整融合。换整段输出而非共享步进的执行器又失效。应先验执行器再评价表示；结果限装置、模态和受控动力学。

### [Daedalus-150M: A Convolution-Attention Hybrid Designed for CPU Inference](https://arxiv.org/html/2608.20210v1)

v1 §III/IV、§VII 表 VII、§IX/XI。18 块仅 6 块全注意力，其余深度可分短卷积保两步状态。约 59.9B 数据、近同参 dense twin；Q4_0 权重、8 个 CPU 线程、单用户，预填指定深度后生成 128 token，双臂交替避免背景漂移。深度 0 几乎无收益，2,048 下差距扩大且简单带宽估算不能完全解释；具体 CPU 未稳定披露，不报倍率。假量化训练遇非有限 loss 停用，运行时固定形状阻止剪掉闲置通道。不外推其他 CPU/runtime、并发和质量约束。

### [Projecting BrowseComp-Plus onto ClimbMix: Toward More Realistic Corpora for Agentic Search](https://arxiv.org/html/2608.20317v1)

v1 §3–6、图 2/5/6。语料不是按问题收集证据和难负样本，作者把同一问句拆为可证跳，按原样 BM25 工具让独立 agent 复验、再人工验所有限定。830 题里只 57 通过，最强被测系统在同一幸存子集上答案 86.0%→80.7%，证据召回 84.3%→21.4%，搜索调用增 63%；喂已核证据能答完 57 道。不能推广到被淘汰题、其他 retriever 或认定失误永远来自检索。历史数据制品已有 08-18 记录，但提交不是可见日期，数据与首公开正文是不同事件；当前制品已有扩展版本，未把它拿来重现 v1。

### [What You Can't See Is What You Learn: Restricted Evidence Visibility Favors Compositional Generalization in Shared-Genome Language-Model Societies](https://arxiv.org/html/2608.20054v1)

v1 §3–7 表 1/2。四个 cell 共冻结 Qwen2.5-0.5B-Instruct 和 rank-8 LoRA；20,000 更新的十个配对固定初始化、数据顺序、计算和布局，仅改外域 evidence 可见 mask。9/10 对在两个深度都领先至少 .20，切全部消息落到随机；同值包替换在审计个体中验证接口可复用。但限制臂 depth-3 中位数 .6988 < .70，整套门槛失败，全可见臂存在高分例外；中心化对照不同 GPU 且不等计算，早期资格实验通用语言保持失败。结论是给定任务中的学习偏置，不是中心化架构普遍落后。

### [Qwen Code v0.21.15](https://github.com/QwenLM/qwen-code/releases/tag/v0.21.15)

npm 公布 08-21 01:36:46 BJT、GitHub tag 01:38:51 BJT；nightly 不另计。发布摘要写 CI retry 可续，但 [#9092 维护者结论](https://github.com/QwenLM/qwen-code/pull/9092)明确以本地保留工件为条件，[稳定版固定 CI workflow](https://raw.githubusercontent.com/QwenLM/qwen-code/v0.21.15/.github/workflows/qwen-code-pr-review.yml)实为 fresh-only，重试并不传 `--resume`；不能依据 [#9153 初始描述](https://github.com/QwenLM/qwen-code/pull/9153)相反措辞授予运行时保证。另据 [#9331](https://github.com/QwenLM/qwen-code/pull/9331)，fast 压缩 UI marker 没有实际截断模型历史；rewind 不能把它当摘要截断边界，否则会退到 startup context。版本实现/测试源可见，不宣称本次运行了 CI 或回放测试。

### [DeepSeek-V4-Flash-Vision-Exp Release](https://api-docs.deepseek.com/news/news260821/)

08-21 官方公告与 [Changelog](https://api-docs.deepseek.com/updates/#date-2026-08-21)互证：独立实验 model ID 可在 Chat Completions、Messages、Responses 接混合文本与图；图片可用 base64、URL 或 Files ID，上传一次可重复引用，公告的每图上限 384 token 是计费说明，不是通用视觉编码的序列长度。公告的公开 benchmark 配方中有文本基座忽略视觉输入，故不拿分数归因同协议模型机制。此为当日历史契约；当前生命周期与支持矩阵另外核对，未调用历史 endpoint 也不验证文件重用等于模型计算缓存。

### [OpenAI API：请求级区域处理](https://developers.openai.com/api/docs/changelog#august-2026)

官方 Changelog 日期级标 08-21；[数据地域文档](https://developers.openai.com/api/docs/guides/data-residency#select-a-processing-region-per-request)区分项目固定存储/处理地与合资格 Global project 在单请求选择地域域名前缀。仍要求启用选项、资格、endpoint/model 支持与 retention 约束；当前示例的 EU 请求要用 EU project key，不从「Global key」推成所有区域任意切换。系统元数据、第三方和客户自己的传输范围是另一个边界，不从 API 接入推出法规合规、物理隔离或端到端验证。

### [Learning how to Forget: Fine-tuning for Long-Context Sparse Attention](https://arxiv.org/html/2608.19920v1)

v1 §3.2–3.3.1、§4 表 1/2 与 Appendix A.4。正向保存每层每 chunk 的实际淘汰决定，反向重放 cache 状态；不对淘汰决策本身求导。Qwen3-4B-Instruct-2507、rank-16 LoRA、64k/128k HELMET，对照同推理策略下 sequence-parallel 精确注意力微调；单 A100 40GB 能容纳梯度路径，实际用 4 卡 DDP，不能写成所有训练只用一张卡。H2O/若干策略多格改善但非普遍；训练、重放与专用 SDPA 都付费，比较不证明超越成熟 dense runtime 的通用时延。

### [Let's Scale Step by Step: Compute-Efficient Hyperparameter Transfer for Large-Scale Mixture-of-Experts](https://arxiv.org/html/2608.20061v1)

v1 §2.1–2.2、§3.2–3.3 图 3–6。先在 MLA/Muon/固定 batch 下迁移宽度，5.6B/1.8B→20.7B/3.8B 有至 100B-token 的代理对照；再用 10.8B/3.3B 的 255–502B token EMA 检查点估计 loss 曲线极值并在 log-log 拟合（R² .95 是拟合，不是 10T 测试）。预测值用于 155B/17B 的 10T 训练；单条稳定路径不复现目标规模 LR sweep，不推出最优、batch 迁移或训练配比不变。

### [Discrete Diffusion Inference-Time Control with Nested Sequential Monte Carlo](https://arxiv.org/html/2608.20123v1)

v1 §2–3、Algorithm 1/2、§4、Appendix B/C/F。外层目标是在原路径分布上按最终奖励倾斜，未来势只辅助 proposal/重采样，需在全路径 telescoping 后回到该目标。若子样本重用近似归一权重而不满足 proper weighting，不能宣称目标无偏；内层同时给 proper weighted 子状态和预测归一量，fully-adapted 版本在传播前择父。表 1 对照 Best-of-N / bootstrap，示例外层 4、内层 8、每步 4 个前瞻样本；保留近似势、有限粒子方差、计算增加及奖励代理/评价不外推，未验证生成质量或部署。

### [HiTac-WAM: A Hierarchical Tactile World Action Model for Contact-Rich Robot Manipulation](https://arxiv.org/html/2608.19574v1)

v1 §III-B–D、IV–V、表 I 图 6/7。contact→deformation→slip 的有向分工保留可执行参考。IMETA-Y1+双触觉传感器，主实验各配置×任务 30 次、共 360，另固定 K=4 的配种子排行对照 61.1% vs 35.6%，全系统 72.2%；选前排行与执行中残差复测是两个决策。异常统计来自记录回看，检测仍有假阳性及漏报；作者没单测生成候选的 forecast 质量，slip 未为在线检测标定。

### [Where Grounding Accuracy Lives on the IoU Curve: Label-Free Inference-Time Boundary Refinement](https://arxiv.org/html/2608.19553v1)

v1 §3–6、表 1–3。冻结 Qwen3-VL-8B 先定位，小区域选第二次高分辨率观测，再几何 guard 和折中框。Ref-L4 31,921 行仅回顾，冻结 RefCOCO 30,969 行 mAcc +.645 pp 却整体严格 IoU≈不变，prospective 图像隔离 Flickr 14,481 行 mAcc +.973；同候选取消 guard 时各指标都退。两个公开 specialist 效果异质，约两倍延迟，不拿单阈值替统一基线。

### [Beyond Memory Majority: Latent-Source Reasoning for Multi-Agent Memory Arbitration](https://arxiv.org/html/2608.19701v1)

v1 Methodology/Experimental Setup、表 2/3。神经 query-conditioned evidence slots 与 provenance 先验做软归属，随后有预算寻找其他证据；不同 agent 不等来源相互独立。DeepSeek-V4-Flash、Qwen3.6-27B，在同底模/池/检索初始设置下以 K=10、J=6、预算 3 检验 MemoryAgentBench/LongMemEval/LoCoMo，以及作者构造的相关记忆条件。额外检索和归属训练不能视为免费，证据簇不是外部 source 真值；Ch77 已要求独立 corroboration 和不以邻居投票当置信度。

### [MileGPO: Milestone Inference with Local Evidence for Graph-Based Policy Optimization of Long-Horizon LLM Agents](https://arxiv.org/html/2608.19803v1)

v1 §3.2–3.5、§4.1–4.5 表 1–3。同 rollout graph 而非另采外部教师，用条件成功频率估计相邻分支区别；候选发现、可靠性加权和局部校准各有作用。作者本地 Qwen2.5-1.5B-Instruct、2×H20、16 task groups、每组 8 rollouts，同协议的 ALFWorld OOD 94.60 对复跑 GraphGPO 91.47；移除 PCC 后约 90.9。仍依赖 canonical state 与可见同状态分支，分支频率是选择后的关联，不当真实反事实信用。

### [Orthogonal JEPA: Factorized Predictive States for Latent World Models](https://arxiv.org/html/2608.20065v1)

v1 §方法与表 1/2、continuous control 对照。学习基把目标分析为多个分量，正交约束减少重复方向，活动/方差约束避免分量空掉，仍须保重组尺度。相同 learned-grid 的 DINOv3 / SigLIP2 下较标准 JEPA 的视觉识别度小幅变好，受控控制任务同属局部对照；基/分支和损失一同改变，不能从中归因全为正交或认为因子对应唯一物理量。不采用暂缓的 AI for Science 应用结果。

### [EXIMO: VLM Guided Exploration of VLA Policies](https://arxiv.org/html/2608.19891v1)

v1 Explore/Imitate/Optimize 与图 2–4。GROD 的无编排、VLM 编排采集、筛选后 SFT 和 SFT+residual RL 分开看；原 BASE VLA 的 RL 增加环境步数以抵消采集互动作对照，仍未达到组合方法在 20 项任务的平均表现。提升可能由采集内容和 SFT 共同造成；VLM 调用、数据过滤、SFT 和 RL 不等总预算。

### [Scaffolding Minds: Optimizing Latent Visual Target Representations for Multimodal Reasoning](https://arxiv.org/html/2608.19669v1)

v1 §3.2/3.3、§4 表 1/2 与阶段消融。辅助图只在训练时经 encoder 学到能驱动冻结 VLM 的 target，部署从任务输入预测；再学条件 Gaussian mean/variance，在 latent residual 中探索，而非只对生成 latent 作确定性正则。FrozenLake 8–32 网格和九个视觉推理测集给局部增益，SFT target 与 RL 变化可互补；所有 helper 图、训练与 latent sampling 费用均需计入，不能迁移绝对增益或推断通用 VLA 行动。

### [Quantization Beyond Uniform Bit Allocation](https://arxiv.org/html/2608.19388v1)

v1 §3–5 图 1–3。在 text-embedding-3-large 与 Cohere embed-v4 上把维度分 8 个连续桶，约 .17–1 bpd 内与均匀 PQ/SQ 比较，贪心分配偏前部；低位宽下 recall 改善更大。位宽预算是码长，不自动等同包含 codebook、索引和查询路径的全存储预算；未跨足够桶数或非 MRL 骨干验证。

### [Truncate Bad, Upweight Good: BoN-Style Distillation via Rank-Based Classification](https://arxiv.org/html/2608.19748v1)

v1 §3.1–3.3、§4 图 2/4 与表 1–5。排序池尾部零概率、保留部分另调 sharpness；理论比较需在单调秩重加权与可自适应阈值假设下，不是对任意 oracle 固定阈值普遍最优。UltraFeedback/Magpie Air、Llama 8B Tülu 3 SFT 的代理奖励、独立 Skywork 评估和长度控制表明保守截尾有价值；不同模型在榜首分歧更大，池采样及 scorer 训练费用不能省略。

### [PEA-DPO: Perception-Enhanced Alignment Direct Preference Optimization for MLLMs Alignment](https://arxiv.org/html/2608.19598v1)

v1 §3.2/4/5、§6 表 1/2。区分换图是否保持同回答、与图内比较是否依赖证据，分别引入视觉偏好和回答偏好。LLaVA-v1.5-7B 消融两项都帮部分评价，MMHalBench 与 AMBER 的局部性能并非每个指标都由组合取得最高；覆盖度可能下降。拒绝图的生成/评分有代价，理论 margin 不替真实分布识别凭据。

### [Towards Quantifying Benchmark Optimization in ASR Models](https://arxiv.org/html/2608.19936v1)

v1 §3.1–3.5、§4 与图 2–4。在 VoxPopuli 和 LibriSpeech 比较声学证据不足处，加入独立数据的语境对照；部分高分模型在不支持原参考时仍重复参考，说明排名受 benchmark 条件策略影响。参考本身和构造样本均可能有偏，某些说话人训练/测试重叠不等价于对所有模型证明见过样本；只保留评价设计与反证，不记操纵细节。

### [ExPhy: A Benchmark for Explicit Physical Property Learning in Multi-Object Trajectory Forecasting](https://arxiv.org/html/2608.20009v1)

v1 Benchmark/Evaluation Protocols/Experiments、表 2 与图 3。24,000 模拟场景明确对照物性变化与初始状态变化；PhyODE 以质量、摩擦、回弹作为结构化 readout，再结合物理 solver 与 residual。OOD-Initial 较强参照的轨迹误差下降，但高轨迹准确不等隐参数可靠；模拟标签和可见时间段限制迁移。

### [Auditing Cross-Lingual Fairness in Language Model Watermarking](https://arxiv.org/html/2608.20047v1)

v1 §3–6、图 1–3。六方案、三个开源生成器、十一语言、base-FLORES / instruct-AYA 两条独立设定；匹配误报率的检测效果与阈值无关陪测不同，质量的分布/配对语义/困惑度三指标也不互换。按 typology 的分解在披露语言/方案成立，跨任务族、其他脚本或实际威胁得另验；不记规避步骤。

### [DECOWAM: Decoupled Whole-Body World-Action Model for Legged Mobile Manipulation](https://arxiv.org/html/2608.20114v1)

v1 §IV–VI、表 II/VI、图 2。privileged future teacher 只训练，部署保 causal student，机身/手臂分工与 ego-motion 条件一起改变。使用 50k FastWAM 初始化并比同重放协议，动作 MSE 低约 21.7%；独立训练的消融必须在其套中比。每方法 79 闭环试验见更佳协调、任务完成和强基线相当；样本偏操作、不是通用 locomotion 保证。

### [RoMAN-Flow: Taming Autoregressive Normalizing Flows for Offline Reinforcement Learning in Robotic Manipulation](https://arxiv.org/html/2608.20208v1)

v1 §3.2–3.4、§4 表 1–3，图 1/2。用数据已有动作计算 exact conditional likelihood 和 advantage-weighted 更新，避免每步优化抽 actor 的逆过程；部署学生只模仿多步逆变换，不能继承似然。MetaWorld/LIBERO/RoboMimic 及带 XHand 的 Franka 只对论文协议成立；教师训练、蒸馏、控制/感知路径与不同成功率须分账，单步耗时不等端到端 SLO。

### [Inject, Align, Recover: Staged Post-Training for Retrieval-Free Document Knowledge Internalization](https://arxiv.org/html/2608.20281v1)

v1 Method/Fig. 1、Results RQ1/RQ2 表 1/2。两语料、Llama/Phi/Qwen/SmolLM 多系列，区分同 token 预算 QA-only 的真实前沿；预算匹配四组中三组领域和综合项同时上升，CC Llama 领域 -3.9 pp 换综合 +11 pp。merge 选择、重写语料和评估是额外成本，检索对照不在本闭卷设定，不能说全面优于 RAG。

### [Question-Guided Evidence Acquisition for Multimodal Visual Question Answering](https://arxiv.org/html/2608.19739v1)

v1 §3、§5.1–5.5、表 1/2 与附录 C。问句决定缺哪类局部证据再补 OCR、裁剪或定位、而非一次读完或所有页重复。DocVQA2026 validation 是 80 问题，M109NC 504；后者强依赖真实文字供给，Q-Guide 在 Claude-OCR 32.4%，GT-OCR 53.7%，两者不合并。比较更多规划角色与有限轮数时，不能把多观察的 token/调用代价归为模型理解本身。

### [LoRA-GA²: Low Rank Adaptation with Multi-step Gradient Adaptive Alignment](https://arxiv.org/html/2608.19800v1)

v1 §3.2–3.5 图 2，§4 表 1–3，§5/A.2。探查做完整模型短暂位移并还原，保存沿途方向给两项设计共用；同参考 rank 的 T5-Base / Llama3.1-8B / CLIP 局部对照，真实 per-layer rank 不是固定相同。训练时保普通 LoRA，不代表 probe/累计、SVD、还原和比较人工成本为零；小幅材料不作为通用最优。

### [Measuring What a Specification Determines: A Formal Semantic-Block Model and an Execution-Judged Benchmark](https://arxiv.org/pdf/2608.19475v1)

v1 PDF §IV、VIII 表 II、X、XII。18 个语义块、19 边和依赖闭包约减 71% 上下文；75 个固定执行单元，在相同实现者面板里 clean-loading 72.0→97.3%，但三实现者 aggregate agreement 83.1→83.8%，二实现者 83.2→79.7%；实际数据正确两臂均 19/42。25 项重复差值中位跨度 14.4 pp，默认行为已会高度一致。形式上约束可证明与模型行为可归因不是一回事；单 Oracle→PostgreSQL 测试不能泛化到其他团队、变更期或所有属性。

## 5. 缺口与下一步

本窗终态保留项不用于正面证据、Books 或无遗漏断言；各项定点重开条件如下。

- 外部目录缺口：[混元动态 Research](https://hunyuan.tencent.com/research)明确不复访、不绕行，只有平台恢复并允许查看当日目录，或用户给出官方目录原件时重开相应行。[Meta Publications](https://ai.meta.com/research/publications/)、[Google Research Publications](https://research.google/pubs/)、[MiMo Paper](https://mimo.xiaomi.com/#paper)与 [MiniMax Agent Tech Blog](https://agent.minimax.io/docs/techblog)未给可复核的完整日期目标段，只有含窗口两端的原始官方快照或具体同日正文才定点重开，不整站回溯。外部保留项不用于正面证据、Books 或无遗漏断言。
- arXiv 日期隔离：[19202](https://arxiv.org/abs/2608.19202v1)、[19203](https://arxiv.org/abs/2608.19203v1)、[19204](https://arxiv.org/abs/2608.19204v1)、[19207](https://arxiv.org/abs/2608.19207v1)、[19208](https://arxiv.org/abs/2608.19208v1)、[19269](https://arxiv.org/abs/2608.19269v1)。单 DOI 的登记当日不能消除最早公告界跨日；历史日表已超留存期。恢复只查精确 v1 的直接公告、正式作者正文日期或同等权威可比日期界，不以上下号推同批。本次不计为确定候选，不进入 Books，不支撑覆盖断言。
- 除已隔离的外部缺口及 6 个日期保留项外，本窗无尚可执行的待办。

## 6. 复核

复核者：`/root`（独立于补查作者 `/root/aug22_author`）
结论：通过

逐批校准后复核 31/31 个家族的结论与处置，独立从单篇 DOI 核 28/28 个联合日期界；六条较早提交记录不据登记日强收，官方按日索引超 90 天的错误响应不记作零。重点交叉核实 Qwen 发行说明与该版 CI 的差异、两项 API 合同和 Nested SMC 的权重纠正；其余按分数标准审阅。终审移除 SAPO、Daedalus 不带完整适用测量条件的倍率/时长，把 `19475` 改回标准审阅，复查 Ch77 已有的有效状态及独立证据判定。代表排除抽核了同文重复、领域用途、单任务对照和窗外模型发布信号，不称全量全网。对照原稿、真实标题锚、V3 与 `git diff --check` 通过。原 `/root/aug09_16` 复核仅对应[原滚动窗](../_sources/daily-20260822/baseline-before-supplement-20261121.md#6-复核)。
