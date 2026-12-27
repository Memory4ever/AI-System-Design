# 2023-04-01 Daily：发现、首批准入与恢复

北京来源窗：2023-03-31。此文件是作者记录，不是独立复核回执。

最新作者停点见[末段的主题收口](#原榜主题收口与实质更版)。下方早期的“待校准”“未写”保留为历史过程，不覆盖已入表的 26 项及四份 Books 写后结果。

## arXiv 官方日公告

- [Wayback CDX](https://web.archive.org/cdx/search/cdx?url=arxiv.org%2Flist%2Fcs%2Fnew&from=20230331010000&to=20230331195959&output=json&filter=statuscode:200&fl=timestamp,length&limit=8) 返回 UTC 2023-03-31 01:03 起的成功记录；CDX 本身不作公告内容。读取 [01:03:04 UTC 快照](https://web.archive.org/web/20230331010304id_/https://arxiv.org/list/cs/new)，另取得 [12:03:30 UTC 快照](https://web.archive.org/web/20230331120330id_/https://arxiv.org/list/cs/new)。
- 第一份页面头 `announced Fri, 31 Mar 23`，显示 `1-492` 一页完整；分段 New #1–269、Cross-lists #270–304、Replacements #305–492。抓取时间不是论文提交或首次公开时间；使用页面的公告身份。已保留[同目录原榜](20230331.arxiv.20230331010304.html.gz)，解压 SHA-256 `4aca2b74619b435a21ec844e3a8d099db6e2b2a554bda28b7738b00f8f5671b0`，与主协调取得的 origin 正文一致。
- 从跨类别宽列表按语言模型训练/后训练/解码/评估、多模态表示/生成、具身决策、面向模型计算的稀疏/并行/运行时、Agent/RAG 收窄，部分关键词为 language、multimodal、diffusion、foundation、retrieval、GPU、parallel、planning、token、compiler；标题只用于发现，完整题摘用于贡献筛选。安全边界范围外材料不打开题摘或全文。以下只列本次实际读完题摘的代表样本，未宣称筛选完成。

## 首批准入校准请求（给主线程）

| 原件 | 建议 | 日期及准入理由 |
| --- | --- | --- |
| [2303.17076v1 DiffCollage](https://arxiv.org/abs/2303.17076v1) | 拟入选，Ch24 | New #63。相对逐块因果生成，在共享重叠变量上合成多个局部模型的逐步更新，改变并行生成和跨块一致性的取舍。 |
| [2303.17604v1 ToMeSD](https://arxiv.org/abs/2303.17604v1) | 拟入选，Ch24 | New #267。定长去噪执行可改为去噪层临时合并冗余空间 token；核加速和工作量削减的组合需按同配置核查。 |
| [2303.17605v1 SparseViT](https://arxiv.org/abs/2303.17605v1) | 拟入选，Ch23 | New #268。非结构化削减 FLOP 未必改善延迟；以稠密批处理单元为窗口剪枝粒度，需比较同模型稀疏搜索和实机代价。 |
| [2303.17557v1](https://arxiv.org/abs/2303.17557v1) | 拟入选，Ch28 | New #237。少次曝光不能当作未记住；拆分训练样本的识别、回忆与后续更新中的保留，改变对遗忘的测量。 |
| [2303.17548v1 OpinionsQA](https://arxiv.org/abs/2303.17548v1) | 拟入选，Ch66 | New #233。主观选择不能沿用单一 gold/accuracy；以与分组调查答案分布的距离比较，仍需核查提示和抽样限制。 |
| [2303.16909 RetClean](https://arxiv.org/abs/2303.16909v1) | 代表性排除 | New #4。三种单元格清洗部署方案；摘要没有新检索机制、校验语义或可泛化的比较结果。 |
| [2303.17511](https://arxiv.org/abs/2303.17511v1) | 代表性排除 | New #219。关于可靠性、社会与伦理风险的议论，题摘无新的风险测量或机制证据。 |

首批五项已由[独立准入回执](ADMISSION_INDEPENDENT.md)授权取证。Books 尚未写入。

## 可复核的后续筛选

- RetClean 定点补读[精确 v1 §§2、4.2、4.3、4.5 表 1](https://arxiv.org/html/2303.16909v1#S4.SS5)：CP（100 元组）无检索/检索+ChatGPT/检索+本地模型为 97/96/97%，SM（100 元组）为 27/57/74%。前两列保持模型品牌但检索内容、提示输入和证据可得性随设置改变，原文也没分列 Elasticsearch/Faiss、有无重排、候选召回或错误来源。这个切片可作“无外部证据时不能把世界知识当企业证据”的窄示例，但不能在这份手工拼成的 12 表湖中识别某一检索设计/失败阈值；报告不把差异称作无实验。Ch76 的现有检索—生成拆分不因此改变，建议维持排除，供复核。
- 第二批拟校准（均读原榜完整题摘；未评分）：[2303.17006](https://arxiv.org/abs/2303.17006v1) #36 挑战“对话解码的信息密度更均匀即可提高质量”，待核 GPT-2/Persona-Chat 人评和控制总 surprisal（MODEL-SAMPLING）；[2303.17015](https://arxiv.org/abs/2303.17015v1) #38 把连续隐式场的生成对象从采样网格改为每例拟合的 MLP 权重，待核参数规约与形状/动态证据（MULTIMODAL-GENERATIVE-PARADIGMS）；[2303.17396](https://arxiv.org/abs/2303.17396v1) #181 把 offline 初始化到 online replay 后的初期策略崩溃与渐进适配区分，待核数据 diversity 与同预算反侧（MULTIMODAL-EMBODIED-VLA）；[2303.17561](https://arxiv.org/abs/2303.17561v1) #241 让模态内相似度显式改变 CLIP 正负配对量尺，待核实际 soft targets 效果（MULTIMODAL-REPRESENTATION）；[2303.17590](https://arxiv.org/abs/2303.17590v1) #256 用可控合成样本检验属性/关系能否改善而保留原零样本能力（MULTIMODAL-REPRESENTATION）；[2303.17600](https://arxiv.org/abs/2303.17600v1) #264 从“每回合复位或永不复位”改为不可逆事件触发的有限复位，需分别验重置与泛化（MULTIMODAL-EMBODIED-VLA）。
- 后续代表性排除建议（同样读完题摘）：[2303.17161](https://arxiv.org/abs/2303.17161v1) #96 只证 TOPv2 固定解析树词表下合并生成单位的局部结果，树结构可预枚举不代表通用 LLM token 决策；[2303.17183](https://arxiv.org/abs/2303.17183v1) #103 语料覆盖说明但题摘未提供会改变预训练配比或去重选择的比较；[2303.17503](https://arxiv.org/abs/2303.17503v1) #212 棋局模拟批处理，不把 GPU 环境吞吐等同策略更新吞吐或大模型训练瓶颈。上述仅为样本，其他已读题摘和 Replacements 尚待完成归并。

## 同期官方机构及日期边界

- [OpenAI News RSS](https://openai.com/news/rss.xml) 的共用 XML 已解析 1,492 个带 `pubDate` 项；原始范围换算北京为 2015-12-11 至 2026-12-23，3 月 31 日无条目（3 月 28 日～4 月 2 日均无）。仅 News 可见切片，由 [Research Milestone](https://openai.com/research/index/milestone/) 定点补检；并非历史 Research 完备存档。
- [Google Research 2023-03 Blog](https://research.google/blog/2023/03/) 名义 3 月 31 日的 [ViT-22B 博文](https://research.google/blog/scaling-vision-transformers-to-22-billion-parameters/) 是既有 [2302.05442v1](https://arxiv.org/abs/2302.05442v1) 的说明；以带时区的 Atom 为准，主线程得到这篇的北京归属为 04-01，此处不算 03-31 命中。DeepMind 当前 `/blog/?year=2023` 实际页首 2026-12，未获同期归档；Google Pubs 同期范围尚未核毕。
- 北京本窗 Google 原 Atom `2023-03-31.google.atom.xml` 读完 1 项：[DataPerf 2023 challenges](https://research.google/blog/data-centric-ml-benchmarking-announcing-dataperfs-2023-challenges/)，`published=2023-03-30T10:05:00.000-07:00`，转换为北京时间 03-31 01:05。触发 [SRC-MLCOMMONS 原公告](https://mlcommons.org/2023/03/dataperf-the-leaderboard-for-data/)；同一挑战批次不另计家族。与 [2022 预印本 v1 §§2.2、3、3.1–3.3](https://arxiv.org/html/2207.10062v1#S2.SS2) 比较：固定被训模型、按数据选择/清洗/估值来比较及 Dynabench 挑战设计早有；本窗新的是第一轮具体可参赛批次和平台规则入口，而文字未证明切换成可在隐藏数据执行容器的全量版本，也没有该轮结果。建议校准排除为赛期/运营事实、既有机制的落地，不把原方法重列；如需保留为指定发布事件，范围只限普通的视觉/语音选择、视觉送审标签和 NLP 数据采购。限制范围内的其他赛道不进一步读取或纳入。
- [Meta AI Blog 第 15 页](https://ai.meta.com/blog/?page=15) 03-31 指向[官方 VC-1 / ASC 发布](https://ai.meta.com/blog/robots-learning-video-simulation-artificial-visual-cortex-vc-1/)；博客明确署日 03-31，分两个独立家族。VC-1 是人类视频预训练表征、任务级策略与适配的分离；ASC 是仿真中训练基础技能之外的协调和纠偏，实机受限检验。拟校准这两个机构公开事件；分别用 [2303.18240v1](https://arxiv.org/abs/2303.18240v1)、[2304.00410v1](https://arxiv.org/abs/2304.00410v1) （题摘均已读）作精确后续证据，不把论文提交或后续公告改填成 03-31。ASC 最新摘要明显多于 v1 的实机环境，审阅不得混版。若作者项目页早于 Meta 博文，只保留当日独立发布事件的实际变化。
- [DataCite 辅助查询](https://api.datacite.org/dois?query=client.id%3Aarxiv.content+AND+registered%3A%5B2023-03-30T16%3A00%3A00Z+TO+2023-03-31T16%3A00%3A00Z%5D&page%5Bsize%5D=300&page%5Bnumber%5D=1)：共用快照 `20230331.datacite.json.gz` 的 1～3 页、706 条及原查询已核，仅用于 v1 检索/交叉核查日期，不代替官方日榜。首批五项都具有同名 findable DOI 登记（UTC：DiffCollage 00:54:35、ToMeSD 01:09:25、SparseViT 01:09:26、Recognition 01:08:14、OpinionsQA 01:07:59），以官方日榜为主证。VC-1 不在本日注册快照中；这不否定 Meta 同日发布。

## 机构快播及修订新补校准

- 精确 CDX 北京 03-31（UTC 20230330160000–20230331155959）中 OpenAI Research、Anthropic Research、DeepMind Research、FAIR 旧题录、Qwen、DeepSeek、Kimi、Z.ai、ERNIE 以及 MiniMax 英文/中文为 11 个 200 空索引；Google Pubs 唯一[当日捕获](https://web.archive.org/web/20230331154145id_/http://research.google/pubs/)已成功重放，看见 Angular Publication database 壳与明确 JSON 路径，而[实际索引载荷](https://web.archive.org/web/20230331154145id_/https://research.google/static/data/publications-c25c9c1bcbc3d0da1efd13ed21f4ae5974229050deddb03832a1f4d9f2b68c49.json)同年定点 CDX 空且重放 404，不能宣称可查完整目录。[Seed 年档](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&page_token=0&count=20&order_desc=true)四组 11/0/0/0，无下一页，按 PublishDate 本日 0。已捕获的 ERNIE legacy Git 图同窗零提交，非完整研究页。Anthropic [同年 05-27 捕获](https://web.archive.org/web/20230527043826id_/https://www.anthropic.com/research)可见 03-16 与 05-04 邻项，仅做可见切片。Qwen 04-11、DeepSeek-Coder 10 月和 MiMo 2025 日期只限制具名路线，不冒充组织首发。
- **拟入选本窗修订：SigLIP v2（Replace #471）。** 实读 [v1](https://arxiv.org/html/2303.15343v1) 与 [v2](https://arxiv.org/html/2303.15343v2) Fig. 1 伪代码，唯一可见语句差异是 logits 的相似度项由负号改为正号；标签矩阵仍为正对角、负非对角并乘 logit 进入二元 logistic loss，§3.2 正文 v1 已描述正确方向，因此按 v1 伪代码实现会将相似度梯度方向反转。作者在 v2 摘要页记“fix typo in pseudocode”，但这具体改变可复现实现，不把 v1 训练方法、TPU 性能或分类精度当本窗新证据，也没有证据说作者运行用过错误符号。候选走重要修订而非重复评分，唯一 owner `MULTIMODAL-REPRESENTATION`。先校准是否正文只需附读法、不新增独立章节段。
- **拟入选工件发布：ChatGLM-6B 首批 P-Tuning v2。** [GHArchive 02Z](https://data.gharchive.org/2023-03-31-2.json.gz) 的 `28107450891` 是公开 `THUDM/ChatGLM-6B refs/heads/main` push，UTC 2023-03-31T02:46:51Z（北京 10:46:51），head `a100769153b8718288d8825c28e003e1af87077c`，同一事件的 commits 明列实质新增 [968a306](https://github.com/zai-org/ChatGLM-6B/commit/968a30672ab90b6d0f3b6be9a098db567b34e06f)，该补丁才正式加 ptuning 目录的训练与评估入口。post tree 的 [main.py](https://github.com/THUDM/ChatGLM-6B/blob/a100769153b8718288d8825c28e003e1af87077c/ptuning/main.py#L107-L119) 将 prefix 专用参数与低精度主干设置分开；[当日 08d8801](https://github.com/zai-org/ChatGLM-6B/commit/08d880141d7450099a579e00877e3318be26da5f)只定点改加载参数，不确认每个后续提交的公开日或真实成功。需核冻结范围、权重/配置配对、原始 P-Tuning v2 已有方法与本次工件差别；不将旧方法算新，也不外推显存或兼容性。
- Replace 抽查：实核对应版完整题摘/当前版本史，FlatFormer v1/v2 核表中主精度/时延对照不变、变化集中在参考和项目页，留作建议排除；LLM-Planner v2/v3 仍读同一 ALFRED 输入/指标，不凭相同摘要签无实质变化；MaMMUT v1/v2 差分仍有同一两次 decoder pass，已抽正文表格原数值没变，但文字/位置编码解释差异还需局部归并；其余 v2/v3 版号作为原榜 Replace 线索，不从版号本身推独立新增。

## 机构补检和 ChatGLM 交接

- 同一仓当窗捕获历史以 `[1680192000,1680278400)` 过滤，ChatGLM 21 条 ancestry（含分支及合并），ERNIE 捕获的 legacy 分支 0。另从[08Z 原小时流](https://data.gharchive.org/2023-03-31-8.json.gz)读到公共主支事件 `28112821362`，08:32:42Z（北京 16:32:42）发布 [08d8801](https://github.com/zai-org/ChatGLM-6B/commit/08d880141d7450099a579e00877e3318be26da5f.patch)，只移除 `AutoModel.from_pretrained` 的 `revision=True`，未锁定后续每次实际解析到的模型、未证明所有加载错误消失。[10Z 原小时流](https://data.gharchive.org/2023-03-31-10.json.gz)公共主支事件 `28115244289`，10:13:29Z（北京 18:13:29）发布 [893706a](https://github.com/zai-org/ChatGLM-6B/commit/893706a82d5529e6a99861c31335c99b440f8842.patch)，数据参数入口允许仅提供 `test_file`，训练示例输出路径另改名；允许通过参数门不等整个测试脚本运行或评价效果。对 `73f4fe1` 的确版补丁（改验证文件和去掉十样本预测上限）查了 12Z 小时流未命中公共主支；仅保留具名时间线索，不把 Git 作者戳当发布。上述变化属于一份 P-Tuning 工件家族，不另计三个候选。
- [同期 HF 模型 c949d03](https://huggingface.co/THUDM/chatglm-6b/blob/c949d031528dc3fd166ee0757f715674804809a7/modeling_chatglm.py#L789) 的仓历史字段为 `2023-03-30T17:13:32Z`，只定位对应代码，不当实际公开时刻或训练脚本的锁定依赖。`pre_seq_len` 有值时，构造器先冻结已有的 `ChatGLMModel` 参数，再创建新 `PrefixEncoder`；`get_prompt()` 产生逐层前缀 K/V，并转入实际 dtype。这个边界不可推广到所有包装模块。原 tag 前缀训练可选量化主干、回升 prefix encoder 到 float，评价 README 指定对应 checkpoint；[既有 P-Tuning v2](https://arxiv.org/abs/2110.07602)已给深层前缀方法。本窗可核的新增仅是原仓的具体训练、评估入口与跟进加载/输入修正，不采用宣传显存，不证明已实际运行或所有软硬件配置兼容。拟 `2 + 2 + 1 = 5`，发布/正确性变更定点深审，暂不写 Books。
- 追加原样查询 [Anthropic News CDX](https://web.archive.org/cdx/search/cdx?url=www.anthropic.com/news&from=20230330160000&to=20230331155959&output=json&filter=statuscode:200&limit=6) 和 [Meta 新 Research CDX](https://web.archive.org/cdx/search/cdx?url=ai.meta.com/research/&from=20230330160000&to=20230331155959&output=json&filter=statuscode:200&limit=6)，均 HTTP 200 `[]`。另实取 [Meta Newsroom](https://about.fb.com/wp-json/wp/v2/posts?after=2023-03-30T16:00:00&before=2023-03-31T15:59:59&per_page=100&_fields=link,date_gmt,title) 返回 2 条：UTC `04:30:40` 文化报道在窗内，`17:08:08` 商业应用在窗外；按独立 `date_gmt` 字段过滤，不假定 API 查询参数和 UTC 一致。Newsroom 不能替 FAIR 题录，也不否定同日原作者 VC-1/ASC。

## Ch26 复位预算写前提案

唯一 owner `MULTIMODAL-EMBODIED-VLA`，[`Reset-free 学习必须把可逆性当作环境合同`](../../../../../books/part-03-multimodal-world-models/26-multimodal-embodied-vla.md#reset-free-学习必须把可逆性当作环境合同)第二段（`恢复动作、oracle 和隔离试验会增加环境建模与操作成本`）之后、`可自动复位还不等于已经允许自动改写整个实验` 之前。现有上文已讲物理可逆性、oracle 与停止条件，后文讲固定试验接口；只补训练时何时付出环境复位、以及曲线按哪个预算比较。[独立 PRE 已通过](SECOND_ADMISSION_AND_PRE_INDEPENDENT.md)，获准单段已实际保存、待独立 POST，未触及其他 Ch26 段落。

> 可逆性检查之外，训练还要决定**何时付出一次环境复位**。与每回合或固定步数复位相比，可用最近状态多样性不足作为环境可能卡住的代理，在预先限定的训练环境中请求复位；低多样性既可能是卡住，也可能是重复有效动作，不能用它证明物理不可逆。[Sawyer-Peg 的有限对照](https://arxiv.org/html/2303.17600v1#S5.F7)中，频繁复位的基线按环境步较快，但按已用复位次数对齐后几条曲线接近。报告应分别记训练交互步、复位次数和代价、终点成功，以及在独立 held-out 场景的冻结策略表现；这不是实机复位自治或执行安全。代理不准或人工成本/恢复支持不明时，回到固定间隔、外部复位或停止试验，不把训练触发器授予部署控制权。<!-- source-family:SF-2023-ARXIV-2303-17600 -->

## 另一批更版确版对照

原公告的 Replace 序号与前后版本原文下列逐项对读，只针对方法、主比较或复现规格，不将整栏变成待全文审阅的队列。

| 公告 / 旧新版 | 作者差额与拟校准处置 |
| --- | --- |
| #361 [Paraformer v2](https://arxiv.org/html/2206.08317v2) → [v3](https://arxiv.org/html/2206.08317v3) | **拟排除本次论文修订。** 预测长度后并行解码、CIF 和训练 sampler，AISHELL/工业任务及 V100 RTF 的比较均原有；v3 在实验段加 FunASR 公开仓链接，未验证该日有当版运行原件或新机制，不能把摘要已有倍率改成新测。 |
| #399 [CODA-Prompt v1](https://arxiv.org/html/2211.13218v1) → [v2 §§5–6](https://arxiv.org/html/2211.13218v2) | **拟重要评价修订。** v1 已有多随机任务顺序、20% 训练内验证，不能说 v2 发明这些条件；v2 实质换了报告的 Table 4 和平均值/标准差：全量 `76.66/1.60` 改报告 `75.45±0.56 / 1.64±0.10`，去正交项 `73.11/1.39` 改 `70.66±0.60 / 1.74±0.25`。旧稿无正交的遗忘代理反而较小，v2 在平均值上不再同方向；差很小，不证显著、没有复现实验。只采影响复现的评价口径与旧结论不可沿用，不把新版数值归因于未公开修改。 |
| #402 [FLIP v1](https://arxiv.org/html/2212.00794v1) → [v2 §4.1](https://arxiv.org/html/2212.00794v2#S4.SS1) | **拟重要验证修订。** 遮蔽后调 batch、短时无掩码再调与主要 scaling 表已在旧稿。v2 增 [OpenCLIP](https://github.com/mlfoundations/open_clip) 重实现的内存口径说明：256 GPU 设置的 0/50/75% 遮蔽报告 25.5/23.9/24.5G，作者用近似相同占用说明 batch 配平，非单调降低；没有分离报告 per-device/peak 的必要字段，不替 TPU footprint 或固定 batch 的省存比较，也不推部署。 |
| #406 [LLM-Planner v2](https://arxiv.org/html/2212.04088v2) → [v3](https://arxiv.org/html/2212.04088v3)；#469 [Text Structuralization v1](https://arxiv.org/html/2303.14956v1) → [v2](https://arxiv.org/html/2303.14956v2) | **拟排除。** 精确两版正文标题、段落和表逐对象提取一致（未用哈希替语义比较）。原本的按环境反馈重新规划、原任务输出结构验证分别仍是旧方法；外部纯格式改动不增加当窗有效性证据。 |
| #408 [ULIP v1](https://arxiv.org/html/2212.05171v1) → [v2](https://arxiv.org/html/2212.05171v2) | **拟排除。** 主三模态对齐与单模态消融均已有；ScanObjectNN SSG ALL 的 P+T/P+I/P+I+T 同为 44.9/35.3/55.7，在新稿重排表及重述边界不等新实验。没有据此说所有 3D 几何不变。 |
| #415 [DiHT v1](https://arxiv.org/html/2301.02280v1) → [v2 Table 5](https://arxiv.org/html/2301.02280v2#S4.T5) | **拟重要修订。** 过滤、蒸馏、难负例联合机制原有；v2 新加多种 shift 比较，同 PMD 63M、ViT-B/16 的组内 CLIP→DiHT ImageNet-A 35.5→54.3、ObjectNet 38.5→52.8。联合处理对照不能隔离三组件；LAION-CAT 与 LAION-2B 数据量/分布不等，不能替同模型成本或普适稳健性证明。 |
| #492 [MaMMUT v1](https://arxiv.org/html/2303.16839v1) → [v2](https://arxiv.org/html/2303.16839v2) | **拟重要复现规格修订。** 主模型和双 pass causal/contrastive 分工未变，TubeViT 部分主要是位置文字精简；模型配置和消融开头两处把同一 ViT-Base 4k batch 对照的文本 decoder 从 350M 改报为 128M，主数值表并未随之改。只修复现身份，不称 128M 更快或原实验已经独立重跑，也不把大模型的 1B decoder 误改。 |

## 语言模型训练记录与空间生成补检

从同一原榜 New/Cross 补读完整题摘；以下是局部作者建议而非准入签核。定点补读仅为拆开贡献与标题、识别是否存在实证对照；其余实验不预称已审。

| 榜位 / 精确原件 | 范围与拟判断 |
| --- | --- |
| #243 [BloombergGPT v1](https://arxiv.org/html/2303.17564v1#S4) | **拟入选限训练记录**（`TRAIN-PRETRAINING`）。单个领域模型指标不能证明最佳配比；论文区分 709B 可用语料、最终检查点实际见 569B，以及再往后跑到 146,000 步后选回 139,200 的决定。Fig. 2 特意不画被回滚的分支，不把幸存路线或 LR/加 dropout 的关联当成稳定训练因果。域内/通用评价可并列，但没有同规模纯通用、纯域内、同预算数据混比的控制，不从不同基线推无代价专业化。发行商[新闻稿](https://bloomberg.com/company/press/bloomberggpt)只显示纽约日期 March 30、现在指向 arXiv；直取页面 403，未取得带时区发布字段或更早全文。用确版官方 03-31 日榜与 [DOI 原件](https://api.datacite.org/dois/10.48550/arxiv.2303.17564)（`findable`, `arxiv.content`, `registered=2023-03-31T01:08:26.000Z`）锚定可审 arXiv 正文，不把新闻稿日期改成北京时间点、不称全球首发；若得更早可公开同版正文，仅重开此家族。 |
| #105 [LayoutDiffusion v1 §§3.2–3.4、4.5](https://arxiv.org/html/2303.17189v1#S4.SS5) | **拟入选**（`MULTIMODAL-GENERATIVE-PARADIGMS`）：图像网格与布局目标共享几何参数，让对象条件参与跨注意力，而非只拼接整体框文本。Table 2 压低 FID 并改善部分布局评估，DS 多样性反向；窄核能否改变布局控制与多样性的预期，不称精确满足所有目标或普遍优于其他生成路线。 |
| #232 [PAIR-Diffusion v1 §§3.1、4.1](https://arxiv.org/html/2303.17546v1#S3.SS1) | **拟入选**，只读普通非人像对象：把掩码/类别与参考区域外观作为两种独立可替换输入。局部编辑 Table 1 中 PAIR 的外区 L1/内区 SSIM 与 copy-paste、inpainting 并不全面胜；不把 mask 变成独立像素保真证书，需区分外观编码和普通参考图权限。 |
| #239 [DDP v1 §§3.3–3.4、Table 5e](https://arxiv.org/html/2303.17559v1#S4.SS5) | **拟入选**（`MULTIMODAL-REPRESENTATION`）：密集标签不是只作固定判别头输出，可作为带噪可迭代状态；同一 ADE20K / Swin-T 路径的 1、3、4 步是 46.1、47.0、46.8 mIoU，FLOPs/FPS 随步数升／降，不支持“步数越多越精确”或采样方差已校准为不确定性。 |
| #262 [Pose-guided view synthesis v1 §§3.2、4.4](https://arxiv.org/html/2303.17598v1#S4.SS4) | **拟入选**（`MULTIMODAL-GENERATIVE-PARADIGMS`）：沿已给相机几何限制跨视图读取，同一 Re10K 对照的无约束 attention 与极线约束 FID 81.37→69.63。相机本身不是模型估出；超分支路更好的 FID 与较差的 warp 一致性可以同时发生，生成不可见区也不是新观测。 |
| #263 [vid2vid-zero v1 §§3.1–3.3、4.3](https://arxiv.org/html/2303.17599v1#S4.SS3) | **拟入选**（`MULTIMODAL-GENERATIVE-PARADIGMS`）：重用冻结图像权重、在推理重构跨帧注意力并逐片优化反演条件；车辆/自然场景的组件消融主要是可视证据，32 段评偏好不能证明任意时长一致或无运行成本，不取受保护影像或示例音频。 |
| #92 [Discriminative class tokens v1 §3、Table 2](https://arxiv.org/html/2303.17155v1#S3) | **拟入选仅普通分类生成。** 用外部分类信号训练一个输入 token，而非全模型微调；分开同一分类器给生成图打分与用合成样本训练、在真实保留集测试的证据。优先通用 ImageNet 类与成本，不读/采用利用模型抽取私人训练信息的分支。 |
| #61 [DERA v1](https://arxiv.org/abs/2303.17071v1)、#234 [DAE-Talker v1](https://arxiv.org/abs/2303.17550v1)、#257 [Forget-Me-Not v1](https://arxiv.org/abs/2303.17591v1) | **分层代表项**：DERA 目前仅见特定医疗任务验证和角色式自评，不采用其临床结论、不进一步读；DAE-Talker 的本次证据依赖真实脸部驱动，不开生成工件或自由复用身份；Forget-Me-Not 如只考普通对象，须独立判断其对固定 prompt 的行为抑制是否提供足够新评价，不能称训练数据已删，不读去限制或不当生成路径。 |

## 原榜主题收口与实质更版

以留存 01:03:04Z 原榜一页的 New #1–269、Cross #270–304、Replace #305–492 分栏重取标题，范围是视觉／语言基础模型目标和表示、训练/推理成本及稀疏执行、Agent 普通模型调用与评价，以及有具体差额信号的修订。不逐篇读通用应用，不扩大到安全边界外。下列是阶段性记录；[原 26 项独立证据复核](FINAL_INDEPENDENT.md)复用不变，[尾批准入](TAIL_INDEPENDENT.md)的 14 个首版和 4 个更版已经实际写入[日报 §§3–4](../../01/README.md#3-候选与判断)。当前 44 项。主题筛选止于原榜 #492 与下列具名精读，不称全文覆盖；§2 源内作者检查已收口，日级须再核尾批与排除。

尾批补充日期：实际[原榜](20230331.arxiv.20230331010304.html.gz) #32 和 #251 绑定对应 v1，[PopSparse DOI](https://api.datacite.org/dois/10.48550/arxiv.2303.16999)原字段 `registered=2023-03-31T00:52:37.000Z`、[HuggingGPT DOI](https://api.datacite.org/dois/10.48550/arxiv.2303.17580) `2023-03-31T01:08:50.000Z`，均 `findable`、关系 `arxiv.content`。HuggingGPT repo 元数据中的日期未提供可裁北京时间的同核心全文公开证明；PopSparse [厂商后续 04-17 博文](https://www.graphcore.ai/posts/accelerating-block-sparse-matrix-multiplication-on-ipus-with-popsparse)不改此原榜归属。不得把 DOI 字段当公告时刻、把论文公告当仓代码首次公开或据后期版本补参数。

### 终审后有界查漏

在同一原榜加查 decoder/语言对话模型、操作部件表示、视觉编码/解码预训及普通声音条件。以下不重开既验的 44 项。[六条独立裁定](LAST_SCREEN_INDEPENDENT.md)通过前五项确版及仅报告，Cross #299 的确版标准证据通过，定日条件见下文；六项已实际同步[日报 §§3–4](../../01/README.md#3-候选与判断)，总数 50。

| 原榜项 | 已读确版的限定差额 |
| --- | --- |
| #173 [LiT Decoder v1 §§4–5](https://arxiv.org/html/2303.17376v1#S4) | 主表同冻结 ViT-B/16 的单/多任务比较，ImageNet 83.7/82.8、Flickr30k 50.0/54.6，另有 COCO 118.8/118.7；不能把平均相抵读成全任务一致。单任务调参投入更高，多任务训练数据及目标也不相同。拟 6，只采共享 decoder 的任务得失。 |
| #248 [Elastic Weight Removal v1 §§2–4/Table 1/Figs. 2–3](https://arxiv.org/html/2303.17574v1) | 对反例任务向量使用近似 Fisher 权重而非统一减法；WoW-seen 同 Flan-T5-base 的 Critic 24.3→18.1、Q² 76.2→78.0，但摘录 Density 12.4→13.5。去摘录的独立专家不能同单支当等训练成本；不认证普遍忠实、配权真因果。拟 6。 |
| #245 [CodeGeeX v1 §2.4/Table 4](https://arxiv.org/html/2303.17568v1#S2.T4) | [2022-10 确版 README](https://github.com/zai-org/CodeGeeX/blob/eec507815110b18c99b6acfb85ba5be905cdef9d/README.md)已有 13B/850B、五语言 HumanEval-X 及普通生成/翻译结果；[2023-03-28 确版 README](https://github.com/zai-org/CodeGeeX/blob/23ee51505a2bcd34d59d2e271b22e5bd91475462/README.md)已有 2022-12 量化与并行发布、27→15 GB，不重列这些。论文是 A100 同模型 `L=512` 的表：PyTorch FP16→INT8 `27.6→16.1 GB` 但 `14.35→37.38 s`，FastTrans FP16→INT8 `26.3→15.2 GB`、`10.21→6.35 s`。模型位宽与执行后端作用不同；可作此前所见原件未给出的定点反例，不能套用通用服务提速。限普通编程。 |
| #16 [PartManip v1 §5.3/Table 5](https://arxiv.org/html/2303.16958v1#S5.SS3) | 已知零件标准化是训练专家的额外可见量，供普通视觉学生蒸馏；同一 OpenDoor 专家消融的跨类增量大于同类两组，并不意味着部署可读专家状态或通用安全。若作为课程证据，限普通对象仿真及两种观测权限。 |
| #146 [MAEIP v1 §4.3/Table 7-B](https://arxiv.org/html/2303.17316v1#S4.SS3) | 同 CSformer-T 检验 encoder-only 34.00 / decoder-only 34.17 / shared 34.28 dB，与从零 33.78 dB 分开；两阶段 34.25 与同时预训练很近。只证所测去雨的 encoder/decoder 监督分工，不当通用视觉底模决定；建议以此判断是否需要单列而非架构演示。 |
| Cross #299 [Prefix Audio Captioning v1 §3.3/Table 4](https://arxiv.org/html/2303.17489v1#S3.SS3) | 冻结 GPT-2，同一受测模型报告全量时/全局映射前缀 `.455` SPIDEr、部分/无映射组另有 `.440/.413` 等，不可直接比较不同输入媒体或 claim 音源事实；[IEEE 正式稿](https://ieeexplore.ieee.org/document/10096877/)标 2023-05 加入。仅普通环境声音的文本方法与对照，不读媒体；与 PACT 独立，不借另一报告的早期重复裁定。 |

同轮代表性排除：#54 的核心评价与音乐和乐器任务混合，这里没有可独立采用的普通声音限定证据；不获取媒体。#106 的主命题依赖驱动真实人脸的合成配对，不进一步取工件；#116 是特定 HAR 三维卷积与 FPGA 的编译适配，不从峰值称通用基础模型效果；#175 是固定 RGB-T 任务互补缺帧，题摘没有可移植到本窗主线的独立条件；#183 的局部到全局 OT 管线只读到受限分割人口，不拿伪标签当无需外部先验；#204 的视觉训练后闭环另需真实力/力矩，不能证明仅视觉部件策略。无正面采用或 Books。

### Cross #299 v1 定日

- 身份：留存原榜 #299 仅作线索；[arXiv 原版本史](https://arxiv.org/abs/2303.17489)给 v1 `Thu, 30 Mar 2023 16:01:28 UTC`，唯一 v2 显示 `Tue, 4 Apr 2023 07:39:28 UTC`。以 `America/New_York` 换算，v1 提交于 03-30 12:01:28 EDT，尚未过周四 14:00。依[载有 2023 假期表的官方日程](https://github.com/arXiv/arxiv-docs/blob/f5ae15ba6afd7151d45e950355595a2fc0875458/source/help/availability.md#L10-L51)，该周四无列出延期，最早名义公告 03-30 20:00 EDT，即 **03-31 00:00:00Z / 北京 08:00:00**。提交不等公告，日程也不证明已经公告。
- [精确 DataCite DOI 原件](https://api.datacite.org/dois/10.48550/arxiv.2303.17489)的 `data.id` 与 `attributes.doi` 同为 `10.48550/arxiv.2303.17489`，`publisher=arXiv`，`state=findable`，`relationships.client.data.id=arxiv.content`，唯一 `dates` 的 `Submitted/v1=2023-03-30T16:01:28Z`。同一作品 DOI 的 `registered=2023-03-31T01:06:02.000Z`，早于 v2 提交；当前 `version=2` 不是登记时的版次。按公告后才发号的规则，该字段提供 **北京时间 03-31 09:06:02** 的上界。不用 `created`、`Updated/v1` 或月份 `Available` 替代登记。
- 两界有序且完整落于北京 03-31；`python3 -B scripts/arxiv_publication_date.py - --arxiv-id 2303.17489v1` 对原 JSON 回 `bounded`，`bounded_bjt_date=2023-03-31`、`reasons=[]`。只限定 arXiv v1 公告日期，不声称全球首次或精确公开时刻。已见 [IEEE 官方页](https://ieeexplore.ieee.org/document/10096877/)的入库日期为 2023-05-05，不改上述结论。

下列条目为前轮收口的历史记录，已有结论以独立回执和同期日报为准，不形成新待办。

- **已读完整题摘，新增需校准：** New #32 [PopSparse](https://arxiv.org/abs/2303.16999v1)为编译期固定/动态稀疏比较，不能从 IPU 稀疏度跨 GPU 推性能；#251 [HuggingGPT](https://arxiv.org/abs/2303.17580v1)只核普通任务的模型挑选、交接、指标和出错原因，不能把成功示例签成可靠自治。两项已请主协调独立核。
- **其余明确的主线题摘、尚待独立准入：** #10 [Dense SSL](https://arxiv.org/abs/2303.16947v1)隔开背景耦合与位置偏差；#29 [Video Grounding](https://arxiv.org/abs/2303.16990v1)由松配对字幕取代空间/时间标注，需用相同可见标签的对照确认；#87 [SNCLR](https://arxiv.org/abs/2303.17142v1)让其他实例的软邻居变成加权正例，与本窗 SoftCLIP 的跨模态软目标分开；#91 [MixedAE](https://arxiv.org/abs/2303.17152v1)有朴素混合反退与 patch 同源恢复；#99 [Mutual Learning](https://arxiv.org/abs/2303.17169v1)用类查询读不同视觉内容，与输入同一全局视觉提示给所有类有可核对的差异；#121 [Kaizen](https://arxiv.org/abs/2303.17235v1)允许分阶段读已可得标签，需确版区分旧类和当前类暴露以及累计预算；Cross #295 [WavCaps](https://arxiv.org/abs/2303.17395v1)只审普通环境声音的派生文本过滤和可匹配训练对照，不下载音频或将数据集数目直接当贡献。以上均已读原榜完整题摘。
- **已读题摘的非入选边界：** #13 受限最小二乘与一般优化器元学习不等大模型训练线，仅在有同预算联结时重开；#81 是特定 exemplar translation 的复合配方，未有可独立归因的匹配失败对照；#95 在小数据 GAN 合并两种教师监督，题摘未给能区分实际正则作用的比较，若正文有同数据隔离须定点重开；#216 为人类实验的简单 β-VAE 仿真，不改模型训练机制；#221 是现有教学形式语言换提示；#280 是具名教学题从 3.5 到 4 的行为比较，未形成跨设置可识别机制。#138 模型同时更接近真判断和反偏差的证据、#197 语言提示改变不同人口的分布是否混杂，仍是评价轴的定点待裁项，不以“只换题目”草率排除。
- **Replace 确版实体已读并比较：** #325 [NViT v1](https://arxiv.org/html/2110.04869v1) → [v2 §5/Table 7](https://arxiv.org/html/2110.04869v2#S5.T7) 才给按层/模块重分配后从头训练的 ReViT，ReViT-S 与 DeiT-S 的 81.22/81.01 伴随 4.7/4.6G，不能视作精确同预算。#354 [v1](https://arxiv.org/html/2205.12186v1) → [v2](https://arxiv.org/html/2205.12186v2) 同 ID 已从句表示目标换为增量学习全局类别原型及旧表示漂移，属于实质更换，不能只比较题名或从 v3 回填；需核独立日期、同课程对照和当前版本身份。两项明确不得当作版式修整。
- **Replace 代表性近似或待裁：** #370 [Fengshenbang v2](https://arxiv.org/html/2209.02970v2)→[v3](https://arxiv.org/html/2209.02970v3)、#463 [Correlational Image Modeling v2](https://arxiv.org/html/2303.12670v2)→[v3](https://arxiv.org/html/2303.12670v3)、#472 [Few-shot Distillation v1](https://arxiv.org/html/2303.15466v1)→[v2](https://arxiv.org/html/2303.15466v2)、#490 [MDP v1](https://arxiv.org/html/2303.16765v1)→[v2](https://arxiv.org/html/2303.16765v2)的正文段落/表文本对读未见主命题变化，不等附件完全相同。#412 [TempCLR v1](https://arxiv.org/html/2212.13738v1)→[v2](https://arxiv.org/html/2212.13738v2)的时间序列对齐核心和表不变；#451 [STViT v1](https://arxiv.org/html/2303.08685v1)→[v2](https://arxiv.org/html/2303.08685v2)标明部分基线脚注，DeiT-S 核心行仍 79.8/1.91G，不重列旧模型。#326 [CATRO v1](https://arxiv.org/html/2110.10921v1)→[v2](https://arxiv.org/html/2110.10921v2)的原算法去除对照已在 v1；v2 新 SCOP 对照项并补 DNCP，相同 41.6% FLOPs 降幅的 94.27/93.71 需核是否同训练费用；#426 [PVDM v1](https://arxiv.org/html/2302.07685v1)→[v2](https://arxiv.org/html/2302.07685v2)需进一步隔离新引文、比较人口和机制。只保这些有具名差额迹象的旧稿待裁，不给所有版号生成新队列。
