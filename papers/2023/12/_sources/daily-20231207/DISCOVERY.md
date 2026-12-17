# 2023-12-07 Daily：首批发现与准入停点

来源窗为北京时间 2023-12-06，即 UTC `[2023-12-05T16:00:00Z, 2023-12-06T16:00:00Z)`。2026-12-09 22:21–22:24 +08:00 启动。独立从官方原件发现，不复用其他日期候选，不用 Catchup，不查暂停的混元。

## arXiv 实际入口

- [CDX 查询](https://web.archive.org/cdx/search/cdx?url=arxiv.org%2Flist%2Fcs%2Fnew&matchType=exact&from=20231206040000&to=20231206160000&output=json&filter=statuscode:200) 后重放 [04:32:53Z](https://web.archive.org/web/20231206043253id_/https://arxiv.org/list/cs/new) 和[右界前 15:17:16Z](https://web.archive.org/web/20231206151716id_/https://arxiv.org/list/cs/new)，均 HTTP 200，以页面栏题而非 CDX 时间确认是 Wed 6 Dec。SHA-256 分别为 `f5ef754f1e670329e9442e34558dc5e989dec6b2288a5ab7635bec14324b638f`、`4cc448b49b7ea6797147198a8912ce1810ec2fe2d8e82e83fc64e11fbf1bcef1`；编号、论文 ID、区段全相同：New #1–364、Cross #365–407、Replace #408–627。总页 1–627，不是项目候选或题摘审阅数。
- [同期官方规则](https://raw.githubusercontent.com/arXiv/arxiv-docs/f5ae15ba6afd7151d45e950355595a2fc0875458/source/help/availability.md)本日例行名义批次为 12-05 20:00 EST，即本窗 12-06 01:00Z；公告名单直接支持入榜版本，不以提交日归档。ASPEN 的[精确 DOI](https://api.datacite.org/dois/10.48550/arXiv.2312.02515)为 `arxiv.content/findable`、v1 Submitted 12-05 05:38:38Z、registered 12-06 02:21:34.000Z，组合也仅落本窗；EDM2 [相同字段](https://api.datacite.org/dois/10.48550/arXiv.2312.02696)分别为 12-05 11:55:47Z 与 12-06 02:25:46.000Z。CoT [DOI](https://api.datacite.org/dois/10.48550/arXiv.2312.02179)为 11-28 17:47:32Z 和 12-06 02:13:27.000Z，组合本身跨日，以官方 New #15 直接日榜解决，不将推断当实榜。
- 首轮检索限制为 12 个合同 CS 类别，主题为 LLM 训练/推理/上下文、分布式、GPU/编译/调度、评测、RAG/Agent、视觉语言与扩散/World Model/VLA。用模型/工作负载同义词查新提交和交叉列出，已看完整首批题摘或官方核心说明；尚未完成主题补检或高信号替换。下一轮从 #23、#26、#32、#40、#53、#62、#71、#72、#83、#113、#136、#140、#178、#190、#199、#270、#291、#328、#344、#350、#357 起按贡献定点，先区分真实机制和临时应用，不将 627 条入队。

## 首批准入

| 拟处置与定位 | 约束、增量、工程选择 |
| --- | --- |
| 拟准入，New #176 [ASPEN v1](https://arxiv.org/abs/2312.02515v1) | 单作业 LoRA 仍重复占用冻结参数 → 同一底座的多个训练作业共驻与按内存/服务时间调度 → 核同底座身份、单任务与多任务基线、作业完成指标及 OOM 回退。Owner `TRAIN-LORA`。 |
| 拟准入，New #253 [Analyzing and Improving the Training Dynamics of Diffusion Models v1](https://arxiv.org/abs/2312.02696v1) | 普通 ADM 训练中量级和更新漂移 → 架构内期望量级约束与训练后重构 EMA 两个可区分变化 → 核能否用同训练预算解决漂移，以及后选 EMA 的基底与存储边界。Owner `MULTIMODAL-GENERATIVE-PARADIGMS`。 |
| 拟准入，New #15 [Training Chain-of-Thought via Latent-Variable Inference v1](https://arxiv.org/abs/2312.02179v1) | 只有正确答案没有人工 rationale → 对理由作潜变量近似边缘化，用条件后验样本与控制变量训练 → 比较只用成功自采样与持续维护后验样本的偏差/预算。Owner `TRAIN-SFT`；NeurIPS 会稿另核更早公开，会议州历不代正文。 |
| 拟准入，New #134 [PEFA v1](https://arxiv.org/abs/2312.02429v1) | 重训或重新蒸馏检索 encoder 成本高 → 索引期引入 kNN，推理融合底座与近邻分数 → 核是用 ANN/存储和分数校准换训练，非免额外线上费用。Owner `AGENT-RAG`。 |
| 拟准入，[Gemini 1.0 官方发布](https://blog.google/innovation-and-ai/technology/ai/google-gemini-ai/) | JSON-LD 的 `datePublished=2023-12-06T15:00:00+00:00`，同页链接技术稿。在域内把图像、音频、视频、文本放进共同预训练，而非只连后接头 → 核原始技术稿披露的 joint representation 与评价边界，不能用 marketing 归因。Owner `MULTIMODAL-REPRESENTATION`。 |
| 拟准入，[AlphaCode 2 精确报告](https://deepmind.google/AlphaCode2_Tech_Report.pdf) | 发布博客同时引报告，PDF 首页 2023-12-06。有限提交机会面对大量候选 → public-test 过滤、执行行为聚类、同一底座另外微调 scorer → 比较总样本预算、合格率与真实提交预算，不把成绩全部归于基础模型。Owner `AGENT-PLANNING`。 |
| 拟准入，[Claude 2.1 长上下文提示](https://www.anthropic.com/news/claude-2-1-prompting) | 官方原入口迁到 Claude Resources，两处日期字段只给 2023-12-06，未发现有冲突的时刻；按官方日级字段记录。被测模型能否读取并不等于愿回答不合上下文的证据 → 模型固定、改变证据提示再测，在合成任务中检验召回与拒答混杂。Owner `MODEL-LONG-CONTEXT`。不是 11-21 的 2.1 发布重收。 |

## 代表排除与可恢复边界

- New #58 [MedXChat v1](https://arxiv.org/abs/2312.02233v1)：题摘关注胸片报告、问答与合成，所给证据为该领域多任务效果，未提出足以改变通用基础模型设计的验证。医疗/科学派生方向不扩扫。New #289 [LLM on Graphs v1](https://arxiv.org/abs/2312.02783v1)：只是综述整理 LLM 作预测、编码、对齐的分类、应用和材料，不给新的受控设计结论。
- [Meta AI 产品公告](https://about.fb.com/news/2023/12/meta-ai-updates/)明确原始 12-06 09:00 PT = 12-06 17:00Z = BJT 12-07 01:00，排除本窗；12-12 后续更新是另一事件。Gemini 不是用相同的本地日期猜测：Google 原页时间是 15:00Z，仍落窗。
- Gemini 短链当前返回 90 页 PDF，元数据创建为 2025-05-09，不能替代同期技术稿。[原 PDF 路径的 CDX](https://web.archive.org/cdx/search/cdx?url=storage.googleapis.com%2Fdeepmind-media%2Fgemini%2Fgemini_1_report.pdf&matchType=exact&from=20231206&to=20231208&output=json&filter=statuscode:200)定位本窗 [15:16:50Z 真实重放](https://web.archive.org/web/20231206151650id_/https://storage.googleapis.com/deepmind-media/gemini/gemini_1_report.pdf)：HTTP 200，27000203 bytes，60 页，SHA-256 `b3fdc05bfa178a2af49cff4f538a63b50a5138b46cba42d06b0bfcdadd15e3e8`，PDF 内的创建时间 `D:20231206135842Z` 只证该文件版次，不是发布时间。15:59:08Z 另一次重放超时但不阻塞已取得的版本。后来的 [arXiv v1](https://arxiv.org/abs/2312.11805v1)显示 12-19 提交，不能替换同期 PDF 或改首发归属。
- 机构停点：已确认 Google、Anthropic 的首批具体发布与 Meta 窗外；其他每日机构与 Google Research/DeepMind 当日目录仍待独立切片；OpenReview 因 CoT 会稿触发，待精确身份核验。未检查时间后缘外的条目，不启动其他报告类型。

## 证据与时钟后续

- TRICE [v1 §2–3](https://arxiv.org/html/2312.02179v1)与 [NeurIPS 会稿](https://proceedings.neurips.cc/paper_files/paper/2023/hash/e69a9560c450ca76584d9eb37e7f5ae8-Abstract-Conference.html)同核心。给定正确答案，用 rationale 可校验性定义接受，保每样本已接受路径并从当前 proposal 更新；它既不是只按当轮通过样本重跑蒸馏，也不证明路径忠实。BBH 零/少样本初始化必须分别比较：同三条 Q-R-A 初始化表 1 无/有控制变量 greedy 为 73.4/76.7、自一致为 75.2/77.6；GSM8K 表 2 受比 rejection sampling 为 77.9/87.0，高于同为 bootstrapped 的有 CV 74.7/82.3。图 2 讨论相近每迭代 proposal 成本的收敛，不把训练早期收益推广成最后准确率优势。arXiv 实榜日明确；精确的 NeurIPS 更早公开待出具会前可下载同核心正文、作者发布日期或可验证分发时间，不能用会期或 PDF 生成替代。故仍单独保留日期边界，先不作 Books 判断。
- 精确时钟后验：`10.48550/arXiv.2312.02179` 的 DataCite `registered=2023-12-06T02:13:27Z` 与 New #15 相合。会方目录实际 HTTP 200，HTML `citation_publication_date=2023-12-15`，不是会前可见时钟。[OpenReview forum `a147pIS2Co`](https://openreview.net/forum?id=a147pIS2Co) HTTP 200 实为 4,787 bytes 的校验页；该 ID 的两个官方 notes API 和 PDF 返回 403，论坛历史 CDX 对 `2023-09-01` 至来源右界定点请求未返回（超时）。[Google 会方参展目录](https://research.google/conferences-and-events/google-at-neurips-2023/)和[合作者发表目录](https://charlessutton.org/publications-by-topic.html)具名同稿，未提供可核的会前正文公开时钟。§3/4 只收已确认的 arXiv 事件与 v1 证据、不称全球首发或另计会稿；阻塞项仅为更早公开的排重。若取得 `2023-12-05T16:00:00Z` 前匿名可访问的同题同核心原稿／论坛 note（须有可核公开时间、不用创建或改稿时间代替），精确比较 v1 是否另有实质增量后重开归属。
- [作者仓库 notebook 首笔确切 Git 对象](https://github.com/google-research/cascades/blob/c366a7a22e4d04df4c03ea2de1739cd889c83aef/cascades/examples/notebooks/trice.ipynb)：`git log --all --follow` 的首次引入提交 `c366a7a22e4d04df4c03ea2de1739cd889c83aef`，committer `2023-11-20T08:55:07-08:00`。实读 markdown 表明它不只是标题，展示主算法并指向同一 `a147pIS2Co` 论坛；运行需调用者自备 `sample/log_prob/grad/init` 后端。提交时钟不等当时已对外 push 或公开，且 notebook 不是原论文的实验正文。记录为早稿强线索；除原稿外，也可由同期公开仓库快照或可验证首推事件重开机制归属，正文证据仍须单独比较。

## 第二轮 New 原榜题摘

仍使用本日早、晚真实榜单的同序 New 栏编号。以下已读取早榜整段题摘，未代看论文或当作证据完成。拟准入先送非作者，不在校准前深化受影响材料。

| 编号 / 精确 v1 | 拟准入的差额与待证边界 |
| --- | --- |
| #23 [Diffusion Handles](https://arxiv.org/abs/2312.02190v1) | 将预训练扩散模型中间特征随代理深度抬到 3D，再编辑、投影；拟核遮挡、重投影与身份保持，不能把 2D 输出视作重建真几何。 |
| #26 [Local Masking Meets Progressive Freezing](https://arxiv.org/abs/2312.02194v1) | 分开多尺度局部重建和逐层停止反传；拟核总训练时间、冻结点和精度代价，不按单个层停梯度等比例推整体节省。 |
| #40 [Low-Precision Mixed-Computation](https://arxiv.org/abs/2312.02210v1) | 敏感权重选 Posit4、其余 FixP4，并且乘法器/累加器口径不同；拟核硬件范围和精度对照，不能扩作通用 4-bit LLM kernel。 |
| #53 [PixelLM](https://arxiv.org/abs/2312.02228v1) | 用分割 codebook 的隐藏表示接轻 decoder、组合多目标损失而非默认再运行分割模型；独立核训练与推理成本，先查旧机构目录可能的更早同核心原件。作者[项目页](https://pixellm.github.io/)现在主链 arXiv，[仓库](https://github.com/MaverickRen/PixelLM)仅称 2023-12 发布代码与数据；本次 2023 Seed API 没返回文章实体，不足以确认先前披露。 |
| #62 [X-Adapter](https://arxiv.org/abs/2312.02238v1) | 兼容旧插件需保旧底座、学习新桥接并分段对齐潜变量；拟查双路径计算、训练桥接和实际插件范围，不能说零开销或无需训练。 |
| #72 [Diversify, Don't Fine-Tune](https://arxiv.org/abs/2312.02253v1) | 用上下文／风格提示控制合成覆盖，并将合成域 BN 单列；拟核是否改变旧混合数据失效点和真实样本、全部生成训练成本。 |
| #83 [VaQuitA](https://arxiv.org/abs/2312.02310v1) | 以问题条件决定选帧而非均匀采样，再对入选的视频特征和问句交互；拟核帧预算、稀疏事件与表中具体收益，提示词不是检索机制。 |
| #136 [Orthogonal Adaptation](https://arxiv.org/abs/2312.02432v1) | 多个彼此隔离训练的扩散增量用方向约束减小直接求和时的干扰；拟核残差参数和输出不干扰的差别，不从参数正交推出概念完全独立。 |
| #140 [MUFFIN](https://arxiv.org/abs/2312.02436v1) | 固定一个输入来拓多种任务，而非每条指令扩更多输入或删输入；拟查多样性/重复量、生成器与评估题族去重。 |
| #178 [Creative Agents](https://arxiv.org/abs/2312.02519v1) | 语言到目标提案与控制执行分开，只拟核可换的中间目标表示、控制约束和评价混杂；Minecraft 结果不外推机器人。 |
| #190 [Machine Vision Therapy](https://arxiv.org/abs/2312.02546v1) | 从预测混淆取正反示例指导多模态标签清理后再训练；拟核噪声估计与真实标签来源，不能把模型清理后的伪标签当真值。 |
| #291 [Weakly Supervised Detection](https://arxiv.org/abs/2312.02798v1) | 仅拟核防御审计：无目标异常类的参考激活和测试集合上找偏移，分立参考洁净条件、真假标签和探针证据；不从集合统计推单样本可部署或节点致因。 |
| #357 [Rank-without-GPT](https://arxiv.org/abs/2312.02969v1) | 对比逐项标注和 listwise 顺序监督，拟核开放模型对位、整组 rerank 成本和标注来源，不能从特定 passage benchmark 宣称独立 GPT 的普遍胜出。 |

代表排除与窄停点：#32 ImageDream 和 #71 StoryGPT-V 有具体模块，当前题摘主要证特定条件生成基准；除非确版能分离相机/局部全局控制或多帧指代的独立反侧，不先增加同类 pipeline。#113 只作防御评价检点，题摘未证需要新增通用模型验收机制，不延展去水印。#199 的小模型迷宫线性探针不证通用世界表征；#270 指出 7B 表征相似度误判风险，题摘无可执行的校验替代合同；#328 以风格轴 benchmark 为主，提示词未触发可迁移机制；#350 主要为着地对话数据与常规 segmentation+LLM 接合，若全文能分离保持 chat 性能的归因可重开。#344 WhisBERT 单留同族核验：题摘保留联合训练可能不及文本基线的反侧，[ACL BabyLM 正文入口](https://aclanthology.org/2023.conll-babylm.21/)只标 Dec 2023；取确版会稿差分与可核公开时钟再决定是否值得入选，不先把会期或题摘不同当新证据。Cross 和高信号 Replace 未在这一轮处理。

## 机构定点续查

- **Qwen 具名制品拟准入。** [72B-Chat 作者制品历史](https://huggingface.co/api/models/Qwen/Qwen-72B-Chat/commits/main)的 [6ec89f8 确切补丁](https://huggingface.co/Qwen/Qwen-72B-Chat/commit/6ec89f8f57aacb87d055c8f81c15674be977b987.diff) `2023-12-06T03:36:11Z` = `11:36:11+08:00`。不是 12-03 掩码返回值修订：紧邻 [12-04 版本](https://huggingface.co/Qwen/Qwen-72B-Chat/commit/87272d8b8fabbdd0727c376fe0271f0b5cd10b24.diff) 已从原地写换为接收返回值。今补丁只将 torch SDPA 非量化 KV 且有输入 mask 时的 `causal_mask.size(2)` 改成 `key_size`；确版上游 q 和 k 长度不等时可能根本没有 `causal_mask`，所以移除该空值依赖，但输出 mask 的倒数第二维仍须与实际 query/attention 形状相容。缓存续写常使 q≠k，不能据此认证所有 decode shape；后邻 [c23acd5](https://huggingface.co/Qwen/Qwen-72B-Chat/commit/c23acd50b623e0087fc17486f4ef98b11658ace5.diff)（`2023-12-07T03:10:18Z`）再次将此轴改用已 permute 的 `query.size(2)`，仅用于辨认当前修订不完整、不算当窗。确版静态证据，未运行、不称普遍修复或新模型。拟送非作者准入，书稿未判断。
- **Qwen 覆盖范围。** [Audio-Chat 作者主支历史](https://huggingface.co/api/models/Qwen/Qwen-Audio-Chat/commits/main)近邻 `11-30T09:41:30Z` / `12-08T02:51:34Z`，本窗无该制品行；`Qwen/Qwen-1_8B-Chat/commits/main` 实返 401，当前 [Qwen 作者模型页](https://qwenlm.github.io/blog/qwen/)所列 72B/1.8B 旧发布为 11-30，不照产品页当成当窗所有模型或技术博客完整覆盖。
- **Baidu。** [千帆原 2023 年 12 月账](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj#2023%E5%B9%B412%E6%9C%88)实际 HTML 表在 12-07 七行后结束，当月无 12-06 行。裁判模型、Post-pretrain 指引与 70B 压缩接口均标 12-07，不移入本窗，也不拿平台账证明 [ERNIE 研究博客](https://ernie.baidu.com/blog/zh/)已覆盖。
- **Seed。** [2023 年论文 API](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&count=20&page_token=0&order_desc=true)这次响应无记录数组，为目录缺口而非零。PixelLM #53 已依真实 arXiv 榜拟准入，机构归属的更早时钟单独保留；仍须同期 Research/Blog 或具名作者材料。
- **MiMo。** [小米 2025 中期报告 PDF p.11](https://ir.mi.com/static-files/29a59068-f19f-4199-9114-4450211c9461#page=11)实见首代开源推理模型 Xiaomi MiMo 于 2025-04 推出。2023 窗对登记 MiMo 源不适用，不外推其它小米团队。
- TPU v5p：Gemini [官方主公告](https://blog.google/innovation-and-ai/technology/ai/google-gemini-ai/)的 15:00Z 主文明确具名宣布，并链接 [Google Cloud 独立规格页](https://cloud.google.com/blog/products/ai-machine-learning/introducing-cloud-tpu-v5p-and-ai-hypercomputer)。Cloud 页复取原始 `published_time=2023-12-06T15:00:03-0800`，即 UTC 12-06 23:00:03、BJT 12-07 07:00:03；仅有日期的 JSON-LD 12-06 不能覆盖原时区。主文只证当窗有产品名称/目标，不携带 3D torus、pod 上限、Multislice 及对照分母，不靠目前有超链推页面在 15:00Z 当下可达。单独技术候选按下一窗独立处理；若有当窗可重放规格正文，才定点重开。
