# 2026-09-29 Daily：北京 09-28 独立增量证据

补查始于北京时间 2026-11-21，核验延至 11-22。只补 2026-09-28 自然日；既有 43 家族的原滚动窗、事件、评分、URL、证据与原验收保留于 [原档](baseline-before-supplement-20261121.md)及当前正文。未触发常规周源或新会议批次；已读论文所附的作者证据不构成新的来源扫描。混元本次没有访问任何入口，亦无替代、镜像或绕行。AI for Science 暂缓。

## 来源停止点和日期权限

- [初始发现](DISCOVERY_20261121.md)保留 OpenAI/Google RSS 与 Qwen/Kimi npm 各自的命中和边界。OpenAI Lenfest 为合作扩展，Basis 是单客户工作簿案例且没有同预算机制对照，Codex Originals 是案例征集；均无新的模型、训练、控制或评价方法，不给客户宣称正面证据。Google Research Publications 年份排序不可恢复日级序，不能用 Blog RSS 替代。
- [Anthropic 官网发布](https://www.anthropic.com/claude-sonnet-5-5)和[平台上线日志](https://platform.claude.com/docs/en/release-notes/overview#september-28-2026)均标 09-28；平台日志按 09-30→09-28→09-24 夹窗。[AWS GovCloud 公告](https://aws.amazon.com/about-aws/whats-new/2026/09/claude-sonnet-5-5-aws-govcloud-us/)原 HTML 行内 `postDateTime=2026-09-28T15:00:00Z`，是已知、精确可定窗的渠道上线公告，不是 Anthropic 博客的首发时间。结合相同型号、Anthropic 同日平台发布明确可用渠道及[Google Cloud 同日上线记录](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/sonnet-5-5)，以 09-28 公开发布家族记录；不生造博客时间。规格和迁移约束取 Anthropic 原件，不从 AWS 时戳推出 Claude API 行为。
- [MiniMax changelog](https://agent.minimax.io/docs/changelog.md) 0.5.9→0.5.8/0.5.7→0.5.6。 [GitHub 0.5.8 元数据](https://api.github.com/repos/MiniMax-AI/minimax-code/releases/tags/v0.5.8) `published_at=2026-09-28T11:01:41Z`，源码锚 `e3d78551c241211ed055f259ad842ddc8fcb44d7`；[官方 npm 历史](https://registry.npmjs.org/@minimax-ai%2Fcode) `time[0.5.8]=2026-09-28T11:47:08.831Z`。两渠道同版本不双计；与作者 changelog 相互补强身份，不推 npm 制品字节同一。0.5.7 是模型目录和自备 provider 配置发现的局部实现；0.5.9 npm 在 09-29 北京日后，保原贡献关闭。
- [Seed Publications](https://seed.bytedance.com/en/public_papers) 第 1 页 1–20/278，2026-10-01→09-28→09-25，越窗即止；独立 Blog 请求仅返回无日期壳（约 11 KB），定点限定同日检索未恢复历史日期有序列表。[Periodic Weak Spots](https://seed.bytedance.com/en/public_papers/periodic-weak-spots-phase-sensitivity-from-chunked-kv-cache-compression) 卡 `PublishDate=1790596800000`（北京 09-28 20:00），`UpdateTime=1791873950000`（北京 10-13 14:45:50）；所见文本为摘要，两个 PDF 入口均指 [arXiv 2609.36322](https://arxiv.org/abs/2609.36322)；v1 提交 09-28 21:54:14Z，反而晚于卡日期。官方 [arXiv DataCite](https://api.datacite.org/dois/10.48550/arXiv.2609.36322) 注册 09-30 03:15:05Z。作者卡不是在卡日期已可取全文的证据；不冒认本窗首次公开，仍保留这一具名早正文缺口。RWTD 的卡标签 09-25 同样只链接 arXiv，并无更早可读全文，目录日期不能覆盖原公告。只保目录邻域，不向后打开论文通年页。
- [Meta](https://ai.meta.com/research/)和 [Qwen](https://qwen.ai/research) 的本日限域补检，按官网域内 09-27 后至 09-30 前、模型/系统研究主题；Meta 搜索回无日级旧 demos/library，不能证明无发布；Qwen Research 87,786 字节文档壳无 2026 日期字段，搜索返回已知 08-03 宣布实例等窗外项，npm 无主包命中不能证明 Research 无更新。
- [MiMo](https://mimo.xiaomi.com/) 保留原 8 条有序 Paper 与无时标 Blog 卡限制；[官方 MiMo-Code release API](https://api.github.com/repos/XiaomiMiMo/MiMo-Code/releases?per_page=12)实际返回四条，09-22/23 后接 10-26，没有可跟进的 09-28 release，不能代替无时标模型技术卡。Z.ai 研究首页首组出现 08-26→08-14→06-16，保距窗较早的原 release 索引停点；DeepSeek、Kimi、ERNIE沿用原档跨过本窗的正向有序边界或更老停止点，不推全组织零变更。

## arXiv 有界题摘、排除与复核样本

实际读取 [Catchup](https://arxiv.org/catchup?subject=cs.CL&date=2026-09-28) 的 12 类 `?subject=cs.<分类>&date=2026-09-28` 单页，三 section 均显示 showing X of X；分类与原始计数见[初始发现](DISCOVERY_20261121.md)。查漏是 New、Cross、Replacement 中涉及模型架构/后训练、KV/prefix/推理与并行、检索/记忆/工具和多 Agent、视觉生成/World Models/VLA 的标题切片。主题入口含 KV/prefix cache、speculative、MoE、LLM inference/serving/train、world model、VLA、agent memory/harness/workflow/tool、distillation、reward、long context、GPU kernel/collective、safety/revision 等同义表达。对日期和已纳选事件按 ID 点对点去重，不把全部分类转为全文或逐项关闭队列。旧滚动日报以 Tue29 另一批为主，不能替代本次的 Mon28；邻日报只定点核对同源事件和原证据是否已处置。

拟入选 v1 均在下表所列分类 **New**；DataCite 登记方均为 `arxiv.content`、状态 `findable`。按 [arXiv 公告、发号规则](https://info.arxiv.org/help/availability.html#announcement-schedule)，对应 Friday 提交批次最早周日 20:00 ET（北京时间周一 08:00），下列 registration 为公告最晚界，均落 09-28；直接 New 为公告日期证据。表记录登记，不把登记当真实首发秒。无具体更早全文线索的不遍历所有潜在发布渠道。

| arXiv 家族 | New | DataCite registered（2026-09-28 UTC） |
| --- | --- | --- |
| [StarWM 2609.30667](https://api.datacite.org/dois/10.48550/arXiv.2609.30667) | CV | 02:07:06.000Z |
| [KV Memory Wall 2609.30854](https://api.datacite.org/dois/10.48550/arXiv.2609.30854) | DC | 02:11:48.000Z |
| [MemProbe 2609.30558](https://api.datacite.org/dois/10.48550/arXiv.2609.30558) | CL | 02:04:22.000Z |
| [HybridInfer 2609.30270](https://api.datacite.org/dois/10.48550/arXiv.2609.30270) | LG | 01:57:45.000Z |
| [TalkMesh 2609.30578](https://api.datacite.org/dois/10.48550/arXiv.2609.30578) | LG | 02:04:52.000Z |
| [RWTD 2609.30840](https://api.datacite.org/dois/10.48550/arXiv.2609.30840) | LG | 02:11:27.000Z |
| [LW2S 2609.30734](https://api.datacite.org/dois/10.48550/arXiv.2609.30734) | AI | 02:08:47.000Z |
| [SPSD 2609.30936](https://api.datacite.org/dois/10.48550/arXiv.2609.30936) | AI | 02:13:52.000Z |
| [Hierarchical VLA 2609.30833](https://api.datacite.org/dois/10.48550/arXiv.2609.30833) | RO | 02:11:16.000Z |
| [VLaRL 2609.30868](https://api.datacite.org/dois/10.48550/arXiv.2609.30868) | RO | 02:12:09.000Z |
| [Causeway 2609.30913](https://api.datacite.org/dois/10.48550/arXiv.2609.30913) | RO | 02:13:17.000Z |
| [AgentWorld 2609.31590](https://api.datacite.org/dois/10.48550/arXiv.2609.31590) | MA | 02:29:09.000Z |
| [Prompt Format and Distillation Safety 2609.30802](https://api.datacite.org/dois/10.48550/arXiv.2609.30802) | CL | 02:10:30.000Z |

明确排除的代表性完整题摘或必要原文：

- [2609.31162v1](https://arxiv.org/abs/2609.31162v1) 是多模态协变量的两阶段时序预测，冻结 predictor 再解码，21 数据集不支持 action、闭环控制或大模型机制；[2609.30711v1](https://arxiv.org/abs/2609.30711v1) 是 MovieLens/KuaiSim 的 utility-constrained slate 推荐，不因相似术语升级为通用 Agent 接口；[2609.31313v1](https://arxiv.org/abs/2609.31313v1) 在已有 VLA 视觉 embedding 接预测模型和短期规划，关键 action-relevance 仍是概念假设，和相邻日报的独立关闭结论一致。
- [2609.31159v1](https://arxiv.org/abs/2609.31159v1) 的蒸馏服务 smart-building 预测，未建立此项目的基础模型机制；[2609.30988v1](https://arxiv.org/abs/2609.30988v1) 的异构蒸馏在六种 SR backbone 上改变感知/保真，局限于有配对重建的超分，无证据改变通用视觉生成范式；[2609.30698v1](https://arxiv.org/html/2609.30698v1) 定点补读 Tool-Execution Cache：固定参数、无状态工具键是 sample/name，miss 转在线；报告的是命中及领域准确率，而非 live-vs-replay 匹配轨迹或端到端训练成本对照。这个已知固定输入复用只使任务局部工具组合省掉部分调用，不采纳为新的 Agent 回放合同。
- [2609.31603v1](https://arxiv.org/abs/2609.31603v1) 不采用改变或操控拒绝结果的实现；防御性约束只保留“拒绝审计应考虑上下文影响”，不把未复现的干预当安全机制。部分宽列表命中（心理治疗、金融模拟、交通信号、超高分遥感、MRI、普通边缘视觉等）题名已表明是领域应用，无需打开无关全文。
- 撤回 [2608.04408](https://arxiv.org/abs/2608.04408) v2/v3、[2605.25375v2](https://arxiv.org/abs/2605.25375v2)：09-28 公告中旧版本处置与现行撤回标记分开；前者 v2 09-25 提交、现行 v3 明写 false information，后者 v2 特指方法/实验需调整。已受影响的原采用另见[撤回回执](WITHDRAWAL_20261121.md)。同批 [2505.09738](https://arxiv.org/abs/2505.09738) 与 [2506.22497](https://arxiv.org/abs/2506.22497) 的撤回不打开风险正文，本次不纳入、不评分；独立复核定点检查无活动采用。

## 重要修订信号

取官方 Replacement 当日报出且对应提交史的精确版本，不用现在 latest 代替。老版只为区分某个实质信号而比较摘要、贡献段及对应实验标题，不逐字比全版本。

- [ETA v2](https://arxiv.org/html/2609.20888v2#A12) 新增 App. L、Table 20，§4.8 区分单步 kernel 与全模型 step；批 64、float16、22 层 1.45B、H100 SXM 80GB，256K 在 16% union 下作者给出 2.15×，64K/51.2% union 仅 1.03×，另有 prefill indexing 与训练 step +27.4% 成本。观察到分项和相加的 step accounting，未证请求级 TTFT＋TPOT、线上并发或各质量条件同一；不将正文泛称 “up to 512K” 读成该测点在 512K。v1 原 [09-21](../../21/README.md) 在 `MODEL-SELF-ATTENTION` Ch14 已保 tail bound、GQA union 与执行边界，修订是局部代价证据，不改既有注意力机制或重复评分。
- [SimpleMemVLA v2](https://arxiv.org/html/2609.05533v2#S4.SS3) 相比 v1 新 §4.3/App. B 的实机证据；Piper 双臂头视历史、腕视当前，真机示教微调，盖积木 35/60、复位 28/40，两任务共 10 种条件，无配对实机其它 memory 路，不能把误抓后的识别当动作完成、把视频分支证成比 learned memory 稳健。保留有限真机可行性和原有成本/质量边界，不书写普遍替代；修订事件不重复评分。
- [HaM-World v2](https://arxiv.org/html/2605.05951v2#A3) 新 App. C 明确反侧，在同 100k checkpoint 扫 planner horizon；与 TD-MPC2 相比 k=20 四任务中没有仍保持低 rollout error，延长规划也会出现回报退步和更长时延。固定状态/历史与同 64 候选的 600 个诊断中扩大比较了排序与首动作收益，代价约三倍 planning latency；短期预测和对真实观测重锚的闭环不能混同长开环。原 [05-08](../../../05/08/README.md) 家族的 Soft-Hamiltonian 结构不重列分数；Ch25 原有 Imagined rollout 已保长度、误差传播和重锚边界。
- [Scepsy v2](https://arxiv.org/html/2604.15186v2#S7.SS5) 新 §5.2/§7.5 和 Fig. 9、11–12 是对同核心分配代理的在线边界验证；原 [04-18](../../../04/18/README.md) v1 结论不因 v2 或后续 v3 重评分。单工作流切换与联合流都要计检测、实际重部署到位和共驻时延；只报告 30 秒分桶均值和具体重启成本。Ch56 现有统计管线/运行时状态分责及 Vertumnus 的有效容量、drain 与接流已有相同决策边界，局部数字不再写进书。
- [VLANeXt v5](https://arxiv.org/html/2602.18532v5) 相对 v4 新 §V/VI 的规模、LAM、JEPA、WAM 与配对组件对照；具体读 Table V–VIII 及真机 Table IV 人口边界。老核心方案支持域扩大但不是模型/动作/预算全因子；不写“最佳 VLA”。[Holo-World v4](https://arxiv.org/html/2606.20083v4#A1.SS4) 新 nuScenes 数据经同格式补入训练，只有部分成功的定性画面且细节可变；没有匹配未补数据基线或可改变控制结论的试验，停在必要原文，不列重要修订候选。
- Replacement 对位来自官方当日分组与精确提交史：ETA v2 09-25 06:02:20Z、SimpleMemVLA v2 02:16:43Z、HaM-World v2 13:58:19Z、Scepsy v2 08:33:19Z、VLANeXt v5 04:02:28Z。各为提交时刻，不是公开时刻；公开日期按同一批次，仅取日级。Scepsy v3、VLANeXt v6 晚于本窗，不替换本次版本。
- [UniPrefill](https://arxiv.org/abs/2605.06221v2)、[Weave](https://arxiv.org/abs/2609.21483v3)、[CaC](https://arxiv.org/abs/2605.11723v3)、[Hide-and-Seek](https://arxiv.org/abs/2605.30834v2)、[Cloak](https://arxiv.org/abs/2606.22836v2)、[AD-WM](https://arxiv.org/abs/2609.30264v2)、[Conservation/Factoring](https://arxiv.org/abs/2609.19674v2) 所见精确题摘的既有中心命题未变，无独立纠错/撤回信号；Weave 和 Conservation/Factoring 对应方法 headings 仍同。 [NAC](https://arxiv.org/abs/2606.21372v2) 题摘措辞整理，kinematic loss 与 codec 取舍未变。[Aim Short](https://arxiv.org/abs/2609.30036v2) 明确对照称谓小改，v2 仍是固定 predictive world model 与目标 cost 的有限比较，后续 v3–v4 不倒填。这里不是逐字相同或所有未读附件无变更的声明。
