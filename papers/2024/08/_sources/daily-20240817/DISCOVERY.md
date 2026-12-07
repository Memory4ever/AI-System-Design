# 2024-08-17 Daily：原始发现与筛选

窗口仅北京时间 2024-08-16。执行窗口 2026-12-03 04:50–05:04 +08:00；以下保留当日入口、筛选及具体修订核对。证据和 Books 处置维护在[日报](../../17/README.md)。

## 启动线索（历史停点，以下文处置为准）

- [完整 CS 官方当日榜](https://web.archive.org/web/20240816013006id_/https://arxiv.org/list/cs/new)正文 Friday, 16 August 2024，275 New / 33 Cross / 189 Replacement，CDX digest `JTEZDV7K2TM6UEMB55JAPIEGPA3DJE6H`。本地 `/private/tmp/asd-julaug24.Wfv7wY/20240816.html` 及同目录 `browse.rb` 只取当前合同主题与学科切片。窗口是报告日前一自然日，公开榜不是提交/抓取日；宽表条数不作候选总数。
- [DeepSeek-Prover-V1.5 exact v1](https://arxiv.org/html/2408.08152v1)确认在当日 New。原始提交 08-15 与公告不是同一日期，[作者仓](https://github.com/deepseek-ai/DeepSeek-Prover-V1.5)及[作者讨论](https://github.com/deepseek-ai/DeepSeek-Prover-V1.5/discussions/1)作发布辅助；Host 权重对象时间须和可对外取独立分开。题摘要研究是从已核前缀继续、稀疏验证用 proof assistant 与搜索预算，不能把定理证明结果泛化为科学自动发现、所有 Agent 或推理能力。需与 Ch48/79 的既有验证与 runtime 分工点查；与较早 DeepSeek-Prover v1 不重记。
- 有界题摘线索：`2408.07978` drafter-invariant coupling（改变验收/联动协议，非任意访问缓存）；`2408.08147` P/D-Serve（prefill/decode 不同负载及可恢复 KV 传输、routing）；`2408.08146` KOALA（多层起草头，相同 verifier 与吞吐比较）；`2408.08274` BAM（已训练 dense FFN 到可共享稀疏专家，独立比初始化和额外预算）；`2408.08015` Asteroid（异构端侧 DNN 的 pipeline 条件，确认是否有当前项目可复用增量）；`2408.08066` Mamba Retriever（state 与 embedding 长输入），`2408.07846` 仅普通测试的缺陷判别与评估。还需对规定主题做正式题摘范围筛。攻击/复现、安全例和真实暴力材料不使用。
- [Meta 08-16 作者页](https://ai.meta.com/research/publications/dual-approximation-policy-optimization/)列同名技术原件，[arXiv 2410.01249](https://arxiv.org/abs/2410.01249v1)后出；勿把名字与后来的 LLM DAPO 混淆。先确认该早期论文的具体 RL 约束差额是否足以支撑项目训练选择，之后再按正文角色和日期处置。[Google Research 08-16](https://research.google/blog/transformers-in-music-recommendation/)是音乐推荐任务，不能仅由 Transformer 形式判项目主线；按题摘要旨/实际方法查有无可迁移机制后再关闭。
- [OpenAI RSS](https://openai.com/news/rss.xml)该日有题名日期为 08-16 11:00Z 的平台安全披露。仅定点核防御性标记、审计/Evidence 边界是否实际改变，不读取、复述或复现攻击过程；用户未授权侧拓。对其他日源按 14 个入口，不扫描每周组。
- Replacement 具名 `2407.21783` Llama 3、`2407.06172` 评估成本、`2406.10957` DPO 长度和 `2407.15508` 量化；只看本窗版是否改变实际机制、对照或纠错，不能由于名字或版本号入选。不读暂停的混元/不可分割材料、指定 OpenReview 及其替代途径、AI for Science。

## 恢复、主题范围与停止位置

- arXiv 原榜从 New、Cross、Replacement 三处标题到各区完整尾项，在当前清单的 `cs.CL/LG/DC/AI/CV/RO/AR/PL/OS/PF/IR/MA` 取相关事件。先按 arXiv ID 和对应 event 去重，再按论文、作者项目或技术报告关系归 family。查词按主题而非入选规则：language/foundation/LLM、Transformer、MoE、tokenizer、data quality；prefill/decode、accelerator、tensor/pipeline parallel、GPU/kernel、quantization、collective；multimodal/vision-language、world model、image/video diffusion、flow matching、temporal/embodied；Agent、planning、formal proof、RAG/retrieval/embedding、dataset/benchmark/faithfulness。规则漏项用三段标题的同类短语补查（例：Kraken、Continuous Perception、Normalized AOPC、Branch-Attend-Mix）。宽榜计数仅是覆盖分段原件的校验，跨分类不建全量逐条关闭队列。
- 文本核验优先 `arxiv.org/html/<paper ID>vN`；当窗入选的源记录供应 exact v1 或 exact v2；当前 `abs` 页核版本/撤回字段，日榜定公开事件，两个字段不可互换。日期歧义但已清晰范围外的记录不作窗内贡献，不为排除额外追首次日期。暂停来源材料、指定 OpenReview 及替代途径、AI for Science 不进行全文或扩扫。攻击或复现材料不纳入、无操作内容。
- [OpenAI RSS](https://openai.com/news/rss.xml)解析原 `pubDate` → UTC+08 后，本窗仅拟查的一项处置披露，`2024-08-16 11:00Z`；只核账号处置和审计资料所支持的范围。仓外目录未按公司全年遍历；Anthropic Research 分页尝试 1/3/5/7/9/11/13 返回同一近况范围，另看[官方新闻](https://www.anthropic.com/news)和 [平台 release notes](https://platform.claude.com/docs/en/release-notes/overview) 08-16 日与模型、系统、Agent 关键字，未恢复到同窗完整研究目录。
- [Google 2024-08 博客目录](https://research.google/blog/2024/08/)原月页向 08-16 定位；DeepMind 官方研究页从 1/4/8 参数未获得日期切片，结合官方 Blog 的当日报告主题定点搜索，未将未找到的目录内容记零。Meta Publications 第 13 页实际可见 08-12、15、16、20、23，停止于日期夹口。Qwen RSS 08-09/29 之间；DeepSeek API 日志 08-02/09-05 之间；Moonshot 现存 changelog 07-31/08-28 之间，定点加官方仓 project/release。Z.ai 主 Research 当前页配合 GLM-4 时代官方工程与当日关键词，MiniMax 英/中文 Blog 与官方日期 release，Baidu ERNIE 官方历史日志 2024 年 8 月段及项目日期定点；均不把当前首页凭空说明成旧日原档。
- Seed [原站 API](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2024&count=20&page_token=0&order_desc=true)可复查：英文 header `x-tt-locale: US`；`article_type=1` 论文 token 0、20、40，实际分别 19/18/10，总计 47，第三页 `has_more=false` 而接口 `total=52`。可见页最接近本窗同在 token 20 页。类型 2 技术博客 token 0（2 条，日期 10-11～12-12）、20（0 条，`has_more=false`）；另用中文站公开技术入口定点，没有把缺损报告成零。MiMo 从首发官方项目与首报告的 2025 时间判断不适用。
- 没有把按需名单转换成每日名单；未发现需查的会议整批、重要运行时/协议变动。实际触发的是候选对应的 FuseAI 原作者 card 与 2 月技术报告。仅对同窗 arXiv/机构信号补查发布与首次正文、版本和工件身份。

## 负向分层样本与同族归并

| 样本 | 切片 / 处置 | 判断依据 |
| --- | --- | --- |
| [OpenAI 当日原披露](https://openai.com/index/disrupting-a-covert-iranian-influence-operation/) | 日源 / 防御性证据复核 | 对已识别事件的账号处置，不披露可重用的检测/隔离协议、不证明总体覆盖。未读取或保留攻击操作。 |
| [Google Music Recommendation](https://research.google/blog/transformers-in-music-recommendation/) | 日源 / 应用 | 同窗文章将既有 Transformer 用于音乐序列推荐，并点测部署方案；对本项目基础模型架构没有独立的机制、训练或系统边界差额。 |
| [Meta Dual Approximation Policy Optimization](https://ai.meta.com/research/publications/dual-approximation-policy-optimization/) | 日源 / 一般 RL 理论 | 摘要所称 dual Bregman projection 与一般函数逼近有增量，查同名后出作者正文 §3–5 比对后，适用对象为声明的 MDP/函数误差与控制；不能转充 LLM DAPO、LLM preference 后训练方案或作者页面日期所发版本。作为项目准入关闭，未合并 arXiv 10 月提交和页标。 |
| [2408.07705](https://arxiv.org/abs/2408.07705v1)、[2408.07930](https://arxiv.org/abs/2408.07930v1)、[2408.08054](https://arxiv.org/abs/2408.08054v1) | New / 业务场景与 workflow | 分别验证供应商关系抽取、NL2SQL 特定 schema/迭代修复、建筑建模工具组合；没有独立的模型机制或可迁移的权限、状态、回退增量。 |
| [2408.07846](https://arxiv.org/abs/2408.07846v1) | New / 普通软件质量 | Java 类级测试整理及自动评量，范围限普通测试；原候选在首次审查保留其数据与测量方法线索，未见独立 LLM/系统执行合同，不走复现路径。 |
| [2408.07884](https://arxiv.org/abs/2408.07884v1)、[2408.08058](https://arxiv.org/abs/2408.08058v1)、[2408.08070](https://arxiv.org/abs/2408.08070v1) | New / 范围边界 | 科学综述 workflow、医学 benchmark，以及只有医学下游证据的通用性宣称；均不把应用侧结果转写成项目机制。 |
| [2408.07975](https://arxiv.org/abs/2408.07975v1)、[2408.08282](https://arxiv.org/abs/2408.08282v1)、[2408.08188](https://arxiv.org/abs/2408.08188v1) | New / VLA / planning | 分别是桌面物体视觉 pose、受限移动操作动作库、层次任务规格到 LTL 的场景验证；未见可分离的新执行/确认接口或闭环失败边界。无真实场景操作方法。 |
| [2408.08027](https://arxiv.org/abs/2408.08027v1) | Cross / 语音提示 | 已有音频 encoder/适配连接和文本关键词 prompting，罕见词受益但没有改变通用多模态状态或流式交接。 |
| [2408.08145](https://arxiv.org/abs/2408.08145v1) | New / 传统规划 | MBSE 工程模型导出 PDDL；并非基础模型 Agent 推理或行动机制。 |
| [2408.07832](https://arxiv.org/abs/2408.07832v1)、[2408.08105](https://arxiv.org/abs/2408.08105v1)、[2408.08184](https://arxiv.org/abs/2408.08184v1)、[2408.08210](https://arxiv.org/abs/2408.08210v1) | New / 评价近邻 | 以现有分类头和分组重平衡验证自然语言切片，图像对题验证合成线索匹配而非独立因果机制，文本反演长度不识别版权或可靠训练来源，概率因果例子未在可归因对照上改变通用推理判断。 |
| [2408.08212](https://arxiv.org/abs/2408.08212v1) | New / 安全近邻 | 两个现有社会观点任务的隐/显提示差异有局部性；原文保留范围限制，没有改变生产安全或评价保证，不复述例子。 |
| [2408.08072](https://arxiv.org/abs/2408.08072v1)、[2408.08291](https://arxiv.org/abs/2408.08291v1)、[2408.08313](https://arxiv.org/abs/2408.08313v1) | New / 自训练、数据与多模态 | 迭代自产数据/自评组合未隔离升级效应；志愿汇集会话未建立质量或代表性的新约束；符号程序题能测该任务且图像解释被另一个模型消费，有限 prompt/微调对照未隔开图形理解与总体表现。 |
| 范围外或安全边界 | New/Cross/Replacement | 不保留不可分的生物生成优化材料或攻击/实地复现原件，不把标题接近生成、安全、规划误当准入。 |
| DeepSeek-Prover 旧版与 V1.5 | 同窗日源×arXiv / 版本家族 | 以当窗榜和 [08-16 作者公告](https://github.com/deepseek-ai/DeepSeek-Prover-V1.5/discussions/1)定位 V1.5 论文与作者工程。HF `…/commits/main`：Base `a216ed3` 文件 08-15 15:07Z，SFT `f1a3a22` 16:26:39Z、RL `c7ea101` 16:26:28Z；后两项最早已知模型文件存在时间落北京时间 08-16，且当日有公开作者说明。不能把 Base 的 git object 时间改称公开访问；旧 V1 独立、工件不额外计家族。 |
| [FuseChat 原 2 月稿](https://arxiv.org/html/2402.16107v1) → [8 月稿](https://arxiv.org/html/2408.07990v1) | New / 同族重要修订 | 作者明示技术报告更新；原 pivot/MinED/VaRM 先于本窗，本窗的新增统计映射与对应对照不是换 ID 就算首发。 |

## 当日 Replacement 定点对读

看日榜的当日本次 Replacement，再以各自 `abs` 的提交时序确认精确版本。不是所有旧论文重跑；对当前版本的机制、对照或纠错信号定点比较。SamPO、CoTFormer 和 Persona Inconstancy 只采用其本次差额，不逐项复写旧主张。

| 触发 | 精确差异及筛选 |
| --- | --- |
| [Llama 3 v2](https://arxiv.org/html/2407.21783v2) / [v1](https://arxiv.org/html/2407.21783v1) | 可读正文差异集中在署名及致谢；原机制、实验、限制未变，不因机构或版本号再入选。 |
| [On Speeding Up Language Model Evaluation v2](https://arxiv.org/html/2407.06172v2) / [v1](https://arxiv.org/html/2407.06172v1) | §2–4 重组织、符号命名与相关工作变化；v1 已有同一 UCB-E Corollary 的 `T−n` 和 `H1` 条件、LRF、三个数据集，不能把改标题或符号当新保证。 |
| [SamPO v2](https://arxiv.org/html/2406.10957v2) / [v1](https://arxiv.org/html/2406.10957v1) | §3 的梯度系数实际修正，Appendix I 增入大模型的人评；本日仅评新证据与纠错，不重复给早期方法评分。 |
| [CES+/DESV v2](https://arxiv.org/html/2407.15508v2) / [v1](https://arxiv.org/html/2407.15508v1) | §2/§4 重述和分析收窄：已在 v1 的 W4A4 退化、微调波动与部署对照不能重记；v2 补叙上下文敏感任务但自述未确立具体调权到退化的关系，没有更强可采用机制。 |
| [DistTrain v2](https://arxiv.org/html/2408.04275v2) / [MMScale v1](https://arxiv.org/html/2408.04275v1) | §4 明确命名 GPU 与 CPU 两种分离；旧 §6 已有 dedicated CPU producer、异步 GPU consumer、RPC 及可选 RDMA，既有 GPU 分工和管线主对照也已在原版；未把重命名或移动小节当新机制。 |
| [CoTFormer v2](https://arxiv.org/html/2310.10845v2) / [v1](https://arxiv.org/html/2310.10845v1) | v1 固定重复；v2 §4 加训练时随机容量、真实重复决策和推理预算对照，最低重复有明确反侧，按重要修订审阅。 |
| [MCQ Limitations v2](https://arxiv.org/html/2401.07955v2) / [v1](https://arxiv.org/html/2401.07955v1) | 有限 prompt/模型读数的范围未改变，§6.4 增报解码设定及 §10 限定，未找到新的格式选择或纠错证据。 |
| [Model Openness Framework v4](https://arxiv.org/html/2403.13784v4) / [v3](https://arxiv.org/html/2403.13784v3) | §7 呈现目录、评价页、badging 与争议提交细节；旧版已有 MOF.JSON、材料盘点、等级断言与 badge。新 tool 文档未改变等级权威或实际证实可复现性。 |
| [Contamination Survey v2](https://arxiv.org/html/2404.00699v2) / [v1](https://arxiv.org/html/2404.00699v1) | 仅核正常评估覆盖：v1 已有污染类型和 LLMSanitize，v2 更新案例与工具说明，没有可独立归属于当前修订的新评估合同；不读、复述其他操作。 |
| [Persona Inconstancy v3](https://arxiv.org/html/2405.03862v3) / [v2](https://arxiv.org/html/2405.03862v2) | v2 §4.1/表注对受支配低熵组的描述，被 v3 按单独异议者和接近阵营的条件解释替换。新版数据语义影响设计诊断，按重要修订；不采用身份替换细节。 |
| [ControlNeXt v2](https://arxiv.org/html/2408.06070v2) / [v1](https://arxiv.org/html/2408.06070v1) | §3–4 的剪枝、cross normalization、兼容与成本控制已在 v1；本次未识别改变机制或结论的新增边界。 |

作者在 §3–4 保留逐篇精确版本与真实对照；本记录不为待审或隔离来源签发当日全量召回。独立复核身份与最终结果由日报 §6 维护。
