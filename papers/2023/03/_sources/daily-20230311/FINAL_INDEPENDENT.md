# 2023-03-11 Daily：日级独立终审

复核者：非本日报及 Ch28 DSQ 段作者。读回[实际日报 §§1–6](../../11/README.md)与[发现和修订记录](DISCOVERY.md)。实数 27 个唯一材料家族，23 首发、3 重要修订、1 既有数据集的论文评价协议增量；证据与 Books 处置逐条对应。复用 Zeno 的[第二批十一项确版与书稿回读](EVIDENCE_SECOND_INDEPENDENT.md)、[DSQ 独立 PRE](DSQ_PRE_INDEPENDENT.md)及[实际 POST](DSQ_POST_INDEPENDENT.md)，不重复全面读附件。未编辑日报、作者侧记或 Books。

## 最后四项的确版原证

- [nl2spec v1 Table 1](https://arxiv.org/html/2303.04864v1#S4.T1)：36 例的 Codex 初译 16、加 ID 示例初译 21、交互 31，分母相同但人力、上下文条件不同。人修局部映射和统计初次翻译正确率不是同一干预；日报未称交互人数、成本或真实需求正确性已获普遍验证。仅报告成立。
- [Baldur v1 §3.4/Fig. 5](https://arxiv.org/html/2303.04910v1#S3.SS4) 的额外 266/6,336 约 4.2 个百分点是两次尝试对一次，作者另做尝试成本归一；失败候选预先去重，移除诊断不胜纯生成。[Table 4](https://arxiv.org/html/2303.04910v1#S3.T4) 的 8B、64 samples、无修复是 40.7%/47.5%，不是合并 Thor 的 65.7%。Ch66「Deterministic-first」已有生成候选、确定检查和确认对象的权限区别；不声称已经覆盖这个模型及预算效果。只用普通聚合，不取例题或受限内容。
- [LDGM v1 Tables 2/4](https://arxiv.org/html/2303.05049v1#S5.T2)：Sequential/Parallel 的 FID 26.69/21.59、MaxIoU 0.56/0.59；Partial/Parallel 的 overlap 54.24/54.77 是另一组反侧；C-Flags 的 retention 11.25/99.66 不是全部布局合法。§4 按字段分隔的是前向腐化，反向是共享上下文。Ch24 已有离散支持与训练/采样重验，也有统一读取不同布局角色的独立条件；覆盖的是设计判断，不是已经载入本论文的状态转移与标记实现。不另写书成立。
- [ICL-D3IE v1 Table 1](https://arxiv.org/html/2303.05063v1#S4.T1)：FUNSD 普通 ID 的 GPT-3 Standard/D3IE F1 71.52/90.32，分别是整套配置。§3.3–3.6 用标注的训练近邻更新示范，不用测试标签；保留 OCR/布局、示范、提示、解析与额外调用的账。只采用普通 ID，不用扰动评测。四件的确版日期与同核心边界见[增量准入](ADMISSION_FOUR_INDEPENDENT.md)。

## 其余证据与 Books

- [CCv2 v1 §3/App. A.2](https://arxiv.org/html/2303.04838v1#A1.SS2) 的自报/标注、同参与者多片段以及约 354/320 小时不是独立人口量；Meta 正式数据集发布日期 UTC 03-09 14:30:14 折北京 03-09 22:30，修改字段不改变归属，和本日论文协议切开。Ch66 人口、标注与组内相关的分责在现有正文。X-Pruner Table 3 的完整/去掩码为 −0.50/−1.92 点，FLOPs 少 30.3%/28.8%；VPTM Table 1 两个 CIFAR 的方向相反，均不转换为系统时延或通用同预算优劣。InfoBatch Table 2 同工作点 98.4/140.0 GPU 小时，Top-1 为 76.6±0.2/76.4±0.2；Ch27 的抽样期望/方差只覆盖原则，不证明其无放回与末段恢复实现已写。
- Cloudless 正确区分 OpenFaaS 资源与优化更新、腾讯云与自建区域环境；原 PDF §III Table III / Fig. 7 是三个小模型背景，Figs. 10–11 的同步对照是 ResNet，建议正文明确这一句分母。ACE 确版 Table 1 的 15/18 是所列 25-bin ECE 比较，不是分类正确率；Grounding DINO Table 6 的完整/去融合三列 46.7/56.9/16.1 与 45.8/56.1/13.1 符合原表，Ch23 现有局部消费者覆盖设计约束。Edge 的单流、多流、离线及两类硬件未混，晚会议版证据见[定点准入](ADMISSION_EDGE_VQ_INDEPENDENT.md)。
- 三件 Replace 都有实际增量、未复评分：BT² App. E/Table 8 的 18.3±0.4 与 21.4±0.3 对应新→新、重复只在所述模型；Style Transfer 是 v2 的拆项消融与两组不同人评（87 人/2,262 票另于 60 人），stochastic inversion 在 v1 §3.4 已有；TW-BERT v3 的 HFS 与 Tables 2–3 帧预算/层位是新差额，v2 已有 T2W。旧发现侧记 #440 宜与已正确的正文统一，明确是「新增 inversion 的消融」，不是「新增 inversion」。
- 十一项证据复用[独立回读](EVIDENCE_SECOND_INDEPENDENT.md)并已与当前正文对位，其中 RGM 建议换链至 [Ch24 分别改变退化、表示和计算主干](../../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#从基线路径出发分别改变退化表示和计算主干)，不新增书写。只一项 Books 整合：查实 [Ch28 实际段](../../../../../books/part-04-training-system/28-pretraining.md#activation-checkpointing-移动了什么瓶颈) 的 `SF-2023-ARXIV-2303-05295` 仍在 Adacc 与 rematerialization 两段之间，写后证据、旧副本原格式解码、非单改 `q1` 的实验及估算边界均保留。

## 覆盖与终态

- 读回 [Fri 10 Mar 原公告](https://web.archive.org/web/20230310165826id_/https://arxiv.org/list/cs/new)的 New 1–285、Cross 286–328、Replace 329–529 分界。DataCite 原 JSON `data.length=683`、683 个唯一 DOI、`links.next=null`，上报 `meta.total=696`；后者不充作实取量，登记不代修订覆盖。分层核 RBF coresets 的项目范围、原榜 #414 人评/题池已旧、#446 重排但诊断旧、#497 资源措辞而无新增成对工作点，另复用具名 Replace 比较和[早稿回执](ADMISSION_SECOND_INDEPENDENT.md)：#144 同题同核心 Workshop 线索缺带日公开正文，#283 同核心 ICLR 及明确历史路由停止点，不作本日无争议首发；#252 [NAVER 03-08 同核心条目](https://europe.naverlabs.com/research/publications/disco-a-toolkit-for-distributional-control-of-generative-models/)足以保留去重界限，不把现页反推逐小时首次公开。只核具名与分层样本，不全榜重扫，不打开受限条目。
- 补核 OpenAI [精确窗 CDX](https://web.archive.org/cdx/search/cdx?url=openai.com%2Fresearch%2F&from=20230309160000&to=20230310155959&output=json&fl=timestamp,original,statuscode,digest)返回两个原路径 `/research` 200，均已读回标题 `Research index` 和目录结构：[03-09 17:32:03Z](https://web.archive.org/web/20230309173203id_/https://openai.com/research) 与 [03-10 06:39:19Z](https://web.archive.org/web/20230310063919id_/https://openai.com/research) 都在北京时间 03-10，原 HTML 没有 `time` 或可用的当窗日期标记。请把这两件实物并入 §2；RSS 仅限 News，Research 仍缺能定日的研究目录或具名官方原发布，按此条件定点重开，不宣称零研究事件或全覆盖。
- FAIR 窗内首屏不代翻页，Newsroom 当窗 `[]` 仅该频道；Anthropic 档案不可界定同窗完整题录，Google Pubs/DeepMind 精确窗空，GLM/ERNIE 为实际限额，Seed 四查询到末页且只限现存官方历史结构。DeepSeek/MiniMax 仍需同期目录或具名带日原件，Hunyuan 暂停不访问。区分有邻近材料与仍需当窗原件的来源，并对 #144/#283 显式链接带日期同核心正文或确版新增的定点重开条件。以上不作正面证据、不进 Books、不支持无遗漏。

结论：通过。作者收日时同步 §2/§5/§6、上述锚点和范围措辞后复跑 V3；本复核不替代作者的完成状态变更。独立 V3 已复跑通过，只证明结构和一致性。
