# 2024-02-17 Daily：来源与筛选

只查 2024-02-16 北京时间自然日（UTC 02-15 16:00 起、02-16 16:00 前）。主会话负责独立校准、Books PRE/POST 和最终接受，作者只写本日。

## 官榜与首批校准

[原榜影印](https://web.archive.org/web/20240216054815id_/https://arxiv.org/list/cs/new)使用预置 `/private/tmp/asd240102-boards/20240216-20240216054815.html`。原始 SHA-256 `771e44866e74064b85ad326da7456dc33e97aa0068ef20fd171ca502a2fda33f`；解析三段 h3 均为 Fri 16 Feb 24，首尾均显示 1–692。New 366 项（#1–366），Cross 84 项（#367–450），Replace 242 项（#451–692），692 个唯一 arXiv ID。榜的公告日用于落窗；影印时间、arXiv 提交时间不代替公告日。三栏先按合同主题扫题名和相关分类，具名项再查完整题摘；不是 692 篇逐项审阅。

| 榜号和精确身份 | 初筛供独立校准 | 需要证明或排除的具体边界 |
| --- | --- | --- |
| N147 [QuRating v1](https://arxiv.org/abs/2402.09739v1) | 拟入选，`TRAIN-DATA` | 用成对判断学习文档分数，但最上层分数直接截断会伤多样性。重点核固定 30B 预算、1.3B 模型、按分数抽样和人群/来源偏差，不把评分写成普适数据质量。 |
| N297 [QUICK v1](https://arxiv.org/abs/2402.10076v1) | 拟入选，`INFER-TENSORRT-LLM` | 离线 weight interleave 把 layout 决策提前，目标是避免反量化后的 shared-memory 写回和 bank conflict；查对照的位宽、shape、GPU 与阶段，分开 kernel 与整模吞吐。 |
| N344 [Data Engineering for Scaling Language Models to 128K Context v1](https://arxiv.org/abs/2402.10171v1) | 拟入选，`MODEL-LONG-CONTEXT` | 在继续训练中把长度采样和域配比拆开，重点区分定点检索、多任务长程能力与遗忘，不能把新增 context 额度写成任意长文保真。 |
| N40 [Rethinking Large Language Model Architectures for Sequential Recommendations v1](https://arxiv.org/abs/2402.09543v1) | 代表排除 | 推荐目录内改成 item 投影和直排是有意义的任务替代，但会改变输出契约，不是开放 token 生成可删除 beam 的对照；暂未见可独立采用的通用生成系统增量。 |
| N152 [Model Compression and Efficient Inference for Large Language Models: A Survey v1](https://arxiv.org/abs/2402.09748v1) | 代表排除 | 题摘是对现有压缩家族和运行框架的分类，不见新机制、受控反证或可改现存章判断的独立证据。 |
| R645 [L4Q v1](https://arxiv.org/abs/2402.04902v1) → [v2](https://arxiv.org/abs/2402.04902v2) | 修订校准，待比确版 | 官方版本史显示 v2 提交于 02-15 11:30:08Z、入当窗 Replace；v1 属已处理观察日，不重收原低秩/QAT。只检查 v2 是否改变机制、实证或适用结论。 |

严格暂停混元，禁用 Catchup；无定点触发不扫按需项目。敏感条目只留非行动性防御判断或范围排除，不展开实现。

## 首批独立回执与 R645 处置

主会话已独立复算 692/三栏/尾 item692，读 N147/N297/N344 题摘与 N40/N152 代表排除，同意准入边界。随后实际核 QuRating v1 §§4/5、表 1–3；QUICK v1 §§3.2–4/5、图 7–8、表 1；128K v1 表 4/5、图 3/4。核实温度采样反侧、QUICK 三种数字口径与 >512 反侧、128K 预算对应的长度和域对比，细见日报 §4。只覆盖具名证据，不是 Books PRE 或日级 §6。

R645：[v1 精确 HTML](https://arxiv.org/html/2402.04902v1) 与 [v2 精确 HTML](https://arxiv.org/html/2402.04902v2)均返回 200。按 article 内标题、段落、图注、表行归一后各 147 个文本块；唯一正文文本差别是第三作者名大小写，核心机制、实验、限制与表 4 未改。主会话另已独立核表 4 一致。无实质修订，不收、不评分，不移动 v1 归属；不以 2025 正式版本覆盖此 Replace。未声称逐图像素或二进制相同。

### 第二批独立原件回执与定点改判

- **N249 FVT：排除本日贡献，保留 02-16 原榜 New。** 主会话指出 [EMNLP 2022 正式记录](https://aclanthology.org/2022.emnlp-industry.41/)。作者对比正式 [ACL PDF](https://aclanthology.org/2022.emnlp-industry.41.pdf) 与 [arXiv v1 PDF](https://arxiv.org/pdf/2402.09977v1)的八页正文，不仅是标题：§3 共享词沿用原 embedding、新词以原 tokenizer 子词 embedding 均值，PVT 随机未见项；KD 按同词表先做再迁移。表 2/3 的 ADE、LEDGAR、CoNLL03 F1 行、表 5 成本对照已经完整存在。此次有版式、删致谢、删泛化到拼音书写体系的宽泛假定及压缩讨论措辞变化，未见新的支持机制、对照或收益；不是逐字相同，但不足以收当窗贡献。仅移除本批新建的候选行和 §4，不移动任何原日期，不补 2022 报告。
- 主会话已实际核 N106 fixed 524B 与样本复用、N142 图 2 的 pair-conditioned readout、N157 表 3 NarrativeQA 的 Full Article 反侧、N275 表 3 同阈值下不同温度的双指标反侧、N363 表 2 的二目标五偏好成本边界。另已核 N98 v1 PDF §4 的 GPT-J/CounterFact 与 §5 表 1 的 GPT-2-XL 是不同模型/分母，ME-PPL 只作阈值之外的诊断代理。已同步日报 §4；不是日级复核。

## Books 实际保存与 POST 入口

主会话独立阅读两处逐字候选、直接两侧与确版原文后通过 PRE，授权只写下列位置。作者已保存两段及各自的唯一 source marker，并自读实际正文及两侧。下引为初稿；写后审阅时，作者将 QUICK 单 GEMM 峰值改为不带倍率的描述（详细台架口径保留在日报），将 Ch22 的 5B 改为继续训练 token 预算。主会话实际重读末次差分及两侧后通过，见[日报 §6](../../17/README.md#6-复核)。QuRating 对照 Ch27 的 Quality filtering 段：已载保留率分布、从域层恢复份额不等恢复域内支持、按源分位/顺序另验，保留原始差异在日报。

### QUICK：Ch49 的解码消费

在 [Ch49「先解码再乘与直接查表是不同算术路径」](../../../../../books/part-05-inference-system/49-tensorrt-llm.md#先解码再乘与直接查表是不同算术路径) 中，“非均匀weight-only码本也可仍由普通浮点矩阵核消费”段及其 any4 source marker 之后、“自定义低位kernel还可能被框架边界迫使改变消费精度”段之前。只增以下一段，不重写 any4 查表或插件接口。

> 即使仍用普通的反量化和浮点 MMA，权重排布也能省掉一次片上搬运。若按旧布局读低位码，放大成 FP16 后再写回 shared memory 对齐矩阵核，写回和下一次读取都要付费；同一 warp 访问同一 bank 的不同地址还会串行。[QUICK v1](https://arxiv.org/html/2402.10076v1)在离线打包时交错 4-bit 权重，使运行时载入的低位片段在寄存器内反量化后即可按 MMA 要求消费，省的是反量化后的写回与重读，不是整个 shared-memory 路径或反量化本身。单 GEMM 的 1.91× 峰值、4090 上 Mistral-7B 的 Decode 吞吐峰值，以及另一组 A6000/vLLM 对照须分开；很大 batch 还可能不及 FP16，也不能由此推定任何 TensorRT 版本采用该路径。须绑定打包、分组尺度与实际消费者；布局不匹配或总开销不合时，保留原 kernel 或已验 FP16。

### 长窗继续训练：Ch22 的利用率

在 [Ch22「Effective utilization 为什么不能由长度推出」](../../../../../books/part-02-model/22-long-context.md#effective-utilization-为什么不能由长度推出) 中，“‘Needle in a haystack’可以测试精确检索”段之后、“评估至少应切分”之前。只补域配比与域内长度分布的实验关系，不另写 Ch27 数据流水。

> 增加长训练样本也不必改变语料的主题权重：如果直接从全池多抽长文，长文较多的来源也会被放大；可以改为先固定各来源的配比，再在来源内上采样长样本。[128K 继续训练首版表 4/5、图 3/4](https://arxiv.org/html/2402.10171v1)在 7B 的 80K 训练设置下发现，近似的验证 loss 可以对应明显不同的远位检索结果；该训练轨迹的单针检索在约 500M–1B token 时已在 80K 有效，第 5B 配置才展示该协议下 128K 外推；10B 配置的外推还有局部退步。这不意味着其他配置只有到 5B 才可能外推，也不证明 4K 基座已学成任意长程能力，不能将单点检索认证成多证据推理。应绑定域份额、域内长度、位置配置与训练预算，独立验各距离和任务；长程收益不足或短窗能力回退时，保留原模型、保守长度或分段检索，不用标称窗口覆盖实际反退。

## 机构日期及早稿恢复

- Gemini 1.5：[官方公告](https://blog.google/innovation-and-ai/products/google-gemini-next-generation-model-february-2024/) JSON-LD 为 `2024-02-15T15:00:00+00:00`（北京 02-15 23:00）。[早报告 PDF](https://web.archive.org/web/20240215153430id_/https://storage.googleapis.com/deepmind-media/gemini/gemini_v1_5_report.pdf)重新 GET 且不跟随跳转，HTTP 200、0 跳转、`application/pdf`、58 页、4,139,827 bytes，SHA-256 `6ebd34bed5bf8cb36f282b9c4725e8082b1bcc2ff4f774b86dfdb44be616e11f`。实际响应的 `Memento-Datetime` 为 02-15 15:34:30Z（北京 23:34:30），原服务头 `Date=15:00:44Z`、`Last-Modified=14:49:00Z`、GCS generation `1708008540048003`。用 `pdfinfo -rawdates` 核内嵌 `CreationDate=ModDate=D:20240215142124Z`，与邻窗所报 `17:34:21Z` 不是同一元数据工件；以实际响应头而非请求 URL 或 PDF 编译时间证实窗前可见。PDFKit 首页为首代 1.5 Pro，不是今天短链所指含新版 Pro/Flash 的 154 页后版，也不倒用 03-08 提交的 [arXiv v1](https://arxiv.org/abs/2403.05530v1)。已把早工件交邻窗协调，不在本日报重记。
- Sora：[产品页原档](https://web.archive.org/web/20240215181732id_/https://openai.com/sora)在北京 02-16 02:17:32 有实质正文；[技术稿原档](https://web.archive.org/web/20240216004954id_/https://openai.com/research/video-generation-models-as-world-simulators)在 02-16 08:49:54 已含 latent spacetime patches 正文。官方 RSS 项的日期字段为北京 02-15 16:00，不能把影印时间当首发时刻；[发布账号帖](https://x.com/OpenAI/status/1758192957386342435)直接入口不可读，不复试平台限制。原档证实当窗可见且非后版，不单独给下界；待主会话协调书面首公开/API 时间原件或可夹住边界的同稿档案，不跨日重收。
- Anthropic 具名政策公告页面标 Feb 16，站点日期字段 00:00Z；公告正文说明分类后转介权威信息仍是将逐步试验，不披露可对比模型/系统效果，5 月欧洲更新另属窗外。实际 Research 回放跳到 02-10，未据此判本窗零。
- Meta V-JEPA 的 [博客](https://ai.meta.com/blog/v-jepa-yann-lecun-ai-model-video-joint-embedding-predictive-architecture/)与公开论文目录均只给 Feb 15、未提供时区。可见最近同期博客回放记录是 02-17 04:24:58Z，不能补实际首公开下界；[2404.08471v1](https://arxiv.org/abs/2404.08471v1)显示 02-15 18:59:11Z 的提交时间，编号是 04 月，不能当二月 arXiv 公告。与邻日仅协调身份/时间，不接管其正文。
- 机构入口的实际止点：OpenAI RSS 1,444 项，Sora 条目原时标 `2024-02-15T08:00:00Z`；Qwen RSS 44 项，02-04→03-28。FAIR p19 可见 02-21／15／14／13／12，工程月档 02-20→12；Google Research 02-16 03:55:18Z 回放无日级索引。Anthropic Research 请求 02-17 邻点实际重定向到 02-10，首卡 01-14。DeepSeek-Math、Moonshot 官网仓、ChatGLM3 的当窗 GitHub REST 请求都实际返回 403 限流，不再请求该平台时段 API，也不把 JSON 错误当空列表。Seed 2024 论文 API 游标 0→20→40、标称 52，三个当前响应均没有实体数组，末页标 false；仅说明不可清点。文心博客只见当前截面，千帆官方月档止点 02-18→06；MiniMax 英文现博客和中文末页不够回溯 2 月，后者最早 10-23；智谱官方 Research/发布说明未定位同期日段。

## 有界筛选和版本处置

按相关分类在 New/Cross/Replace 三段浏览模型/训练、长上下文与 Attention、低位 kernel、表示/生成、Agent/工具、RAG、评测与安全防御等主题标题，定点读拟入选和代表排除的完整题摘；另检查历史修订版本页、相邻版本正文差分及有首公开信号的具名早稿。到真实尾 item692 后停止扩列表，不把全部 692 项转成题摘或正文工单。正文从精确版本读到支持命题、主要对照和反侧；未做外部复现、实现审计或论文逐像素复查。

| 分层点检 | 处置 |
| --- | --- |
| N10/N37/N47/N65/N82/N98/N103/N106/N142/N147/N157 | 理论、条件隐私防御、评价、音频适配、概率推理、模型编辑、数据选择与证据检索；以官方 New 及确版为准。 |
| N164/N177/N196/N241/N275/N297/N322/N324/N344/N354/N363 | 训练驻留、视觉支持、离线多任务、敏感度、偏好、低位内核、数据适配、硬件及长窗；分开数据、任务、模型和运行条件。 |
| N234 [MWT](https://arxiv.org/abs/2402.09949v1) | [EMNLP 2023 论文](https://aclanthology.org/2023.emnlp-industry.58/)先公开相同跨词边界机制及实验，题摘未见独立当窗新增；只含本榜上榜证据。N249 的同家族差分见上。 |
| N208、C428 | N208 的 23 benchmark 综述以共性问题梳理为主，未见验证新 gate 或新协议的对照；C428 为信号恢复综述，以语音增强/音乐恢复为主，不用一般 diffusion 标记纳入多模态基础链。 |
| N108/N110/N138/N358/R656/N364 | 安全范围排除；只记录有真实系统攻击、自动化滥用或安全对齐逆转风险的信号，未阅读、提取或复现操作细节。不用这些条目支撑正文能力宣称。 |
| R496/R549/R600/R612/R614/R621/R631/R666 | 真实修订信号，按当窗 Replace 处理；分别保留 SCM 新对照、SimulMT 离线 ASR 噪声和时延分账、CoT-Influx 补消融、ZOE 分类目标/新表、ChartAssistant 微调对照、自解释计时口径、SWEA 消融/CPU 成本、语言反馈的 Touchdown 分母限定，见日报。 |
| R498 [X-adapters v3](https://arxiv.org/html/2305.07358v3) | 对比 [v2](https://arxiv.org/html/2305.07358v2) 的视觉/文本两路、mask 比例、噪声图像库及颜色示例；都在旧版，v3 主要换刊物模板和表编号，未见所查命题新增。不把榜后提交的 v4 替入本次。 |
| R536/R643/R644/R650 | 各自邻接精确版本返回 200，article 段、表、图注文本一致；不把版本号当新机制。不由文本相同断言附件相同。 |
| R597 [VLAP v2](https://arxiv.org/html/2312.08367v2) | 与 [v1](https://arxiv.org/html/2312.08367v1) 的可见差分仅一行四个结果中三处值变化（72.3→71.8、74.9→75.3、75.5→75.6），未见改变结论的新协议或发现；当窗更正只留原迹，不重收论文。 |
| R640/R654/R658/R680 | R640 新致谢；R654 主要版式/引用调整及加入已有基线结果一行，未见所提方法的表和结论改判；R658 图 3 注释补色块含义，机制/结果不改；R680 同表、表位置及术语调整，无可证新评价机制。 |
| R648 [NoisyICL v2](https://arxiv.org/html/2402.05515v2) | 与 [v1](https://arxiv.org/html/2402.05515v1) 主要限定记号和修 MRPC 简写（旧表误写 RTE）、补引用，核心 Accuracy/Macro-F1 对照未获得新的独立支持。只保数据标签纠正，不把加噪重新归当窗。 |

### 隔离的早稿线

- N219 [GRIT v1](https://arxiv.org/html/2402.09906v1) 有可核 02-16 New。题述之外实际读 §2–4、图 3/4、表 6：同模型并不使双向 embedding KV 与因果生成 KV 可交换，分别预缓存 query 与 doc 又失去相互条件；短文无明显收益，固定输出长度的延迟、Match 与 43GB→30TB 存储各算。作者 [Contextual AI Blog](https://contextual.ai/research/training-with-grit)现存版标 02-15 但字段为整日零点且 2025 改过；最近回放为 2025-10-17，无同期正文可绑定；[OpenReview](https://openreview.net/forum?id=8cQrRO9iFe)验证页停止。只在取得可校时早稿并比较这里的缓存实验口径后判断是否本日新增，不用当前博客证明哪日首发。
- N205 [Social Reward v1](https://arxiv.org/html/2402.09872v1)列 ICLR spotlight，同作者[正式终稿](https://proceedings.iclr.cc/paper_files/paper/2024/file/1f7e17e9d60e7bc692b72f41d2178b95-Paper-Conference.pdf)可对应机制，不能用终稿给首发定时。作者仓的近档只到 2025；[论坛](https://openreview.net/forum?id=tjn2YZSHUv)要求验证，无重试或绕过。仅在取得包含同一社群偏好数据/对照的早期可校时正文后比差额，不以不存在早记录作放行。
