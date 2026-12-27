# Daily Research — 2023-02-24

**规范：** V3
**窗口：** 2023-02-23 ～ 2023-02-23
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-26T10:15:35+08:00

## 1. 结论

当窗 6 个材料家族经非作者独立验收，5 项标准、1 项因采样器设计反证深入；当窗未确认应另收的实质修订。最会改变设计判断的是 RRR：组合后的 score 可用，不代表原反向扩散仍是该终态目标的采样器；换成退火 MCMC 也须为内步和能量计算付费。Books 为 1 项已有覆盖、5 项仅报告，未改书。原榜、部分机构目录和 FAQD 日期仍按 §5 隔离。

## 2. 来源覆盖

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [News RSS](https://openai.com/news/rss.xml) 实取 1,492 条，UTC 窗裁零 | 已检查 | 仅 Feed 切片 |
| SRC-ANTHROPIC | 同窗 Research 精确 CDX 空，[03-09 近邻](https://web.archive.org/web/20230309171557id_/https://www.anthropic.com/research)窗外 | 受阻 | 缺当日刊出目录或具名作者正文 |
| SRC-GOOGLE-AI | 当窗 Atom 一条量子硬件，范围外；[Pubs 当窗原 HTML](https://web.archive.org/web/20230222165349/https://research.google/pubs/)和关联 JSON 实取 15,053 项，其中 2023 年 90 项，仅年字段；DeepMind 近邻为 02-16 | 受阻 | 目录没有原发日，另缺 DeepMind 本窗切片 |
| SRC-META-AI | [Newsroom UTC 窗口](https://about.fb.com/wp-json/wp/v2/posts?after=2023-02-22T16%3A00%3A00Z&before=2023-02-23T15%3A59%3A59Z&per_page=100&_fields=title,date_gmt,link)四条治理/政策，范围外；FAIR 精确 CDX 空、仅窗外 02-22 近邻 | 受阻 | 缺 FAIR 同窗目录或原发 |
| SRC-QWEN | [官方具名通义千问发布](https://www.alibabacloud.com/en/press-room/alibaba-cloud-unveils-new-ai-model-to-support?_p_lc=1) 04-11 | 不适用 | 仅具名项目 |
| SRC-DEEPSEEK | 官网历史精确 CDX 空，当前 Research 不提供同日目录 | 受阻 | 须有同期可读题录或具名原发 |
| SRC-MOONSHOT | Kimi Blog 同窗精确 CDX 空，[具名上海 Moonshot AI 设立披露](https://www1.hkexnews.hk/listedco/listconews/gem/2024/1101/2024110102491.pdf#page=2)为 2023 年 4 月 | 不适用 | 只限具名项目，不外推前身或个人 |
| SRC-TENCENT-HUNYUAN | 用户暂停，未查 | 受阻 | 仅用户解除暂停后重开 |
| SRC-ZAI | 官方 Research 当日 CDX 空，[GLM-130B](https://api.github.com/repos/THUDM/GLM-130B/commits?since=2023-02-22T16%3A00%3A00Z&until=2023-02-23T15%3A59%3A59Z)窗内仓接口 403 | 受阻 | 缺同期题录或原发，不能用限额证明零 |
| SRC-BYTEDANCE-SEED | [英语目录](https://seed.bytedance.com/en/public_papers)的 2023 API 回填 11 条，02-20 与 05-25 标签之间无本窗项 | 已检查 | 非当时原目录 |
| SRC-BAIDU-ERNIE | [官方 develop 分支](https://api.github.com/repos/PaddlePaddle/ERNIE/commits?sha=develop&since=2023-02-22T16%3A00%3A00Z&until=2023-02-23T15%3A59%3A59Z) 403，Blog 同日精确 CDX 空 | 受阻 | 缺同期可核日的具名原发 |
| SRC-XIAOMI-MIMO | [公开披露](https://www1.hkexnews.hk/listedco/listconews/sehk/2025/0527/2025052700616.pdf#page=3)首个开源 MiMo 推理模型 2025-04 | 不适用 | 仅 MiMo |
| SRC-MINIMAX | 官网 Blog 精确索引无记录 | 受阻 | 缺同期目录或具名原发 |
| SRC-ARXIV | [确窗原件](../_sources/daily-20230224/DISCOVERY.md#原件与限制)精确 CS/CL CDX 空，最近实际榜为 Mon 20 Feb；DataCite 三页 682 DOI 按主题收窄 | 受阻 | 缺实际 Thu 23 Feb 名录，v1 逐篇条件不补全 Replace |

查询、原件和实际停止点见[发现记录](../_sources/daily-20230224/DISCOVERY.md#原件与限制)。

## 3. 候选与判断

[分层排除](../_sources/daily-20230224/DISCOVERY.md)及[非作者准入回执](../_sources/daily-20230224/ADMISSION_COORDINATOR.md)。日期为核实的北京公开归属，非提交日或精确上线时间。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Reduce, Reuse, Recycle](https://arxiv.org/html/2302.11552v1) | 2023-02-23 | 密度乘积与加噪次序决定可用的反向核；逐噪声层混合有另外的成本；3 + 1 + 2 = 6 | 深入完成 | 已有覆盖：`MULTIMODAL-GENERATIVE-PARADIGMS` [Ch24 的 guidance 目标与实际轨迹](../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#先定位真正承载语义的生成窗口再讨论动态调度)；具体 MCMC 对照留本报 |
| [Distribution Normalization](https://arxiv.org/html/2302.11084v1) | 2023-02-23 | 将参考人口的跨模态一阶统计量放入相似度接口；2 + 1 + 2 = 5 | 标准完成 | 仅报告：局部检索评分校准，未验跨域与服务隔离 |
| [Directional Stimulus Prompting](https://arxiv.org/html/2302.11520v1) | 2023-02-23 | 训外置提示策略而非更新冻结生成者，利用生成任务反馈；2 + 2 + 1 = 5 | 标准完成 | 仅报告：普通任务的两段策略与代理信号，未产生通用后训练或执行结论 |
| [ICL with Prompt Tuning](https://arxiv.org/html/2302.11521v1) | 2023-02-23 | 将检索示例和学习软提示组合，收益由近邻和任务约束；2 + 1 + 2 = 5 | 标准完成 | 仅报告：指标与波动随模型、示例和任务而反转 |
| [DeTT](https://arxiv.org/html/2302.11187v1) | 2023-02-23 | 固定教师分类头、重权特征转移；教师合格不自动满足学生最差组；2 + 1 + 2 = 5 | 标准完成 | 仅报告：受限分类蒸馏基准与标注条件，不升级为偏差保证 |
| [KS-DETR](https://arxiv.org/html/2302.11208v1) | 2023-02-23 | 有标注的训练辅助支路与主注意力共享部分投影输入，部署去掉辅路；2 + 1 + 2 = 5 | 标准完成 | 仅报告：特定检测模型的训练增量，不推出通用注意力或推理收益 |

## 4. 证据与知识整合

### [Reduce, Reuse, Recycle](https://arxiv.org/html/2302.11552v1)

§4 式 (11)/(12) 中，先乘 clean 密度再加噪，不等于先加噪再乘各分量。Algorithm 1 在后者的退火族上分层运行 MCMC；不把正文附近的波浪号混用读成能计算前者的 score。表 1 的 2D 乘积同为 score 模型，普通反向、等步数反向和 U-HMC 的 LL 分别为 −6.47、−2.92、2.40；等步数不是等 NFE。表 3 的 128×128 ImageNet，energy + HMC 的分类准确率 94.61 高于 score + U-HMC 的 89.93，但 FID 30.52 反差于 26.89。混合还依赖相对归一常数，作者假设其比值为 1；内步、模型求值与显式能量的梯度都计费。Ch24 已显式区分逐噪声层的目标与实际轨迹，也已有「先改 clean 密度再加噪不等于在噪声态重加权」的受限对照，不再放一条局部 sampler recipe。

### [Distribution Normalization](https://arxiv.org/html/2302.11084v1)

式 (7) 对图文 embedding 分别减经验均值的 0.25 倍再点积。表 1 用 100 个随机无标签验证样本估计，五次采样下 Flickr30K CLIP 图到文 R@1 81.3→83.5；表 5 的单样本均值却将 ImageNet CLIP Acc@1 从 61.0 降到 60.6。统计量可离线冻结，不等于线上同批互读；若按线上批刷新，批的域构成及租户边界就进入评分语义，原文没测这种部署。表 6 的简式与完整式在所测 caption 人评分相关指标相近，不外推只需一阶矩。保留为特定表示读出的校准实验。

### [Directional Stimulus Prompting](https://arxiv.org/html/2302.11520v1)

§2 普通摘要/对话中，单独的策略模型预测离散关键词或对话提示，冻结生成者读取原输入加提示；启发标签 SFT 后以生成结果奖励更新策略。§3.1 摘要使用同三条示范，但 DSP 示范额外有关键词；RL 每个输入生成四份输出取均值，图 3 的纯 SFT 收益弱于 SFT+RL。在 MultiWOZ 表 1 的 250 样本档，SFT→SFT+RL 的 Success 为 60.6→75.0，BLEU 却为 11.8→10.9。训练需要基座 rollout，推理增加策略生成；没有端到端同延迟成本，不能从结果推出通用基座能力增强。

### [ICL with Prompt Tuning](https://arxiv.org/html/2302.11521v1)

冻结基座，以含检索示例的上下文训练 soft prompt；表 2 固定 25 个可调 embedding，BLOOM-1.1B 的 ToTTo BLEU 为 36.3→47.1，而 Spider exact match 35.5→33.2；GPT-2-XL 的 MTOP 为 41.4±5.6→19.8±14.9，不能写「方差总降」。§4 图 2 中低相似示例能拉低成绩，ToTTo 的同表/同父页面重合和模板是重要解释；表 1 中 MTOP 输入平均长度 680→1,390，另付搜索与长输入预算。保留为检索示例与提示联合适配的局部结果。

### [DeTT](https://arxiv.org/html/2302.11187v1)

§4 把教师线性分类头移给学生，维度不合用 projector；学生特征对齐教师，另按常规模型误分的样本重权，权重仍需少量带组标注验证集调节。表 2 的 Waterbirds 教师最差组 90.8，移植不重权 71.4，完整方法 87.5，重权的 KD 为 86.3；最后一个对照同时改变蒸馏目标，不是纯头部单因素。平均与最差组不能互代，另训识别模型及可能保留的 projector 也不免费；不由少训标注推出无须群组验证。

### [KS-DETR](https://arxiv.org/html/2302.11208v1)

§3.2 从 GT 框构造前景掩码，训练时一条辅路复用主 Q/K，另一条复用主 V，监督经共享量反传；两辅路和 sMLP 不部署。表 2 同一 DAB-DETR-R101、50 epoch，AP 为原 44.0、两个双支方案 45.0/44.8、三支 45.3，但 small AP 三支 24.3 低于双支的 25.6/25.2。无附加推理分支说的是结构，不是实测训练或服务 SLO；GT 可得及附加训练计算是前提。

确版、对照和 Books 处置边界见[作者证据](../_sources/daily-20230224/EVIDENCE.md)；未改 Books。

## 5. 缺口与下一步

- 无内部待办。以下为本窗终态保留项，只按所列条件定点重开。
- 外部隔离：缺标示 Thu 23 Feb 的 New/Cross/Replace 原榜或同期邮件，未验证 Cross/Replace 覆盖；有该榜后仅重开受影响的主题切片。[FAQD v1](https://arxiv.org/abs/2302.10899v1) 的提交与 DOI 登记联合区间跨日，UCI/出版元数据、CDX 和官方仓现有响应不能绑定日期；只在收到可绑定确版的正面公告或作者原发后重开该项，不移动已有日期。
- 机构外部隔离：Google Pubs 需能绑定发布时间的原版条目或日期字段，DeepMind/FAIR/Anthropic/DeepSeek/MiniMax 需各自同窗有效目录或具名带日原件，GLM-130B/ERNIE 需可验证的窗内 release/题录或具名原发。Hunyuan 仅用户解除暂停后重开。外部保留不用于候选、Books 或无遗漏判断。

## 6. 复核

复核者：主线程协调者（非本日报作者）

结论：通过

[日级独立终审](../_sources/daily-20230224/FINAL_INDEPENDENT.md)逐项核六份确版、差异与反侧、Books 已有覆盖及仅报告、来源主题停止点和 FAQD 保留，复用[首批准入与分层排除](../_sources/daily-20230224/ADMISSION_COORDINATOR.md)。无 Books 写后待办；V3 结构校验通过，不代语义终审。
