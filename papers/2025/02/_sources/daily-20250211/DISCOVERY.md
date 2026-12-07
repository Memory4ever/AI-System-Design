# 2025-02-11 Daily 原始发现记录

历史目标窗：北京时间 2025-02-10 自然日。执行日期 2026-12-02 CST；不使用历史 Weekly 反推。作者停止点为下列实际范围，报告整日验收由非作者在正文 §6 签署。

## arXiv 官方原榜

- 原件：[官方 CS 列表 Mon 10 Feb 快照](https://web.archive.org/web/20250210163135id_/http://arxiv.org/list/cs/recent?show=2000&skip=0)，原字节 SHA-256 `3d3a22a9157895b43d8584058ec45eab122a8b3c435507c01798c40f0e0d7cd6`。仅用 `Mon, 10 Feb 2025 (showing 481 of 481 entries)` 至下一个 `Fri, 7 Feb 2025` 标题之前的 New/Cross；不查邻窗条目。纽约当时为 EST，这个星期一榜的常规公告是纽约周日 20:00，换算北京时间周一 09:00；[适用的 2025-01-06 版官方公告规则](https://github.com/arXiv/arxiv-docs/blob/46793211923f3e84140efe04524a250a93b2577b/source/help/availability.md)。这是当窗 arXiv 公开日证据，不等于同核心全球首公开；有早稿信号就定点回查。
- 先按 cs.CL/LG/DC/AI、cs.CV/RO/AR/PL/OS/PF、cs.IR/MA 限定范围，交叉分类按 arXiv ID 归并。检索标题及同义词锚点：模型/训练（foundation、transformer、pre/posttrain、distill、fine-tune、alignment、quantization）、推理（KV/cache、speculative、latency、kernel、runtime、GPU、communication、scheduling）、多模态（视觉 tokenization、vision-language/action、video/image diffusion/flow、world model、embodied）、Agent（retrieval、agent、reasoning、benchmark），包括首段与系统、视觉、多 Agent 的标题抽查。匹配噪声只用于分流；需要贡献判定的材料读取完整题摘，强相关新命名作补检；481 是总榜 New/Cross 大小而不是完成的初筛或候选数。
- 本窗 cs.CL New 与 Replacements 暂未恢复；可见 [cs.CL/recent 最近存档](https://web.archive.org/web/20250209183007id_/https://arxiv.org/list/cs.CL/recent)早于当窗榜，[cs.CL/new 最近存档](https://web.archive.org/web/20250211184502id_/http://arxiv.org/list/cs.CL/new)晚于当窗，不能补本窗修订；`recent?show=1000` 无匹配存档，`pastweek?show=1000` 最近返回 2025-07-05 非当窗。不能把当前摘要页及作者提交日期等同更早公开。
- 独立恢复到 [cs.AI/new 同日原榜](https://web.archive.org/web/20250210134606id_/http://www.arxiv.org/list/cs.AI/new)，SHA-256 `47ad178afbf1a773108073d5b03879141a0482501ea91889e80e2920db804837`，页头 Monday, 10 February 2025，17 New、139 Cross、87 Replacements。前两组按 ID 并入 CS New/Cross，不额外加总；修订部分仅按相同主题和写明的替换版本做窄查，未声称 87 个逐项审阅。其他类别 CDX 检查同目标 UTC 段和精确路径变体无返回不等于未发布。

## 精确修订检查

| 原榜标识 | 实质差异与结论 |
| --- | --- |
| [2411.19477v2](https://arxiv.org/html/2411.19477v2) | [v1](https://arxiv.org/html/2411.19477v1) §4.3 已讨论固定 K 的可行性，v2 新给出 Theorem 2 及 league-style §§3、4.2/A.3：两个实验/假设各自限界，入选新版，不重自 v1 打分。 |
| [2502.02406v2](https://arxiv.org/html/2502.02406v2) | [v1](https://arxiv.org/html/2502.02406v1) 对照 §2/§3/Eq. 1；单行统计的核算修订影响 payload 公式，不是新的加速实测。入选纠错事件。 |
| [2502.00026v2](https://arxiv.org/html/2502.00026v2) | 对 v1/v2 的相关正文及有效机制、对照口径未发现变动；不把原稿的归属日期缺口算作新版独立贡献。 |
| [2502.03540v2](https://arxiv.org/html/2502.03540v2) | 与 [v1](https://arxiv.org/html/2502.03540v1) 比，核心生成次序、ELBO 与 remask 实验未改；摘要语言和 planner 关联引用调整，不重报同贡献。 |
| [2502.04098v2](https://arxiv.org/html/2502.04098v2) | 对 [v1](https://arxiv.org/html/2502.04098v1) 相关正文，结构化视觉编码器更新、任务设置和新旧任务权衡未实质变化，不重报。 |
| [2409.02908v4](https://arxiv.org/html/2409.02908v4) | [v3](https://arxiv.org/html/2409.02908v3) 已有 time independence、first-hitting sampler 与 Gen PPL/熵受数值精度影响的纠错；v4 §6.1/附录 J.3 新增网络/抽样双分母与 DiffSound 的低提速反侧；入选新版，不重报旧数值纠错。 |

## 首批独立准入校准

| 原榜条目 | 精确身份 | 初筛 |
| --- | --- | --- |
| #2 | [2502.05178v1](https://arxiv.org/abs/2502.05178v1) QLIP | 单视觉生产者的离散编码和对齐/重建目标可共存，但比较输出层和不同消费者，不预设等效。 |
| #8 | [2502.05172v1](https://arxiv.org/abs/2502.05172v1) Joint MoE Scaling | 稀疏激活使同参数上限/训练预算下重分配 tokens；服务预算另计 KV 与生命周期。 |
| #9 | [2502.05171v1](https://arxiv.org/abs/2502.05171v1) Latent recurrent depth | 不输出中间 token 的共享块循环为另一条 test-time compute 轴。 |
| #287 | [2502.04563v1](https://arxiv.org/abs/2502.04563v1) WaferLLM | 局部权重、状态、PE 邻接通信与网格路径改变共享内存假设下的 GPU 布局。 |
| #320 | [2502.04507v1](https://arxiv.org/abs/2502.04507v1) STA | 同 tile query 共用完整 key 块，不处理暂停基座材料或转述相应实测；独立机制另验。 |
| #352 | [2502.04420v1](https://arxiv.org/abs/2502.04420v1) KVTuner | 单一 KV 精度不能利用层/K/V 差异，离线混合选择需核质量与真实 reader。 |
| #20 | [2502.05151](https://arxiv.org/abs/2502.05151) | AI for Science 应用综述，暂缓范围；不参加贡献评分。 |
| #44 | [2502.05104](https://arxiv.org/abs/2502.05104) | 消费能耗预测是域应用，标题足以定范围；不混同训练/serving 系统能耗研究。 |
| #142 | [2502.04883](https://arxiv.org/abs/2502.04883) | Frisian ASR 特定语种与方言对照，无已知通用机制或系统故障边界，不追精确首发。 |
| #186 | [2502.04759](https://arxiv.org/abs/2502.04759) | 只记录防御性检测比较的范围，不采数据生成、攻击复现或流程。 |

主智能体独立通过此批准入校准；未声称其余条目已复核。

## 主题筛选和分层停止点

正式入选以正文 §3 的 60 家族及 §4 精确版本为准，不另复制名单。对召回项分路阅读完整题摘，随后只对进入证据的具体命题读方法、评价、必要反证或改动。以下记录包括上面主题查询带出的代表排除、题摘读后的明确排除、重复和仍须外部补证的家族，不把 481 条宽榜/87 条替换榜变成逐条审核：

| 层 | 抽检身份和处置依据 |
| --- | --- |
| 标题可定范围/暂缓 | #20 `2502.05151` AI 科学应用综述，#44 `2502.05104` 消费能源预测（不同于当窗入选的 serving 碳成本），`2502.05034` fMRI 解码，`2502.04684` 基因表型生成，`2502.04394` 医疗标签生成，`2502.04397` 医学编码：这些核心目标是领域研究/应用，未把领域效果当主线机制或打开敏感方法。 |
| 窄任务与评测边界 | #49 `2502.05092` ClockQA/CalendarQA 题摘确认改钟面、历法任务难度，对所查切片给任务测量，未分离模型表示、视觉预处理或任务推理的失效机理；#142 `2502.04883` Frisian ASR 是既有语音模型跨方言的微调/语言识别对照；`2502.04424` 情绪基准、`2502.04379` 游戏视频情感、`2502.04376` 会议代理干预时点、`2502.04355` 竞赛代码测试只作各自应用评价，不将打分器和场景标签直接晋升为通用可靠性或执行机制。 |
| 题摘关闭或仅保工程实例 | `2502.05036` nvAgent 把可视化任务分给已有 processor/planner/validator；`2502.04689` ARR 先做意图分析再检索推理，未说明新增状态/证据合同；`2502.04686` Werewolf latent exploration 受单游戏目标与回报绑定，本次不从游戏胜率外推多 Agent 系统；`2502.04506` 是呼吁多模型分工的立场文，不给新可验证执行机制；`2502.04358` 提议 work/depth 式复杂度词汇，所见题摘未给足可验证工作量模型来更改已有调度分账；`2502.04492` 既有 ensemble/RL 与 diversity reward 实例，不以任务准确率替消融或资源边界。 |
| 具体但不足以进入当前采用链 | `2502.04847` pose/reference-conditioned 人体渲染，读到了稳定身份/长视频条件，但训练数据和人物场景绑定的局部表现没有回答能否改变通用生成/控制接口；`2502.04644` 工具/图存储/检索的深研组合，文中合成问答与研究任务优惠不能单独证明图写读或可靠性机制的边际改变；`2502.04774` 用生成端筛选反馈降低被丢指令量，题摘与首稿方法只支持该数据流水线，不从更多保留样本推统一质量选择；`2502.04628` PTQ 面向 ViT 的局部量化测量，与所查 VLM/服务路径没有共同实证；`2502.04770` 神经 codec 局部量化代理未给主线 foundation codec 的独立选型证据。 |
| 类别辅助/旧公开 | `2502.04537` 是 2023 的正式译文研究，`2502.04535` 是 2024 EMNLP 摘要长度控制，当前 arXiv 榜不能作它们的首次公开；#27 Audiobox 已于 [Meta 2/7 官方论文页](https://ai.meta.com/research/publications/meta-audiobox-aesthetics-unified-automatic-quality-assessment-for-speech-music-and-sound/)与[带论文入口的作者 README](https://github.com/facebookresearch/audiobox-aesthetics/blob/2fffe9c517f095043d2be424d604da9a66bc03b8/README.md)出现相同四轴机制，不重新评分。 |
| 安全/纠错 | #186 `2502.04759`、#174 `2502.04786` 的所见应用为既有方法的防御检测比较，未采用攻击示例；#245 `2502.04643`、#403 `2502.04360` 保留原榜身份供审计，研究重点涉及规避或数据提取，不访问实现或采流程，不作正面证据。 `2502.04411` 当前官方页有后版文本重叠提示，原版合并增量归属不宜据此直接认定；本次不采用该命题，不把重叠标签写成已定责。 |
| 归属缺口/授权 | [OpenReview Hummingbird](https://openreview.net/forum?id=6kPBThI6ZJ)和 [Cached Multi-LoRA](https://openreview.net/forum?id=4iFSBgxvIO)由原始作者/会议入口定位，论坛返回验证页且 API 403；可见 PDF 不证明最早公开日。只留这两个早稿根件。PDDL [TMLR 发表版](https://openreview.net/forum?id=zVo6PfBa0K)为 2025/05 后期刊发证据，未读取不相关投稿。暂停源及具名家族不检索、不镜像，Long-VITA 仅凭传递的原榜邻接标识隔离、不判技术。 |

没有以排除数量为目标；未逐项审阅的宽榜余量、未恢复的其他 Replacements 和暂停范围均不在已核范围内。

## 机构入口与实际停止位置

- 官方目录及域名查漏只看首批结果和北京时间 2/10 可能对应的欧美 2/9–10 本地日期，不扫历年全站。使用 `Feb 10, 2025` / `2025-02-10` / `2025年2月10日` 联同模型、推理、训练、Agent、视觉生成等术语。OpenAI 读到 o3-mini 1/31、deep research 2/2、2/5、2/25 的直接日期和巴黎公告就停止，2026 同月更新不倒填。Anthropic 读初篇 Economic Index 的劳动力任务、使用类型、抽样局限；行为分类、职业映射和匿名聚合不说明模型真实完成工作、可执行性或准确性。Meta 读到 FAIR 公告与作者直接论文身份，Google 读到公开限日结果和当日巴黎讲话，当前两个目录未能复原该日历史段，也未针对暂停家族另搜。
- Qwen Blog 第 3 页首末切到 2/25，第 4 页回到 1/28，代理重定向未用于证明历史公开。Qwen2.5-VL 旧 URL 当前转向 Qwen3-VL，但 [精确 f0af2996 patch](https://github.com/QwenLM/Qwen3-VL/commit/f0af2996e843cf46aa5f778c38d6694500c2ca81.patch) 与期后 [v1 Table 5](https://arxiv.org/html/2502.13923v1) 表明交换是 VideoMME 无字幕/有字幕顺序，不是新模型或仅 HTML 排版；作者提交字段不是公开发行，未发现本窗正式公告或公开快照，见日报 §5。DeepSeek R1/V3、Kimi-k1.5、GLM-4、ERNIE 公开网页日期页只支持具名仓和给定切片，无提交不替该源原历史目录。MiniMax-01 同日 `0633f4e` 只改 README 与两个 model card 的 HF 徽章文案，代码、指向和技术不变。
- Z.ai Research 和 ERNIE Blog 最近恢复候选时间分别为 `20260628180638` 和 `20250630092452`，不能作 2 月当窗目录；无具体源项可继续。MiMo 组不采用小米其他产品，MiMo-7B 两个原工件登记 `2025-04-29T23:41:27Z` / `23:48:55Z`，GitHub 里程碑晚于当窗。Seed 只定点查有日期的 VideoWorld 与从原榜检出的 Goku/FlashVideo，不将 [论文目录](https://seed.bytedance.com/en/public_papers)当前第 1 页的 2026 记录当历史覆盖。VideoWorld 直接发布、作者仓版本、受限复现及 2/14 后续文件均在正文 §4，复用同一家族历史身份，不把续上传或官网宣称当完整训练复现。Hao Lab 只定点去重 GameArena 公告、早期论文和后维护仓；未扫描其全部 Blog，不把同一机制的演示写成独立技术论文。
