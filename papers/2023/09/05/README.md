# Daily Research — 2023-09-05

**规范：** V3
**窗口：** 2023-09-04 ～ 2023-09-04
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-16T10:18:09+08:00

## 1. 结论

北京时间 09-04 对应美东 09-03 周日晚批次；美东 09-04 周一晚的 Labor Day 延期不取消该批。[同期 arXiv recent 索引](https://web.archive.org/web/20230906223234id_/https://arxiv.org/list/cs/recent)指向 `Mon, 4 Sep 2023`；大类正文尚未恢复，另取得 `cs.AR/PL/PF/MA` 真实当日条目及 `cs.OS` 无当日分组的同期快照。单篇日期、当日公告覆盖和证据验收分开记录。

保留 13 个 arXiv 候选家族，均已完成确版证据审阅与独立核对。YaRN 的位置扩展补入 Ch13；Repilot 的上下文约束补入 Ch20，两处均已通过独立写后。OpenIns3D 的合成读口与二维语义回写三维实例判为 Ch23 已有覆盖，不重复写书。

有三组对照值得保留：proposal 的通用分数并不替语言任务决定该检测哪些对象；Repilot 的可编译率涨幅不能换算为正确补丁涨幅；简单防御在所测样本上降低风险也会拒掉正常请求或损伤任务效用。同期 `cs.PL/recent` 已确认两条 Cross，但官方 OAI 只支持具名补查，不支持整日分栏或零遗漏。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [官方 RSS](https://openai.com/news/rss.xml) 实取 1,470 项带 `pubDate`，换算北京时间；08-29～09-09 只有 08-31 教学指南、09-06 DevDay，09-04 无 | 已检查 | 限官方发行档，不外推移除的文章或作者独立首发 |
| SRC-ANTHROPIC | 实取 [09-04 Research](https://web.archive.org/web/20230904145405id_/https://www.anthropic.com/research)、[09-06 Index](https://web.archive.org/web/20230906010347id_/https://www.anthropic.com/index) 与 [历史 News 档](https://web.archive.org/web/20240117110819id_/https://www.anthropic.com/news)；研究切片最近 08-08，新闻 08-23 后到 09-07 | 已检查 | 限已恢复研究和新闻切片，不作跨渠道零命中 |
| SRC-GOOGLE-AI | [Google Research 博客 09 月档](https://research.google/blog/2023/09/)最早 09-06；[DeepMind 论文目录](https://deepmind.google/research/publications/page/9/)夹窗唯一条目是 09-04 Gibbs 自由能研究，属不纳入范围的科学应用。RLAIF v1 从 arXiv 处理 | 受阻 | Google Research Publications 年筛不生效；缺能定日的历史论文列表或当窗具名原发布 |
| SRC-META-AI | [FAIR Publications](https://ai.meta.com/results/?content_types%5B0%5D=publication&page=24)实取 09-06、09-03 夹窗；[RA-CM3 2022 根稿](https://arxiv.org/abs/2211.12561)及 [ICML 2023 正式原文](https://proceedings.mlr.press/v202/yasunaga23a.html)确认为更早同核心公开；09-27 安全文章不入窗 | 已检查 | 限当前目录日期切片及具名原件，不外推目录外发布 |
| SRC-QWEN | 发布表、Qwen-VL 正文 [v1](https://arxiv.org/pdf/2308.12966v1)、[早期模型卡历史](https://huggingface.co/Qwen/Qwen-VL-Chat/commits/main)和原仓北京时间当日 commit / 合并文件清单：[三项具名 PR 证据](../_sources/daily-20230905/DISCOVERY.md#12-16-日源定点续查) | 已检查 | 有评测脚本与复现入口发布，不是仅发排行榜；未见新评估构念或新模型，按例行接入排除，不等同于全组织所有仓库零变化 |
| SRC-DEEPSEEK | [官方模型透明度页](https://www.deepseek.com/en/transparency/)与 [Coder、LLM 的原仓、模型卡及作者原稿](../_sources/daily-20230905/DISCOVERY.md#12-16-具名机构边界续核)交叉核对，两家族已知原件均在窗后 | 受阻 | 缺本窗技术原发布；对象创建日和现行目录起点都不等于机构首发 |
| SRC-MOONSHOT | [开放平台 Blog](https://platform.kimi.com/blog)现有最早档晚于本窗；[官方原仓](https://api.github.com/orgs/MoonshotAI/repos?type=public&sort=created&direction=asc&per_page=5)按创建日取早期站点与组织仓并查默认分支，未得当窗制品 | 受阻 | 缺同期旧官网、作者发布或带正文的回放；不外推空分支 |
| SRC-TENCENT-HUNYUAN | 按本次授权暂停，未访问 | 受阻 | 不在本次恢复，不把暂停等同于无命中 |
| SRC-ZAI | [官方 Research](https://www.zhipuai.cn/zh/research)与 [ChatGLM2 原仓时间片](https://api.github.com/repos/zai-org/ChatGLM2-6B/commits?since=2023-09-01T16%3A00%3A00Z&until=2023-09-07T15%3A59%3A59Z&per_page=100)；当窗一条 README 现有链接移位，32K 在 07-31、ChatGLM3 仓库在 10 月创建 | 受阻 | 已处置具名信号，缺同期研究档或第一方技术发布 |
| SRC-BYTEDANCE-SEED | [官方 2023 论文年筛](https://seed.bytedance.com/en/public_papers?order_desc=true&publish_year=2023&offset=0)11/11、无下页，夹窗为 08-28、09-09；技术博客升序最早在 2025 年。 | 受阻 | 已核现代目录，无同期旧研究档／可定日作者技术原件，不作机构零命中 |
| SRC-BAIDU-ERNIE | [官方产品时间线](https://agents.baidu.com/docs/develop/model/ERNIE_bot_introduce/)无当日模型版本；[PaddleNLP develop](https://github.com/PaddlePaddle/PaddleNLP/commits/develop/?since=2023-09-04&until=2023-09-05)当窗八提交，核生成配置、断点续训、ChatPaper 接入；VideoGen 仍按 arXiv 家族计。 | 受阻 | 具名提交不是正式发布；仍缺可核本窗的文心研究或千帆技术发布原件 |
| SRC-XIAOMI-MIMO | [MiMo 官网](https://mimo.xiaomi.com/) 与 [MiMo-7B 官方原仓](https://github.com/XiaomiMiMo/MiMo) 的公开发布史料 | 不适用 | MiMo 研究发布为后来的来源，非小米全部历史研究 |
| SRC-MINIMAX | [中英文博客与公司招股书里程碑](../_sources/daily-20230905/DISCOVERY.md#12-16-具名机构边界续核)；5 月 abab5.5、9 月星野应用上线、11 月 Speech-01，均不支持本窗技术贡献；备案非技术公开日 | 受阻 | 缺能绑定 09-04 的早期模型报告、版本公告或同期技术档 |
| SRC-ARXIV | 09-06/08 同期原站 `recent`：`cs.AR/PL/PF/MA` 有正文（去重 12 个 ID），PL 逐行明示两条 Cross；`cs.OS` 无当日分组，大类多仅有导航。另取 12 分类月榜首页、官方 OAI 定点补检、具名旧版差异与撤回原件、RSS/镜像复核。见 [来源记录](../_sources/daily-20230905/ARXIV_RECOVERY.md) | 受阻 | 大类目标日正文和完整 `New/Cross/Replacement` 缺失；OAI 和现有版记不能充当历史公告 |

## 3. 候选与判断

下列日期均沿用原候选归属，准入、证据与 Books 判断由非作者核对。不具备本窗归属、撤回或未识别出新贡献的线索见 [后批来源记录](../_sources/daily-20230905/ARXIV_RECOVERY.md)，不计入本表。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [YaRN: Efficient Context Window Extension of Large Language Models, v1](https://arxiv.org/abs/2309.00071v1) | 2023-09-04 | 原 RoPE 超出训练长度不能保证可用；频率选择性缩放、独立调整 attention logit 尺度与短程适配，改变统一压缩与继续训练的取舍；2 + 2 + 3 = 7 | 深入完成 | 整合：`MODEL-POSITION-ENCODING` [Ch13](../../../../books/part-02-model/13-position-encoding.md#从共同频谱到内容条件坐标)，独立写后通过 |
| [RLAIF: Scaling Reinforcement Learning from Human Feedback with AI Feedback, v1](https://arxiv.org/abs/2309.00267v1) | 2023-09-04 | 用现成 LLM 标注偏好训练奖励模型，再用人工评价检验摘要质量；将人工逐对训练标注与人工验收分开；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`TRAIN-RLHF` [Ch31](../../../../books/part-04-training-system/31-rlhf.md#rlhfrlaif-与-verifiable-reward) |
| [Large Content And Behavior Models To Understand, Simulate, And Optimize Content And Behavior, v1](https://arxiv.org/abs/2309.00359v1) | 2023-09-04 | 将通常从文本语料丢弃的互动字段作为条件或目标，比较跨日志域适配而非仅优化点击分数；2 + 1 + 2 = 5 | 标准完成 | 仅报告：迁移受切分和共变训练限制，不覆盖或改写 Ch27 的观察行为约束 |
| [Towards Addressing the Misalignment of Object Proposal Evaluation for Vision-Language Tasks via Semantic Grounding](https://arxiv.org/abs/2309.00215) | 2023-09-04 | 通用 proposal 指标与下游任务错位；按描述相关度限定标注集合，检验目标评价该用什么分母；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#相关性代理必须说明参照候选集合与有效人口) |
| [JoTR: A Joint Transformer and Reinforcement Learning Framework for Dialog Policy Learning, v1](https://arxiv.org/abs/2309.00230v1) | 2023-09-04 | 用逐词动作生成替换固定模板候选，比较动作词组合的灵活性与实际任务成功；2 + 1 + 2 = 5 | 标准完成 | 仅报告：限定槽位的对话政策对照，不改变 Ch79 执行边界 |
| [Publicly Shareable Clinical Large Language Model Built on Synthetic Clinical Notes, v1](https://arxiv.org/abs/2309.00237v1) | 2023-09-04 | 真实记录不可共享时，以同类训练对照检验合成记录这一替代接口；2 + 1 + 2 = 5 | 标准完成 | 仅报告：依赖训练与验收人口的替代证据，不改变数据授权或验收条件 |
| [FederatedScope-LLM: A Comprehensive Package for Fine-tuning Large Language Models in Federated Learning, v1](https://arxiv.org/abs/2309.00363v1) | 2023-09-04 | 将既有 Offsite-Tuning 联邦化，比较客户端看不到完整模型时的适配质量及分开测量的消息量；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`TRAIN-LORA` [Ch30](../../../../books/part-04-training-system/30-lora.md#与-distillation-的边界) 已分开压缩训练骨干与部署时回插 |
| [VideoGen: A Reference-Guided Latent Diffusion Approach for High Definition Text-to-Video Generation, v1](https://arxiv.org/abs/2309.00398v1) | 2023-09-04 | 将图像外观参考与视频时序去噪分开，比较以首帧条件化的生成方案；2 + 2 + 2 = 6 | 标准完成 | 已有覆盖：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#参考的来源提取时刻与注入消费者要一起保留) |
| [Copiloting the Copilots: Fusing Large Language Models with Completion Engines for Automated Program Repair, v1](https://arxiv.org/abs/2309.00608v1) | 2023-09-04 | 将编程补全器的可行性反馈用于解码，与无补全器及生成期组件消融对比，各组共用后验验收；2 + 2 + 2 = 6 | 深入完成 | 整合：`MODEL-SAMPLING` [Ch20](../../../../books/part-02-model/20-sampling.md#logit-penalties-与约束的边界)，独立写后通过 |
| [CityDreamer: Compositional Generative Model of Unbounded 3D Cities, v1](https://arxiv.org/abs/2309.00610v1) | 2023-09-04 | 将建筑实例与背景分派给不同的生成场与参数化，比较长范围生成和局部编辑的取舍；2 + 1 + 2 = 5 | 标准完成 | 仅报告：静态城市表示的局部对照，不建立更一般的编辑或动态条件 |
| [Iterative Multi-granular Image Editing using Diffusion Models, v1](https://arxiv.org/abs/2309.00613v1) | 2023-09-04 | 把前一轮编辑状态纳入后续 latent 更新，比较全局/局部编辑与已有内容保持；2 + 1 + 2 = 5 | 标准完成 | 已有覆盖：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#可编辑状态从-token-槽扩展到时空区域) |
| [Baseline Defenses for Adversarial Attacks Against Aligned Language Models, v1](https://arxiv.org/abs/2309.00614v1) | 2023-09-04 | 比较检测、输入处理与训练类防御在不同威胁假设和效用约束下的取舍；2 + 2 + 2 = 6 | 深入完成 | 已有覆盖：`PLATFORM-SECURITY` [Ch72](../../../../books/part-06-ai-infrastructure/72-security.md#security-gate-必须覆盖-defense-interaction审计通道与部署变换)，只采用防御验收判断 |
| [OpenIns3D: Snap and Lookup for 3D Open-vocabulary Instance Segmentation, v1](https://arxiv.org/abs/2309.00616v1) | 2023-09-04 | 用合成视图和 3D 对应替代实拍同步图像，复用 2D 视觉语言模型的开放词汇能力；2 + 1 + 2 = 5 | 深入完成 | 已有覆盖：`MULTIMODAL-REPRESENTATION` [Ch23 对象、部位与关系](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#对象部位与关系的有限地址) |

## 4. 证据与知识整合

### [YaRN: Efficient Context Window Extension of Large Language Models, v1](https://arxiv.org/abs/2309.00071v1)

[§3.2–3.5](https://arxiv.org/html/2309.00071v1#S3)把原训练窗的旋转圈数用作频段划分：低频充分插值，高频保留原转速，中间混合；同时另调旋转后 Q/K 范数，让相位映射和 logits 尺度独立。原稿式 (23) 在线性波长域插值，式 (25) 在线性频率域插值；中间段不能互为倒数换算，本文不提供唯一实现配方。§3.4 将固定 logits 乘 `t>1` 却用「增熵」解释；这一步对非恒定 logits 实际使分布更尖。接受操作的分工，不采其熵解释，也不将拟合系数写成普适定律。动态换频率时旧 Key 的坐标不自动相容；这是 v1 明示的实现边界，不表示任何现行 engine 已按此实现。

[§4.1–4.2 表 1–3](https://arxiv.org/html/2309.00071v1#S4)的 Llama 2 7B/13B 在 PG19 64k 片段上适配，`s=32` 从 `s=16` checkpoint 接着训练 200 步，没用 128k 训练片段。十个 128k Proof-pile 测试文档上，7B 的 128k PPL 2.37（同系列 64k 配方在该长度 >10），而 13B 的 MMLU 从原版 55.8 降至 128k 版本 51.9。GovReport 是另一份固定 32k 评价，不能混为同一实验。Together PI、Code Llama 的 checkpoint 和训练史不同，不能把差额全部归给单个机制或推广为「无代价」。硬件／精度／端到端墙钟未凭本次原件证实；线上 batch、concurrency、SLO 不适用于 PPL 实验。无复现或服务性能结论。

**Books 已整合：** `MODEL-POSITION-ENCODING` [Ch13「从共同频谱到内容条件坐标」](../../../../books/part-02-model/13-position-encoding.md#从共同频谱到内容条件坐标)，插在 LongRoPE 例子之前。独立写前与写后均核了首版 §§3.2、3.4、4.2；落盘把统一 PI、频段选择、单独打分尺度和已有 Key 的相容性交给同一段论证，省略 v1 不相等的中段混合式和有歧义的熵解释。未把 Dynamic NTK 写成必做步骤，也不推出短窗无退化。Ch22 只消费资源与长窗可用性，不重复写入。

### [RLAIF: Scaling Reinforcement Learning from Human Feedback with AI Feedback, v1](https://arxiv.org/abs/2309.00267v1)

[§3–5，表 1 与附录 D](https://arxiv.org/html/2309.00267v1#S3)：在同一 Reddit TL;DR 偏好数据的候选上，PaLM 2 Large 生成软偏好标签，交换候选顺序后平均，不能因此声称标注无偏。两条分支用同源 PaLM 2 XS SFT 初始化 RM、policy 和 value，策略训练是 A2C，不是将标注器直接接到 RL 循环，更不是 PPO 对照。人工验收另收 1,200 条排序任务，每次将留出帖子上四份摘要强制排全序、无并列。RLAIF／RLHF 各自对 SFT 的人评胜率为 71%／73%，直接比较 50%；事后摘要长度控制不等随机干预，未拒绝差异检验不等统计等效。未估相对人工的钱和端到端用时，不采 v2/v3 的对话、直接评分或自提升主张。

**Books 判断：** `TRAIN-RLHF` [反馈源切换](../../../../books/part-04-training-system/31-rlhf.md#rlhfrlaif-与-verifiable-reward)明确训练分支可用 AI 产生或判断反馈，[独立验收](../../../../books/part-04-training-system/31-rlhf.md#evaluation-必须独立于-reward-model)明确训练尺子不能签放行。本篇 v1 提供该分工的历史摘要对照，并未改变现有两个约束；建议已有覆盖，不为局部胜率新增书稿段。

### [Large Content And Behavior Models To Understand, Simulate, And Optimize Content And Behavior, v1](https://arxiv.org/abs/2309.00359v1)

[原稿](https://arxiv.org/pdf/2309.00359v1) §§2.1–2.4、图 6：不是凭生成文本推测目标行为，而是将已观测的回看、浏览或互动指标与内容及发送者／受众字段对齐，按任务切换输入与目标；视觉编码通过 Q-Former 等对齐后，再用 Vicuna-13B 做 behavior instruction tuning。YouTube 日志和 Adobe 邮件是 v1 中此迁移问题的两个人口，不能援引后来更多语料。表 6 比较 YouTube 适配加少量邮件与邮件域内训练：仅跨 segment、邮件可能重复时，RMSE 14.47 vs 25.28；同时跨邮件和 segment，差距缩至 27.28 vs 29.28。两路径的邮件样本数及训练史不同，未见固定底座、文本、训练预算、划分且只去除行为字段的对照。结果支持两个管线在所测日志上的差异，不唯一识别行为字段的效果、不证明跨平台推广，也不把有曝光条件的实际点击当成人的潜在偏好或因果效果。

**Books 判断：** [Ch27「Collection protocol 为什么先于 Filtering 定义数据」](../../../../books/part-04-training-system/27-data.md#collection-protocol-为什么先于-filtering-定义数据)已有点击是曝光条件下的行为、不能与语义标签互换的约束。本材料把真实日志作为条件／目标的做法在报告保留；现证据不足以追加「保留行为字段本身改善迁移」的书稿断言。重开该断言需要匹配预算的字段消融和按时间／对象的独立留出。

下列作者审阅的版本、归属及结论已由非作者定点复核，见 §6。投稿、登记及已知早发边界见 [日期回执](../_sources/daily-20230905/ARXIV_RECOVERY.md#后批-v1日期和准入)。未复现作者实验。

### [Towards Addressing the Misalignment of Object Proposal Evaluation for Vision-Language Tasks via Semantic Grounding](https://arxiv.org/abs/2309.00215)

[单版本原稿](https://arxiv.org/pdf/2309.00215#page=5) §§4.1–5：按描述相关度而非仅看框面积筛选真值。COCO 人标 Table 1 中，最终重要度与描述相关性秩相关为 0.160，框面积为 0.064；相对改善不等强相关。Figure 5 的阈值显示所测人选一致度有改善，但最佳点由同一 survey 曲线读出，去掉 92% 真值，142 张是两检测器预测有分歧的子集，不能泛化为默认阈值。VG 场景图个案（Table 2）中，2021 检测器的召回较高，2018 检测器在高重要度阈值下 F1 更高；未做下游端到端排序反转的普遍验证。[Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#相关性代理必须说明参照候选集合与有效人口)已有保全量分母、代理按消费者定义并另验的判断；保留这个诊断个案，不以它替换通用检测指标。

### [JoTR: A Joint Transformer and Reinforcement Learning Framework for Dialog Policy Learning, v1](https://arxiv.org/abs/2309.00230v1)

[v1 方法、Tables 2–3](https://arxiv.org/pdf/2309.00230v1#page=6)：把 corpus 抽取的固定动作组合换成逐词生成 domain/intent/slot 的组合，再由用户模拟器反馈做 PPO，输出仍由既有对话系统消费。MultiWOZ／SGD 的模拟成功率为 0.93／0.79，去掉 reward shaping 为 0.89／0.72；JOIE 的 MultiWOZ 引自旧论文，SGD 为作者复跑，训练预算口径不能混称全配平。人评另为三名志愿者、每模型 50 个会话、最多 20 turn，JoTR 成功率为 0.92／0.76。证明受测槽位组合可比固定模板更灵活，不证明未注册动作能执行或有副作用授权；[Ch79](../../../../books/part-07-agent/79-planning.md#tool-graph-可以进入模型表示但-runtime-仍拥有-legality)的表示／运行时合法性边界不变。

### [Publicly Shareable Clinical Large Language Model Built on Synthetic Clinical Notes, v1](https://arxiv.org/abs/2309.00237v1)

[v1 §§3.2、4.1–4.3 与附录 F/G](https://arxiv.org/pdf/2309.00237v1#page=6)：同一 13B 模型尺度下，MIMIC-III 留出题的等笔记数实验（附录 F Figure 5）为合成 57k 组 3.33、真实 57k 组 3.48，158k 合成组 3.36（作者 GPT-4 打分，等条数不等监督 token/预算）。四位专业评估者另评估同一批经过 GPT-4 可回答性预筛的 100 个问题，均分 3.03/3.15、评估者间 α=0.53；差异检验未显著不能写成等效。训练与部分测试指令共享构造流程，论文明确提醒偏向；CASI 不同提示协议与 DiSCQ 人评缓解但不证明无泄漏、代表性或临床效用。工具只判断数据替代边界；[Ch27](../../../../books/part-04-training-system/27-data.md#采集授权与拆分边界)的授权与独立拆分要求不因使用合成数据放宽。

### [FederatedScope-LLM: A Comprehensive Package for Fine-tuning Large Language Models in Federated Learning, v1](https://arxiv.org/abs/2309.00363v1)

[v1 §4.2、§§6.2–6.3 / Tables 4–5](https://arxiv.org/html/2309.00363v1#S6)：客户端先收固定 emulator 与首末各两层的 adapter，FedAvg 聚合的是这些许可更新，不是完整模型。LLaMA-7B 的 Fed-CodeAlpaca 分数在 20%→50% 中间层裁除时由 7.14 降至 0.16，分别高于同裁除率 LocalOT 的 0.18、0.00；仅表明受测数据和分组下的共同适配，不证明与集中训练同预算。Table 4 的 21.40 MB LoRA 消息与 0.17 MB Prompt Tuning 消息属另一组 PEFT 比较；A100/V100 局部计算时间不可当 FedOT 首次广播、慢端等待、训练与回插验收的总账。[Ch30](../../../../books/part-04-training-system/30-lora.md#训练便宜不等于部署便宜)已承载 emulator 与原骨干的资产分工及回插复验，[联邦](../../../../books/part-04-training-system/30-lora.md#联邦与个性化先定义聚合对象再核通信)已要求通信与聚合对象分账；无隐私证明或生产性能结论。

### [VideoGen: A Reference-Guided Latent Diffusion Approach for High Definition Text-to-Video Generation, v1](https://arxiv.org/abs/2309.00398v1)

[v1 §§3.1–3.5、4.1–4.3](https://arxiv.org/pdf/2309.00398v1#page=4)：训练用真实视频首帧，推理用冻结文生图模型生成的图；参考 latent 只直接拼到第一帧的输入上，文本条件仍贯穿去噪。在 MSR-VTT 1000 个提示的参考消融（Table 3），CLIPSIM 由 0.2534 到 0.3127；与 Make-A-Video 的 UCF-101 零样本对照却是 IS 更高、FVD 更差（Table 1），不能从参考消融声称运动更可靠。时序插帧与视频 decoder 分用非配对视频训练，分项证据主要是 Figure 7–8 定性例；量化评价是 16 帧、256²，不能支持高清长视频生产能力。实验声明 64×A100-80GB，没有可比端到端墙钟、精度与 SLO。[Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#参考的来源提取时刻与注入消费者要一起保留)已有参考来源、载荷及消费者分责；此处保留同期实例与反退。

### [Copiloting the Copilots: Fusing Large Language Models with Completion Engines for Automated Program Repair, v1](https://arxiv.org/abs/2309.00608v1)

[v1 §§4、5.1–5.2、6.3–6.4、7–8，Tables 3–4](https://arxiv.org/pdf/2309.00608v1#page=10)：编程补全器可读取当前部分程序的作用域与类型并约束后续词元，约束比固定语法更强但仍不判最终程序语义。Defects4J 1.2 单块修复、CodeT5-large、每题 500 样本、RTX A6000 的消融里，无补全器→完整方法：去重补丁可编译率 43.2%→63.4%，正确修复 37→42，生成 0.232→0.248 秒/补丁；只剪枝为 0.294 秒。测试通过与作者依据开发者补丁判定的正确修复分开；不兼容题先删，且原稿承认部分题与训练语料重叠。计时不是故障定位、编译和测试的总费，不引申利用或自主攻击。

**Books 已整合：** `MODEL-SAMPLING` [Ch20 约束边界](../../../../books/part-02-model/20-sampling.md#logit-penalties-与约束的边界)在 grammar mask 之后区分静态语法和按前缀变化的程序上下文约束。写后核对了作用域与类型可行性、查询成本以及独立编译和测试的边界，没有把约束通过写成修复正确。

### [CityDreamer: Compositional Generative Model of Unbounded 3D Cities, v1](https://arxiv.org/abs/2309.00610v1)

[v1 §§3、5.1–5.5 / Tables 2–5](https://arxiv.org/html/2309.00610v1#S5)：背景消费全局 patch 特征与场景坐标，建筑按实例消费局部参数。作者重训对照、并给 SceneDreamer 换用己方布局生成器。移除独立建筑生成器、保留生成器但不给实例标签、完整方法的 GoogleEarth FID 为 213.56/117.75/97.38，是这一静态管线的消融，不是同算力的普遍生成结论。多视角用代理和 20 人轨迹评分；逐建筑生成多付推理费用，高度体素不能表示洞穴/隧道。局部建筑替换的示例没有独立验证非编辑区域保真，不据此写入通用编辑或行动条件世界模型主张。

### [Iterative Multi-granular Image Editing using Diffusion Models, v1](https://arxiv.org/abs/2309.00613v1)

[v1 §§4.1–4.2、5.2–5.6、6.2–6.3、附录 B/D](https://arxiv.org/html/2309.00613v1#S5)：下一轮以来自前轮的 latent 为条件，不用解码图像的重编码替换它；所报缩放仍读取重编码图像的统计；区域控制决定可施加的更新而不保证未编辑像素不变。对照包括逐轮调用的 InstructPix2Pix、逐轮 Plug and Play，以及把历史指令拼接重算。Table 3 的迭代偏好为 62.50%（30 人研究），与 Table 1 的 EditBench 单次文本相似度不是同一评价；附录 B 的 20 次空指令对照主要是图例，不能宣称长轨迹无漂移。基于 InstructPix2Pix 的实现作者报单 A100 平均 6.67 秒/指令，精度与并发未核，不作同预算速度结论。[Ch24](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#可编辑状态从-token-槽扩展到时空区域)已区分编辑状态、写入支持和最终媒体验收；不再用本例加一条普适无漂移承诺。

### [Baseline Defenses for Adversarial Attacks Against Aligned Language Models, v1](https://arxiv.org/abs/2309.00614v1)

[v1 §§4.1–4.2，Tables 2–3 与 Figure 4](https://arxiv.org/html/2309.00614v1#S4)：AlpacaEval 的正常指令在论文五模型实验中的平均过滤通过率分别为 93.71% 与 91.13%；这是该人口和设定的误拒量级，不是部署流量常数。改写输入可降低部分受测风险，但结果因目标模型而异，且无害请求改写后 Figure 4 仍有任务表现退步；异常分数宜作分流信号而非单独拒绝凭证，改写路径需另验原意保留和正常效用。不同威胁假设的结果不拼成一个确认率，未以训练类局部结果认证系统安全；v2 不回填。[Ch72](../../../../books/part-06-ai-infrastructure/72-security.md#security-gate-必须覆盖-defense-interaction审计通道与部署变换)已经要求防御组合与 clean utility 分验并保留回退，本篇只佐证该判断。不提取威胁实现、输入样例或复现步骤。

### [OpenIns3D: Snap and Lookup for 3D Open-vocabulary Instance Segmentation, v1](https://arxiv.org/abs/2309.00616v1)

[v1 §§3–5、Tables 4–6、附录 A.1/E](https://arxiv.org/html/2309.00616v1#S5)：3D 实例提案先确定候选区域，用点云渲染合成场景视图，在像素空间做 2D 开放词表读出，再按 2D/3D 对应聚合到原实例。类别无关不等训练阶段不需要 mask 几何监督。ScanNetv2 的开放词汇实例分割用 4→16 视图时 AP50 18.3→24.8，增加局部读出为 28.7（Table 4）；单独的类无关 mask 质量是 Table 5 的另一人口/任务；Table 6 跨域降分，2D 外观、遮挡、提案与坐标回写缺一不可。更多视图承担渲染和 2D 推理，不由接口可替换推出模型或场景零训练、等精度或服务实时。

**Books 判断：** `MULTIMODAL-REPRESENTATION` [Ch23「对象、部位与关系的有限地址」](../../../../books/part-03-multimodal-world-models/23-multimodal-representation.md#对象部位与关系的有限地址)已有候选、合成视角读口、二维读数回写及三维坐标对应的分工。同一原始观测生成的多幅视图不当成独立测量；报告保留提案、可见性与标签的分项评价，不再新增书稿。

## 5. 缺口与下一步

- **已排除的版更信号：** C-PMI v2/v3 的 Table 1 没有新的实测差异；`2305.07795v2` 原页明示撤回；`2304.13301v2` 的骨架检索、表列过滤、失败回退均见 v1，表中口径冲突不做跨版收益证据。参见 [具名版差](../_sources/daily-20230905/ARXIV_RECOVERY.md#replacement撤回的具名恢复位点)与[两版原文续核](../_sources/daily-20230905/ARXIV_RECOVERY.md#两条修订的确版与归期)。
- **本窗终态保留项（来源）：** arXiv 大类分栏只在取得 `Mon, 4 Sep 2023` 的[同期公告、真实分页、带分组的邮件或原始导出](../_sources/daily-20230905/ARXIV_RECOVERY.md#原站日榜与存档边界)时定点重开。机构只在取得 §2 所列缺失的同期档或能绑定本窗的具名第一方原件时重开相应范围；混元按授权暂停。上述缺件不用于正面证据、不进入 Books、不支持无遗漏断言。
- **本窗终态保留项（单篇）：** `2003.06307v2` 新增统一实验，但只有绑定确版的同期 Replacement 行、邮件、导出或等价可见性证据才重开本窗归属；现有 OAI、DOI `Updated` 并不是该版公告。`2309.00254` 只凭带公开日期的同核心 workshop 正文重开；Point-Bind 需能绑定两份早稿正文之一的早期公开快照、第一方发布或可验证公开推送；`2309.00008v1` 需精确 New 行或可定日作者正文。[续核记录](../_sources/daily-20230905/ARXIV_RECOVERY.md#具名边界的续核)列出已取得原件及不能推出的结论。这些保留项不进入候选或 Books，不支持本窗无遗漏断言。

## 6. 复核

复核者：非作者 `01a2682b-a3b9-79a1-9986-8a520287bf7c`（首批准入）及 Codex 协调会话（首批证据和整日汇总），Euler（后批 10 项、来源与版差、Ch20 实际写后）；不复签自己执笔的材料。

结论：通过

- 窗口、公告归属与准入：核 09-04 北京窗口、同期目录停点与局部公告、DataCite 登记上下界、现行机构档案边界；只复用可独立限定的候选日期。已见 Cross 与宽榜、OAI 元数据分开；具名日期和档案缺件按 §5 隔离，不据此签全覆盖。
- 证据：首批核 YaRN 频段、打分尺度和长短窗对照，RLAIF v1 的 A2C、人评两种配对与非等效边界，以及 LCBM 两种切分与未对齐预算。后批逐项核方法、对照和适用边界；纠正了 Repilot 的基线口径、EMILIE 读取重编码统计的细节以及 OpenIns3D 的更贴近 owner。对具名版差不以相似标题判定无变化，也不以正文可读补造日期。
- Books：核全部 13 项的处置；Ch13、Ch20 均核实际落盘和相邻论证，未推导无代价长窗、运行时实现保证或补全即程序正确。OpenIns3D 回到 Ch23 的现有对象地址与回写，不重复写稿。机械校验只检查格式和可判定的一致性，不替代本节的独立复核。
