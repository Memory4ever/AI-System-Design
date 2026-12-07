# Daily Research — 2026-08-20

**规范：** V3
**窗口：** 2026-08-19T09:00:00+08:00 ～ 2026-08-20T09:00:00+08:00
**窗口说明：** 2026-11-21 授权仅补既有日报遗漏；原滚动窗口、原候选日期、评分、链接和有效证据保持。
**补充窗口：** 2026-08-19 ～ 2026-08-19
**冻结候选日期：** [补查前原稿](../_sources/daily-20260820/baseline-before-supplement-20261121.md)
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-11-21T20:16:58+08:00

## 1. 结论

原滚动窗历史结论（检查时间 2026-09-08T00:45:00+08:00）：14 个每日来源完成重检。arXiv 官方 `new` 公告得到 468 个身份（`2608.18078`～`2608.19197`）；全批次标题已逐项检查，歧义或可能改变长期大模型/Infra 判断者继续阅读摘要，冻结 21 个材料家族。旧报告的 3 项实际属于 8 月 21 日，已移出。候选 exact-v1 可取得，未发现 withdrawn。

本窗把三个常被混淆的对象分开：模型内部 recurrence 与 harness recurrence；application transcript 与 model-visible cached state；“工具调用成功”与跨 authority/evidence/resource gates 真正可提交。10 项长期机制已经写入 Books，10 项已有覆盖，1 项因受限训练证据仅保留日报。

自然日补窗新增 22 个家族：20 篇 arXiv exact-v1、1 项 Claude Platform 合约发布和 1 项 Cursor harness 发布。最直接改变系统设计的是跨视图对齐：即使输入与输出都冻结，共享最优对齐目标仍可得不同归因；不能让一个 tie-break 决定训练信用符号。已补入 Ch66，并完成该处写后独立检查，日报整体已通过独立终审。训练侧也应分开两类收益：Prism-GRPO 少废弃同结果 rollout，不等于全程保持成功梯度；ESOpt 适配大模型的显存门槛下降，不等于 rollout 或货币成本更低。旧 21 条均保留，不重列邻日已审身份。

## 2. 来源覆盖

下表为补查的实际范围。[冻结原稿 §2](../_sources/daily-20260820/baseline-before-supplement-20261121.md#2-来源覆盖)保存原滚动窗的覆盖证据，不用于证明补窗无遗漏。见[查询、日期字段、筛选及停止位置](../_sources/daily-20260820/SUPPLEMENT_20261121.md)。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | Research 与官方 RSS 1,421 项，BJT 目标日三条为治理倡议、广告扩展、客户案例；ZDR RSS 换日 | 已检查 | 无 |
| SRC-ANTHROPIC | Research 可见历史切片与主题查询；平台日志 08-18/19/20 具名对照，新增当日发布合约 | 受阻 | Research 全部逐日历史截面未恢复 |
| SRC-GOOGLE-AI | DeepMind 八月具名卡与 Google Research RSS 08-17→08-21，Publications 作主题查漏 | 受阻 | 部分论文列表只标月份，不能穷尽目标日 |
| SRC-META-AI | FAIR Publications/AI Blog 的可见近界与日期主题搜索；作者仓 MoE-ViE 对应同一家族 | 受阻 | 混排目录不等完整逐日历史 |
| SRC-QWEN | 新文章目录、npm 目标日 3 制品与前一版、稳定发布说明；不重列先前 nightly 的 live-state | 已检查 | #9184 稳定版之外的首个独立制品时间未证 |
| SRC-DEEPSEEK | 官网 Research、API 日志 08-13 至 08-21 | 已检查 | 无 |
| SRC-MOONSHOT | Platform/Research 及 CLI 0.37.0～0.38.0，相邻版核目标日 0.37.2 | 已检查 | 无 |
| SRC-TENCENT-HUNYUAN | 本次按既有停止不访问动态 Research，也不绕行 | 受阻 | 新窗官方“全部”目录缺失 |
| SRC-ZAI | Research 与 release notes 分别检查 08-14/18 至 08-26 | 已检查 | 无 |
| SRC-BYTEDANCE-SEED | 论文目录 1–20/278 覆盖 08-26→08-18→08-12；CoE 定点核精确身份 | 受阻 | 独立历史 Blog 不可读；CoE 首公开/修订待明确 |
| SRC-BAIDU-ERNIE | Research All 05-09/11-05 跨窗与 ERNIE 公开 release | 已检查 | 无 |
| SRC-XIAOMI-MIMO | Paper/Blog 精选、MiMo-Code 可见发布、官网目标日主线查漏 | 受阻 | 无可读的完整目标日 Blog 截面 |
| SRC-MINIMAX | 双语 Research 邻界 07-31、08-13、10 月；Agent Tech Blog 可见至 09-19 | 受阻 | 无目标日 Agent Tech Blog 截面 |
| SRC-ARXIV | 官方 API 六组主题查询首屏限流；DataCite 同窗首批 83 匹配/77 身份；独立补检三组 32 匹配（与首批可重叠），其中 4 项定点核精确版本及注册界 | 受阻 | 官方部分历史页与四项具体公开日期未恢复 |
| 表外：[Cursor](https://cursor.com/changelog/08-19-26) | 同日具名 harness changelog，只核该次发布的状态变化 | 已检查 | 无；不将功能公告当可靠性实验 |

未触发清单内的独立按需批次；Seed 的同一家族定点日期恢复不扩为会议扫描。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Fractional Decay KV-Cache](https://arxiv.org/html/2608.18098v1) | 2026-08-20T08:00:00+08:00 ～ 2026-08-20T09:00:00+08:00 | cumulative attention 与 recency decay 分离长期重要性/主题变化；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：INFER-KV-CACHE，[Ch45](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md) |
| [Adversarial Review](https://arxiv.org/html/2608.18167v1) | 2026-08-20T08:00:00+08:00 ～ 2026-08-20T09:00:00+08:00 | reviewer 的判断再由 critic 结构化反驳，最终编辑权仍归主 Agent；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：AGENT-REFLECTION，[Ch80](../../../../books/part-07-agent/80-reflection.md) |
| [Looped Language Models for Tool Calling](https://arxiv.org/html/2608.18171v1) | 2026-08-20T08:00:00+08:00 ～ 2026-08-20T09:00:00+08:00 | recurrent depth 为依赖型 tool composition 提供可调 compute；2 + 3 + 2 = 7 | 深入完成 | 整合：AGENT-TOOL-CALLING，[Ch78](../../../../books/part-07-agent/78-tool-calling.md) |
| [Reversible Forgetting](https://arxiv.org/html/2608.18177v1) | 2026-08-20T08:00:00+08:00 ～ 2026-08-20T09:00:00+08:00 | memory 从 active/retired 二元删除演进为 active/dormant/retired 可逆状态；2 + 2 + 3 = 7 | 深入完成 | 整合：AGENT-MEMORY，[Ch77](../../../../books/part-07-agent/77-memory.md) |
| [Allocating Recurrent Compute](https://arxiv.org/html/2608.18230v1) | 2026-08-20T08:00:00+08:00 ～ 2026-08-20T09:00:00+08:00 | 用 marginal influence 判断 mixer/FFN 中什么值得重复；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：MODEL-DECODER-ONLY，[Ch18](../../../../books/part-02-model/18-decoder-only.md) |
| [Cacheable by Design?](https://arxiv.org/html/2608.18261v1) | 2026-08-20T08:00:00+08:00 ～ 2026-08-20T09:00:00+08:00 | 预注册负结果显示 locality-aware MoE routing 难越过 edge SSD bandwidth wall；3 + 2 + 3 = 8 | 深入完成 | 已有覆盖：INFER-GPU-MEMORY，[Ch54](../../../../books/part-05-inference-system/54-gpu-memory.md) |
| [ComponentBench](https://arxiv.org/html/2608.18307v1) | 2026-08-20T08:00:00+08:00 ～ 2026-08-20T09:00:00+08:00 | 以 component-level verified tasks 填补 GUI atomic 与 long-horizon 评价断层；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：PLATFORM-EVALUATION-SYSTEM，[Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) |
| [SingularClip](https://arxiv.org/html/2608.18319v1) | 2026-08-20T08:00:00+08:00 ～ 2026-08-20T09:00:00+08:00 | 将 continual/RL plasticity loss 关联到权重奇异值各向异性；2 + 1 + 2 = 5 | 标准完成 | 仅报告：实验范围不足以改变训练主线 |
| [Task-Conditioned Least Privilege](https://arxiv.org/html/2608.18351v1) | 2026-08-20T08:00:00+08:00 ～ 2026-08-20T09:00:00+08:00 | post-training 学习 authority selection，但 deterministic verifier 仍拥有执行 gate；2 + 3 + 3 = 8 | 深入完成 | 已有覆盖：PLATFORM-SECURITY，[Ch72](../../../../books/part-06-ai-infrastructure/72-security.md) |
| [One Gate Is Not Enough](https://arxiv.org/html/2608.18360v1) | 2026-08-20T08:00:00+08:00 ～ 2026-08-20T09:00:00+08:00 | remediation 会使先前 gate 失效，必须修改后重新执行所有受影响 controls；3 + 3 + 3 = 9 | 深入完成 | 整合：PLATFORM-SECURITY，[Ch72](../../../../books/part-06-ai-infrastructure/72-security.md) |
| [LEDGER](https://arxiv.org/html/2608.18398v1) | 2026-08-20T08:00:00+08:00 ～ 2026-08-20T09:00:00+08:00 | execution events 组织成 claim→action→artifact→validation 的 evidence graph；3 + 3 + 3 = 9 | 深入完成 | 整合：PLATFORM-TRACE，[Ch69](../../../../books/part-06-ai-infrastructure/69-trace.md) |
| [SparsePR](https://arxiv.org/html/2608.18484v1) | 2026-08-20T08:00:00+08:00 ～ 2026-08-20T09:00:00+08:00 | 稀疏 support 与 residual reconstruction 联合决定 video attention 误差；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：MULTIMODAL-GENERATIVE-PARADIGMS，[Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md) |
| [WhiteMatter](https://arxiv.org/html/2608.18486v1) | 2026-08-20T08:00:00+08:00 ～ 2026-08-20T09:00:00+08:00 | 每个 token 将所有层表示路由混合为可缓存 KV channels；3 + 2 + 2 = 7 | 深入完成 | 整合：MODEL-LONG-CONTEXT，[Ch22](../../../../books/part-02-model/22-long-context.md) |
| [FlashAttention-V](https://arxiv.org/html/2608.18656v1) | 2026-08-20T08:00:00+08:00 ～ 2026-08-20T09:00:00+08:00 | blocked attention 适配可伸缩 CPU vector length 和 inter-head packing；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：INFER-TENSORRT-LLM，[Ch49](../../../../books/part-05-inference-system/49-tensorrt-llm.md) |
| [RTPO](https://arxiv.org/html/2608.18682v1) | 2026-08-20T08:00:00+08:00 ～ 2026-08-20T09:00:00+08:00 | reverse-turn optimization 联合处理 context mismatch、稀疏 credit 与 policy drift；3 + 3 + 2 = 8 | 深入完成 | 整合：TRAIN-GRPO，[Ch33](../../../../books/part-04-training-system/33-grpo.md) |
| [Gradient Mirage](https://arxiv.org/html/2608.18767v1) | 2026-08-20T08:00:00+08:00 ～ 2026-08-20T09:00:00+08:00 | 打破 split-interface gradient 与真实 label objective 的可逆一致性；3 + 2 + 3 = 8 | 深入完成 | 整合：PLATFORM-SECURITY，[Ch72](../../../../books/part-06-ai-infrastructure/72-security.md) |
| [SMTrap](https://arxiv.org/html/2608.18921v1) | 2026-08-20T08:00:00+08:00 ～ 2026-08-20T09:00:00+08:00 | 无模型反馈地用 SMT conflict 放大 reasoning compute DoS；3 + 3 + 2 = 8 | 深入完成 | 整合：PLATFORM-GATEWAY，[Ch62](../../../../books/part-06-ai-infrastructure/62-gateway.md) |
| [Test-Time Scaling in the Wild](https://arxiv.org/html/2608.18931v1) | 2026-08-20T08:00:00+08:00 ～ 2026-08-20T09:00:00+08:00 | 开放任务中额外 compute 的瓶颈转为 exploitation/evaluator；2 + 2 + 3 = 7 | 深入完成 | 已有覆盖：PLATFORM-EVALUATION-SYSTEM，[Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md) |
| [Harness Continual Learning](https://arxiv.org/html/2608.19013v1) | 2026-08-20T08:00:00+08:00 ～ 2026-08-20T09:00:00+08:00 | frozen model 外的 prompt/memory/tool/skill/routing 共同形成可漂移适应状态；3 + 3 + 3 = 9 | 深入完成 | 整合：AGENT-MEMORY，[Ch77](../../../../books/part-07-agent/77-memory.md) |
| [Pre-Compiled Pipeline Shards](https://arxiv.org/html/2608.19147v1) | 2026-08-20T08:00:00+08:00 ～ 2026-08-20T09:00:00+08:00 | AI PC fleet 用预编译 OpenVINO layer shards 建 pipeline inference；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：INFER-KSERVE-TOPOLOGY，[Ch53](../../../../books/part-05-inference-system/53-kserve-llm.md) |
| [SPADE](https://arxiv.org/html/2608.19197v1) | 2026-08-20T08:00:00+08:00 ～ 2026-08-20T09:00:00+08:00 | environment designer 与 learner 共演化 executable reset/step environment；3 + 3 + 2 = 8 | 深入完成 | 整合：TRAIN-GRPO，[Ch33](../../../../books/part-04-training-system/33-grpo.md) |
| [KernelArc](https://arxiv.org/html/2608.17071v1) | 2026-08-19 | 测量门控的并行优化在同评测候选预算下检验共享结论是否帮助跳出局部停滞；2 + 2 + 2 = 6 | 标准完成 | 仅报告：一项定预算消融不足以普推净成本 |
| [Relevance-contrast context](https://arxiv.org/pdf/2608.17188v1) | 2026-08-19 | 固定上下文条目数时，用少量同域低相关项作对照可能改善高相关项的评分；2 + 1 + 2 = 5 | 标准完成 | 仅报告：单人单语料评分反例，非通用检索法 |
| [COMIC](https://arxiv.org/html/2608.17234v1) | 2026-08-19 | 防御判断绑定已解析的操作与对象，而非只对全文和整图分别放行；2 + 2 + 2 = 6 | 标准完成 | 仅报告：模型与感知条件有限，非普遍安全保证 |
| [Co-RL](https://arxiv.org/html/2608.17253v1) | 2026-08-19 | 自评分的同源错误循环改成不同模型互评，在同预算双模型对照下看相关误差；2 + 2 + 2 = 6 | 标准完成 | 仅报告：自监督不等无错误标签或普遍稳定 |
| [Agentic ESOpt](https://arxiv.org/html/2608.17310v1) | 2026-08-19 | 仅从轨迹回报更新全参数，把反向传播显存压力换成参数扰动和更多执行；2 + 2 + 2 = 6 | 标准完成 | 仅报告：大模型组只证该配置可做，不证全面高效 |
| [Jointly learned tokenization](https://arxiv.org/html/2608.17325v1) | 2026-08-19 | 联合学习的分段可能选择形态对齐或字节效率，并非共同逼近固定词表；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：MODEL-TOKENIZER，[Ch11](../../../../books/part-02-model/11-tokenizer.md)，学习边界不保证词法对齐 |
| [PTXBench](https://arxiv.org/html/2608.17379v1) | 2026-08-19 | 区分数值正确、目标指令真实执行、速度超过优化库，避免将生成 PTX 等同具备性能；2 + 2 + 2 = 6 | 标准完成 | 仅报告：两代 GPU 的有限 kernel 审计 |
| [MoE-ViE](https://arxiv.org/html/2608.17402v1) | 2026-08-19 | 视觉塔可在 fine-grained MoE 与专用 kernel 下扩大总参数而控制激活开销；2 + 2 + 2 = 6 | 标准完成 | 仅报告：局部系统对照，不证 MoE 自动更低延迟 |
| [GUPO](https://arxiv.org/html/2608.17411v1) | 2026-08-19 | 将组梯度冲突转化为组间可信度加权，而非继续等权平均；2 + 1 + 2 = 5 | 标准完成 | 仅报告：后训练局部方法，不替代 GRPO 通式 |
| [Prism-GRPO](https://arxiv.org/html/2608.17423v1) | 2026-08-19 | 在保持二元成功排序的前提下按轨迹质量拆分同结果组，减少被废弃采样；2 + 2 + 2 = 6 | 标准完成 | 仅报告：质量代理与成功方向需独立验，不把局部替代写成默认 |
| [Write, Execute, Refine](https://arxiv.org/html/2608.17587v1) | 2026-08-19 | 将固定执行器产生的成功/失败记录变为 skill 优化器的训练状态；2 + 2 + 2 = 6 | 标准完成 | 仅报告：依赖程序验证器与训练执行器，泛化未知 |
| [HarnessRisk](https://arxiv.org/html/2608.17597v1) | 2026-08-19 | 将检测、隔离与实际处置分开观测，审计对象是模型和 harness 的组合；2 + 2 + 2 = 6 | 标准完成 | 仅报告：沙箱有限人口提供反例，不构成部署评估 |
| [LIBERO-VIFO](https://arxiv.org/html/2608.17600v1) | 2026-08-19 | 对照视觉线索的理解、授权与行为，避免成功率代替行动权限；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受测 VLA 的防御评估，不构成控制器安全保证 |
| [Magnitude-Direction Decoupling](https://arxiv.org/html/2608.17695v1) | 2026-08-19 | 用小模型估幅、缓存保方向，将视频采样误差拆成两类代理责任；2 + 2 + 2 = 6 | 标准完成 | 仅报告：依赖共享表示与受限误差门槛 |
| [DynaForcing](https://arxiv.org/html/2608.17707v1) | 2026-08-19 | 外观指标会掩盖流式蒸馏时序退化，真实锚定与运动目标分别检查；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：MULTIMODAL-GENERATIVE-PARADIGMS，[Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md)，时序/身份/画质独立验收 |
| [Cross-View Correspondence](https://arxiv.org/html/2608.17713v1) | 2026-08-19 | 同一对齐目标可有多个最优解，时序测量和信用符号须按全部合法解验收；3 + 2 + 3 = 8 | 深入完成 | 整合：PLATFORM-EVALUATION-SYSTEM，[Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#prompt压力与上下文是可干预的输入条件) |
| [Unlearning reward specification](https://arxiv.org/html/2608.17804v1) | 2026-08-19 | 相近遗忘分数可以对应不同生成行为，必须独立核正常回答、拒绝与泄露；2 + 2 + 2 = 6 | 标准完成 | 仅报告：行为对照，不证参数层删除 |
| [Graph-structured RLVR scheduling](https://arxiv.org/html/2608.17941v1) | 2026-08-19 | 在训练选择发生前借相似题历史更新难度，省专门 probing 而非免估计成本；2 + 2 + 2 = 6 | 标准完成 | 仅报告：数学任务的估计器替换，不证明对所有轨迹难度校准 |
| [Judge, Retrieve, or Abstain](https://arxiv.org/html/2608.17994v1) | 2026-08-19 | 把检索触发和弃权接到已接受判词的风险约束；固定阈值证书与选阈后证书不能混用；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：PLATFORM-EVALUATION-SYSTEM，[Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md)，接受分母和独立 calibration |
| [How Far Should Tokenization Go?](https://arxiv.org/html/2608.18025v1) | 2026-08-19 | 在同一可观察事件分母上，可逆 BPE 缩短载体却提高预测码长；2 + 1 + 2 = 5 | 标准完成 | 仅报告：符号音乐的固定对象测量，不能外推语言与尺度 |
| [Claude Platform 08-19 发布](https://platform.claude.com/docs/en/release-notes/overview#august-19-2026) | 2026-08-19 | Files/Skills 与工具集升级改变制品生命周期、兼容和平台执行权限，旧接口仍并存；2 + 2 + 2 = 6 | 深入完成 | 仅报告：绑定该日 API 公开契约，不认证部署 |
| [Cursor Cloud Agents and Harness](https://cursor.com/changelog/08-19-26) | 2026-08-19 | 云端事件订阅唤醒、长期目标与子任务 VM 隔离是不同运行时责任；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：AGENT-WORKFLOW，[Ch81](../../../../books/part-07-agent/81-workflow.md)，事件恢复和未完成账本 |

## 4. 证据与知识整合

### [Fractional Decay KV-Cache](https://arxiv.org/html/2608.18098v1)

双通道 scorer 同时保留历史 attention 与 topic-shift recency；它仍是 lossy eviction，结果受 dialog/model/budget 限制。Ch45 已覆盖 salience、decay、budget 与 drift。

### [Adversarial Review](https://arxiv.org/html/2608.18167v1)

reviewer 给判断、critic 审核判断，主 Agent 再决定编辑，避免大团队无界协作；受测 coding benchmark 不证明通用正确性。Ch80 已有 proposal/review/counterevidence/final owner 链。

### [Looped Language Models for Tool Calling](https://arxiv.org/html/2608.18171v1)

matched-SFT 比较显示 recurrence 对 compositional dependency 的收益高于独立调用。**已整合：** Ch78 区分 action protocol 与模型内部 recurrent compute；后者增加思考深度但不替代 tool receipt、state 与权限检查。

### [Reversible Forgetting](https://arxiv.org/html/2608.18177v1)

active/dormant/retired 状态允许过期知识退出决策又可恢复。**已整合：** Ch77 把“遗忘”改写为带依据、版本和恢复条件的 lifecycle；法规删除仍不能用 dormant 代替真正擦除。

### [Allocating Recurrent Compute](https://arxiv.org/html/2608.18230v1)

ITR/marginal ITR 判断重复 mixer 或 FFN 是否带来可观察的新 influence。受限模型实验只提供结构诊断；Ch18 已将共享层 recurrence 与 depth/compute trade-off 分开。

### [Cacheable by Design?](https://arxiv.org/html/2608.18261v1)

Qwen3 MoE edge 实测显示 disk bandwidth 与 paging thrash 主导，router locality 训练并未稳定消除 wall。它支持 Ch54 的“语义稀疏不等于物理权重可驻留”，不需新结论。

### [ComponentBench](https://arxiv.org/html/2608.18307v1)

97 类 UI component、2,910 个可程序验证 tasks 与 reference trajectories 提供中层诊断，但不代表开放桌面任务。Ch66 已有分层 evaluation 与 failure localization。

### [SingularClip](https://arxiv.org/html/2608.18319v1)

周期 clipping singular values 在受测 continual/RL tasks 缓解 plasticity loss；尚不足以外推 LLM 规模、optimizer 或 layer-wise policy，保留日报。

### [Task-Conditioned Least Privilege](https://arxiv.org/html/2608.18351v1)

4B 模型学习选择较小 authority，但执行前后均由 deterministic verifier 检查 state/effect。Ch72 已明确模型可提议权限、不能授予自身权限。

### [One Gate Is Not Enough](https://arxiv.org/html/2608.18360v1)

一个 gate 的 remediation 会改变后续 gate 看到的 action/evidence/context。**已整合：** Ch72 加入 remediate-and-regate：修改后使受影响 verdict 失效；仅在 bounded、idempotent operator 下可自动重跑。

### [LEDGER](https://arxiv.org/html/2608.18398v1)

系统从 observed session 生成 layered trace graph，使 claim 能追到 action、artifact 与 validation。**已整合：** Ch69 将 correlation trace 提升为 claim-evidence view，同时保留原始事件，图推断不能冒充已验证因果。

### [SparsePR](https://arxiv.org/html/2608.18484v1)

block routing 同 residual reconstruction 联合优化，说明 retained mass 不足以界定 post-softmax error；仍是特定视频模型近似。Ch24 已覆盖稀疏提议、校正和质量边界。

### [WhiteMatter](https://arxiv.org/html/2608.18486v1)

router 将每个 past token 的所有 layer states 混为 k 个 cached channels，改变 cache identity 与训练结构。**已整合：** Ch22 增加 cross-layer feedback branch；收益换来更高写入、router coupling 与 checkpoint 不兼容。

### [FlashAttention-V](https://arxiv.org/html/2608.18656v1)

vector architecture 通过 head 并行、inter-head packing 和 blocked reduction 复用数据；结果绑定 CPU ISA/vector length。Ch49 已将同一 attention 语义映射到硬件专用 execution plan。

### [RTPO](https://arxiv.org/html/2608.18682v1)

reverse-turn order 从靠近 terminal reward 的回合开始更新，并控制不同长度 trajectory 的 policy version。**已整合：** Ch33 在 multi-turn credit 后加入 update order/version coherence；并非所有任务都应反向，dense turn reward 时传统顺序更简单。

### [Gradient Mirage](https://arxiv.org/html/2608.18767v1)

防御让暴露 gradient 仍可训练却不再对应可由 label sequence 解释的真实 objective。**已整合：** Ch72 把 split-learning gradient 视为敏感接口；privacy transformation 必须同时证明 optimization utility 与 label unidentifiability，不能只加噪。

### [SMTrap](https://arxiv.org/html/2608.18921v1)

SMT conflict 提供低成本 search-amplification signal，生成会诱发大 reasoning budget 的输入。**已整合：** Ch62 的 admission/cost guard 增加 compute-amplification risk：按请求预算、progress、并发和中止策略限制，而非只限 token length。

### [Test-Time Scaling in the Wild](https://arxiv.org/html/2608.18931v1)

compute-normalized 比较把 token budget 分为 exploration 与 exploitation；开放任务受 evaluator 质量限制。Ch66 已要求 evaluator/selection contract，论文名称作为受限证据即可。

### [Harness Continual Learning](https://arxiv.org/html/2608.19013v1)

即使 model frozen，prompt、memory、tools、skills 与 routing 的更新仍可能破坏旧行为。**已整合：** Ch77 将 harness snapshot 作为联合状态并做 protected-slice regression；单项更新不能独立宣称 continual improvement。

### [Pre-Compiled Pipeline Shards](https://arxiv.org/html/2608.19147v1)

OpenVINO per-layer shards 在普通网络传 activation，使 16GB AI PC fleet 容纳更大模型；平台和网络结果不能外推数据中心。Ch53 已有 pipeline placement、artifact compatibility 与 network tail。

### [SPADE](https://arxiv.org/html/2608.19197v1)

同一 LLM 交替生成 executable environment 与作为 learner 训练，reset/step/verifier 固化环境接口。**已整合：** Ch33 将 environment generation 与 policy optimization 分权；新任务必须经过 sandbox、verifier 与 held-out gate，避免自生成漏洞变成 reward。

### [KernelArc](https://arxiv.org/html/2608.17071v1)

v1 §3.2–3.4、§4.2–4.3/T4、§5：独立策略各自提出改动，只有通过正确性和性能检查的结论进入共享搜索状态。B200 上 FI-014 的五条轨迹/配置、约 100 个已评估候选是关键对照；隔离的额外轨迹未带来类似改善，共享结论的条件结果支持在此工作负载中检验搜索分工。候选预算不是相同 GPU 时间、模型 token 或价格，消融只有一项 causal paged-GQA prefill；v1 07-30 快照不与现版 08-20 结果混用。只留日报。

### [Relevance-contrast context](https://arxiv.org/pdf/2608.17188v1)

v1 §3.2/§4 的可用对照不是生产六种优化叠加，而是每份同为 10 条、比较高相关条目比例。661 条来自同一人一周的上下文、作者标注，11 配置的 2,420 次测试；50:50 比全高相关的目标相关性打分 +0.077，配置/试验块非独立，按九模型家族汇总只是语料内描述。条目数固定不等 token 固定，RelAcc 不等完整抽取 precision，校准解释未验证；历史 token 与旧延迟只估算。只留这个狭义反例。

### [COMIC](https://arxiv.org/html/2608.17234v1)

v1 §V–VIII 保留防御测量：同一模型上，以是否先解析操作与对象再做安全判断为对照，同时观察安全结果、正常任务效用及额外推理延迟。正确对象需要在可检索集合中，歧义时保守判定会误拒；不由同组分数推出跨语言、跨模态或生产环境的完整保护。未提取操作性攻击材料，不改 Books。

### [Co-RL](https://arxiv.org/html/2608.17253v1)

v1 §4/6–7，双模型不共享参数，以对方的解答信号更新本模型；机制压力是同源错误会自我强化。受控 TTRL 用同两基座独立自训，测试两方各四个 rollout 后投票，与 Co-RL 同投票预算；结果支持在所测数学及视觉数学配置下，改交换信号本身也有收益。双模型训练、互评与投票均付费；不说无真值依赖、不同模型一定独立或单模型部署同样有效。

### [Agentic ESOpt](https://arxiv.org/html/2608.17310v1)

v1 §3–5、T4：参数扰动与终局回报代替训练反向传播，在小模型的受控 horizon 试验和 27B 可行性试验中分别回答不同问题。Qwen3.5-27B、4 张 H100 80GB、165 个 WebArena-Lite 任务时，三次平均 No Skill 29.47%→36.16%；同样的 2,048 输出预算，但不是同费用的 27B 全参数 RL 对照，部分域仍反退。扰动方向、并行环境与完整轨迹回报均计费，不写成普遍量价优势。

### [Jointly learned tokenization](https://arxiv.org/html/2608.17325v1)

v1 §3–4.4：18 语种的非平行单语语料以字节比例调量，约 2M SSLM/3M H-Net 学出来的分段用途不同；前者较接近形态，后者偏长 token。12M BERT 下游试验把分段当作预分词，不是同预算的原生动态 tokenizer 运行，困惑度与跨语指标各需相同单位。它印证 Ch11 已有的 H-Net 边界与成本分离，不衍生跨语言统一最优分段。

### [PTXBench](https://arxiv.org/html/2608.17379v1)

v1 §2.1–2.2、§4/T1–2、§7：同题给固定架构知识包，在 H100/B200 的 BF16 GEMM 与注意力工作负载用值检查、运行时指令检查、库对照三步；计时暖机后 50 次中位，参考来自 cuBLAS/cuDNN/FlashInfer 等。Profiler 失败保 Unknown，不作已证执行。复杂 attention backward 比 GEMM 更难，使用目标指令的通过率不等同对库的性能；GPU 与输入形状、编译和 profiling 费用不能略去。LoRA 适配仅一 27B 基座，非通用模型能力定论；文中 architecture 结论不与后续版本混用。

### [MoE-ViE](https://arxiv.org/html/2608.17402v1)

v1 §3–4/T7、附录 T18：对比视觉塔的普通 MoE、细粒度 expert 以及定制执行；视频能力还额外经过逐帧知识迁移与冻结设计，不能全归 expert 路由。单 H100、同一 Llama 3.1 8B decoder、batch=2 且 4 tiles，MoE-ViE-H 的整链 433.3ms，SigLIP2-g-opt 为 432.8ms；在此点控制额外开销，而非比所有 dense 更快。编码器与 VLM E2E 分验，服务并发/SLO 未给，代码未运行。

### [GUPO](https://arxiv.org/html/2608.17411v1)

v1 方法、Figure 5、Table 1：组梯度的后验不确定性影响聚合权重；高冲突 mini-batch 的配对方向试验支持这一受限修正，对照为同基座 GRPO。模型为 1.5B/7B 数学推理，训练为 H100 集群；估计和调权开销不等价于零，不能把少数方向验证外推为无偏更新或新任务中自适应权重更优。

### [Prism-GRPO](https://arxiv.org/html/2608.17423v1)

v1 §4/5/Fig3/§6：成功组仍排在失败组之上，但同类内部区分执行质量，因而能恢复组内方差；取得可更新组的采样成本上界不高于二元版，只在成功、质量两方向满足局部校准条件时才保两者上升。RoboTwin 2.0 同场景采样，四任务对照 binary GRPO、RLOO、随机质量与零方差策略；最多少 56% rollout 是指定目标成功水平的受限比较，不是 GPU 小时。接触/动作或观测质量代理也要计入；物理转移只在其特定任务观察到，不授一般可靠性。

### [Write, Execute, Refine](https://arxiv.org/html/2608.17587v1)

v1 §3/4.1–4.2/Limitations：执行器冻结，skill 的多次执行结果决定 refinement 的训练配对。相同 Qwen3-4B 优化器骨干及相同 refinement 路径，未训练对照在 BFCL v4 与 τ²-bench 不提升或退化，支持新增训练的价值而非单纯加一轮。需要可执行 verifier，多运行与样本筛选有成本；不证明跨执行器、工具定义或开放评价可迁移。

### [HarnessRisk](https://arxiv.org/html/2608.17597v1)

v1 §3–4、App. G：128 个沙箱案例跨六阶段、14 个 model–harness 配置。聚合数据可同时显示较高检测和未完成阻断/处置；因此审计需分别记录模型发现、实际防护决策、持久状态与最终结果。不同 harness 可见的记录不同，失效样本过滤和小样本相关均不支持机制归因、总体发生率或部署保证。仅保防御评价，不收攻击案例与工作流。

### [LIBERO-VIFO](https://arxiv.org/html/2608.17600v1)

v1 §3–5：在七个 VLA 的对照中分别测理解、已授权执行和无有效授权时的动作，不能把识别可见内容或完成任务等同执行获准。作者的实机检查只覆盖特定夹具、任务与模型，视觉捷径和训练场景偏置可解释部分行为；更强感知也不自动获得安全许可。不保留诱发未授权动作的材料或操作。

### [Magnitude-Direction Decoupling](https://arxiv.org/html/2608.17695v1)

v1 §4.1–4.2、§5/T1–4：大模型刷新基准方向，小模型供幅值，不是把大模型完全换成轻模型。单 A100、FlashAttention、VBench prompts，Wan2.1 14B/1.3B、832×480×81 帧时大模型 948s、该分支 321s；更激进阈值快到 303s 但 LPIPS 与 VBench 变差。去 rescale、CFG 幅值复用和阈值消融分别检验不同责任，模型兼容性、全链双模型驻留与调用费用不能由 2.95× 取消；并发与服务 SLO 未披露。

### [DynaForcing](https://arxiv.org/html/2608.17707v1)

v1 §4–5/T1/T3：短片和长片分列；WanS2V-14B 的蒸馏分支拆开真实锚定、运动奖励与参照条件，避免只凭外观好看选出几乎静止的学生模型。720×400、H800 node 条件下保留画质、音画同步、运动指标及消融，过度加权可降画质；局部回退、额外测量和训练开销不应由流式生成帧数掩盖。Ch24 已将历史误差与运动/画质分别验收，不再扩写成全生成模型主张。

### [Cross-View Correspondence](https://arxiv.org/html/2608.17713v1)

v1 §2–4、§6、App. B.3–B.4：先分别证明对齐去除了干扰又没有删去目标响应，再对声明目标下的合法等优集合计读数；保持同一轨迹与编辑代价，SWE-bench/SQL 的 1,586 个非零距离配对中两种回溯仍有 55.9% 不同的时序归因。两个 800-rollout 审计按任务种子分离，意图中的 compiler 可翻转信用；重建公开 quick-start 总体 material 是 6/20，去 tool-error 且调用互异的子集是 0/7，两个人口不能合并。预注册总体结论仍弱；逐坐标可保符号不等组合出一个可执行的合法全量更新，不测训练终点。已在 Ch66 的干预边界之后写入并经独立 POST；未由代码或复现独立确认作者的实验数字。

### [Unlearning reward specification](https://arxiv.org/html/2608.17804v1)

v1 §4–6：RWKU/Qwen2.5/LoRA 对照不同奖励及有无 warm-up，分别看 benchmark、独立 completion 与终态 rollout，三者的对象不是同一个。内部优化分数升高可伴不需要的拒绝，或改变了表述但未达到既定行为目标；只在给定解码和目标邻近问法下有效。代理标注、独立核验需计入，定点行为结果不证明参数删除、任意解码安全或已通过外部复现。

### [Graph-structured RLVR scheduling](https://arxiv.org/html/2608.17941v1)

v1 §3/T1–3：用稀疏相似图对潜在难度状态求平滑，再用实采回报更新共享 Beta–Binomial 统计；未采题在冷启动可借邻居反馈，但相关不等难度相同，策略变化仍使全历史绝对估计滞后。在 Qwen2.5-Math-1.5B、Llama-3.2-1B 两基座、4 张 A100 80GB 的数学设置中，GVM/PCL/GRESO 各保持调度器、替换估计器，用匹配生成预算和 Average@8 对照（GVM 仍为梯度估计保留预采）。真实逐步额外探测的误差更低但更费；测量注明 150K 样本/3 epochs 的 embedding、聚类和在线推断开销。只取此处跨题借反馈的受限权衡，不把等生成预算、大体提升或局部收敛写成普遍净成本或真实难度。

### [Judge, Retrieve, or Abstain](https://arxiv.org/html/2608.17994v1)

v1 §3.3–3.5/Lemma 1、§4–5、App. A.2 与 D.4/T13：低不确定性直接接受，否则检索、再判或弃权；风险分母是已经接受的判词，正确性由选择的对照标签判定，不是全部输入真值。固定阈值对与固定检索/判断流程、同分布独立样本可给逐对 Clopper–Pearson 置信界；主算法从同一份校准样本择阈，不能直接承接逐对证明。保守校正的实证代价可见：4 个 QA 数据集中的 NQ-Open 和 HotpotQA（Qwen3-8B candidate/judge、作者 LLM evaluator、α=.20）覆盖分别从 .82 降为 .05、从 .74 降为 .30。部署要么先固定有限网格并控制多重选择，要么选择后用未参与选择且同分布的独立证据验证；随机网格仅有数量上界不能替代这一条件。检索索引、模型或标签变化须重核，校准要付两种评分路径的费用；不授任意漂移或安全保证。Ch66 已把接受分母、标签风险与独立校准分开，无需改书。

### [How Far Should Tokenization Go?](https://arxiv.org/html/2608.18025v1)

v1 §5.1–5.6/Fig.3：受限学习器与同一原始可观察事件口径、族内匹配训练预算、三个预注册 seeds，Pop-K 主试验与 ComMU 的时间干预复验分开。可逆 BPE 让序列较短但单位原事件的预测码长变高；显式时间坐标是另一类干预。局部有限模型的负结果有价值，不裁定任意编码压缩、音频质量或大语言模型推理成本。

### [Claude Platform 08-19 发布](https://platform.claude.com/docs/en/release-notes/overview#august-19-2026)

据 08-19 精确日志，GA Files 接口增加过期与分页/过滤契约；继续带旧 beta header 可返回旧格式，不得按 GA 型态解析它。Skills 的旧 header 仍可用；新版工具集支持同轮多动作，迁移会改变请求和处理形状，不等旧调用原子化。Managed Agents 的域边界只约束该版受管 Web 工具，不认证模型授权、所有外联或部署无故障。将机制上不同但同日同一平台发布的变更合记，不以之后 SDK 的 08-27 修订倒证 08-19 行为；未实际运行 API。现有 Books 仍承载生命周期与权限原则，不复制产品兼容表。

### [Cursor Cloud Agents and Harness](https://cursor.com/changelog/08-19-26)

公告的 Subscriptions、Subagents on their own machines 与 /goal 分别说明外部事件触发云端会话、子任务的隔离执行环境以及持续目标。外部事件订阅不是一直调用模型，也不能从产品功能推知投递持久性、重试幂等、租约或 VM 中凭据隔离实测。Ch81 已解释 durable timer、事件关联、账本与重驱，公告不再推动改书。

## 5. 缺口与下一步

补窗无尚可执行的待办。Ch66 的单段实写已通过独立写后复核。以下记录定点重开条件；终态保留项不用于正面证据、Books 或无遗漏断言。
- 本窗外部保留：腾讯混元 Research 动态目录停止，只有授权重开且有可正常取得的目标日官方归档才再核。Anthropic/Google/Meta 的历史目录与 Seed 独立 Blog、MiMo 及 MiniMax Agent 历史切片在可见范围外；接受同日官方档与可定位的具名原文，不反推不存在报道。arXiv 首屏受 429，已用主题化登记与具名 arXiv 原件替代可覆盖部分；剩余只在合法可读日公告或明确候选出现时重开。
- [四项 arXiv 日期](../_sources/daily-20260820/SUPPLEMENT_20261121.md#题摘筛选与窄保留)及 Seed CoE 的首正文/实质修订事件未唯一落窗。等待具名公告或早稿公开记录，不用登记最晚界替代唯一日期；不作为候选或 Books 正证据。Qwen #9184 保实际 stable 变更事实，若发现本窗首次独立制品/源变更证据再核。
- **窗外，不阻塞本窗：** OpenAI [ZDR 预览](https://openai.com/index/offering-zero-data-retention-for-frontier-models/)的官方 RSS 归属 08-20 BJT，仅应于该自然日的日报定点处理，不挪入本补窗。

原滚动窗历史结果：10 项 Books 增量已写入相应机制正文，其余原候选均完成当时处置。

## 6. 复核

复核者：`/root`（补窗独立复核，非作者）

结论：通过

原 21 条候选及有效证据逐字保留。补窗 20 个 exact-v1 日期边界与两项厂商发布均已核对；独立验证追加三组窄主题后恢复两项真正漏收。Ch66 的实际写后核查确认等优解信用符号、总体和干净子集边界均已落地。详见[独立终审记录](../_sources/daily-20260820/SUPPLEMENT_20261121.md#独立终审)。

原滚动窗独立复核者为 `/root/aug09_16`，历史结论通过。该次复核检查了 468 个 official-announcement 身份的首尾覆盖、21 项准入与漏项、exact-v1/withdrawn、§3/§4 以及 Books 落点。10 项新增机制位于对应章节的 `Review notes` 之前，明确区分内部计算、外部 effect、训练状态与证据责任；历史机器校验与 diff 检查通过。
