# 2023-07-20 Daily：尾补与独立日级复核

复核者：当前接力对话，非 07-20 报告作者、非 Ch29 写入者。复核 [实际报告](../../20/README.md)、[发现账](DISCOVERY.md)与下列原件，不编辑主稿、Books 或状态。

## 尾补四项

以 2023-07-19 北京时间自然日归属公告事件。实际读 `/tmp/asd-0720-primary.mZyyvE` 下 [CS 当期原榜](https://web.archive.org/web/20230719003750id_/https://arxiv.org/list/cs/new)、[eess 当期原榜](https://web.archive.org/web/20230719155027id_/https://arxiv.org/list/eess/new)、[stat 当期原榜](https://web.archive.org/web/20230719154519id_/https://arxiv.org/list/stat/new)及对应 `tail-…v1.pdf`。CS 与 eess/stat 的交叉编号只计同一精确 ID 一次。#287 的 07-13 是投稿日，实际公布看 07-19 的 CS New/eess Cross，不提前到投稿日。

| 候选 | 必要确版证据与反向对照 | 独立判定 |
| --- | --- | --- |
| CS New #161 [2307.09084v1](https://arxiv.org/pdf/2307.09084v1#page=8) | p. 4 Eq. (2) 单一可训文档查询；p. 5 Table 1 为 O(t·l²+t)，句内成本仍在。p. 8 Table 5 冻结时 AoSE/Longformer 准确率 79.1/77.7、训练时间 4:58/2:05，且最大序列 8192/4096；微调准确率方向反转为 83.5/84.1。原榜日成立，首次正文归属被具名早源反证，见下。 | 移出本窗正表，只保早源/重复记录 |
| eess New #12 / CS Cross #340 [2307.08978v1](https://arxiv.org/pdf/2307.08978v1#page=12) | §III 的基础层供固定检测后端，增强层用于人看重建。p. 12 Table I 对 x265 的帧数加权同 mAP 码率差 −53.2%，短 TVD −14.6% 与部分基线并列；Table II 同 TVD 画质按 PSNR 的完整码流 +17.6%，仅增强 −7.8%。§IV-E/Table IV 是相对 VVenC 的收看比例/传输码率盈亏模型，不计额外编码时钟；后者是独立未闭的实际工程成本。 | 保留 6，仅报告；把码率模型与未测时钟拆开 |
| CS New #287 / eess Cross #53 [2307.09378v1](https://arxiv.org/pdf/2307.09378v1#page=4) | p. 2 Table 2 同一例的 Raw/Standard/Speech WER 为 0.50/0/0.33，规范化改变被测目标。p. 4 Table 7 的 17 h、Linguaskill General 原模型/全参/软提示为 16.4/8.1/8.9，插入 1.3/2.1/2.8 逆向上升，删除 10.7/1.7/1.7；Table 8 残词只恢复 0/55/51（参考 358），不授下游评分或迁移。[后续 SLaTE 正式版](https://www.isca-archive.org/slate_2023/ma23_slate.html)不代 v1。实读 [Ch66](../../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#让-evalspec-的构念参照与信息通道逐步闭合) 中原声、原参照和转数字/去 filler 变换的分责，已有覆盖，无写入。 | 保留 6、已有覆盖；报告审阅列须收为标准完成 |
| CS New #301 / stat Cross #34 [2307.09423v1](https://arxiv.org/pdf/2307.09423v1#page=5) | Table 1 限 isoFLOP 拟合列，BC loss 的 N/D 为 .57/.43，BC return 为 .35/.65；对应 95% CI 各有交叠，另列 parametric fit 不混入。§4.3/Table 2b 的单训练 seed 30M/115B 行为克隆，随机角色/指定 human monk 为 2740/5218，均未达用于寻优的约 10k 示范者。Table 2a 的约 127k 人类目标是从头 RL 的两套外推，不是更大 BC 模型的实测。 | 保留 6，仅报告；明确两种训练和外推合同 |

**#161 早稿实物。** ReNeuIR 官方发布仓 [2023-07-05 18:15:55Z 的 Publish program 提交](https://github.com/reneuir/reneuir-web/commit/b5b30f15259b7dfc39f34f4ae0686e20a483d6c4)同时将 [具名条目链接](https://github.com/reneuir/reneuir-web/blob/b5b30f15259b7dfc39f34f4ae0686e20a483d6c4/program.md)与 [完整 PDF](https://github.com/reneuir/reneuir-web/blob/b5b30f15259b7dfc39f34f4ae0686e20a483d6c4/assets/pdfs/ReNeuIR_2023_paper_1842.pdf)放入发布分支；实际下载该提交的 12 页 PDF，SHA-256 `39ab25511c3fcc45aa6bbacfb2943c82204ecf1010bfca7f02571cf9884ea161`。对照 arXiv v1：p. 4 Eq. (2) 提取差异是求和符号排版，p. 5 Table 1 文本相同，p. 8 Table 5 全部数据行相同，p. 9 全页提取文本相同。不是摘要或 PDF 创建时间推断；仅不宣称精确互联网首发秒。只找到 12 月的独立 Archive 回放不抹消官方已提交的具名全文发布证据。不得仅以 07-27 会期为由忽略这份附件，不改写其他日期。

## 两个修订边界

- **CS #457 / stat #53 Score-Difference，保留不采用。** [TMLR 04-12 每日公告](https://groups.google.com/g/tmlr-announce-daily/c/FfXtLlD8n2k)的 New submissions 与 [04-16 周公告](https://groups.google.com/g/tmlr-announce-weekly/c/-NF8eHubEXo)同指 `dpGSNLUCzu`，已公开题名、核心摘要与论坛入口。实际打开的早期匿名 PDF（18 页，内嵌创建 03-30）与包含 §7.1 Table 2 的 25 页终稿不是同一版。实际读 [具名编辑附件](https://openreview.net/notes/edits/attachment?id=lQYj5x7Ya1&name=pdf#page=15)和 [arXiv v2](https://arxiv.org/pdf/2304.12906v2#page=15)；25 页附件内嵌创建 07-11 18:49:05Z，所查主文关键页与 arXiv v2 归一化后仅有刊头差异，§7.1 五试验低维 Table 2 是同表。创建时间证明文件可先被制作，不证明附件当日已公开；4 月公告也不能给 7 月新增表定日。OpenReview API 403/论坛挑战，未得具具体编辑版本身份的公开时间。只在有可裁日的 revision 记录、同期可验证保存体或另一新差额原件时重开；不用作当窗正面、Books 或无遗漏证据。
- **CS #430 PPOCoder，旧主表与矛盾数字不采用。** 对照 [v2 pp. 6–8](https://arxiv.org/pdf/2301.13816v2#page=6) 与 [v3 pp. 9–12](https://arxiv.org/pdf/2301.13816v3#page=9)，Table 1 completion 及 Table 4 MBPP 主读数重用，Table 2 逐语言配对的数值重用。Table 3 不是完全相同：PPOCoder 的 pass@1000 Intro/Inter/Comp/All 从 35.20/13.10/13.60/17.62 到 35.20/13.35/13.90/17.77。按两版声明的公开测试分层 1000/3000/1000，v2 加权 17.62；v3 对三格的同口径复算为 17.83，不是 17.77，无分母解释不采用。v3 正文按 PPOCoder、CodeRL 顺序写 63/68.2，紧接一句及两版 Table 4 实为 CodeRL 63.0、PPOCoder 68.2，不当新迁移结果。v3 Fig. 3(c) 将限定 Java→Python 编译反馈的 KL 开关画成单独面板，但旧版已讨论这项约束；不能用该窄消融为变动表格或通用能力背书。恢复以作者勘误、明确评估分母与重测对照为准；不采与普通代码功能无关的内容。

## 日级判定

**结论：通过，可据本独立回执签 07-20 日级 §6。** 已回读作者最终重交，初查未通过项已解除。标题和路径为 07-20、窗为北京时间 07-19；§1/§3/§4 是同一组 27 个唯一家族，20 New + 7 Replace，逐 ID 双向对照，无待审。#161 已移出 §3/§4，§5 保存 07-05 同稿与 07-19 榜日的区分。#19 只收新书面对照、#89 已写联合重加权、#469 已改为 App. B；#340 已将相对 VVenC 的码率盈亏与需另实测的编码时钟拆开，#301 已将单 seed BC 结果与从头 RL 到约 127k 的外推拆开。#287 已为标准完成，Books 已有覆盖不再与审阅状态冲突。

**来源、排除和边界。** 对照来源合同确认 §2 的 14 个每日 ID 齐全。独立从原榜重算 CS 两副本 549 槽和同指纹、eess 83、stat 63；只验证原榜结构、版本和约定主题停点，未重扫宽榜全文。机构抽核实际原件：OpenAI RSS 1,487 个可解析日期、窗内 0，不代 Research；Seed 2023 目录论文 11、博客 0，两者到末端，不代历史发布；Meta Newsroom 日切为空但 Llama 2 同期 76 页正文由首批实际原件确认；DeepMind 当窗快照首卡 07-17、Google Pubs 邻档为 Angular 列表壳、FAIR 窗前有列表，均不作历史全覆盖。其余机构按 §2 和发现账的已查边界处理；不恢复暂停源。最终 §5 区分具名早稿与外部保留，#97/#20、Anthropic 两项、#457 和机构目录缺口没有进入候选、Books 或无遗漏断言，有明确材料到达后的定点恢复条件。

候选证据复用 [首批](INDEPENDENT_FIRST_BATCH.md)、[后批](FOLLOW_ON_INDEPENDENT.md)、[七项尾批](TAIL_INDEPENDENT.md)及本回执，覆盖全部入选项。排除复核与未查范围：先用已有独立回执覆盖 #20/#97/#387，再实核 #161/#430/#457 三条新增实质信号；版本对照另抽/核 #441/#479/#483/#485/#503/#507/#517/#518/#521/#526/#530，保留 #479 的离线差异但不把未验的 EfficientFormer 当作既有 A/B。其他排除按 CS 工程观点/交互 (#90/#115/#141)、eess 数据交付 (#2)、stat 范围外 (#20) 五例分层回读，双榜重复用同一 ID 验算。对安全及超范围条目只确认范围处置，不打开相关操作内容或样例，不声称这些抽检覆盖其他排除项全文。

**Books 与校验。** 四条处置链接、实际标题锚已回读。唯一整合是 Ch29 GAtt，复用独立写后、再确认实段和标记仍在；Ch23 区域地址、Ch66 预测集及原声/参照/规范化为三条已有覆盖，无新写入。独立运行 `python3 -B scripts/validate_research.py --report papers/2023/07/20/README.md` 通过（1 份 V3）。校验只证结构；以上是具体语义复核边界。按当前授权结论落在本回执，未改主稿的状态或 §6，也未改 Books 或 Learning State。
