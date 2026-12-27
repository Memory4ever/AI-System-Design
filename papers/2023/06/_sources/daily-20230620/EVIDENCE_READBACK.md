# 2023-06-20 后续证据独立复核

复核者：本轮主协调，非日报作者。复用 [首批准入](CALIBRATION.md)、[首批五项证据及 Ch36 实际写后](FIRST_EVIDENCE_REVIEW.md)；下表是其余 14 项精确 v1 的标准复核。核对相应方法、结果与边界，不重读全部附录、后续版本或运行 artifact。

| 榜项 | 精确原件所支持的判断与核对范围 |
| --- | --- |
| #39 | [RMDT](https://arxiv.org/pdf/2306.09459v1) §§4–6 区分跨段读写槽和继承 hidden；三次运行各 10 轨迹，Walker2d Medium-Expert 84.7 对 DT 108.1，增槽四项中三项无改善；只保受限策略案例。 |
| #116 | [估计器](https://arxiv.org/pdf/2306.09618v1) §§3–5/Figs.1–6 实验先固定支持的内外距离，再对原指标与互补定义取最小；自然图像对比度变换不是表征等距控制。不升为通用评价规则。 |
| #123 | [CLIPSonic](https://arxiv.org/pdf/2306.09635v1) §2/Fig.2 和 §4/Tables 1–3 确认跨模态 prior 的分工；MUSIC FAD 19.30→13.51 与 CLAP 0.284→0.254 不同向，人评 3.87±0.24 与 3.91±0.24 不支持普适收益。 |
| #129 | [ReactGenie](https://arxiv.org/pdf/2306.09649v1) §4.2 的数据流为 300 收集、172 个目标命令、101 支持、91 正确；§4.3 的 16 名参与者不证明普遍操作能力。独立复取 [npm 发布时间](https://registry.npmjs.org/reactgenie-dsl) 的 0.0.4 为 05-30T04:45:45.747Z；保本次论文评价，不重收 parser 工程首发。 |
| #157 | [Semi-Offline RL](https://arxiv.org/pdf/2306.09712v1) §§3–4/Tables 1、3–4，局部 mask 限制探索支持；8K SQuAD 14.7 min 对 BRIO 18.8、AVG 121.0，但 SAMSum 是 8.9 对 9.3，XSum R-L 40.52 对 40.60；App.E 长 mask 反退。不作开放 rollout 选型。 |
| #164 | [E3VA](https://arxiv.org/pdf/2306.09729v1) §§3–4 的独立反传路径，Swin-L 对照 4819/10127 MB 与 box AP 86.5/87.5；同一训练路径选择已有 [Ch30 QST 段](../../../../../books/part-04-training-system/30-lora.md)，不能混用视觉与语言实证数字。 |
| #203 | [UGRO](https://arxiv.org/pdf/2306.09821v1) §3、Tables 1–2 与 §4.5 的模拟满意度准确率/宏 F1 为 78.1/21.1，BLEU 34.3/19.2 的无反馈臂未进入 50 条/系统人评；不把人评作反馈单因素因果。 |
| #212 | [Logical Reasoners](https://arxiv.org/pdf/2306.09841v1) Tables 2–3、Fig.6，联合理由与答案的目标不能用答案单项代替；EntailmentBank 25.88、落差 57.94 个百分点；不同任务的 hop 切片非单变量控制。 |
| #226 | [Energy-Based Cross Attention](https://arxiv.org/pdf/2306.09869v1) §3、Algs.1–3、App.D，条件层间更新而每去噪步重新初始化；Table 1 的对应切片 CLIP-Acc 81.1/71.2，结构距离 0.052/0.028，不等质量和成本都好。 |
| #237 | [GPT Self-Repair](https://arxiv.org/pdf/2306.09896v1) §3.2、Figs.3–5、Table 1，仅普通 APPS。Pass@t 用期望采样输出 token；反馈/修复角色及独立尝试控制不等完整端到端预算；[Ch80](../../../../../books/part-07-agent/80-reflection.md)已有同预算负控和反馈可行动性的选择依据。 |
| #257 | [GRM](https://arxiv.org/pdf/2306.09938v1) §§3–5/Figs.1–2/Table 1，用真实近邻相关性为合成文档加权；Robust04 MAP/R@1k 0.342/0.805 对 GRF 0.318/0.776，CODEC 0.848 对 Uniform 0.850，不支持答案真实性或端到端净收益。 |
| #282 | [VQA prompting](https://arxiv.org/pdf/2306.09996v1) §4/Tables 2–6，所测分支的 48.61、39.23、43.75、46.48 分属不同提示条件；更改输出格式和额外采样均不是免费或条件相同，不外推所有 VLM。 |
| #288 | [Sensorimotor Pre-training](https://arxiv.org/pdf/2306.10007v1) §§3、6/Figs.5–8，仅普通 Franka 台面对照；冻结读出 picking 43.75%，token 与整时间步或模态遮盖有可比较反退，不认证其它任务或环境。 |
| #291 | [MagicBrush](https://arxiv.org/pdf/2306.10012v1) §§3–4/Tables 2–5，Table 4 的 51/33 为 100 样本分给五位评估者后的选择数，并非每图五票。App. 的总成本近 $11k 含两类平台费用，不是标注单价乘总样本的准确账。复用发现记录里早版公开树与 v1 评价之差，不重收数据首发。 |

复核排除项：实际比较 [#348 v2](https://arxiv.org/pdf/2205.10003v2)/[v3](https://arxiv.org/pdf/2205.10003v3)、[#440 v1](https://arxiv.org/pdf/2304.11267v1)/[v2](https://arxiv.org/pdf/2304.11267v2)、[#462 v1](https://arxiv.org/pdf/2306.03421v1)/[v2](https://arxiv.org/pdf/2306.03421v2)、[#474 v1](https://arxiv.org/pdf/2306.08161v1)/[v2](https://arxiv.org/pdf/2306.08161v2)、[#477 v1](https://arxiv.org/pdf/2306.08388v1)/[v2](https://arxiv.org/pdf/2306.08388v2)的有关正文。#462 v2 更明确同容量比较并解释小模型，不新增表值或机制；#474 有实质的叙述重排，但指定配置的容量表和短序列 batch 1 的边界已有；其余三项未见拟收主张的新方法/对照。复用首批 #86/#160 排除，另查硬件类 #52/#63/#239 的归属和主题边界；不声明全部榜外来源或 492 项逐个审完。

窗锚独立复取 [23:04:53 北京时间榜](https://web.archive.org/web/20230619150453id_/https://arxiv.org/list/cs/new)，页首宣布 06-19，492 个 Abstract 条目，SHA-256 与发现记录一致。19 项都有原件及 Books 处置；本记录本身不替代机构覆盖和最终整日验收。

## 机构原目录及分页止点

- Anthropic Research 的六月精确 CDX 有 4 次有效档。实读 [06-18 08:20 UTC 末次正文](https://web.archive.org/web/20230618082011id_/https://www.anthropic.com/research)，其真实条目头是 05-24 的两篇研究；请求 06-28 回放仍落同一快照。与当前 News 的 06-13 和 07-11 正文端点分开使用，不把研究列表静态截面当作 06-19 全站公开情况。
- DeepMind 历史主机实际为 `www.deepmind.com`；复取 [06-09](https://web.archive.org/web/20230609152531id_/https://www.deepmind.com/research/publications) 与 [06-28](https://web.archive.org/web/20230628063015id_/https://www.deepmind.com/research/publications) Publications，解码后首 25 个链接次序一致，所列日期 05-29 到 01-25；下一页指向更旧记录。此目录不能代替当窗的独立发布；RoboCat 官方正文的 06-20 归属不动。[Google Publications 06-10](https://web.archive.org/web/20230610033429id_/https://research.google/pubs/)正文只有类别入口与代表性旧作，六月可用的末次 CDX 也在 06-10，不产生 06-19 论文目录覆盖。复用作者对 Google 六月 Blog 与 CVPR 具名材料的早本核对。
- [Seed 2023 英文年筛](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&query=&page_token=0&count=20&order_desc=true&publish_year=2023&research_area_id=&work_team_id=)偏移 0 实取 11 条、`total=11`、`has_more=false`，06-12/08-27 UTC 标签夹住当窗；主动偏移 11 为空。英文博客以及中文论文、博客的同年筛均空；旧 Research 及 Publications 同期 CDX 不提供必要目录记录。只声明当前目录所见，不把历史团队边界或后续站点空响当零命中。
- MODeL 粗标签与论文下载链接分开：现行 Meta 确有 June 19 页签；旧版已经有联合规划，差异是精确实验；作者的同版附件和能限定该实验公开日的端点未恢复。对其它机构，复用 [具名恢复记录](DISCOVERY.md#机构回放止点)，只把对应公开原件或同日期可切分原列表作为重开条件。腾讯按用户暂停状态未查询。
