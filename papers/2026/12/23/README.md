# Daily Research — 2026-12-23

**规范：** V3
**窗口：** 2026-12-22 ～ 2026-12-22
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-25T21:29:14+08:00

## 1. 结论

分布式稀疏注意力的主 KV 仍在，并不保证对应请求可以从头复用同样长的前缀；需要把每个必需状态组的连续可用长度分别核算。数据管线方面，预编译 LLM-wiki 可以缩小查询上下文，却没有在所测合成 QA 上稳定提高事实召回；编译丢失、查询费用和重建费用要分开看。

本窗 42 个候选家族，39 个新入选家族、3 个已处理家族的重要更新；23 项深入、19 项标准审阅。Ch45 已写入可用前缀的状态组边界，另 1 项已有具体章节覆盖。四处历史撤回的旧依赖已按精确版本解除，不把 OAI 记录日期当撤回公告日期。无未处理的当窗普通工作；Replacement 段与暂停来源的外部限制见 §5。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [Research](https://openai.com/news/research/?display=list)与 [RSS](https://openai.com/news/rss.xml) 从 12-23 两篇到 12-21 Voyager；[Codex alpha 比较](https://github.com/openai/codex/compare/rust-v0.180.0-alpha.16...rust-v0.180.0-alpha.27)定点核 12-21 16Z 到 12-22 16Z。 | 已检查 | Safety Cases 和 alpha 发布各一同族差额；RSS 12-22 19Z 的金融服务更新属北京 12-23。 |
| SRC-ANTHROPIC | [Research](https://www.anthropic.com/research)与 [News](https://www.anthropic.com/news)跨 12-23 至 12-21；[CLI 发行](https://github.com/anthropics/claude-code/releases)及 [npm](https://registry.npmjs.org/@anthropic-ai/claude-code)核 v2.1.354–356。 | 已检查 | OSS Scanner 防御性评估入选；暗物质应用范围外，CLI 例行稳定性修复未入选。 |
| SRC-GOOGLE-AI | [DeepMind Publications](https://deepmind.google/research/publications/) 12-04→11-29，[News](https://deepmind.google/blog/)近端 Helium、Agent 实时监督和 Live；[Research Publications](https://research.google/pubs/)及 [RSS](https://research.google/blog/rss/) 12-23→12-18，Gemini API [changelog](https://aistudio.google.com/docs/changelog#12-18-2026)可见上沿 12-18。 | 已检查 | 具名 Agent 监督原页 `2026-12-21T14:00:00Z` 已出窗；Shopping 的 D/P 机制来自旧论文，本窗博客不新增可比证据。 |
| SRC-META-AI | [Research](https://ai.meta.com/research/)和 [FAIR 论文目录](https://ai.meta.com/results/?content_types%5B0%5D=publication)可见 12-18→11-12→11-04，[Muse 发布记录](https://github.com/meta-models/muse-inference/releases)近端 rc.7 12-19 UTC。 | 已检查 | 可见研究目录及确版发布内无本窗事件。 |
| SRC-QWEN | [旧博客](https://qwenlm.github.io/)上沿 Qwen3Guard；当前[英文目录](https://qwen.ai/api/v2/article/retrieval?type=qwen_ai&language=en-US)、[中文目录](https://qwen.ai/api/v2/article/retrieval?type=qwen_ai&language=zh-CN)近端 12-10／11-16；[Qwen Code 稳定、SDK 和实验制品](https://github.com/QwenLM/qwen-code/releases)核本窗前后。 | 已检查 | v0.31.0 的新发行合同入选；SDK 同版本 bundling 不计另一家族。 |
| SRC-DEEPSEEK | [官方新闻和 Research Index](https://www.deepseek.com/en/news/)、[API 更新](https://api-docs.deepseek.com/zh-cn/updates/)最新 12-14；[Harness](https://github.com/deepseek-ai/deepseek-harness/releases)12-17 rc.4→12-23 rc.5／0.4 初版，中间无本窗发行。 | 已检查 | 无。 |
| SRC-MOONSHOT | [研究目录](https://www.kimi.com/en/blog/) 12-22 K3.2 Flash→10-24；[开放平台博客](https://platform.kimi.com/blog)上沿 2025-11-07；[Kimi Code](https://github.com/MoonshotAI/kimi-code/releases)确版查 12-21 稳定→12-23 稳定及夹间预发行。 | 已检查 | 博文与 Code 上线分属两个事件；本窗博文和 canary 未入选，[筛选理由](../_sources/daily-20261223/DISCOVERY.md)。 |
| SRC-TENCENT-HUNYUAN | 依[用户暂停记录](../_sources/daily-20261204/DISCOVERY.md)，未发请求，不启用替代路径。 | 受阻 | 仅明确解除暂停后定点查官方「全部」的目标日期切片。 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)置顶 11-22→08-26，[Model Release Notes](https://docs.z.ai/release-notes/new-released)日期上沿 08-26，[ZCode](https://zcode.z.ai/en/changelog) 12-15→12-08。 | 已检查 | 可见官方目录本窗无机制变化。 |
| SRC-BYTEDANCE-SEED | [Research](https://seed.bytedance.com/en/research)模型头条 12-14→11-30；[模型博客](https://seed.bytedance.com/en/blog_list/models?view_from=research)、[研究博客](https://seed.bytedance.com/en/blog_list/research?view_from=research)新序；[论文目录](https://seed.bytedance.com/en/public_papers)上沿 11-14→11-08。 | 已检查 | 不因具名代码目录运营更新触发全站扫描。 |
| SRC-BAIDU-ERNIE | [技术博客](https://ernie.baidu.com/blog/zh/)及 [Research](https://ernie.baidu.com/zh/research/) 11-11→11-09→11-05；[模型发布](https://github.com/PaddlePaddle/ERNIE/releases)首项 2025-06-30。 | 已检查 | 无。 |
| SRC-XIAOMI-MIMO | [Paper／Blog](https://mimo.xiaomi.com/)可见论文头部 06-29 MOPD→03-13；[MiMo Code 发布](https://github.com/XiaomiMiMo/MiMo-Code/releases)上沿 11-27。 | 已检查 | 限官方可见目录及发行。 |
| SRC-MINIMAX | [英文](https://www.minimax.io/blog)/[中文](https://www.minimaxi.com/blog) 12-22 EDA 合作→12-16 技术，查 [Agent Tech](https://code.minimax.io/docs/techblog) 11-17→11-05，[OpenAgentCore](https://github.com/MiniMax-AI/OpenAgentCore/releases)上沿 12-21。 | 已检查 | EDA 公告为合作范围，不给核验模型或系统增量的证据，不入选。 |
| SRC-ARXIV | [12 类官方当日 New/Cross 标题区块与停止点](../_sources/daily-20261223/DISCOVERY.md#arxiv-日期实际范围与停止点)按主题和基础 ID 去重后核题摘及精确原件；以 arXivRaw 的 metadata 更新线索核具名撤回和更正。 | 受阻 | `recent` 不保存旧日 Replacement 段；OAI 与提交历史不证明版本公开日。该限制不影响已验证 New/Cross 的正面判断，不支持没有其他修订。 |

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [OpenAI safety cases 更新](https://openai.com/index/openai-safety-cases-update/) | 2026-12-22 | 重要修订，不重复评分；每个带模型推理的研究作业都必须落在已批 case 范围，运行入口执行该约束 | 深入完成 | 已有覆盖：`PLATFORM-SECURITY` [Ch72 的部署范围与剩余风险](../../../../books/part-06-ai-infrastructure/72-security.md#从-model-capability-gate-到-deployment-context-residual-risk-loop) |
| [Codex 0.180.0-alpha.18–27](https://github.com/openai/codex/releases/tag/rust-v0.180.0-alpha.27) | 2026-12-22 | 重要修订，不重复评分；派生历史索引损坏与原 rollout 不可读不同，独立命令可有 turn 生命周期但不污染主对话输入 | 深入完成 | 仅报告：Ch81／Ch84，预发行恢复与命令接线 |
| [Anthropic OSS Scanner 早期评估](https://www.anthropic.com/research/oss-scanner-dec-2026) | 2026-12-22 | 把人工核实有效发现、严重度一致及真实修复分别计数，不由报告量或分类分数推断修复成效；2+2+2=6 | 深入完成 | 仅报告：Ch72，仅采防御评价；未见受控系统安全的因果证据 |
| [Qwen Code v0.31.0](https://github.com/QwenLM/qwen-code/releases/tag/v0.31.0) | 2026-12-22 | 重要修订，不重复评分；持久化接线、慢任务与 reader 分池、SSE 恢复和 workspace 读取确认分别有明确的发行合同 | 深入完成 | 仅报告：Ch81／Ch84，具名发布与验证边界 |
| [FolioKV v1](https://arxiv.org/html/2612.34721v1) | 2026-12-22 | 多个必须状态组最短连续前缀决定 reuse 到哪里，主 KV 与 indexer 副本/有效 backing 分别结算；3+2+2=7 | 深入完成 | 整合：`INFER-KV-CACHE` [Ch45 稀疏注意力的可用前缀](../../../../books/part-05-inference-system/45-why-kv-cache-speeds-up.md#稀疏注意力的可用前缀由最短的状态组决定) |
| [TreeChunk v1](https://arxiv.org/html/2612.35191v1) | 2026-12-22 | KV 前缀复用不解决所有分支激活峰值，逆序 DFS 分段与梯度累加决定实际峰值；2+2+2=6 | 标准完成 | 仅报告：Ch36，单卡训练 kernel 工作点，不外推并行配置 |
| [RAG over Compiled LLM-Wikis vs. Raw Documents v1](https://arxiv.org/html/2612.35420v1) | 2026-12-22 | 区分实体事实在汇编、查找和生成中首次丢失，查询 token 下降不推出质量或总成本获益；3+2+2=7 | 深入完成 | 仅报告：Ch76，既有原始证据与索引派生物的分工不变 |
| [When Visual Signals Fade v1](https://arxiv.org/html/2612.35168v1) | 2026-12-22 | 成功参考下的动作对齐视觉贡献可另作故障读出，不能只用总注意力判断；2+1+2=5 | 标准完成 | 仅报告：Ch26，报警分数不直接授予执行干预权 |
| [MemVista v1](https://arxiv.org/html/2612.34311v1) | 2026-12-22 | 冻结消费策略，在匹配记忆预算约束下只换保存的事实，检验哪些历史丢失无法由下游弥补；2+1+2=5 | 标准完成 | 仅报告：Ch77，限定离线推荐及测试数据 |
| [StrideKV v1](https://arxiv.org/html/2612.35527v1) | 2026-12-22 | 同步批内把独立纠偏换为共同刷新 clock，保中间步可信工作集；3+2+2=7 | 深入完成 | 仅报告：Ch45，已有索引吞吐与误差分开验；非 exact cache |
| [Admission Before Arithmetic v1](https://arxiv.org/html/2612.32537v1) | 2026-12-22 | 同批算术路径排序可被 checkpoint 放出的 request-state 容量反转；3+2+2=7 | 深入完成 | 仅报告：Ch54／Ch56，现有容量、调度和 kernel 层分账 |
| [LoopLattice v1](https://arxiv.org/html/2612.33353v1) | 2026-12-22 | 流水可读临时深度状态，但纠错级联及唯一最终层提交决定可用吞吐；3+2+2=7 | 深入完成 | 仅报告：Ch48，既有验证/提交责任不变，仅 greedy |
| [SurroKV v1](https://arxiv.org/html/2612.32638v1) | 2026-12-22 | 线上修复预算相同时，离线用虚拟前缀构造数据块比独立构造可能更可用；2+2+2=6 | 标准完成 | 仅报告：Ch45，受限近似分支，不获 exact hit |
| [When Tool-Using Agents Write After Verification v1](https://arxiv.org/html/2612.34054v1) | 2026-12-22 | 固定真实读证据后，提示受理能减少复查，但也提高错误提交，不能只测动作快慢；3+2+2=7 | 深入完成 | 仅报告：Ch66／Ch81，已有流程与 effect 验收分开 |
| [How World Models Misjudge Actions v1](https://arxiv.org/html/2612.32755v1) | 2026-12-22 | 固定候选对照预测和实跑排序，将物理不可辨与 planner 输出聚合混杂拆开；3+2+2=7 | 深入完成 | 仅报告：Ch25，已有预测与真实可达分开 |
| [Train Harder, Transfer Easier v1](https://arxiv.org/html/2612.32913v1) | 2026-12-22 | 视觉几何不变时用负载轴控制和延长动作对照检验示教覆盖缺口；2+2+2=6 | 标准完成 | 仅报告：Ch26，接触任务特例，不合并到视觉覆盖指标 |
| [Mixture of Components v1](https://arxiv.org/html/2612.35034v1) | 2026-12-22 | 可共享 VLA 底座但独立动作头换入涉及物理任务节拍与 GPU 驻留；2+2+2=6 | 标准完成 | 仅报告：Ch26／Ch56，仿真与交通条件限定 |
| [Energy-Optimal Test-Time Scaling v1](https://arxiv.org/html/2612.32885v1) | 2026-12-22 | 同质量目标的延迟最优与能耗最优可走不同串并行推理路径；3+2+2=7 | 深入完成 | 仅报告：Ch70，保功率、机型、并发和质量的约束 |
| [Routing the Speculation v1](https://arxiv.org/html/2612.32635v1) | 2026-12-22 | 同样候选 token 数可激活不同数量的专家；验证成本模型要显式计 footprint；3+2+2=7 | 深入完成 | 仅报告：Ch48，依赖实现、负载与模型的拟合，不固化最佳树形 |
| [AgentForgetBench v1](https://arxiv.org/html/2612.33038v1) | 2026-12-22 | 固定待删提议后投影至不同删除粒度，目标删除与有效兄弟保留并量；3+2+2=7 | 深入完成 | 仅报告：Ch77，已有派生数据的依赖与失效边界，不作擦除认证 |
| [Recall Is Not Enough v1](https://arxiv.org/html/2612.33143v1) | 2026-12-22 | 长度对照及非 owner 反事实把事实背诵、隐含应用和加字效应分开；3+1+2=6 | 标准完成 | 仅报告：Ch77，诊断不证明参数记忆普遍失败 |
| [EvidenceWeave v1](https://arxiv.org/html/2612.34262v1) | 2026-12-22 | 造训练题足够用的证据未必是答题必须，定点替代线索和模态剥离发现捷径；3+2+2=7 | 深入完成 | 仅报告：Ch27／Ch66，已有任务反事实和训练人口分责 |
| [Cut Where Tokens Conflict v1](https://arxiv.org/html/2612.33628v1) | 2026-12-22 | 固定写入及 cache-entry 预算，把按块切界和未来选中的精确保留粒度分开测；2+2+2=6 | 标准完成 | 仅报告：Ch45，离线质量受限，未有可用 kernel 性能 |
| [Post-Training Loops Work in Hybrid LLMs v1](https://arxiv.org/html/2612.35102v1) | 2026-12-22 | 生成 token 相同仍可用不同循环深度；后训练、逐步 KV/GDN 预算、长预算反转分别查；3+2+2=7 | 深入完成 | 仅报告：Ch17／Ch22，局部 loop 与 cache 分工，不称训练或推理无成本 |
| [Shannon's Ruler v1](https://arxiv.org/html/2612.32776v1) | 2026-12-22 | 让探针的 inductive bias 和有限训练区间变成结构读数的显式条件，而不是把单一分数当语料本质；2+2+2=6 | 标准完成 | 仅报告：Ch4／Ch5，不把有限观测代理升级为熵率 |
| [Benchmarking Frontier Models as Post-Training Researchers v1](https://arxiv.org/html/2612.32598v1) | 2026-12-22 | 独立的隐藏任务评分用最终 checkpoint 而非 agent 自报进度，暴露内部收益外推错误；3+2+2=7 | 深入完成 | 仅报告：Ch66，留作者受限协议与污染边界，不外推出自主研发能力 |
| [SSP: Self-Speculative Prefill v1](https://arxiv.org/html/2612.33266v1) | 2026-12-22 | 估计草稿 KV 可用性后选择早用还是继续到后锚点，不把 constructor 输出默认批准；2+2+2=6 | 标准完成 | 仅报告：Ch43／Ch45，局部质量门，不是无损 verifier |
| [FisherAcc v1](https://arxiv.org/html/2612.33050v1) | 2026-12-22 | 先在有限样本空间与 active core 找调查方向，再单次全参数反向 lifting；3+2+2=7 | 深入完成 | 仅报告：Ch36／Ch37，局部 curvature 与平台实现边界 |
| [Hyperparameter Transfer for Muon under CompleteP v1](https://arxiv.org/html/2612.32809v1) | 2026-12-22 | 学习率跨宽深的“最佳”随训练长度改变，换领域的预注册对照也未同时成立；3+1+2=6 | 标准完成 | 仅报告：Ch28，小尺度优化接口，不固化新 scaling law |
| [Why Closing the Modality Gap Hurts Cross-Modal Retrieval v1](https://arxiv.org/html/2612.33336v1) | 2026-12-22 | 把跨模态公共角度偏置和查询特有排序信号分开，距离更近仍可检索更差；3+2+2=7 | 深入完成 | 仅报告：Ch23／Ch76，现有表示到检索不能越级判断 |
| [WorldState v1](https://arxiv.org/html/2612.34122v1) | 2026-12-22 | 将长期视频状态拆成不会再被覆盖的区域，仍保衰减与路由；2+2+2=6 | 标准完成 | 仅报告：Ch25，预知 horizon 的视频状态，不是真实世界状态 |
| [DR-JEPA v1](https://arxiv.org/html/2612.35193v1) | 2026-12-22 | 缺帧时用已执行动作推 belief，有新可信观测才校准；2+2+2=6 | 标准完成 | 仅报告：Ch25／Ch26，仿真退化条件与部署证据分开 |
| [How Should We Loop a Video Diffusion Transformer? v1](https://arxiv.org/pdf/2612.32796v1) | 2026-12-22 | 共享权重的访问间距与跨 step 计算处在不同轴，最优顺序随 fidelity/运动指标变化；2+2+2=6 | 标准完成 | 仅报告：Ch24，局部影像生成预算与 sampler 设置 |
| [Moonwalk v1](https://arxiv.org/pdf/2612.34362v1) | 2026-12-22 | 用 backward suffix 缩小计划提案，再用同 frozen forward replay 判断；3+2+2=7 | 深入完成 | 仅报告：Ch25，已有执行核验不由反向路线给出 |
| [Homogenization Without Repetition v1](https://arxiv.org/html/2612.34832v1) | 2026-12-22 | 合法且不同的输出仍可挤在相似特征支持上，奖励/对照必须跟所声明的覆盖对象绑定；3+2+2=7 | 深入完成 | 仅报告：Ch31／Ch66，参考集与可验证输出高度受限 |
| [Language-Reasoning JEPA v1](https://arxiv.org/html/2612.35332v1) | 2026-12-22 | 正确预测 latent 转移不保证 latent 距离能定向规划，引入 goal-distance readout 控制选择；3+2+2=7 | 深入完成 | 仅报告：Ch79，局部合成语言环境与执行 oracle |
| [Bidirectional Latent World Models v1](https://arxiv.org/html/2612.34388v1) | 2026-12-22 | 反向动力学产生正向搜索的临时子目标，等预报调用再与 forward-only 规划比较；2+2+2=6 | 标准完成 | 仅报告：Ch25，已有可达与预测分开；仿真工作点 |
| [StateFlow v1](https://arxiv.org/html/2612.31529v1) | 2026-12-22 | 重访时保地点属性和预测遮挡期间的变化是两个要求，固定历史 frame 预算下选时间跨度；2+2+2=6 | 标准完成 | 仅报告：Ch25，不能从视频合理性推真实状态演化 |
| [REARVIEW v1](https://arxiv.org/html/2612.35153v1) | 2026-12-22 | 固定历史容量与未来关键帧选择分责，允许低频预测与高速行动通过最新可用条件解耦；2+2+2=6 | 标准完成 | 仅报告：Ch26，局部动作任务与离线异步计时 |
| [CPAR v1](https://arxiv.org/html/2612.35237v1) | 2026-12-22 | 预测在当前有噪状态上用一步，动作在独立粗—细两阶段更新；2+2+2=6 | 标准完成 | 仅报告：Ch26，模型 latency 不等控制周期或实效 |
| [PocketGraph v1](https://arxiv.org/html/2612.31845v1) | 2026-12-22 | 用实际查询重复度决定何时构图，端到端算构建/检索/回答而不只看储存大小；2+2+2=6 | 标准完成 | 仅报告：Ch76，局部时间流量和数据覆盖 |
| [Do RAG pipelines benefit from query-biased snippets? v1](https://arxiv.org/html/2612.33889v1) | 2026-12-22 | 人类搜索用摘要导航的假设转入只读检索结果的 LLM 可失效，压缩和问时生成费用分别量；3+2+2=7 | 深入完成 | 仅报告：Ch76，控制给定 Wikipedia 候选，不改新索引默认 |

## 4. 证据与知识整合

### [OpenAI safety cases 更新](https://openai.com/index/openai-safety-cases-update/)

官方 RSS `Tue, 22 Dec 2026 12:00:00 GMT` 落窗；[09-29 原训练 case](../../09/29/README.md) 是同族旧事件。新文 *Safety cases as part of everyday research workloads* 称 Control Room 要求**每个涉及模型推理的研究作业**被一个批准范围覆盖，适用旧 case 则不重新审批，超范围要 amendment 或新 case。*Pausing experiments with large teams of agents* 提供停、逐级限额重启和更严格监控的同机构事例，不能把具体并发量当成他处安全边界。[IM2 删节原件](https://cdn.openai.com/pdf/b3c67671-2ae4-4106-bb8d-2ede5fc5b389/im2-reinforcement-learning-safety-case.pdf) PDF 页 2、4、8、11 分别限定训练/评估与直接部署的不同 scope、动态风险接受、人工 readout 与暂停阈值、以及无法正常监测时 fail-closed。采用的是作者的准入约束与具名执行例，不是第三方验证效果；敏感证据未公开，不还原技术细节。Ch72 已解释内部实际使用范围、material change 再审批和 residual risk，Ch73 已解释自动 admission 需检查证据；该机构组合不另改长期机制。

### [Codex 0.180.0-alpha.18–27](https://github.com/openai/codex/releases/tag/rust-v0.180.0-alpha.27)

边界发行 [`alpha.18`](https://github.com/openai/codex/releases/tag/rust-v0.180.0-alpha.18) `12-21T18:02:07Z`、`.27` `12-22T15:02:51Z`，`.28` 已过北京日界；[12-21 原日报](../22/README.md)止 `.16`，后日已有 stable，不搬日期。[确版 diff](https://github.com/openai/codex/compare/rust-v0.180.0-alpha.16...rust-v0.180.0-alpha.27) 为 divergent 的 release 分支，用可见的 [rollout 重建变更](https://github.com/openai/codex/commit/d2b390ba4339b795dcab74b423f43af15281cdb9)和[standalone command 变更](https://github.com/openai/codex/commit/c216f45952361c27f56277a564b943877eb2f165)，不把 77 个比较 commits 当 77 项当天新机制。前者用索引备份、文件身份与串行化恢复，仍需可读原始 rollout（fork 会涉及祖先）；后者通过 shared cancellation/completion 管理 standalone review/compaction，却让 reviewer prompt 留在子对话。是预发行实现与项目测试的差额，不称任意故障可恢复或 stable 已验证。

### [Anthropic OSS Scanner 早期评估](https://www.anthropic.com/research/oss-scanner-dec-2026)

官方目录和 JSON-LD 都给 12-22。触发深化审阅的变化是公开分严重度的核验边界和新报送入口，影响哪些送入维护者人工安全处置，不能只看总修复数。*Patch rates* 是 opt-in 维护者队列的观察，报告中 85,077 条、25% 已修和 high/critical 分组是各自分母，不能与手工 CVD 的入队政策直接比成因果收益。*False positives and severity rating accuracy* 中，后期人工核验分别为 100 条标为高/严重、49 条中、51 条低；99、46、39 条达到指定 CVD 可采标准，其中真实但已公开的信息也不等于“可新增披露”。已确认的 186 条中严重度配对只有约 78% 一致，专家可看到模型标签，维护者又有不同判断。*Patch quality* 与吞吐、修复时延进一步是不同终点。只保留按 scope 的防御性人工核验、修复及局限；不把自动候选生成当漏洞有效性或修复正确性的保证。

### [Qwen Code v0.31.0](https://github.com/QwenLM/qwen-code/releases/tag/v0.31.0)

GitHub `published_at=2026-12-22T05:29:12Z`，是 [0.30.9 原记录](../22/README.md) 后的发布增量，不称本日首次公开代码。[#21534](https://github.com/QwenLM/qwen-code/pull/21534) 的精确说明纠正 release headline 的简写：协调定时器只派发，阻塞协调任务用 Java 21 虚拟线程，长寿命 stdout reader 则隔离到有界 platform-thread 池（64→256）；快探测和慢 provision 各有专用池。作者受约束 carrier 实验支持这个分工，未给生产多租户 SLA。[#21277](https://github.com/QwenLM/qwen-code/pull/21277) 保留 H2 默认、引入显式配置的 MySQL 8+，不能把支持连接当成事务/迁移在任意部署下等价。[#21606](https://github.com/QwenLM/qwen-code/pull/21606) 恢复流保留 `Last-Event-ID`，心跳可消除读空闲误判，不代表副作用可被重放。[#21673](https://github.com/QwenLM/qwen-code/pull/21673) 将 AUTO 的工作区外读变成手工确认且非交互拒绝。只保留此版本约束；挂载、租户安全及完整端到端性能没有独立验证。

### [FolioKV v1](https://arxiv.org/html/2612.34721v1)

§2.1–2.3 把缓存端点定义成各必需状态组（此处主 KV 与选择历史用的 indexer）连续可用位置的最小值，再向 engine block 边界对齐；一组的 GPU 热副本可回收，但满足本次用法的有效 backing 仍在则该组不必缩短。§3 分别实现选择驱动读计划、保 backing 的回收、跨 rank 归属与容量域。§4、§5.6–5.8 试验为 GLM-5.3 W4A8、FP8 KV，两个 8×H20 节点、每节点 TP8，tuned vLLM/HiSparse 和同一套 PD 兼容修复。20 GiB device-KV 的 11 路 512K 中基线不接第 11 路，有效容量和算术不能由该比值区分；24–28 GiB 两边都接才剩 5.1–5.4% makespan 差。单路冷请求 32 个 greedy 输出，64–192K 反慢 2.7–6.3%、越过 256–384K 才反转；16×256K 全完成的单顺序慢 13.0%。作者的受限等效性筛查不能证明 bitwise 一致或真实流量 SLO；书稿只补 state 完整性规则和谁可以回退重算，不采用性能保证。

### [TreeChunk v1](https://arxiv.org/html/2612.35191v1)

§2.1–2.2、Tables 1–2 和附录 C：把 rollout 的前缀树按逆 DFS 分段，对祖先先 no-grad forward 供分支的 KV；各子块的梯度先记账，释放分支激活，祖先再沿累积的 adjoints 反传。DP 用内存和 kernel 代价挑跨度，不是仅靠复用 KV 快。单 RTX PRO 5000 上同 GPU 显存预算、Qwen3 0.6B–8B、实采树，必要时各基线 checkpointing；相对 SplitTree 1.06–1.24×、AReaL-DTA Adaptive B 1.12–1.35×。相对 dense 7.76–9.19× 混合了去重与 checkpoint 差，不能当 DP 独立收益；同 kernel 固定 chunk 对照的 DP 减时为 3.7–7.9%。未复现 optimizer 更新、多卡通信或完整 RL 通量。

### [RAG over Compiled LLM-Wikis vs. Raw Documents v1](https://arxiv.org/html/2612.35420v1)

§2.5、§2.8–2.9、§3 与 §5：两种 compiler 对 EnterpriseRAG-Bench 150–600 文档生成 topic pages，原始/编译语料以同题交叉比较；对每个参考 fact 标记第一个缺失层级（源文本、编译物、检索、生成），由 Sonnet 4.6 判定，不能把标签当人工真值。100 条单跳题的八组比较，Holm 校正后只有两组显著且方向相反；另 62 道多跳题在单一语料规模、未加干扰文档，无显著差别不代表等效。多跳查询 token 约减半，但一次编译成本随测规模超线性，输入预算不足还会提前丢事实。已有索引相对原文的责任分界无需改；保留此工作点的反证和可复查分账。

### [When Visual Signals Fade v1](https://arxiv.org/html/2612.35168v1)

§4.1–4.4 按模型架构聚合视觉 token 在动作 query 的贡献，以投影方向及量级构造读出；池化同策略/基准成功轨迹，以 median/MAD 标定，并将累积及近期不足一起计入分数。§5 对照 RoboTwin、LIBERO-10 和真机中的多个策略，消融区分方向项和时间聚合。成功轨迹的参考依赖当前模型、任务和视图；对完整 episode 的区分及离线阈值不能证明在风险动作执行前及时检出，更不能用作机器人干预闭环的保证。

### [MemVista v1](https://arxiv.org/html/2612.34311v1)

§4.1、§4.4、§4.6–4.7 与 Tables 2、4–5：12 个推荐域按用户分割，冻结排名器且 facet 不进入排名 prompt；对照总存储/每次 token 与候选验证预算。GLM 的领域分面相对 shuffled facets 高 5.8 个百分点；配对盲交换在匹配断言条数、相近长度的规范化 profile 中仅替换旧事实，三参考各增 1.5–1.8 个百分点。规范化本身也使 MemVista 从 0.525 到 0.502，故不可与原端到端表混读。只支持有限预算下提取和消费可分责，离线 next-item 正负样本不代表通用可写 Agent memory 或在线推荐。

### [StrideKV v1](https://arxiv.org/html/2612.35527v1)

§3.2–3.4、§4、§5.1–5.4：在 CPU offload + 同步 batch，某一请求/头纠偏便可能让整层步等待，不能由单请求频率估计全批开销。固定共享的 stride=2 交替检索与读 GPU 已驻留集。作者单 A100、Llama-3-8B-1M／GLM-4-9B-1M、60K–244K 的主吞吐表各取可容纳最大 batch，不能归因纯调度；§5.3 控制 ShadowKV 选择器、kernel 和预算，另列 FreeKV 原生系统，不混为同后端消融。RULER 和 LongBench v2 的小平均差并非精确复用或最坏情况保证；在线异步多请求、相位错配和不同 stride 仍须测。当前另有 v2，本文只读本窗 v1。

### [Admission Before Arithmetic v1](https://arxiv.org/html/2612.32537v1)

§2、§3.3、§4–5：固定每请求 KV 状态和非权重预留时，checkpoint 省下的字节才可转成 admission 容量；实际行数还由 prefill 切片与 decode 调度决定。作者 H100 的同批算术对比中 FP8 native 可快于 widened NVFP4，但后者在能多接请求的工作点达到较高吞吐。小 checkpoint 还能改变 GPU 数、实际 weight traffic，原生 FP4 则是不同硬件路径；任一资源不再吃紧，该项收益消失。按同模型/长度/精度回测容量和 SLO，不从最大 admission 比值承诺吞吐或质量；连续比例也不等于整请求可接纳数。

### [LoopLattice v1](https://arxiv.org/html/2612.33353v1)

§4、§5.3–5.5 与限制：草稿借读最深的已生成临时前缀，中间层发现分歧可改预测，但只有最深层按序确认，受更早改写影响的工作不获提交。H100 NVL 上 Ouro-1.4B 的同 engine 消融，单纯 overlap 相对四块 round 约 0.86×，加中间校正、置信门与 standby 才到 1.17×（Table 3）；负载切换依赖每 pass 提交数与实测 pass 时长。正确性证明在 greedy 且 cell 计算一致的前提下，不等低精度实现逐位一致或采样分布保证。

### [SurroKV v1](https://arxiv.org/html/2612.32638v1)

§3–4、§6 和 recompute budget 消融：把固定、与 query、邻居及排序无关的虚拟上下文放到每个 reusable chunk 的**离线**前面，只保存 chunk 的 K/V；线上继续相同预算的选 token 和局部补算。作者用 RULER、LongBench、HELMET 对照独立构造，对低补算预算比较更有利。虚拟上下文产生的 attention routing 与真实后续上下文不保证一致；未证明所有 prompt、索引更新或冷构建成本不变。缓存大小和在线路径不变不是离线免费或无质量回归。

### [When Tool-Using Agents Write After Verification v1](https://arxiv.org/html/2612.34054v1)

§3.1–3.3、§4 与限制：40 个零售/航司任务、三模型、四臂 480 次 continuation，共享两次成功 lookup 后的原生状态；提示是否显式催写以及是否标识证据版本独立变化。规定「下一步写」时加 cue，正确首写 74/120→94/120，错误首写 6/120→18/120；以完整轨迹和 strict completion 另算，不能用减少重复查询遮盖越过目标或到达后不结束。脚本化前缀限制噪声，且未单独剥离仅说「已核实」与列出版本的效果；不能当生产权限或防止错误提交的证据。

### [How World Models Misjudge Actions v1](https://arxiv.org/html/2612.32755v1)

§3.2、§4、§5.3：固定相同候选、初态、goal 与 25 步终点，看预测终点和真实执行后编码终点各自怎样排序。同编码和距离下，真实 endpoint 在四环境排序均较好，仍不是物理成功 oracle 或 50 步策略收益。用知道的速度、执行裁剪和动作空间差异定位不同误判，精英动作均值还能改变最终控制实效。Cube/Reacher/PushT 局部 inference-time 修正有收益，恢复动作 encoder 表达的训练对照并未可靠提高任务终点，不能只用模型内部误差替执行验证。

### [Train Harder, Transfer Easier v1](https://arxiv.org/html/2612.32913v1)

§III–V、Fig. 3、Table III：保持双手拔塞的可见形状/任务几何，独立改变名义运动阻力，ACT 在所测高→低与低→高方向差异强（汇总非对角 99.3% vs 6.9%）。低阻力延长抓后轨迹有部分帮助，仍不复现真实高阻力训练；固定预算混合和实瓶压差复查支持此处的持续负载解释。名义阻力不是逐手真实接触力，该结果不推出任何任务都应采最难示教或完全用同类采集替代安全检查。

### [Mixture of Components v1](https://arxiv.org/html/2612.35034v1)

§4.1–4.3、§6：共享 VLM/WAM 底座而按 milestone 选择动作头、保留热头；CPU 上换入的延迟有时吞掉便宜头的收益，调度要看任务 deadline、GPU 空间/下一头身份。Azure 2×A100 80 GB 以一卡服务、另一卡供仿真；LIBERO 等仿真和 trace replay 的内存敏感性（≤总头内存 70%）优于所测 FCFS/Tetris，换任务/底座头分布会变。没有真实机器人 fleet 上的安全/可靠性或最优机制保证。

### [Energy-Optimal Test-Time Scaling v1](https://arxiv.org/html/2612.32885v1)

§2.2–2.3、§3.1–3.5、Table 2：将同准确率的重复采样并行数与单样本长度配到等式同一侧，分别用 A100、H100-NVL、H100-SXM 的 power/latency 测量计算能量。低并发时延迟最优倾向并行，能量最优可能更偏长序列；同时处理 8 个请求、至 128 序列时差异缩小但所测等准确率点仍有 29% 不同。这个比例依赖 pass@k、vLLM 测量和控制功耗配置，不能从 TDP、token 或 FLOP 的单代理推算生产费用。

### [Routing the Speculation v1](https://arxiv.org/html/2612.32635v1)

§3–4、§5.2–5.6、§6.4：grouped experts 的权重/调度开销跟该批实际点亮的 expert 集合有关，注意力/投影还受 token rows 影响。对一个 dense 对照和三种 MoE 使用原 EAGLE3 头，固定拟合系数再把 batch cap 推到 64/128 并换 arrival rate；12 个组合中 8 个超过各对照、2 个并列最佳，仍有两个被静态形状轻微超过。只支持当前 grouped kernel 中要记录 footprint 和按负载复验，不代表通用最佳草稿树或专家越少必然越快。

### [AgentForgetBench v1](https://arxiv.org/html/2612.33038v1)

§3.2–3.3、§5.2–5.4：固定同一轮 policy 的 proposal，比较按 fact、event 或 association 提交会连带删除什么；跨轮前序改动会改变后序提议，不等完全独立。三个结果分别为变化目标、有效兄弟及附带损伤；宽粒度在整区重映射可帮忙，但与真实变更 scope 错配显著伤 retention。MemMachine 56 个可映射案例里，删源未清掉 69 个派生旧事实；Graphiti 无法恢复同审计快照，跨系统编定协议不成立。不将整理/检索不可见当完全擦除或合规证明。

### [Recall Is Not Enough v1](https://arxiv.org/html/2612.33143v1)

§2–4 与 Fig. 1/Tables 1–2：第一实验对 52 个单事实用户的 Qwen3.5-9B 单 seed LoRA 用直接问答训练，直接 recall 94%、个性化使用 6%（上下文 73%）；换非 owner 事实后仍给同建议的不算专属应用。第二实验用非个人文本匹配额外记忆长度，在主模型上加字的读出下降并不小于其他用户记忆，部分主判据证据不足。未训练应用是第一实验的混杂；不把它当权重记忆不能支持推断或通用冲突结果。

### [EvidenceWeave v1](https://arxiv.org/html/2612.34262v1)

§3–4、§5.1–5.4 与附录限制：先核候选关系的来源、反查替代证据和隐藏答案，再用对证据可访问性的探测，筛掉光靠文本或直猜就解答的「多模态多跳」合成题。Qwen3.5-27B 同主干对比，五核心任务作者平均 39.4→46.4；同基座不自动保证相同生成轨迹和采样成本。探测仅证明受控弱访问条件下更难绕过，不证明任何信息源或强模型都无法恢复答案；不以分数代替对证据必要性的独立核验。

### [Cut Where Tokens Conflict v1](https://arxiv.org/html/2612.33628v1)

§3、§4.3–4.8：冻结 decoder 仍保 sinks 和最近窗口，因果写出定额 entry；将 KV 冲突定位的跑段边界与精确 token 挑选分开核。同一 exact-token 集和各布局重训 merger 后，Qwen3-8B/Llama-3.1-8B 的受限对照比等长分段及 GraceKV-style 边界更低 KL，但净节省仍需算 scorer、merger 及新增参数；作者未融合 cut 路径 17.6 ms/block，不是线上推理加速证据。只在同长度/评价配置下复验质量和端到端开销。

### [Post-Training Loops Work in Hybrid LLMs v1](https://arxiv.org/html/2612.35102v1)

§2–3、§5.1–5.2：冻结前后层与输出头、训练中间共享块和小门。Qwen 9B/27B hybrid 在两个运行都使用完整 1,024 thinking tokens 的组分别 +4.82、+4.67 点，第二遍本身多做计算；短窗 9B 在 65K 反落后 8.52 点。共享 attention KV 可令 1.25× 回到单遍 1.00× attention KV/每 token，但 GDN recurrent state 仍分开，27B 的可容纳并发例从 6 到 7 为设定条件下估计。不能从短预算收益或一种状态省字节外推长预算收益、全状态成本或 bitwise 等价。

### [Shannon's Ruler v1](https://arxiv.org/html/2612.32776v1)

§2–5 与附录 A：随着训练集 N 改变，在有限容量、实测的两段拟合后取归一化第二段斜率。门控 teacher/student 把标签生成和随机成分分开；一层/两层的小 Transformer 归纳任务显示读数受可学表达能力与偏置影响。语料实验用语料专门 tokenizer 并计 token/byte 分解，不能把程式语言的排序当语言本质、定义熵率或随意外推未拟合尺度。当前 v2 评论明确只修摘要元数据漏空格，PDF 不变；本窗证据仍精确 v1。

### [Benchmarking Frontier Models as Post-Training Researchers v1](https://arxiv.org/html/2612.32598v1)

§3.5–3.6、§4–6、Table 2 的 exact-v1：同训练服务与 $10,000/12 h 任务预算，以同评分命令、grader 和题集比较代理交最终 checkpoint 与 untrained 基线。20 次里有四个 lift 的 95% 区间排除零，集中于两类任务；运行内自估较大的七个都高于外评分。套件没有直接给评分题，但原文承认部分公开、部分训练集排重不完整，且不同 agent/harness/自家模型成本不可用来作买方预算或因果归因。v2 作者说明改写文本及 Table 2 注释计数而不改结果；v2 提交在 12-22 05:40Z、晚于宣布本窗的批次，不能覆盖当天 v1。

### [SSP: Self-Speculative Prefill v1](https://arxiv.org/html/2612.33266v1)

§3.3–3.5、§4.1–4.3、§5.1–5.3：用低秩残差映射构造若干层 K/V，以选定注意力证据评估，再选择早采草稿或继续至保守锚点；续算复用 boundary state，不等回到完全 native。相同 aggressive token 数与 rounded speedup 下比随机路由高 2.44 点，能把部分差归给路由而非单独少算；不同模型/长度/阈值仍有差异。FLOP 已计映射和 verifier 却不是所有长上下文端到端 SLO；局部评分假设不构成 exact KV 或通用安全保证。

### [FisherAcc v1](https://arxiv.org/html/2612.33050v1)

§4.2–4.4、§5 和 §6.3/6.5：保留整网 activation 的反向链，先在共享 active core 估计样本方向，全样本校准后才一次全参数 weight-grad lifting；对实际 MoE 分片还有分 rank 的近似。550B、32 Ascend 910B 的可比同步同算法 112.5 min 到 18.1 min 主要是存储、搬运和并行 runtime；估算的多次全参数基线在大模型 OOM，不作实跑 28× 的证明。0.9994 是对同一算法同步参考的子空间对齐，不是 550B 下无偏 Fisher、全训练 Hessian 或静态编辑保证。

### [Hyperparameter Transfer for Muon under CompleteP v1](https://arxiv.org/html/2612.32809v1)

§4.2–4.5、§5、§7：两 T4 的 1.5M–59M 模型在 FineWeb-edu，固定 recipe 比较 Kimi-scaled Muon 的宽度迁移与 spectral 规则，1k 步后一规则漂移更大，但 8k–11k 的损失排序不再稳定。最优学习率随训练长度改变，换合成交易域的 8 个预注册预测仅 3 个成立；另做 exploratory metric 不能取代注册指标。大多 sweep 单 seed，具名关键比较另带 2–3 seeds；不能把有限预算下的近似关系当通用 Muon 定律或另一训练步数的最佳参数。

### [Why Closing the Modality Gap Hurts Cross-Modal Retrieval v1](https://arxiv.org/html/2612.33336v1)

§3.2–3.4、§4.3、§5.1–5.3：余弦可分解出与 query 变化无关、由均值夹角和集合特性决定的分数偏移。作者固定 encoder/index，在部分图文集合把夹角压小后 hub 占比上升，直接取 90° 也会在两个 I2T 场景掉分；旋转/协方差修正在 query 侧完成，无需重建索引。适用目标角度和方差受集合及 encoder 制约；小规模 exact search 与 CPU HNSW/IVF 对照不是任意近似索引的召回与耗时保证。

### [WorldState v1](https://arxiv.org/html/2612.34122v1)

§3.2–3.4、§4.1–4.4：把 erase 与 write 门分开；已填区间从后续写入和擦除隔离但仍可通道衰减，读时按上下文选取。作者事先知道目标 latent 帧数，以对数级状态容量取代单固定状态，SANA-WM 同训练设定比较分区与路由；80 个 SANA-Bench 场景的简易/困难相机路径只测视频生成一致性。不能从路由命中或历史画面相似推得持久事实、行动效果、任意长度和无限存储。

### [DR-JEPA v1](https://arxiv.org/html/2612.35193v1)

§3.2–3.4、§4.2–4.5、附录 B：语言条件的目标 latent、逆动力动作和执行后 belief 分责；无法取新帧时沿已执行动作传播，收到可用帧才纠偏。LIBERO 及 OGBench/Push-T 的合成缺帧、陈旧和腐化观测对照、动作相关消融用于评估有限误差；“50 步一次视觉”是受限仿真工作点，潜变量不是物理真状态，也未验证真实设备时序与安全干预。

### [How Should We Loop a Video Diffusion Transformer? v1](https://arxiv.org/pdf/2612.32796v1)

确版 PDF Tables 1–6 与 §3–8：等 16 block calls 的访问顺序中，立即重用有利图像保真、插两步偏文本对齐、完整第二遍主要降误差；不同任务的排序无法合成一个“最佳”。同模型配 shallow/deep step 的对照、跨帧平移二遍修正的消融和 SPS 相同 inference 的训练对照区分参数宽度、采样次数和重复访问。954M 上 SPS 相对普通 two-exit 在两套综合视频指标改善，但等宽 dense 对照仍可领先，不能跨训练规模/数据或评分协议外推。

### [Moonwalk v1](https://arxiv.org/pdf/2612.34362v1)

确版 PDF §4.2–4.3、§6 与 Table C.2：reverse predictor 生成可试 suffix，forward replay 按同 frozen encoder 和 budget 做拼接验收及 fallback，所有分支 rollout 都计调用。PushT 200 开发集 256 次时等 goal prior 的 KPIECE 34.5% vs 28.2% 先赢，增加到 1,250 次时 Moonwalk 57.0%；Fresh120 独立生成任务的差异近于对照，训练束不确定性另限。backward open-loop 合法性随深度变弱，仍可缩小可试集合；forward replay 也不是物理真值或在低延迟内一定更优。

### [Homogenization Without Repetition v1](https://arxiv.org/html/2612.34832v1)

§5.1–5.3、§6.1–6.5：在可验证产出中，重复率或合法率相近不代表覆盖了同一人类参考支持。GroupOT 用同组相对参考特征分配居中信用；报告 feature map 与保留主任务分别比较、盲评的覆盖提高和 filler 代价并存；编程迁移任务的参考按题分离，不能沿用跨题历史池。信用对自己使用的特征有效性远强于另一通用读出；没有通用创造性、所有奖励模型适用或不损失质量的结论。

### [Language-Reasoning JEPA v1](https://arxiv.org/html/2612.35332v1)

§3.1–3.5、§5.1–5.3：可预测相同的转移即使无误，仍可通过表示改写改变 latent 距离，需另定剩余步数读出。作者在人工生成的符号推导与算术依赖图给出可行动作集和 counterfactual oracle，用 TD/排序 head 比较同长度预算的概率/循环生成。在训练之外较长合成序列上确有更少步骤，没有同能力开放文本或端到端算力等效证据；附录开放文本是概念验证，不证明一般 reasoning。

### [Bidirectional Latent World Models v1](https://arxiv.org/html/2612.34388v1)

§3–4、Table 4：前向与反向在同预测器中共享参数、使用不同方向条件；反向从远目标提出中间点，前向在相同约束下继续规划。冻结已训练 LeWorldModel 后只加反向预测器也使作者 PushT 46→65%、Two-Room 37.5→74.5%；等预测次数与前向 baselines 对照不推出同 wall clock，且改方向不代表物理动作可逆或目标必可达。与 Moonwalk 的区别是反向候选组织为中间目标，不把别处 suffix 直接嫁接到当前动作计划。

### [StateFlow v1](https://arxiv.org/html/2612.31529v1)

§3.2–3.3、§4.1–4.3：以 8 个外部记忆 frame、12 个短窗 frame 比较重访任务的时间和空间覆盖，先拼接视频学被遮挡间隔变化，再以相机回访设置补连续控制。作者对照分别变更该课程/记忆，支持此工作点的时间证据不能只由最大视野重叠代替。生成「合理的遮挡后状态」不验证唯一真实物理轨迹；先验数据和评测由作者生成/选择。官方 v2 提交晚于本窗公告，采用固定 v1。

### [REARVIEW v1](https://arxiv.org/html/2612.35153v1)

§3.2–3.5、§4.5–4.6：固定槽仅在门控允许时写；选一个未来关键 latent 而不渲染未来视频，再由独立快回路读最新结果。Cook Rice 同数据/训练预算重训：去记忆的 SCS 从 82.5% 降至 26.7%，去 key latent 为 62.5%，总项目结果不能归给异步调度；同模型单 RTX 5090 离线 replay 的阻塞延迟从 1051.7 ms 到 369.8 ms 是另一证据。未用于证明实际执行永远看到当前预测或控制时延可保证。

### [CPAR v1](https://arxiv.org/html/2612.35237v1)

§3.2–3.4、§4.2–4.4、附录 A.4/A.7：当前 latent 锚点给未来不同噪声等级，单步未来预测仍需单独 K/V encoding；动作由两层粗细 decoder 接力。A100/4090 结果按作者的单次模型推理计时；在 4090 上附录总时延 644.49→69.38 ms 对 FastWAM-IDM，同时改变视频和动作两侧，不能拿 9.29× 当视频一步化唯一收益或现实时钟。LIBERO-Plus/Pro 及少量真实任务只支持所测场景，不能认作完整安全控制验收。

### [PocketGraph v1](https://arxiv.org/html/2612.31845v1)

§3.1–3.3、§5–6：对新/孤立主题回原 RAG，对重复或突发主题才构/用小图；保存回答直接用及选择保留的 relation，不缓存整个答案当证据。作者对离线全库图与不构图基线分列初建、问时构图与问答 token，开销随请求集中与漂移而改变，度过滤在相同成本下对 retained edge 有测量。合成多跳流及搜索日志不是任意真实请求分布，上限收益不证明图已完整覆盖事实或可免原文核验。

### [Do RAG pipelines benefit from query-biased snippets? v1](https://arxiv.org/html/2612.33889v1)

§2–3、Fig. 1：相同 top-5 Wikipedia 文档替换为压缩表示，对三种开源 generator、过滤后的 2,391 NQ 和 4,588 TriviaQA 单跳题比较两种判分与总 query latency。抽取式 query-biased snippet 大幅减时但降准确率，生成式接近原文质量却把费用移入问时摘要；部分预计算表示能保更多质量。132 次对照只有两项显著更好，未显著不能当等效；不判断多跳不同来源、外部交互读正文或不同召回预算。

## 5. 缺口与下一步

- 以下是本窗终态保留项，不用于正面证据、Books 或无遗漏断言。
- 外部保留：12-22 的 arXiv Replacement 专段缺失，[恢复尝试与实际日期边界](../_sources/daily-20261223/DISCOVERY.md#arxiv-日期实际范围与停止点) 已记录。只用 exact-v2/v3 通知撤回已经无效的采用，不从 OAI/提交时间确认历史公告日。若取得含确切当日标题的官方 `new` 归档、RSS/公告原件或足以锁定精确版本的等价日期证据，只重开相关修订；不据此宣称其他修订未发生。
- 具名修订待公告原件：官方 [GIM v3](https://arxiv.org/abs/2605.18663v3) 增加 prompt-cluster bootstrap，[Typed Decision Models v3](https://arxiv.org/abs/2610.03387v3) 新增标定与精度对照，[Three-Bit Quantization v2](https://arxiv.org/abs/2612.01177v2) 明示由初稿发展为预注册诊断。三项的官方题录与 `arXivRaw` 只能核精确版本和提交序列；没有可取的精确公告原件，故不进本窗候选或 Books。搜索浮现的[滚动 RSS 镜像](https://www.codingissolved.com/ai-research/arxiv/4/)曾露出 2612.01177v2 `replace`，回读原页已为其他批次，未恢复该条原始 RSS `pubDate`，不认作日期上界。
- 已暂停：`SRC-TENCENT-HUNYUAN` 不访问、不以替代路径绕过；只有用户明确解除后从 12-22 官方「全部」分页重开，不用于覆盖断言。

窗外线索（不阻塞本窗）：[DeepMind 运行时监督](https://deepmind.google/blog/bringing-real-time-security-oversight-to-ai-agents/)原页为 12-21 22:00 北京时间；只在前一窗口出现实质漏项证据时于该窗补判，不加入本窗。

## 6. 复核

复核者：主协调者（非本日报作者）

结论：通过

独立复取 12 类 arXiv 官方日榜，核对应日 New/Cross 的条目数与首末位置；检查机构入口、停止位置及修订公告缺口。按四批核对 42 个家族的日期、准入、证据边界与处置，并回查最后一批的主要定量主张。分层抽检 Kimi 预发行、Google 旧机制复述、机构运营消息、专用医疗任务与框架缺陷回溯，未把样本外排除当成全量复做。5～6 分按标准审阅，防御性安全评估单列触发；撤回通知只用于纠错，不反推公告日。FolioKV 的 Ch45 写后内容与独立状态组的连续前缀条件一致，保留作者实验边界；四处撤回所影响的旧日报与书稿已定点回查。§5 的外部保留不算来源覆盖或正面证据。
