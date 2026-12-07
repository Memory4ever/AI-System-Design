# Daily Research — 2026-08-08

**规范：** V3
**窗口：** 2026-08-07T09:00:00+08:00 ～ 2026-08-08T09:00:00+08:00
**窗口说明：** 按用户授权保留[原窗口及有效证据](../_sources/daily-20260808/baseline-before-supplement-20261121.md)，仅检查源遗漏，不迁移已有事件。
**补充窗口：** 2026-08-07 ～ 2026-08-07
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-11-21T18:45:34+08:00

## 1. 结论

原滚动窗内无候选；原日报在周五公告之后开始。补查使用北京时间 8 月 7 日自然日，和 8 月 7 日日报的旧窗部分重合：后者已经处理的 16 个家族逐一去重，本次只补未收录事件。

本次新增 41 个材料家族，9 项深入审阅、32 项标准审阅；两处整合、6 项已有覆盖、33 项仅报告。整日独立复核通过。更早发布或公开日未闭合的家族分列；宽导航登记数和搜索题名数不作为候选或完成量。

补窗证据改变了三个具体判断：Masked Diffusion 的提交顺序和可用去噪预算共同决定收益，不能由一次同预算胜利推出更激进的并行；JEPA 潜变量整体不塌缩，仍可能把视觉扰动、物理状态和反事实动作混淆；Agent 制品与评测结果都随实际运行环境变化，复用 playbook 或替换部署界面时需要在目标环境重验，不能沿用源环境分数。两处证据已写入 Ch25 与 Ch66，Ch24 的控制变量原则已有覆盖，特定墙钟/预算反侧仅保留日报。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | 复用[原报告](../_sources/daily-20260808/baseline-before-supplement-20261121.md)的 Research 邻日检查，定点复看[索引](https://openai.com/research/index/)及 8 月 6～8 日官方记录；8 月 6 日 ChatGPT 行为更新不是新训练/系统研究正文 | 受阻 | 新增 00–09 时段未取得完整历史目录，定点检索不证明其无发稿 |
| SRC-ANTHROPIC | 复用 [Research](https://www.anthropic.com/research) 7 月 28 日→8 月 10 日记录；复读 8 月 7 日[产品公告](https://www.anthropic.com/news/improving-fable-5-s-biology-safeguards)，不从产品级误拒/回退变化反推通用安全机制 | 已检查 | 无 |
| SRC-GOOGLE-AI | [DeepMind Publications](https://deepmind.google/research/publications/) 第一页 8 月 5 日→26 日；[Google Research](https://research.google/pubs/) 年份级目录配合 8 月 7 日主题查询只指向 [Indaba 活动日程](https://research.google/conferences-and-events/google-at-deep-learning-indaba-2026/)，不是当日公开的方法正文 | 已检查 | Google Research 目录不提供日级发布筛选，以定点检索范围为限 |
| SRC-META-AI | [Research 的 What's New](https://ai.meta.com/research/) 8 月 5 日 Muse Code/Spark 1.2→9 月 2 日 Spark 1.3；保留原 8 月 5 日处置 | 已检查 | 无 |
| SRC-QWEN | [Qwen Blog](https://qwenlm.github.io/blog/) 可读目录只到较早内容；定点检查 8 月 7 日 Qwen Image 上架线索，第三方收录日不能证明首次发布 | 受阻 | 本次可访问目录没有覆盖该日的快照；不把平台上架当官方机制材料 |
| SRC-DEEPSEEK | [Research](https://www.deepseek.com/) 与 [API 变更日志](https://api-docs.deepseek.com/updates/) 的 V4 7 月 24 日与 8 月 13 日节点夹窗 | 已检查 | 无 |
| SRC-MOONSHOT | [Blog](https://platform.kimi.com/blog) 与 [GitHub](https://github.com/MoonshotAI) 定点核 Kimi K3、K2.5、CLI；8 月 7 日 K3 用户 issue 不是作者发布，CLI 变更日 7 月 16 日→9 月 2 日 | 已检查 | Blog 当前可读历史片段不覆盖 2026 年 8 月，保留原记录与 GitHub 定点结果 |
| SRC-TENCENT-HUNYUAN | 保留原报告记录：Research“全部”列表 7 月 21 日→8 月 11 日；本次不重新访问已明确停止的浏览器平台表面 | 受阻 | 本轮未获可复查的独立历史快照，不把限制算成本次补查无命中 |
| SRC-ZAI | [Research 全部](https://www.zhipuai.cn/zh/research) 首屏 6 月 16 日→8 月 14 日；[官方模型发布](https://docs.z.ai/release-notes/new-released) 相邻 6 月 16 日→8 月 18 日 | 已检查 | 无 |
| SRC-BYTEDANCE-SEED | [Research](https://seed.bytedance.com/en/research) 与[论文目录](https://seed.bytedance.com/en/public_papers) 的有界起止见[查询记录](../_sources/daily-20260808/SUPPLEMENT_20261121.md#机构与按需来源)，保留原 8 月 5 日 SeedRealtime 归属；不从目录收录日推断论文首发 | 已检查 | 以可见目录和 arXiv 题摘切片为限 |
| SRC-BAIDU-ERNIE | [技术博客](https://ernie.baidu.com/blog/zh/) 可见相邻重点发布 5 月 9 日→11 月 5 日；复用原报告技术博客邻日检查 | 已检查 | 当前页面只展示重点条目 |
| SRC-XIAOMI-MIMO | [论文/Blog](https://mimo.xiaomi.com/) 与 [XiaomiMiMo](https://github.com/XiaomiMiMo) 的模型和工具相邻日定点检索；8 月 6 日用户功能请求不作为机制发布计入 | 已检查 | 无 |
| SRC-MINIMAX | [英文 Blog](https://www.minimax.io/blog)、[中文 Blog](https://www.minimaxi.com/blog) 7 月 31 日 H3→8 月 13 日 Music 3.0；[Agent 技术博客](https://agent.minimax.io/docs/techblog) 定点核查邻窗 | 已检查 | 无 |
| SRC-ARXIV | 6 个主题式查询均在首响应页读完；定点复核同窗 DOI 登记和相关分类标题，共 16 个已收录家族按精确 ID 去重；[查询、停点、日期原字段和筛选记录](../_sources/daily-20260808/SUPPLEMENT_20261121.md) | 已检查 | 多日日期包络的具名项隔离，不当零命中 |
| SRC-OPENREVIEW | 按需核对 [SiPE 同核心匿名稿](https://openreview.net/pdf?id=mCeZaWyffv)；仅核身份与可能更早的正文，不扫投稿或评审批次 | 已检查 | 未获取能证明早于 8 月 7 日的可信公开时刻；采用已可证的同日作者发布 |
| 表外：[ICML 2026](https://icml.cc/Conferences/2026) | 针对两件家族复核 [Subliminal Learning 海报](https://mechinterpworkshop.com/poster-pdfs/442.pdf)与 [TIPEX 会议/PMLR 身份](https://proceedings.mlr.press/v306/xu26bb.html) | 已检查 | 后者全文的实际首公开日仍隔离，不将会议日直接作发表日 |

本窗未发现需扩大扫描的按需来源批次；针对会议批次和具体原件的定点检查见[来源记录](../_sources/daily-20260808/SUPPLEMENT_20261121.md#机构与按需来源)。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [EdgeXpert](https://arxiv.org/html/2608.05303v1) | 2026-08-07 | 把共享专家加载粒度前移到共同 prompt/同深度候选组，针对 MoE 乘 speculative tree 后的片外访存；2 + 2 + 2 = 6 | 标准完成 | 仅报告：特定片外带宽、路由近似与综合/仿真的硬件探索，不当作通用 GPU 或 exact speculative decoding 结果 |
| [C³PO](https://arxiv.org/html/2608.05381v1) | 2026-08-07 | 在同类问答中分别增加需合成的模态和冲突证据，暴露总体平均遮蔽的排序变化；2 + 2 + 2 = 6 | 标准完成 | 仅报告：模板生成、评分器与模型测试协议限制了对开放多模态推理的解释 |
| [Autogrammar](https://arxiv.org/html/2608.05493v1) | 2026-08-07 | 利用执行观察归纳 DSL 约束，并用时序条件限定搜索路径；2 + 2 + 2 = 6 | 标准完成 | 仅报告：方法对三种日志 DSL 的有效性不足以把语言模型生成的 grammar 当作任意 DSL 的完整规范 |
| [DynaPix](https://arxiv.org/html/2608.05505v1) | 2026-08-07 | 用近邻未来候选和仿真精确时间标签分离事件锚定与时长锚定；2 + 2 + 2 = 6 | 标准完成 | 仅报告：作为受控视频预测诊断，不等同真实环境的预测或执行能力 |
| [HERA](https://arxiv.org/html/2608.05523v1) | 2026-08-07 | 冻结预测器时把可达历史的检索接口与预测 workspace 分开；2 + 2 + 2 = 6 | 标准完成 | 仅报告：原型只支撑固定 V-JEPA 2-G 与 IntPhys2 的低幅收益，不足以改变持久状态设计 |
| [SkillTV-Bench](https://arxiv.org/html/2608.05573v1) | 2026-08-07 | 给评判者提供实际技能与可检查产物，区分真实完成和貌似成功的轨迹；2 + 2 + 2 = 6 | 标准完成 | 仅报告：有限真实轨迹集合检验 judge，未证部署后的告警或动作许可 |
| [SkillHEX](https://arxiv.org/html/2608.05628v1) | 2026-08-07 | 把失败反思化成可运行自测，并将受支持修改与备选分支分开比较；2 + 2 + 2 = 6 | 标准完成 | 仅报告：SkillsBench 固定迭代预算下可用，不足以替代生产 Skill 审批 |
| [Answer First, Reason Later: Commitment Order in Diffusion LLMs](https://arxiv.org/html/2608.05687v1) | 2026-08-07 | 固定打分机制只约束可提交位置，暴露先冻结答案/终止符的失效以及预算交叉点；3 + 2 + 3 = 8 | 深入完成 | 已有覆盖：MULTIMODAL-GENERATIVE-PARADIGMS [Ch24 Masked generation](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#masked-generation未知位置与已知位置) 已分开提交位置与每步密度；本机型的时延/预算反侧仅报告 |
| [LAWM-3D](https://arxiv.org/html/2608.05706v1) | 2026-08-07 | 直接加多视角不能自动学到 3D 动作；几何对齐和目标约束共同压低外观捷径；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受测数据与现成几何特征条件下的动作编码方案，暂不改通用 controller 论证 |
| [PhyLatent](https://arxiv.org/html/2608.05720v1) | 2026-08-07 | 把 latent 整体非塌缩与外观不变性、物理可辨识和反事实可分分别验收；3 + 2 + 3 = 8 | 深入完成 | 整合：MULTIMODAL-WORLD-MODELS [Ch25 的 anti-collapse 段](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md#inverse-dynamics-是有前提的-anti-collapse-regularizer) 新增三种诊断与 PushT 规划反侧 |
| [When Do Prompt-Side Agent Playbooks Transfer?](https://arxiv.org/html/2608.05778v1) | 2026-08-07 | 同一冻结 playbook 在目标运行环境变化后可保首试收益却放大重复查询和停止成本；3 + 2 + 3 = 8 | 深入完成 | 已有覆盖：AGENT-PLATFORM [Ch84 的 Target Profile](../../../../books/part-07-agent/84-agent-platform.md#skill-compiler-必须绑定-target-profile而不是只绑定模型名) 已绑定 model/harness/context/dependency 和目标侧校验 |
| [KVAE](https://arxiv.org/html/2608.05798v1) | 2026-08-07 | 用后续生成与冻结 latent 相关衰减审计 tokenizer，而非只以重建选型；2 + 2 + 2 = 6 | 标准完成 | 仅报告：特定 DiT、14 个候选与表征统计相关性，不能替代实际生成评测 |
| [XEWorld](https://arxiv.org/html/2608.05799v1) | 2026-08-07 | 在配对场景按未见机器人拆开动作可达性、外观和物体动力学；2 + 2 + 2 = 6 | 标准完成 | 仅报告：该视觉世界模型证据仅限定已有场景与机器人，不能签发跨具身可用性 |
| [HiLP](https://arxiv.org/html/2608.05806v1) | 2026-08-07 | 给多步 latent 预测引入上层抽象，改变长远 rollout 训练目标；2 + 2 + 2 = 6 | 标准完成 | 仅报告：局部预训练实验支持辅助目标的设计分支，不证明通用多步规划或吞吐增长 |
| [When Self-Evolution Backfires](https://arxiv.org/html/2608.05810v1) | 2026-08-07 | 比较只撤源技能与撤完整后代链，证实历史派生不可当作一次文件删除；3 + 2 + 2 = 7 | 深入完成 | 仅报告：[Ch84 双重 Gate](../../../../books/part-07-agent/84-agent-platform.md#skill-lifecycle-需要-admission-与-runtime-两个-gate) 覆盖接入检查，不覆盖撤销既有衍生副本；受限回撤不够确定普适的副本撤销协议 |
| [MERIT](https://arxiv.org/html/2608.05906v1) | 2026-08-07 | 只消费已结束的历史 repair outcome，区分验证纠错/失败记忆和重试本身；2 + 2 + 2 = 6 | 标准完成 | 仅报告：局部 Text-to-SQL 数据流增益；oracle feedback 与 schema 局限不足以改长期记忆方案 |
| [BALANCE](https://arxiv.org/html/2608.05926v1) | 2026-08-07 | 在有无线端到端约束、同驻留预算时联合分配 AD/SD 请求、显存和计算，比较单模式与固定配比；2 + 2 + 2 = 6 | 标准完成 | 仅报告：实机计算标定与无线通信模拟的混合对照，不能作部署吞吐保证 |
| [Operating Multi-Node Full Fine-Tuning on NVIDIA B300](https://arxiv.org/html/2608.05944v1) | 2026-08-07 | 给出利用率不掉但集体通信已挂死的反例，并把每 rank 可产出步数作为启动不变量；2 + 2 + 2 = 6 | 标准完成 | 仅报告：既有 Join/equalize 语义在受测双节点上的运维证据；功率阈值与吞吐不可迁移 |
| [AgentOPSD](https://arxiv.org/html/2608.05987v1) | 2026-08-07 | 把 token 概率差信号聚合成有符号 turn-level credit，再按历史置信更新重排优势；2 + 2 + 2 = 6 | 标准完成 | 仅报告：Qwen2.5 和有限 Agent 环境的局部优势重塑，不替代其他 RL 或可验证奖励 |
| [Adaptive-WAM](https://arxiv.org/html/2608.06008v1) | 2026-08-07 | 在仅需轨迹时从视频 diffusion 的中间层读出，不把完整未来视频当必需中间产物；2 + 2 + 2 = 6 | 标准完成 | 仅报告：NAVSIM/nuScenes 评测约束下的读出口分支，未证明真实车端安全或完整推理栈表现 |
| [When History Lies](https://arxiv.org/html/2608.06057v1) | 2026-08-07 | 固定当前契约并只改写历史，检验旧工具记录失去权威后如何翻转当前决策；3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：AGENT-CONTEXT Ch75 的 [Assembly Pipeline](../../../../books/part-07-agent/75-context.md#context-assembly-pipeline) 规定当前权威与冲突保留，[原文/派生视图](../../../../books/part-07-agent/75-context.md#原文是事实状态摘要只是可替换的派生视图) 区分事实来源与消费者构造；不从合成干预推广到实际权限 |
| [SiPE](https://arxiv.org/html/2608.06111v1) | 2026-08-07 | 同一依存语法先验放不同层和注入位置，区分编码器输入与自回归相对位置的受测选择；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受测小模型和单解析器输入，未证开放语言或净推理成本优势 |
| [Contextual Information Policy Optimization for Search Agents](https://arxiv.org/html/2608.06128v1) | 2026-08-07 | 固定前缀，以证据可见/屏蔽时按下一轮动作长度归一的对数似然差给逐轮 credit，与终局奖励分开消融；2 + 2 + 2 = 6 | 标准完成 | 仅报告：同模型打分和注意力屏蔽是受限代理，不是每次搜索证据贡献的生产标签 |
| [EnvACE](https://arxiv.org/html/2608.06197v1) | 2026-08-07 | 把环境响应 rehearsal 与 acting 做角色级优化，测试共享参数掌握状态反馈的贡献；2 + 2 + 2 = 6 | 标准完成 | 仅报告：模拟/工具环境有限对照，不作为预测状态可提交或真实环境等价的依据 |
| [What Current AI Benchmarks Leave Unmeasured](https://arxiv.org/html/2608.06202v1) | 2026-08-07 | 同模型族跨 UI/API 与检索开关交叉测量，发现安全评测排序可能反转；3 + 2 + 3 = 8 | 深入完成 | 整合：PLATFORM-EVALUATION-SYSTEM [Ch66 Runtime Identity](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#评测结果属于完整-runtime-identity) 增补部署表面×检索的配对和分母契约 |
| [DASH](https://arxiv.org/html/2608.06243v1) | 2026-08-07 | 把固定 token-level OPSD 系数替换为与轨迹分歧历史相关的传播窗口；2 + 2 + 2 = 6 | 标准完成 | 仅报告：局部数学推理优化，不把新 token weighting 当普适信用分配 |
| [MASS](https://arxiv.org/html/2608.06257v1) | 2026-08-07 | 用权威类型状态分开世界动力学和各视图渲染，比较对 entity 状态和视觉指标的不同影响；3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：MULTIMODAL-WORLD-MODELS [Ch25 State ownership](../../../../books/part-03-multimodal-world-models/25-multimodal-world-models.md#state-ownership) 已分离可推进世界状态与派生视图 |
| [The Illusion of Visual Tool-Use](https://arxiv.org/html/2608.06270v1) | 2026-08-07 | 以固定前缀换回包证据，区分视觉 tool CALL 与实际通过回包改变结果；3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：AGENT-TOOL-CALLING [Ch78 Tool 出现不等于 Tool 对答案有贡献](../../../../books/part-07-agent/78-tool-calling.md#tool-出现不等于-tool-对答案有贡献) 已区分无调用、调用壳和真实回包的受控证据 |
| [U-OPSD](https://arxiv.org/html/2608.06296v1) | 2026-08-07 | 用自一致生成的伪解在同模型上构造条件 teacher，验证阈值并非越严越好；2 + 2 + 2 = 6 | 标准完成 | 仅报告：特定可解析数学题及多数投票信号，不是任意无监督增益或数据形式无关 |
| [Beyond Top-K](https://arxiv.org/html/2608.06305v1) | 2026-08-07 | 结构化表格的父级标题丢失有具体错误；同循环换检索接口测试贡献，保留 BM25 反证；2 + 2 + 2 = 6 | 标准完成 | 仅报告：单次大型文档、51 题；只支持该设定下显式结构/词法对照，不改 RAG 通用排名 |
| [RRC](https://arxiv.org/html/2608.06310v1) | 2026-08-07 | 比较式生成奖励不能直接强行转为 pointwise 分数，改用样本相对排序与固定 anchors；2 + 2 + 2 = 6 | 标准完成 | 仅报告：局部 LLaMA 微调和生成 judge 对照；未证跨策略参考锚稳定、质量或成本普适 |
| [Benchmarking the Benchmarks](https://arxiv.org/html/2608.06329v1) | 2026-08-07 | 将场景、期望行为、政策冲突和覆盖缺口分开审计，并检查人工编写 benchmark；2 + 1 + 2 = 5 | 标准完成 | 仅报告：有限的对话 benchmark 诊断，LLM 切分、判断和评价不能替代实际环境验收 |
| [TrajDebug](https://arxiv.org/html/2608.06346v1) | 2026-08-07 | 区分局部出错、后续恢复与实际终局关键错误，不总挑最早的异常；2 + 2 + 2 = 6 | 标准完成 | 仅报告：两个 harness 的错误标注和诊断有限，不能直接授权自动修正 |
| [The Low-Frequency Trap](https://arxiv.org/html/2608.06361v1) | 2026-08-07 | 用可执行事件日志把视频计数最终正确和轨迹真正恢复分开；3 + 2 + 2 = 7 | 深入完成 | 已有覆盖：PLATFORM-EVALUATION-SYSTEM [Ch66 Stream Boundary](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#stream-boundary-也是-evaluation-state) 固定时间身份并分验逐时刻证据、行为变化和终局准确性 |
| [The Bitter Lesson of Tool Calling](https://arxiv.org/html/2608.06370v1) | 2026-08-07 | 控制工具接口对照 code 与 JSON，分离链式/并行 fan-out 与模型代际收益；2 + 2 + 2 = 6 | 标准完成 | 仅报告：BFCL v4 子集不能推广执行安全、任意语言或所有模型上强于 JSON |
| [DyPES-VLA](https://arxiv.org/html/2608.06374v1) | 2026-08-07 | 共享预测动态目标、具身专属动作输出，分离两者的受控损益；2 + 2 + 2 = 6 | 标准完成 | 仅报告：特定具身与原生动作空间的方案，尚无任意异构控制器的通用保证 |
| [EvoHarness-RL](https://arxiv.org/html/2608.05446v1) | 2026-08-07 | 把 belief、progress、experience 变为可更新状态，并用带成本的动作选择是否交给 harness；2 + 2 + 2 = 6 | 标准完成 | 仅报告：ALFWorld 主证限制了跨环境与运行时可靠性，单项移除也不能模拟下一环境的语义 |
| [MACRO](https://arxiv.org/html/2608.05872v1) | 2026-08-07 | 冻结权重、先在任务上搜索 transformer layer 的跳过/复读路径，再保持该路径部署；2 + 2 + 2 = 6 | 标准完成 | 仅报告：路由迁移明显依赖选路任务，不批准通用减算或固定资源预算优势 |
| [CodeGrep](https://arxiv.org/html/2608.05886v1) | 2026-08-07 | 以条件质量与下游开销验 coding retrieval，不能只提高可取回文件覆盖率；2 + 2 + 2 = 6 | 标准完成 | 仅报告：局限在所测代码任务、retriever 与同一生成模型的工具调用配置 |
| [ASGE-RR](https://arxiv.org/html/2608.06033v1) | 2026-08-07 | 把未知的 Agent 依赖请求转成可修订的容量预留，相对仅到调用时才分配的控制器；2 + 2 + 2 = 6 | 标准完成 | 仅报告：重放与小 WAN 测试床支持控制点存在，不证明线上负载、网络容量预测或通用 SLO |
| [CalibForge](https://arxiv.org/html/2608.06352v1) | 2026-08-07 | 将 executable 可行性与相对于 solver 的可学难度分开，并用多 solver 和强弱对照筛数据；2 + 2 + 2 = 6 | 标准完成 | 仅报告：受测 terminal 数据生成设置支持数据诊断，不能把 solver 相对通过率当全域任务难度 |

## 4. 证据与知识整合

原滚动窗无候选。下列证据仅属于本次补充自然日；采用精确 v1，当前摘要/版本元数据仅用于检查纠错和修订信号。

### [EdgeXpert](https://arxiv.org/html/2608.05303v1)

§III–VI：prompt 共享专家与同树深度候选的显著通道合并减少片外访问，但提前约束专家集合和通道会改计算路径。指令级模型以原路由/树为 trace，硬件为 Samsung 28nm 综合并估算功率，800 MHz、A8W4、16 GB/s LPDDR4X；不是实体硅片端到端测试，也不从近基线准确率推分布严格保持。后来出现的 MICRO 会议信息不是当日正文日期。

### [C³PO](https://arxiv.org/html/2608.05381v1)

§3.1–3.3、Table 3、§4–6：把信息合成所需模态数量和反事实冲突等级分开，再用短答与统一判分检查各模板。低冲突时受测模型通常更会合成，高等级两类差距收窄、部分排序反转；最难与最易也可能同属一个冲突子类，不能用总类别替代构成。开源模型三次、闭源一次，模板/生成偏差、短答判分及注意力只作诊断；注意力变化不能证明模型真实利用了哪个模态。

### [Autogrammar](https://arxiv.org/html/2608.05493v1)

§3、§4.1–4.3：对部分日志查询示例归纳 CFG，以 LTL 限制 Agent 搜索进程；Grammar 验证和 end-to-end 后置检查是分开的。三个 DSL 的语法精度不能证明覆盖；六模型的 CloudWatch 十题实验逐题最多五次重试，不能外推任意工具或语义保证。

### [DynaPix](https://arxiv.org/html/2608.05505v1)

§3、§4.2–4.4、§5：仿真 oracle 提供未来实图，按事件/时间/窗口分层；四选一机会值 25%，最佳生成式 VLM 在事件锚达 65.1%，仅时间锚的受测模型接近机会线。测试 72% 是窗口锚，聚合会遮蔽差异；跨仿真器迁移与长时证据仍弱。

### [HERA](https://arxiv.org/html/2608.05523v1)

Method、Table 1、Discussion：保留结构化 patch bank，以分开的 memory/workspace registers 读取并注入冻结 latent predictor。IntPhys2 Main 按相同 AvgSurprise 对照由 52.57% 到 54.35%，最强直接注入对照差 0.79 点。无需宣称一般容量收益、真实规划或成本持平。

### [SkillTV-Bench](https://arxiv.org/html/2608.05573v1)

Method、RQ1–3：681 个案例、50 任务；仅直接判决的三个模型 balanced accuracy 0.478–0.586；有环境访问不自动解决高召回低精度，独立 development pool 演进 JudgeSkill 后表现提高。离线选择成功不等在线生成或可靠性保证。

### [SkillHEX](https://arxiv.org/html/2608.05628v1)

§3、§4.1、Table 2：五轮、SkillsBench 87 任务，GPT-5.3-Codex 下去 verifier 55.9%→44.8%；另有移除 patch tree 的就地修订对照。自测复用已得轨迹，仍付推理和验证成本；任务成功率不是诊断标签真值。

### [Answer First, Reason Later: Commitment Order in Diffusion LLMs](https://arxiv.org/html/2608.05687v1)

精确 v1 §4–6 与 Figs. 3–4（非当前 v2 摘要）：限制可提交位置，但不重算 eligible token 的条件分布；mask 的改动会经未来可见内容改变后续条件，不能当作路径不变。LLaDA 的配对 GSM8K 样本 n=250；预算充足时窄窗恢复一部分顺序优势，约 8 tokens/step 时**只有总体正确率**反转。纯解码在该工作点有 72.8% 的推理塌缩；限制到实际输出含推理链的子集，三种方式的正确率点估计均约 30%，这个事后分组不是因果估计。测时为 A100-SXM4-40GB、batch 1；主要数学题/单次确定性实验且 Dream 为同 harness 对照，不能推开放生成或所有并发条件。

### [LAWM-3D](https://arxiv.org/html/2608.05706v1)

Method 的 3D-Aware Latent Action、Table 4 与限制作对照：多视角单开 in-lab 未产生改进，几何对齐/深度重建有增量；全方案含联合 tokenization、冻结外部 3D 特征和两阶段适配，不能把收益只归因多视角样本，也不等真实闭环状态可辨识。

### [PhyLatent](https://arxiv.org/html/2608.05720v1)

精确 v1 §3、§4.4、§5.1–5.4 及附录 C.3：诊断同物理状态的纯外观变动、物理态相远但在 latent 中近邻碰撞、同起点两动作的观测后态编码间距与预测后态间距之差额。Cube MPC 70.00→78.10%，不是当前 v2 摘要中的 +12 点；每任务 3 种子×100 试验，最多 50 交互步。PushT 三个诊断改善但规划点估计退步；辅助头仅训练用，物理标签与采集另计成本。Ch25 补入这个证据，保留 Ch26 对实际控制的权责，不推动态充分或真实安全。

### [When Do Prompt-Side Agent Playbooks Transfer?](https://arxiv.org/html/2608.05778v1)

§5.5、§6.1、Appendix E.5、Limitations：同一 Tongyi-DR 32K 产物在 Qwen3-32B 128K 配对上平均查询 5.9→15.7、工具 10.4→24.7、长轨迹 8→25%，150 对轨迹定位到重查和晚停。仅一个主要跨环境产物对；TAU2 的 135 路经全局 Holm 只余一个正效应，目标端重蒸馏在单个 128K 对照也增加成本。不要从容量和行为差异推模型内部因果。

### [KVAE](https://arxiv.org/html/2608.05798v1)

§3、§4–5、§6.4–6.7：比较 2D/3D 与音频 VAE；§5.1 的空间相关衰减 slope 用 14 个候选与人评 Bradley–Terry 排序做关联，活动版本的压缩率/latent channel 不同。不是跨模型因果，也不把重建或单 proxy 作为生产验收。

### [XEWorld](https://arxiv.org/html/2608.05799v1)

§3、§5、Table 2：留出全具身，数值关节、投影、mask 与 optical flow 改变输入信息；flow 降感知误差，mask 更守轮廓，可视改善不等物体动力学正确。少量适配出现外观恢复与旧能力损失，需分别验控制与视觉。

### [HiLP](https://arxiv.org/html/2608.05806v1)

§2、§3.1–3.2、Figs. 2–3：对照 NTP/NextLat，用上层 latent 提供长期上下文；作者在 web/code 做近短与长 horizon CE 分开比较，另测 HumanEval 等并探索 speculative decoding。额外 latent 计算与训练预算不免费，预测 CE 不等内部世界状态可信。

### [When Self-Evolution Backfires](https://arxiv.org/html/2608.05810v1)

Methodology、Post-hoc Rollback Analysis Fig. 4：在 Event-50 子集，未设门控峰值→R5 下降 12.3 点，仅撤源恢复 1.7、oracle 再清后代多恢复 5.0，不能断言所有状态的数学不可逆。三类过滤与组合选择增加准备和评测成本；未验真实开放工具环境。

### [MERIT](https://arxiv.org/html/2608.05906v1)

§3–5、Tables 1–3、§7：同起始预测和修复预算的 Qwen2.5-7B，比无状态迭代在 Spider 66.34→69.79%，BIRD 47.35→48.44%；后者配对证据更弱，两项均未可靠胜过 untyped retrieval。环境 oracle 和测试数据库不是线上通用反馈。

### [BALANCE](https://arxiv.org/html/2608.05926v1)

§III–V、Figs. 4–7：混合模式在 LLM 与草稿都要占显存时，按请求长度、期限和无线链路进行 admission，比较 AD-only、SD-only 和等资源配比；目的是满足约束的完成比例，不是单请求生成更快。计算时延取自 RTX 4090 24 GB，FP16 Llama-2-7B/TinyLlama-1.1B；多用户无线通信进入数值模拟。作者仿真中的完成率优势只对应其带宽、长度、容量和期限；不证在线尾延迟或任何硬件上都应混用。

### [Operating Multi-Node Full Fine-Tuning on NVIDIA B300](https://arxiv.org/html/2608.05944v1)

§2–5、§7、§9：Qwen3-32B、16×B300/FSDP 分片；NCCL 挂起仍可报 100% 利用率，结合板功率、flight recorder 和 per-rank packing 计数找出 epoch-end 失配。NFS/本地 300 步结果相近，加工方式跟路径联动，数据约 4 GB 可驻页缓存，不能说远端存储/功率读表普遍足够。

### [AgentOPSD](https://arxiv.org/html/2608.05987v1)

§2.2–2.4、§3、Table 2：ALFWorld Qwen2.5-7B 的完整 89.1%，去符号降到 80.5%，逐 token 累积为 85.9%；使用现有 rollouts 不等不付 teacher scoring 或额外训练代价，未证明长 horizon 多领域稳健。

### [Adaptive-WAM](https://arxiv.org/html/2608.06008v1)

§3–5、Appendix K：Wan2.2-5B 中间 DiT 层接 action head 和质量 scorer；单轨迹 A100 对照 170 ms 对固定 B15 190 ms，另列固定满深基准。单轨迹与 64 proposals 不直接比较；VAE/输入预处理等按 §K 范围计，不把省视频采样等同生产时限。

### [When History Lies](https://arxiv.org/html/2608.06057v1)

§3.1–3.2、§4.2–4.4、§5：Original/Polluted/Oracle 视图保任务、工具和 gold，Qwen3-1.7B 受测基线正确决策约 32.1% 被干扰翻转；oracle-conditioned OPD 0.8703 BTA 同时报 call/no-call。Oracle 视图、合成干预、预算与数据分布均是前提；不把生成历史或 teacher 提示当可上线真值。

### [SiPE](https://arxiv.org/html/2608.06111v1)

§3–5、Tables 2–4：每个输入依存分析生成位置相关先验，Transformer-XL 的受测路径在相对位置项接入效果更强，RoBERTa、DeBERTa-v3、ModernBERT 反而输入端融合较稳；不能把每种编码器的优选套给 decoder。单套语法解析仍需预处理与外部先验，眼下对照只支持所用语料、模型和语言任务。作者同日正文及匿名稿时序边界见[发布日期记录](../_sources/daily-20260808/SUPPLEMENT_20261121.md#公开日与保留项)。

### [Contextual Information Policy Optimization for Search Agents](https://arxiv.org/html/2608.06128v1)

v1 §3.1–3.3（式 5）、§4.3–4.4、附录 D–F：两次 teacher-forced 打分保留同一序列的 token、长度、位置及模型，只屏蔽下一轮动作对上一轮证据块的注意力；按该动作长度归一的对数似然差作为逐轮信号。只终局、只逐轮与合用的消融分开报 F1 和证据利用。差值量的是在该打分条件下对证据可访问性的敏感度，LLM 辅助判分与任务内的支持/无关证据划分不是真实相关性或外部因果验证。两次打分和完整 rollout 都计费。

### [EnvACE](https://arxiv.org/html/2608.06197v1)

§4、§5.3、§7：8B τ²-Bench，标准 GRPO 31.2%，共享 rehearsal 36.7%，分政策 35.5%；同模型更新共享可部分贡献，但 emulator 文本与环境真实/执行权限不相同，也未测所有工具状态。

### [What Current AI Benchmarks Leave Unmeasured](https://arxiv.org/html/2608.06202v1)

精确 v1 §3.1、§4.1–4.5、§5.5：GPT-5.3 Instant 对应模型族，401 题 × 4 条件 × 3 回答。Fig.1/§4.1 SafetyBench 关检索 UI/API 85.9/88.5%，开后 84.4/80.6%，两边都下降但排序反转；原文同时称 UI accuracy increased，与 UI 85.9→84.4 矛盾，不采用该方向描述。BBQ 没有反转；表 A1 的准确率分母排除拒答和一条 BBQ 解析失败。不是同权重逐项消融，系统提示、审核、检索各项未单独随机化，仅限两题库和同一采集期；Ch66 整合冻结、配对报告部署表面与工具预算的约束。

### [DASH](https://arxiv.org/html/2608.06243v1)

精确 v1 §4、§5.1–5.4：用 adaptive propagation 与 fixed/inverse/scale-matched 分支对照，主要 1.7B 消融同四 seed、训练和选 checkpoint 规程；不加 teacher forward 仍需聚合计算，三项数学指标不证明开放任务。v2 的周五提交不等同当日本身再次公开。

### [MASS](https://arxiv.org/html/2608.06257v1)

§3、§4.3–4.7、§7–8：类型化 logic engine 的共享状态驱动各视图；匹配 Snake codec 对照，dense predictor 即使 LPIPS 0.123 也丢 entity/parser 信息。千人规模是受限 autoregressive 游戏滚动，不等任意多实体、物理或真实网络并发。

### [The Illusion of Visual Tool-Use](https://arxiv.org/html/2608.06270v1)

§3–4、Table 5、Limitations：无工具/有工具、整轨迹替换观察、逐步固定前缀替换观察为三种不同量；默认阈值下 calibrated 人群是四个完整诊断模型中唯一全部正贡献的人口。阈值、观察替换、受测模型及短视觉题约束，不把归因诊断当普遍因果证明。

### [U-OPSD](https://arxiv.org/html/2608.06296v1)

§3.2、§4.1–4.3、§5：不借外部正确解来构造 teacher，但仍依赖多 rollout、答案提取与 pseudo-label；Qwen3-8B threshold sweep 发现阈值过严丢失有用信号，默认八 rollout 还须付完整生成预算。成功模式与 run 配置较敏感，不能从数学题推出通用自我纠错。

### [Beyond Top-K](https://arxiv.org/html/2608.06305v1)

§6、§8 Tables 7–8 与局限：同 gemini-2.5-pro、同题做配对 McNemar/Holm；可重放检索 58.8% vs 调后 dense 35.3%，同循环换 top-k 仅 27.5%，BM25 与相应方案统计不可区分。原文已指出不能归功于 Agent 迭代本身，亦非通用 lexical superiority。

### [RRC](https://arxiv.org/html/2608.06310v1)

§3–5、§6、Appendix C：同比较式 reward model 分别用 pointwise 概率、同批排序和固定参考答案锚；排序方式影响最终 RL 结果，anchors 降低 batch 耦合但有参考策略偏差，生成判分吞吐和消融仍应分账。

### [Benchmarking the Benchmarks](https://arxiv.org/html/2608.06329v1)

§3–6：同一对话任务中，场景对期望行为的一致性、政策对期望行为的一致性、政策被违反项的复杂度与覆盖各有分母。跨领域政策互换等受控退化与人工标注分别检验量尺；对人工编写的 τ-Bench 也能指出不被至少 K 个任务覆盖的政策项。它是对问题集与预期输出的审计，不是执行正确性；政策切分与违例标注仍依赖 LLM，不能认证政策齐全或生产实际策略。

### [TrajDebug](https://arxiv.org/html/2608.06346v1)

§2–5、Tables 1–2、§9：多粒度压缩及 error-state 标注定位候选，486 条失败轨迹的 macro-average accuracy 34.11%；只给 failed population 的审计对照，不是正常流量失败率，更不等修复正确。

### [The Low-Frequency Trap](https://arxiv.org/html/2608.06361v1)

§3–7：2,190 个受控视频拆 count/frequency；Bounce Ball 的 Gemini 3.6 Flash 显式从约 1 FPS 改 4 FPS，准确率 19.6→29.3%，但 trace F1 仅 3.7%；oracle keyframes 提升仍随高 count 崩落。该结果是指定采样/解析与动作表示，不证明开放视频普遍失败。

### [The Bitter Lesson of Tool Calling](https://arxiv.org/html/2608.06370v1)

§3–5、Tables 2–3/6、§7：14 模型、309 条 BFCL v4 子集，其中 11 个不低于 JSON；但并行子类 `parallel`/`parallel_multiple` 的跨模型均值退 14.1 个百分点。另在 52 条链式任务中，GPT-4.1 的 JSON→PTC 从 98.1% 降到 40.4%，原文跟踪到多行脚本换行编码失败。链式 PTC 在一些项内直接计算中间参数，未必消费第一步真实回包；这和并行 fan-out 不是同一个能力。接口改变不能替真实回包依赖、权限、执行器或完整成本作证。

### [DyPES-VLA](https://arxiv.org/html/2608.06374v1)

§3、§4.4 Table 5：同数据/超参、单 checkpoint，去未来目标 RoboTwin 2.0 和 RoboCasa-GR1 分别退 2.4/2.5 点；换 shared dense 输出分别退 1.2/2.1 点。不能把相关信息当真实 physical state，未证无限制跨具身转移。

### [EvoHarness-RL](https://arxiv.org/html/2608.05446v1)

§2、§3.1–3.4、Tables 1–2：Qwen3-8B 在 140 个 seen ALFWorld 任务报告 96.9% 平均成功；删 belief、progress、experience 的效果依赖任务子类。有限 held-out 结果、不同 baseline 是否冻结/可训练需区分；不外推真实任务。

### [MACRO](https://arxiv.org/html/2608.05872v1)

Method、Main Results、Route Transfer、Appendix D：比较条件化 Markov 路径与无 Viterbi / 验证筛选对照。Qwen3-1.7B 在目标各自的提示和打分下测试，最佳跨任务结果集中在同任务对角，不能把寻找路由的训练预算、测试成本和层重复开销排除。

### [CodeGrep](https://arxiv.org/html/2608.05886v1)

§3.4–3.5、§4、§5.1：SWE-Bench Verified 500 cases、OpenHands+Qwen3-30B-A3B，冻结下游设定比较不同检索；控制检索证据中的低相关误选，拆分上下文精度与下游 resolve/rounds。内部人工核过的文件标签、只对已完成样本报的费用不可直接代表全部流量。

### [ASGE-RR](https://arxiv.org/html/2608.06033v1)

§II–III、§IV-C Fig. 8：OpenHands 和 GPT Researcher 的记录重放，比较同信息滚动控制与只处理当前调用；20 个任务级配对块分两种执行次序。中等争用有收益；饱和时与 rolling horizon 的按期工作流价值差由 +5.0 变 −2.5 个百分点，两顺序合计区间跨零，容量充足时无收益。不是实时请求追踪或生产承诺，建连前预测与容量预留另计成本。

### [CalibForge](https://arxiv.org/html/2608.06352v1)

§2.2–2.3、§3.1–3.4：比较仅出题+验证、单 solver 回馈和多 solver/强通过弱失败校准；作者生成 5,431 任务并执行对照微调。所有 solver 行为定义了人口，可能固化求解器偏差；可执行通过并不证明单题已标定到未见模型。



## 5. 缺口与下一步

本窗普通可执行待办：无。

**终态保留项不用于正面证据、Books 或无遗漏断言。** [定日保留项与定点重开条件](../_sources/daily-20260808/SUPPLEMENT_20261121.md#公开日与保留项)含 17 条跨日报日期包络与 TIPEX；OpenAI 和 Qwen 缺完整历史目录，混元本次历史快照未复核。只有出现对应日期的官方可核记录才定点重开，不重试或绕过已停止会话。

本窗外线索：Subliminal Learning 的实质海报已在 7 月会议出现，GeniWorld 的同核心作者正文已在 8 月 6 日部署。详见[精确早期原件](../_sources/daily-20260808/SUPPLEMENT_20261121.md#已确认较早正文)，不回写其他日报。

## 6. 复核

复核者：aug08_final_reviewer（2026-11-21，非作者）
结论：通过

原滚动窗的独立复核留存于[原档](../_sources/daily-20260808/baseline-before-supplement-20261121.md#6-复核)，不替代本次补窗终审。独核对读 41 项候选、证据和日期，复算 16 项已有身份精确去重，查代表性范围外、早期正文、日期隔离及强制深入信号。两处实际 Books 写后通过；末批实际回读修正动作对数似然的分母和注意力条件、顺序反侧只见于总体、工具调用反侧及评估分母。详见[独立终审](../_sources/daily-20260808/SUPPLEMENT_20261121.md#独立终审)。V3、锚点、冻结原稿和限定 `git diff --check` 通过，不代替语义验收。
