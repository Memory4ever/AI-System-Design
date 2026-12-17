# 2023-12-28 Daily：第二批证据及日级复核发现

复核者：主对话，非本日作者。时间窗 2023-12-27 BJT。首批证据沿 [首批独立结果](EVIDENCE_REVIEW_FIRST.md)，书稿沿 [Ch66 实写检查](BOOKS_POST.md)。本次读七个准确 v1、两项交付/修订及当天右缘榜；日级暂未通过，原因见末节。

| 第二批原件 | 独立核对结论 |
| --- | --- |
| [ParalinGPT v1](https://arxiv.org/html/2312.15316v1) §3–4, Fig. 2, Tables 1–2 | wav2vec 2.0-large 第 12/24 层、先当前情感再回复情感/文本。约 140 小时 Switchboard-1；历史标签、文字和当前转写乃真值，使用三类情感和 BLEU-4 不验证真实开放输入。Ch23 的两个消费者不增通用论证，保有限样本。 |
| [LLaRA v1](https://arxiv.org/html/2312.15503v1) §§3.2–4.2, Fig. 2, Tables 1–3 | EBAE 重建本句、EBAR 预测下句；输入注意掩码组织两个读取，不是直接将生成 logits 当向量库。Wikipedia 预适配、MS MARCO 任务微调与 BEIR 零样本协议分开；对照未同预算。Ch76 已区分检索质量与最终回答，历史版本仅报告。 |
| [Split-and-Privatize v1](https://arxiv.org/html/2312.15603v1) §§3–5 的防御抽查 | 分割放置不是隐私保证，受控传递的表示与上下游责任另计；RoBERTa-Large/LoRA/单 V100 的经验隐私、质量比较不是形式界或生产合规。Shallow split 的性能取舍仅在其条件；不转录攻击细节。Ch72 既有边界足够。 |
| [ICD v1](https://arxiv.org/html/2312.15710v1) §§3–4, App. A | 另有诱导分支并按 token 做条件分布差，不等同检索验证。TruthfulQA 多选 与 FActScore 自由生成使用不同 evaluator、数据及运行形态，不能拼成全域幻觉改善；计算/训练不免。Ch20 已有受控双分布比较与预算。 |
| [TF-T2V v1](https://arxiv.org/html/2312.15770v1) §§3–4, Fig. 2, Tables 1–5 | motion 使用 text-free 或部分配对视频，图文外观路径和共享目标仍在。「无文本」不是全数据和方法免语言，FID/FVD/CLIPSIM 的变动与资源/质量另验。Ch24 理由保持。 |
| [Robust Multimodal Prompting v1](https://arxiv.org/html/2312.15890v1) §§2–3, Tables 1–2 | 分模态 prompt、冻结 ViLT 和正交目标；70% 的设置含单侧 70% 与两侧分别 35% 的情形，不把它冒充同一真实缺失机制。MM-IMDb 分数是 macro-F1，Food-101 是 accuracy；Table 2 消融限 MM-IMDb。Ch23 现有输入支持域足够。 |
| [RAHF v1](https://arxiv.org/html/2312.15997v1) §§3.1–3.3、4, Table 1 | 同回复、不同条件的隐藏状态差或双模型差为监督，偏好与隐藏偏移不等行为。Alpaca 初始化的 LLaMA2-7B，另有 repetition penalty 1.2 的不稳定性处理，表 1 的 RLHF-PPO 并未被普遍超越；不同策略的拟合、生成费用不能省。Ch31 采用边界充足。 |
| [Qwen #859](https://github.com/QwenLM/Qwen/pull/859) | 复用 [独立发布回执](CALIBRATION_RELEASES.md)，重新确认两固定 diff、脚本默认变量表达式与 `torchrun` 跨节点配置变化；README 2×2 A100 和单卡不是同全局 batch，`84.9G / 5.17s` 只该工作点，不给模型质量、ZeRO3 角色或网络扩展比。Ch36/39/41 已说明。 |
| GLA [v2](https://arxiv.org/html/2312.06635v2#S3.SS1)→[v3](https://arxiv.org/html/2312.06635v3#S3.SS1) | 重新取得两版，§3.1 新增的普通门值解释是 `exp(log(sigmoid(z))/16)`，展示式仍为 `sigmoid(z)/τ`。`z=0` 归一比较约 0.958 对 0.03125，对局部旧状态保留有实质差异；不从早仓的主张外推所有训练行为。新 §3.4 文本的 SwiGLU 前 LN 也实见，不补为通用代码配方。仅重要修订、不给重复分或 Books。 |

## 仍缺的准入与来源复核边界

独立重放 [15:47:51Z 真榜](https://web.archive.org/web/20231227154751id_/https://arxiv.org/list/cs/new)，实得 1,976,857 bytes，1–1023。确认 Google、Anthropic、Meta、Seed、Baidu 等使用当时可见列表与日期节点；Qwen 新候选与智谱早发已经定点确认。不把暂停/恢复条件记为源清洁。代表排除 N27/144 综述、N45 质性拼例、N378 天气应用、N415 [同题 Springer 首发早于本窗](https://link.springer.com/chapter/10.1007/978-3-031-44693-1_41)口径成立；后者不转录攻击流程。重点检查标题主题回扫后，以下完整摘要确有机制差额未在作者记录承担；由作者接续必要证据，不重置已经验的两批。

| 线索 | 独立准入与需核范围 |
| --- | --- |
| [N24 SLaM](https://arxiv.org/abs/2312.14972v1) | 进入核对：固定真实产品任务的质量、时延和成本决定替换资格，不能由摘要成本倍数推通用省钱；需核调用长度、硬件、流量与评价标注。 |
| [N51 SparseCBM](https://arxiv.org/abs/2312.15033v1) | 进必要证据：按输入、子网和概念拆开读出；只有实际干预对照时才连接解释强度，保非完全因果与额外执行费用。 |
| [N58 GroundVLP](https://arxiv.org/abs/2312.15043v1) | 可进，分别核无专门 grounding 标注输入下将热图与 detector proposal 融合、新依赖成本、定位失败和可迁移条件。 |
| [N138 HLA](https://arxiv.org/abs/2312.15224v1) | 以游戏基准检验慢意图、快宏动作与 reactive executor 的角色；与快/慢单路对照，不能泛化物理安全。需同时定点查已知题名相关 workshop 或早期正文日期信号。 |
| [N248 GFair](https://arxiv.org/abs/2312.15478v1) | 仅防御性衡量：分层群体框架与开放式任务各给误差及人评边界，不给实际分类人群或决策使用。 |
| [N335 deita](https://arxiv.org/abs/2312.15685v1) | 明确入选：分离 complexity/quality/diversity 的选样和 SFT/DPO 成本，核每次对照是否同候选池、参数及评估。6K 与会后正式论文不得混用。 |
| [N432 CBBT](https://arxiv.org/abs/2312.15901v1) | 可进：模型无梯度时用查询给 prompt 调参，同时训练输出 adapter；要求 output feature 可用。与白盒更新、纯 prompt 和 API 只回文字分开，验证查询费用。 |
| [N445 SLM→ICL](https://arxiv.org/abs/2312.15918v1)、[N465 SGT](https://arxiv.org/abs/2312.15964v1) | 两项独立机制：受监督小模型的推理时证据接口，与扩散每步按概念分解调 guidance。保相关性、生成闭环、对照/成本限制。 |
| [N537 JaColBERT](https://arxiv.org/abs/2312.16144v1)、[N545 跨语 reranking](https://arxiv.org/abs/2312.16159v1) | 前者可核 hard negatives 与 monolingual index 的实际训练/分母；后者可核同任务换 query/doc 翻译方向及 ranking 质量/成本。如果正文只有同语域冠军报告或未控制 pool，降为明确有限结果，不以语言兴趣本身作为设计增量。 |

N12 单人操作与引用缺少可分离的自动算法对照；N128 社会行为只保代理条件并与 N263 不同；N188 是通用嵌入式 DNN 部署，不隐含 LLM 结构；N240/N422 若仅任务域应用需说明，无额外跨任务取舍不保；N284 目前仅小样本项目，先查是否区分 ENN 与 contrastive decoding 实际贡献；N530/N532/N549 的提示和测量信号仍需按摘要精确排除理由，不默认同报告。Replace 中 R744 GQA、R935 Moirai、R948 Diversified Preferences、R958 Agent Attention、R969 Osprey、R1009 WaveCoder、R1021 NPHardEval 为未在现有回执处置的信号，需独立核当前精确版和差额（标题相同不重审全文）。不得以所有旧同名论文均存在替代这一步。当前缺项属于正常可执行，不能签收或重标成外部终态。
