# Daily Research — 2026-10-06

**规范：** V3
**窗口：** 2026-10-05T09:00:00+08:00 ～ 2026-10-06T09:00:00+08:00
**窗口说明：** 用户 2026-11-21 恢复既有日报增量补查；新增材料按下列北京自然日处理。原窗口、既有候选日期、评分、URL 和有效证据不改。
**补充窗口：** 2026-10-05 ～ 2026-10-05
**冻结候选日期：** [补查前原档](../_sources/daily-20261006/baseline-before-supplement-20261122.md)
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-11-22T01:06:07+08:00

## 1. 结论

本窗值得保留的是两项可观测判断的边界：RL ratio接近一不证明rollout/replay条件相同；sleep成功不证明物理HBM已交还。UniRL三项main合入纠错给出具体反侧，已在Ch33和Ch36各融入一段。Qwen Code0.25则交付带Linux身份与目录前提的默认恢复配置，并修正Host native拒绝与permission/upstream判定顺序；默认启用不等于重启恢复保证。

自然日补查新增 9 个家族：OpenAI textGrain 和 8 篇 arXiv v1。textGrain 的关键区分不是“有没有隐藏标记”，而是随机密钥平均后的 token 边际不变，固定密钥下的抽样多样性仍可能受损；这段预算与检测分责已写入 Ch72。标准审阅中，六篇后训练研究分别回答教师如何分配、何处监督、何时转入 RL；另两篇分别用同状态反事实定位世界模型的观测瓶颈，以及在低秩 beacon 缓存中分离位置编码与解码物化。采用的是受限机制及对照，不是通用性能预测。

合并后共 11 个唯一家族；3 个完成受影响部分深入审阅，另外 8 个标准完成。原两家族的处置保留；新增仅 textGrain 整合，另外 8 个仅报告。Qwen 的早间夜版无独有运行合约，不重复计入。旧 09:00 窗的具体公告 cutoff，和三个既有动态目录/日期限制仍单列；不把有界主题补查写成无遗漏。未运行代码或复现实验。

## 2. 来源覆盖

主题范围：foundation/language model、训练/后训练与推理运行时、多模态/World Model/VLA、kernel/compiler、RAG/memory和Agent工具/协作；AI for Science暂缓。完整有限停点与实际阅读角色见[本日来源记录](../_sources/daily-20261006/V3_SOURCE_STOPPOINTS.md)。这里的“已检查”仅指下列切片，不声称全机构/全年覆盖。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | 原 [Research Index](https://openai.com/research/)前8至Sep3；自然日补扫 [官方 RSS](https://openai.com/news/rss.xml) 2 个日期命中，完整核心判为 1 个技术事件、1 个广告产品排除 | 已检查 | 有限入口，不扫旧全文 |
| SRC-ANTHROPIC | [Publications](https://www.anthropic.com/research)前10，最新Oct1→Sep4；root实际读取，有限目录无窗内条目，science不扩 | 已检查 | 无；未扫旧全文 |
| SRC-GOOGLE-AI | DeepMind publications第1页/265总项，Sep16→Nov2025；Google pubs15项按年份且含2027不能授本窗；另[Blog](https://research.google/blog/)第1/135页12条Oct5→Aug31，CAPS完整core排除。自然日补核 [DeepMind RSS](https://deepmind.google/blog/rss.xml)、[Google Research RSS](https://research.google/blog/rss/) 各 100 条，无 10-05 北京日期命中 | 已检查 | Google年份目录和有限 RSS 不支持全站零或全覆盖 |
| SRC-META-AI | Research空正文后原[Publications](https://ai.meta.com/results/?content_types%5B0%5D=publication&q=)第1页首12 Oct2→Jul17，随后混旧；有限目录无窗内条目，停止Next，不追旧科学全文 | 已检查 | 后部非严格时间排序，未授全站覆盖 |
| SRC-QWEN | 旧站跳[Research](https://qwen.ai/research)空CSR；org首10/59更新切片恢复qwen-code0.25与D2K init。自然日 GitHub 精确 tag/共同祖先对照核夜版，独有提交仅改清单版本，已入选 stable 家族不重复计 | 受阻 | Research动态目录不能恢复；不由repo更新证明完整研究覆盖 |
| SRC-DEEPSEEK | [主页](https://www.deepseek.com/)最新V4.1Flash→原[事件](https://www.deepseek.com/news/deepseek-v4-1-flash/)Sep10，展示不是本窗发布 | 已检查 | 无；停止该原事件 |
| SRC-MOONSHOT | [Blog](https://platform.kimi.com/blog)26条最新Nov2025；org首10/42 Oct2→Aug3；补查 [Kimi Code 官方包](https://registry.npmjs.org/@moonshot-ai%2Fkimi-code)无本自然日登记命中 | 已检查 | npm 结果不代表所有仓库或 blog 事件 |
| SRC-TENCENT-HUNYUAN | Research skeleton/IAB超时后原JS公开API publicList，page1/size10/renderType0，total9/list9，最新publicAt Sep23→Feb3；org首10/83→UniRL窗内8 main合入，确定1家族 | 已检查 | 浏览器失败已由原public API恢复，不保留过期受阻 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research)首15 Aug26→Dec2025；org10/53 Oct2→Aug5；release-notes18项最新Aug26，有限切片无窗内信号 | 已检查 | 无；不扫旧全文 |
| SRC-BYTEDANCE-SEED | Research首页Blog5/Paper10，置顶SeedRealtime原Aug5；publicpapers newest第一页1–20/242、1/13页Aug18→May14，有限切片无窗内信号 | 已检查 | 无；不扩暂缓science |
| SRC-BAIDU-ERNIE | [Blog](https://ernie.baidu.com/blog/zh/)第1/2页10项May9→Nov2025，有限目录无窗内信号 | 已检查 | 无；停止旧边界 |
| SRC-XIAOMI-MIMO | Homepage Paper8 Jun29→May2025、Blog15标题；前6主题信号定点原页tool repetition Sep27、V2.6 Sep22、Code Jun10、Inference May30均窗外，science#3排除；org10/18最新Oct3 | 受阻 | UltraSpeed原公开时间及未授日期目录范围保留；不把其余标题升级必审队列 |
| SRC-MINIMAX | EN Blog12 Aug13→Oct2025；中文动态壳；Agent docs llms明确入口恢复techblog.md唯一May13 AgentTeam；Code releases首5最新Oct2→Sep29，英文/Agent有限切片无窗内信号 | 受阻 | 中文目录不能恢复，不称中英完全等价 |
| SRC-ARXIV | 原窗止于 12 类 Monday5 目录及 2 个实际题摘；自然日按[12类官方 Catchup 分组](../_sources/daily-20261006/DISCOVERY_20261121.md)有界补查，10 个具名 New 完整题摘中 8 个入选；LG Replacement 三条官方撤回只留源侧依据。[实际停止点](../_sources/daily-20261006/SUPPLEMENT_20261122.md#日期初筛与停止位置) | 已检查 | 已检查指 10-05 补充主题切片。旧窗的 Tue6 早期公开截止仍有缺口；其余宽目录不是已审全文，不声称全分类召回 |

没有每周源扫描，也没有另触发按需固定来源组。候选所需官方PR/精确artifact是Qwen/Hunyuan入口的定点证据，不把整GitHub变为表外日级全扫。

## 3. 候选与判断

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [UniRL main纠错家族](https://github.com/Tencent-Hunyuan/UniRL/pull/547) | 2026-10-05T03:05:03Z | #547/#528/#403合入事件，训练诊断/API成功可能掩盖错conditioning与wake峰→具体实现反侧/recipe归因纠正→独立验证布局与相位资源；2+2+2=6 | 深入完成 | 整合：`TRAIN-GRPO` [Ch33](../../../../books/part-04-training-system/33-grpo.md#版本窗口与-draft-复用仍须保护-trajectory-identity)，`TRAIN-DISTRIBUTED-TRAINING` [Ch36](../../../../books/part-04-training-system/36-distributed-training.md#training-memory-contract-必须覆盖组合峰值)；其余版本事实仅报告 |
| [Qwen Code v0.25.0](https://github.com/QwenLM/qwen-code/releases/tag/v0.25.0) | 2026-10-05T09:44:40Z | 正式交付Linux受限默认恢复与native-only早拒/最终参数upstream检查→默认/平台适用与授权次序不能由UI成功推定；2+2+2=6 | 深入完成 | 仅报告：具体发布配置、局部实现回归，不改变既有长期职责，不授Linux物理重启保证 |
| [textGrain：熵校准文本水印技术报告](https://cdn.openai.com/pdf/e9508624-d767-41b6-a26d-e34ca798ada6/textgrain-entropy-calibrated-watermarking-for-language-model-text.pdf) | 2026-10-05 | 随机密钥平均不变仍会改变固定密钥采样 → 固定边际下按平均条件熵损失限制耦合 → 分开验部署多样性与检测；2+2+2=6 | 深入完成 | 整合：`PLATFORM-SECURITY`，[Ch72 检测单位与生成分布](../../../../books/part-06-ai-infrastructure/72-security.md#检测单位与生成分布必须对应) |
| [Slow-Fast Multi-Teacher On-Policy Distillation](https://arxiv.org/html/2610.02324v1) | 2026-10-05 | 固定初始参考可能限制新域 → 用 EMA 慢参考只校正逆向分量 → 保留部分专家信号；2+1+2=5 | 标准完成 | 仅报告：局部多模态蒸馏对照 |
| [Lexicographic Multi-Objective On-Policy Distillation](https://arxiv.org/html/2610.02359v1) | 2026-10-05 | 标量权重可用简洁交换正确性 → 按优先级路由并局部投影冲突 → 高低目标分开验收；2+1+2=5 | 标准完成 | 仅报告：受限数学任务和触发条件 |
| [Latent Multi-Teacher On-Policy Distillation](https://arxiv.org/html/2610.02381v1) | 2026-10-05 | 域路由不等于更新隔离 → 后层监督按教师衰减，域交错有坍塌反侧 → 分开选择隐层映射和批次人口；2+1+2=5 | 标准完成 | 仅报告：局部同族/跨族对照，不推到普遍混域训练 |
| [Learning from Evolving Errors（Air-OPD）](https://arxiv.org/html/2610.02700v1) | 2026-10-05 | 完整参考不直接解释最新失败 → 按重试状态刷新指导和监督区间 → 分离失败筛选与局部监督；2+1+2=5 | 标准完成 | 仅报告：受限验证器与修复预算 |
| [OPD Before RL（RP-OPD）](https://arxiv.org/html/2610.02781v1) | 2026-10-05 | rubric 原只在终局出奖 → 先作为教师专见逐 token 信号、再作 RL 奖励 → 同阶段一分数不代表相同后续学习性；2+2+2=6 | 标准完成 | 仅报告：领域对照限定在训练机制，不采用领域效果 |
| [Counterfactual Action Evaluation（JEPA）](https://arxiv.org/html/2610.02860v1) | 2026-10-05 | 低预测误差不定位失败 → 同状态分叉分辨物理、观测和动作响应瓶颈 → 不用 latent 均值批准规划；2+2+2=6 | 标准完成 | 仅报告：受限仿真诊断，非实机证据 |
| [SlimKV](https://arxiv.org/html/2610.02953v1) | 2026-10-05 | 压小 KV 后位置旋转仍可能要求重建 → 仅对训练 beacon Key 去显式 RoPE，重排上投影 → 分开验证 raw/压缩态与解码费用；2+2+2=6 | 标准完成 | 仅报告：依赖训练与缓存布局，不视为部署速度保证 |
| [Learning from Repaired Reasoning（RC-OPD）](https://arxiv.org/html/2610.03515v1) | 2026-10-05 | 统一参考可能干扰本来有效的前缀 → 用修补后续写决定局部或回退监督 → 分开验证修复和蒸馏收益；2+1+2=5 | 标准完成 | 仅报告：有限参考、诊断与终答条件 |

## 4. 证据与知识整合

原两家族证据沿用原窗：UniRL #547 merged_at=2026-10-05T03:05:03Z、#528=2026-10-05T03:34:23Z、#403=2026-10-05T09:09:20Z；表内以该家族首个采用事件代表，不称首次bug发现。Qwen release published_at=2026-10-05T09:44:40Z、#13406 merged_at=2026-10-05T07:26:00Z；#13211Oct3仅窗外背景。必要三core/辅助与两exacttag core完成，未审整库或所有release条目。

### [UniRL main纠错家族](https://github.com/Tencent-Hunyuan/UniRL/pull/547)

实际版本与必要位置见[候选证据](../_sources/daily-20261006/V3_CANDIDATE_EVIDENCE.md#c01--sf-2026-unirl-20261005)。#547 exact0a82feb只改BAGEL pipeline三个取prompt helper；先前unwrap后仍查batch字段，导致source_image=None、rollout走另一套图像prefill，trainer replay不同。作者BAGEL7BMoT/LoRA/16×8/512×512、rollout/trainer8×H20、reward另一节点受限对照中，KV长度5938/2263不等但ratio仍≈1；replay old logprob还只是trainer自比。因此采用的是诊断不充分反侧，不把conditioning同时改变后的时延/reward差写成可比净收益。

#528 exact54cc7b6的config validation与engine/trainer证明：Noop saver可以成功返回却不释放HBM；启用saver/CPU backup仍要核wake-before-training-offload组合峰，并支付host副本与搬运成本。Qwen3-4B fp32/2H20有限运行只支持该phase边界，不能得到通用memory fraction。Overflow在组advantage计算后可选删除梯度、保留baseline，改变estimator而非无偏等价；字符clip也不代token预算，均仅报告。

#403最终94e8f26 recipe实际master_dtype fp32、cast_forward_inputs false、ImageBind mode all。旧两seed45rollout的+0.00234/step来自未设master/cast且modeaudio_video的旧配置；最终header明确不是当前配置。Canvas、group、SDE、lr、更新数同时变化及objective/eta共线，使旧斜率、plateau与quality归因不成立；embedding alignment上涨不认证视频artifact质量。这里只纠正公开recipe事实，不授新配置效果。#542 GenEval显式detector路径/GenEval2 fallback与local缺list得0是部署辅助边界，不重复计家族或扩长期owner。

现有Ch33已有policy/group/view身份与概率proxy边界，新增的具体反侧是“同版本/mean ratio≈1仍可错多模态conditioning/KV”；实际写入正文L1382及末注。Ch36已有overlap residency/组合峰和backend状态，新增“sleep API≠物理释放与wake-before-offload”正文L1779及末注。root写前实际对读原源、owner与邻章，授权这两窄处；写后实际正文/完整邻接/末注POST通过，不归因其他既有Books修改。

### [Qwen Code v0.25.0](https://github.com/QwenLM/qwen-code/releases/tag/v0.25.0)

精确tag指向6788c035；[application.yml](https://github.com/QwenLM/qwen-code/blob/6788c035698a0ada471c958d1e789e96c6cddd9b/packages/sdk-java/managed-agent-server/src/main/resources/application.yml)79–115中broker enabled=false，durable local-process与trusted local-reboot recovery=true，operator/verified-workspace=false。这是启用broker后的默认，且原#13211要求Linux machine-id/boot-id与owner UID/0700/非symlink、非workspace内state目录；不满足则startup fail，static provisioner需关闭trusted recovery。LOST-on-reboot问题和精确head物理重启欠验仍是反侧，portable合成身份/Mac测试不代物理reboot；release“No known breaking changes”不能抹除这些启动/迁移条件。

#13406原before/after与[stable Session.ts](https://github.com/QwenLM/qwen-code/blob/6788c035698a0ada471c958d1e789e96c6cddd9b/packages/cli/src/acp-integration/session/Session.ts)14045/15167附近实际实现：native-only confinement早拒在permission前、不调用upstream；允许路径经hooks后，upstream只对最终invocation.params检查一次。原baseline并未泄漏outside文件，修正的是无意义permission RPC先发生的顺序；controlled-provider macOS tests不证明Linux/Windows/真实模型或完整生产安全。仅采用此实现边界，不审整release的普通fix。

Ch84 Primitive Effect/Resume/current-head与Ch72实际effect独立授权仍承担一般责任；本次不把它们改写为Qwen专属框架列表或Linux恢复保证，Books仅报告。昨日13064/13069的旧公开事件只定点复用去重；D2K init同家族artifact不制造新候选。完整细节与精确停止位置见[证据记录](../_sources/daily-20261006/V3_CANDIDATE_EVIDENCE.md#c02--sf-2026-qwen-code-025)。

补查的夜版 0.24.7-nightly.20261004.9915c7ff8f 于北京时间 10-05 06:14 公开。[头部比较与唯一提交](../_sources/daily-20261006/SUPPLEMENT_20261122.md#qwen-code夜版仅验证未覆盖合约)显示夜版相对共同祖先只有 package/extension manifest 版本变化。夜版介绍中的共享机制属于稳定版历史基线，没有未覆盖的夜版独有运行合约，不新增评分。

### [textGrain：熵校准文本水印技术报告](https://cdn.openai.com/pdf/e9508624-d767-41b6-a26d-e34ca798ada6/textgrain-entropy-calibrated-watermarking-for-language-model-text.pdf)

[同日发布页](https://openai.com/index/eu-text-provenance/)与技术报告计一个家族。固定前缀、指定边际保持时，用相对独立耦合的 KL 计量为信号拿走的平均抽样熵；词表分块减优化维度且保块内相对概率。这个预算不能证明每个固定密钥或整条序列都无损。检测按各不同上下文首次计分；去重不等于生成端满足逐步条件均匀。理论 null 依赖独立条件，公开英语实验显示检出随长度、文体和后续编辑变化；Astra 对照也未验证固定密钥的重复多样性或部署全费用。该差异已写入 [Ch72](../../../../books/part-06-ai-infrastructure/72-security.md#检测单位与生成分布必须对应)，一段正文、一条来源注，经写前和写后独立复核。水印阳性只提供有限来源线索，阴性不证明是人写的；不是所有权、真实性或安全性保证。

### [Slow-Fast Multi-Teacher On-Policy Distillation](https://arxiv.org/html/2610.02324v1)

§2–3 在 log-prob 空间用 EMA 慢参考，只校正教师的逆向分量，并仍保留原 MOPD 批次监督。配对模型与预算中局部减少能力损失，但原 instruct 通用分可仍更高；弱冲突设置净收益也较少，不能当梯度或无遗忘保证。[精确证据](../_sources/daily-20261006/SUPPLEMENT_20261122.md#261002324--只在教师更新方向逆向时校正)。

### [Lexicographic Multi-Objective On-Policy Distillation](https://arxiv.org/html/2610.02359v1)

§3–6 按首个不过门槛的目标选教师，再用更高优先级教师对局部更新作约束。四教师对照中投影确实触发并提升首要目标保留，后位目标付出代价；二教师的投影近乎未触发。专有数学负载不证明全局最优或普遍平衡。[精确证据](../_sources/daily-20261006/SUPPLEMENT_20261122.md#261002359--分开教师分配和优先级投影)。

### [Latent Multi-Teacher On-Policy Distillation](https://arxiv.org/html/2610.02381v1)

§3–5 在同一学生响应上选单域教师，同时监督 token 与挑选的后层表征；跨族需额外映射。只改变 batch 内域组织，就能让一个有限的同族全层仅表征对照出现坍塌；不等全部混域更新不安定，也不等稀疏 hidden state 可直接换成完整峰值显存结论。[精确证据](../_sources/daily-20261006/SUPPLEMENT_20261122.md#261002381--隐层路由不只决定教师还决定更新人口)。

### [Learning from Evolving Errors（Air-OPD）](https://arxiv.org/html/2610.02700v1)

§4–7 用当前失败响应重定位老师有新指导、学生尚无新指导的监督区间；它与下一次重试时学生能见指导是不同阶段。失败-only、全响应、仅首错块的对照限制了收益归因；单轮已有效，追加轮次并非无限增益。[精确证据](../_sources/daily-20261006/SUPPLEMENT_20261122.md#261002700--在重试链上重新定位蒸馏区间)。

### [OPD Before RL（RP-OPD）](https://arxiv.org/html/2610.02781v1)

§3–6 比较相同阶段二 RL 配置下 direct RL、SFT warm start 和 rubric-privileged OPD warm start。所测任务上阶段一评分相近不保证后续可学习性；训练所用 judge 和独立重评不同，小模型独立切片优势较有限。该结果只用于解释通用信号切换，不采用医疗或科学领域能力结论。[精确证据](../_sources/daily-20261006/SUPPLEMENT_20261122.md#261002781--rubric-先导监督后进入奖励)。

### [Counterfactual Action Evaluation（JEPA）](https://arxiv.org/html/2610.02860v1)

§3–6 的同状态干预显示物理差异可在栅格消失，在可见子集仍可出现动作路径低响应；两者不能互相替代。误差、latent 谱与预测方向是不同指标，没有下游规划或实机验证。作者较早公开的是配套复制包，并非完整正文。[精确证据](../_sources/daily-20261006/SUPPLEMENT_20261122.md#261002860--操作改变是否活过观测链)。

### [SlimKV](https://arxiv.org/html/2610.02953v1)

§3–5 只对训练的 beacon Key 去显式 RoPE，以调换上投影和 attention 次序；所有 Query 和 raw Key 仍带 RoPE。单 A100、BF16、batch 1 的 per-token decode 对照中长窗 full KV 用合成张量避开 prefill OOM，因此不能把 decode 局部数据读成真实 128K 全请求速度；训练/推理旋转对照也表明不能换成推理时简单关 RoPE。[精确证据](../_sources/daily-20261006/SUPPLEMENT_20261122.md#261002953--去掉-beacon-key-的显式位置旋转才可换计算次序)。

### [Learning from Repaired Reasoning（RC-OPD）](https://arxiv.org/html/2610.03515v1)

§5–6 不是给整次重试一份同样参考，而是修补中间阶段并检验冻结学生能否继续，之后才区分有效前缀、错步和回退路线。局部检查次数提高冻结模型的恢复率，不单调提高最终训练结果；诊断正确、答对与步骤全对仍分开。[精确证据](../_sources/daily-20261006/SUPPLEMENT_20261122.md#261003515--用修补后继续推理决定本地或回退监督)。

## 5. 缺口与下一步

有界增量研究、已授权书稿变更和补查终审均已完成；无可执行待办。下列旧窗或入口为本窗终态保留项，不用于正面证据、Books 或无遗漏断言，定点重开条件如下：

- arXiv 原 09:00 窗的 Tue6 公开时刻：当时的目录/RSS 仍 Monday5，提交 API 首次观察晚于旧截止 01:00Z。现在已见 04721 在 10-06 官方 cs.CV New，且由 [10-07 日报](../07/README.md)按北京日期处理；该材料的可能公开区间仍跨旧截止，不更改原窗资格，也不计入 10-05 补充窗。若以后需重开原非自然日范围，须有当时公告快照或确切公开上界；不处理 230 条提交宽线索。04740 药物工作流已作范围排除，日期不影响处置。
- [Qwen Research](https://qwen.ai/research)与[MiniMax中文Blog](https://www.minimaxi.com/blog)动态目录：当前原始正文只是shell，官方repo/release替代仅覆盖实际事件，不证明目录完整。恢复需可读原目录/公开事件feed带日期，定点补本窗，不泛扫历史。
- [MiMo](https://mimo.xiaomi.com/)Blog #5 UltraSpeed原公开时间与未授日期目录范围：前6主题信号已按实际原页处理四项窗外/一项science排除，#5缺公开日期；接受原事件页或官方日期登记，只恢复该信号与受影响切片，后9标题不是已审队列。

混元已存来源证据仅历史复用，本轮未复访、未换入口。MiniMax Agent techblog.md 及 MiMo Code/Inference/V2.6 的已恢复原结果仍保留，不重开。窗外同家族配套材料仅注日期与角色，不扩大审阅或另启动日报。

## 6. 复核

复核者：root（增量非作者）。

结论：通过

独立核对新增九项的精确原件、New/日历日期定位、评分和限界。核八篇 v1 关键段：EMA 校正、优先投影、混域反侧、重试监督与续写修补的不同作用、rubric 的两阶段身份、反事实观测瓶颈以及 SlimKV 的 synthetic full KV 对照。独读 textGrain 原 PDF 的指定边际和概率结论，核第72章实际正文、整段邻接和末注，保固定密钥与检测校准反侧、无生产保证。对广告、领域论文、共享祖先的夜版和撤回信号按实际停止记录做复核；未展开宽目录、外部受限入口或旧窗队列。OSF 窗外 artifact 与论文正文的范围区别已在源侧记清，不用登记字段独立证明首发。原两条完整候选行与旧窗由冻结档保留，原证据不重审。V3 与目标链接及限定差异检查通过，机械结果不替代以上语义验收。

原窗独立复核及完成证据见[原档 §6](../_sources/daily-20261006/baseline-before-supplement-20261122.md#6-复核)；其既有整合不计入本次改动。
