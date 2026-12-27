# 2023-06-03 定点续跑

窗口：北京时间 2023-06-02。执行：2026-12-21 14:14–14:27 +08:00。沿 [原始公告及日期依据](DISCOVERY.md#arxiv-公开入口) 续跑。行号是原榜全页位置，新稿和修订均以公告判定日期；正文 HTML 为精确版本，不采用网页的抓取或更新日。未调用 Catchup。

## 具名 New 和 Cross

以下精确 v1 正文均已取得，入选项的分数和 Books 处置见 [日报 §3](../../03/README.md#3-候选与判断)。公告 #77–507 不是 431 篇的逐读队列；这里仅记 §5 已列线索和专题核对。

| 公告 | 原件 | 定点证据、反侧及处置 |
| --- | --- | --- |
| New #77 | [RLEF](https://arxiv.org/html/2306.00186v1) | §§2–5、表 3：用来源对摘要的 entailment 当奖励，另用参考策略相对约束；这把人工参考从奖励输入中移开，不表示训练不需要监督数据。XSum 的 100 个样本每份由三人评价，T5-XXL 的 attribution 从 SL 27.3% 到较弱约束 RLEF 56.6%，较强约束组 39.0%。另报显著性、简洁性，不能用 NLI 分数推普遍真实性；另一些数据集为自动评估。入选。 |
| New #163 | [Negative Transfer](https://arxiv.org/html/2306.00354v1) | §§3–5、表 1/3：同一个去噪器共享不同噪声级的学习信号；作者先诊断相互影响，再按相邻时步把任务连成少量簇，用现有 MTL 损失/梯度方法。FFHQ、ADM、50 步 DDIM 下，SNR+UW 从 FID 24.95 降到 20.19，同时 recall 0.3996 降为 0.3635；LDM 梯度分簇 5→8 也非单调。不采一般负迁移定律或等墙钟训练优势。入选。 |
| New #192 | [Dynamic Visual Prompting](https://arxiv.org/html/2306.00409v1) | §§3–4、表 1–3：文本相关 cross-attention 先压图像 token，再独立选择注入层。T5 多 token 路径 49.2G FLOPs、VQA 69.30，对完整 token 192.4G、69.24；BERT 同比较却 66.35 对 68.00。表 3 的选层不统治人工选层；未核全设备墙时或搜索成本抵消点。入选。 |
| New #201 | [ReViz](https://arxiv.org/html/2306.00424v1) | §§3–6、表 2/3：把图文查询直接映射到文本知识索引，同视觉相关文本构造预训练检索目标，不依赖生成 caption 的中间接口。OKVQA、GS-112K zero-shot P@5 为 33.18 对 DPR-GenCap 27.72，但 ReMuQ 对应 P@1 29.52 低于 35.79。微调结果另计；召回不等最终回答质量，索引/端到端耗时未比较。入选。 |
| New #338 | [ReFACT](https://arxiv.org/html/2306.00738v1) | §§3–6、表 1/2、附录 F：限定语义修改可以移到文生图 text encoder，独立检查原提示、改写提示与邻近无关提示。TIME 集上相对 TIME 方法 efficacy/generalization 提升，但 specificity 79.18% 仍低于未编辑的 95.68%；RoAD 与 TIME 的最优层不同。自动评价与局部数据不足以证明任意编辑、知识真实性或无副作用。入选。 |
| New #339 | [SQL-PaLM](https://arxiv.org/html/2306.00739v1) | §§2–4 表 1、§5 表 6：不是按字符串一致性投票，而是用实际执行过滤错误并汇总候选。Spider Dev TS 77.3，去一致性为 72.4，去执行过滤为 73.8；结果相同不证明查询逻辑对任意数据正确，仍支付多次生成与执行。v1 提交 05-26，公告 06-02；[Google 出版索引](https://research.google/pubs/sql-palm-improved-large-language-model-adaptation-for-text-to-sql/) 明确 TMLR 2024，作者及实验范围已经变化，不回填 v1。入选。 |
| New #370 | [UniDiff](https://arxiv.org/html/2306.00813v1) | §§4–5、表 5 与附录 E：不同于只并排做 CLIP 与扩散适配，RSC 将两侧视觉特征互相约束。Fashion-man 删 RSC 的 FID 25.44，对完整 12.62；图检索部分指标同分，不证明唯一原因、普适的共享表示或跨域泛化。窄域小集，仅保留直接消融。入选。 |
| New #401 | [OpenPI-C](https://arxiv.org/html/2306.00887v1) | §§3–5、表 2–3：状态变化先按语义组匹配，消除重复预测对原量尺的偏好，再测条件实体与可更新历史。表 2 的 combined cluster-Exact 8.26，略低于单独 ECond 的 8.27；模型堆叠不必然再提高。来源是文字程序及人标，不提供真实世界状态或可执行保证。入选。 |
| New #414 | [SymbolicToM](https://arxiv.org/html/2306.00924v1) | §§3–5、表 2 和附录 C：以角色可观测事件维护各自相信的状态，另用改写语序/措辞的 ToMi 变体揭开模板敏感性。Flan-T5-XL 在 D1 86→76 而 D2 51→96；不是所有模型、变体都提升，也非开放环境里他人信念可辨识。入选。 |
| New #423 | [TOTO](https://arxiv.org/html/2306.00942v1) | §§III–VI 的共用实体机器人、离线训练、线上 OOD 评测与 [共同作者 Victoria Dean 2022-09-27 的同题公开介绍](https://www.youtube.com/watch?v=QCgZ-m1o_Pw) 已为同一基准贡献；[正式 ICRA 版](https://doi.org/10.1109/ICRA48891.2023.10160594)是独立发表记录，会议日期不等公开正文日期。此次不把 06-02 的 arXiv v1 当共用评测机制首发，也未证实它较早公开材料新增独立机制。早期全文/公开元数据尚缺：OpenReview 项目作者给出的 ByL48G-AW 页面为校验壳，定点 notes/PDF API 未返回原件；如要确认新增实验事件，重开 2022 作者稿与 2023 v1 的 §VI，不能默认无增量。 |
| Cross #483 | [Speech SSL Benchmarking](https://arxiv.org/html/2306.00452v1) | §§2–3、表 1–3：保持冻结 speech encoder，改变监督下游头，表示排名因消费者变化。表 2 中 LibriSpeech 两头 Spearman 0.97，Basque 0.15、IEMOCAP 0.34；均值差和排序稳定性不同。这是冻结 encoder 的局部 crossover，不证明任意模型规模收益或同预算替换。[正式 ISCA 版](https://www.isca-archive.org/interspeech_2023/zaiem23b_interspeech.html) 属后续会议。入选。 |
| Cross #507 | [Birth of a Transformer](https://arxiv.org/html/2306.00802v1) | §§3–7 的合成任务显式区分跨序列全局转移与上下文临时转移；在简化双层模型中先观察前者被学到、后出现 induction 机制，理论部分对特定参数路径和分布给出解释。没有自然语料反事实或实际服务权重的因果识别，不把训练阶段次序当一般定律。入选。 |

## Replace 核对和约束

- #779 [v2](https://arxiv.org/html/2305.18403v2) 对 [v1](https://arxiv.org/html/2305.18403v1)：本次选择正文标题、段落、表格行、图注（去文献区），152/152 文本节点完全相等；前次更宽选择器 160/160 记录保留。两次都不记录机制修订。
- #780 [v2](https://arxiv.org/html/2305.18404v2) 对 [v1](https://arxiv.org/html/2305.18404v1)：术语与叙述实际变化，主表、阈值标定与同/跨主题比较未新增条件或改变结果。不能把其改写的覆盖概述用作跨主题覆盖保证。
- #694 [v2](https://arxiv.org/html/2303.13703v2) 对 [v1](https://arxiv.org/html/2303.13703v1) 在摘要新增官方代码链接；[仓库元数据](https://api.github.com/repos/salesforce/DOODL)及旧提交不能定公开日，不收制品首发或机制修订。#750 的范围判断保持；#760 的正文文本差异为标题拼写，不以版本号当贡献。
- #602 [v2](https://arxiv.org/html/2210.15458v2) 对 [v1](https://arxiv.org/html/2210.15458v1) 新增并行推理成本附录。#629 [v3](https://arxiv.org/html/2212.08410v3#S5.T1) 对 [v2](https://arxiv.org/html/2212.08410v2#S5.T1) 的 GSM8K、符号 OOD 行和取样表未见变化，但非作者实读发现表 1 MAWPS 行的训练分母和学生相对教师结论变动，改为重要修订；二者窄差额见[日报 §4](../../03/README.md#4-证据与知识整合)，都不计首次公开。
- TOTO 已找到 [2022-12-02 NeurIPS Offline RL 官方程序](https://offline-rl-neurips.github.io/2022/papers.html) 的同题同作者和视频项，以及 [DistShift 项目作者稿入口 VMspd1RnI_0](https://openreview.net/forum?id=VMspd1RnI_0)。此处的日期和身份佐证不等同早稿实验内容。对目标稿 v1 之外的两条 OpenReview 线索，网页/精确 PDF 与公开 API 都未取到原件（DistShift 的 PDF 及 API 为 HTTP 403），不是零增量证明。
- #662 按任务安全范围排除，不采用其方法或结果。其余范围排除按用户限定处理，不保存操作细节。

下一组沿公告原行定位，结合 arXiv 版本史与直接父版；同时区分本窗附件/正文差额与后续版本。文本对比剔除纯引用节点并核具体段落，不能替代实现复现或图像原件验证。

| 原行 | 精确父子版 | 判断 |
| --- | --- | --- |
| #655 | [v2](https://arxiv.org/html/2301.13823v2) → [v3](https://arxiv.org/html/2301.13823v3) | §3.4 的 OPT-6.7B embedding width 1024 改为 4096；retrieval projection 仍是 256。纠正张量接口，不宣称新训练，入选。 |
| #658 | [v1](https://arxiv.org/html/2302.02210v1) → [v2](https://arxiv.org/html/2302.02210v2) | 扩实验到 Swin-T、补同量化级别基线及解释；入选的是新架构有效性边界，不重复收 OFQ 方法。当前 v3 的提交时刻晚于本日原公告回放，不代替 v2。 |
| #722 | [v1](https://arxiv.org/html/2305.03935v1) → [v2](https://arxiv.org/html/2305.03935v2) | 增加 old ImageNet-32 的 NLL 对照与训练预算；修正两代 ImageNet-32 同名却不可直接混排的危险，入选。 |
| #743 | [v1](https://arxiv.org/html/2305.14330v1) → [v2](https://arxiv.org/html/2305.14330v2) | 正文和表格相同，仅 Fig.4 图注将 frame-level attention 改称 frame interaction；无新机制或证据。 |
| #744 | [v1](https://arxiv.org/html/2305.14766v1) → [v2](https://arxiv.org/html/2305.14766v2) | 摘要改写，方法和报告的试验表不变；不是额外 QA 方法或结果。 |
| #746 | [v1](https://arxiv.org/html/2305.15255v1) → [v2](https://arxiv.org/html/2305.15255v2) | 归一后 165/165 选定正文、图注和表格节点相同，未见本次可采变化；不借后续 v3/v4。 |
| #799 | [v1](https://arxiv.org/html/2305.19599v1) → [v2](https://arxiv.org/html/2305.19599v2) | 归一后 144/144 选定正文、图注和表格节点相同，未见本次可采变化；不借后续版本。 |
| #817 | [v1](https://arxiv.org/html/2305.20087v1) → [v2](https://arxiv.org/html/2305.20087v2) | 文献编号变化造成表面差异；剔除引用节点后相同的 345 个标题、段落、图注和表格行，不重复收录数据剪枝。 |

### 本轮余项与停止点

2026-12-21 14:28–14:33 +08:00 复用原公告，只补此前标题扫中尚未处置的语言能力/蒸馏/评价、视频/视觉表示与生成、动作模型与端侧视觉比较这些主题。用榜单行定位，核 arXiv submission history，再比较当次精确 HTML 与父版。标题、节、段、表格行和图注用来定位差异，再人工核对受影响的表格、方法和限制；未核图像像素、未复现。17 对正文均取到，8 项列入 [§3 及 §4](../../03/README.md#3-候选与判断)，9 项关闭。停在 #776；更高行号上此前具名的 #779/#780、#799、#813、#817 已处置。其余 Replace 不转换为 299 篇逐篇精审的队列；安全与勘误信号、代表性排除仍由非作者按合同复核。

| 原行 | 精确父子版 | 当次证据与处置 |
| --- | --- | --- |
| #586 | [v2](https://arxiv.org/html/2209.01515v2) → [v3](https://arxiv.org/html/2209.01515v3) | 主要新增竞争解释、语言暴露与能力归因讨论。Results 1.2 的 74.5% 位置对比、73.4% 开放下一词和不同 GPT-3 变体读数已在 v2；没有由此次改写得到的独立归因实验。排除，不把作者讨论当认知机制证据。 |
| #587 | [v4](https://arxiv.org/html/2209.01540v4) → [v5](https://arxiv.org/html/2209.01540v5) | §4 表 1 更正 RAFT-L、Swin-B、DALL-E 三行四处相对基线的 R5/R10 括号差值；绝对值和排序不变。入选纠错，不重复收 MVM 方法。 |
| #589 | [v2](https://arxiv.org/html/2209.11711v2) → [v3](https://arxiv.org/html/2209.11711v3) | §§2–4/附录补人评流程、搜索示意和关键词出处。搜索与排序模型原有；表 1 的训练 60 条、验证 12 条以及八个平均排名全部相同，没有新分布可证明关键词组合迁移。排除。 |
| #591 | [v1](https://arxiv.org/html/2210.02396v1) → [v2](https://arxiv.org/html/2210.02396v2) | 新表 2 与附录 H/I 增加视频架构、等离散码数重建及下采样/保真对照。入选受控取舍，不把 FVD 当独立时间指标或假定码数相等即计算相同。 |
| #621 | [v3](https://arxiv.org/html/2211.16961v3) → [v4](https://arxiv.org/html/2211.16961v4) | 新表 3 固定和 Swin 相同的层数与基本通道，减少先前深度混杂；两模型参数仍不同，且新表没有对应吞吐。入选。 |
| #630 | [v4](https://arxiv.org/html/2212.09597v4) → [v5](https://arxiv.org/html/2212.09597v5) | §5.1 逻辑推理表述改写，未加入新机制、评价或反例。排除。 |
| #632 | [v1](https://arxiv.org/html/2212.10534v1) → [v2](https://arxiv.org/html/2212.10534v2) | §§3、5 表 3–5 扩增量报告，新增 HANS；增强 SNLI 子集和增强 WANLI 的 HANS 方向相反。入选反侧，不把同一名称的增强集合、样本数和各版汇总混作一个固定对照。 |
| #634 | [v2](https://arxiv.org/html/2301.00234v2) → [v3](https://arxiv.org/html/2301.00234v3) | §§4–7 新增演示选取、推理链等已有工作的梳理；没有本稿独立测量、额外机制或改变已有方法适用性的分析结果。排除。 |
| #675 | [v2](https://arxiv.org/html/2302.12057v2) → [v3](https://arxiv.org/html/2302.12057v3) | §3 表 2 由两位小数改成一位，表 3 的主要数字不变；新增说明人类逐项样本不足以计算人与模型逐项相关，而旧版也只报告聚合准确率。排除新实验，保留这一评价限制供独立复核。 |
| #681 | [v1](https://arxiv.org/html/2302.14520v1) → [v2](https://arxiv.org/html/2302.14520v2) | 新增 GPT-4 和 ChatGPT 组；表 2/4/6/7 支持分开核系统排序、句级相关与无效响应的分母。入选。 |
| #693 | [v1](https://arxiv.org/html/2303.12789v1) → [v2](https://arxiv.org/html/2303.12789v2) | §4.3 将 v1 一般性的逐视图一致性失败限定为更具体的新物体放置、删除和显著内容替换限制；表 1 无对应新定量对照。入选适用边界修订，仅采定性限制。 |
| #697 | [v4](https://arxiv.org/html/2303.17803v4) → [v5](https://arxiv.org/html/2303.17803v5) | 将原附录 C 的 CPU-only 比较替换为 §4 表 2 的 CPU/GPU/峰存同表；CPU 条目亦重报。入选设备依赖边界，不把表间时间变动当本模型提速实验。 |
| #699 | [v1](https://arxiv.org/html/2304.02532v1) → [v2](https://arxiv.org/html/2304.02532v2) | §V 表 I 改种子分母和若干基线，表 II 加 CALVIN 并改变 sampler 汇总，附录表 IV 比较同三步 DDIM 的时步日程。入选，只采模拟器和本版协议内结论。 |
| #730 | [v4](https://arxiv.org/html/2305.07437v4) → [v5](https://arxiv.org/html/2305.07437v5) | 剔除引文显示和脚注标号后，283 个标题、段落、表格行及图注相同；无新持续学习证据。排除。 |
| #739 | [v2](https://arxiv.org/html/2305.11520v2) → [v3](https://arxiv.org/html/2305.11520v3) | 唯一受影响的节点是摘要表述，正文方法和评价不变。排除。 |
| #761 | [v1](https://arxiv.org/html/2305.17147v1) → [v2](https://arxiv.org/html/2305.17147v2) | 仅 §7 结论文案变动，没有新增评价人口、对照或度量机制。排除。 |
| #776 | [v1](https://arxiv.org/html/2305.18256v1) → [v2](https://arxiv.org/html/2305.18256v2) | 对超关系知识图谱三元组/限定符的链接、关系和数值预测，修订数据构造和评价叙述；未增加语言模型知识索引、融合或服务接口的约束。按技术主线排除，不否定图谱实验。 |

## 机构复点

- **Google**：入口 [Research Publications](https://research.google/pubs/) 以语言后训练/评价、生成/压缩和多模态检索定点核对。 [RLEF 条目](https://research.google/pubs/factually-consistent-summarization-via-reinforcement-learning-with-textual-entailment-feedback/) 是 ACL 2023 书目，[SQL-PaLM](https://research.google/pubs/sql-palm-improved-large-language-model-adaptation-for-text-to-sql/) 是 2024 版，[StyleDrop 博文](https://research.google/blog/styledrop-text-to-image-generation-in-any-style/) 是 2023-12-15；三条从身份上不新增本窗论文家族，不用网页日期覆写 06-02 的公告。REVEAL 原 Atom 单条及 2022 原文去重保留。不把上述命中等同同期 Pubs/DeepMind 的完整公告列表。
- **Meta/Hiera**：[作者 README](https://github.com/facebookresearch/hiera/blob/main/README.md#news) 初版仅标 2023-06-01；[GitHub 原生 release 元数据](https://api.github.com/repos/facebookresearch/hiera/releases/tags/v0.1.0) 为 `published_at=2023-06-02T02:36:51Z`（北京时间 06-02 10:36:51），首版说明仅 base finetuned 模型可用。README 日历、仓库 `created_at=2023-05-26T05:34:30Z`、arXiv v1 提交 06-01 17:59:58Z 和 arXiv 公告 06-02 四者口径不同。记录同一家族论文和 artifact 两个事件；不新增候选或借后续 release 证明首发权重完整。
- **Seed**：官方 API `x-tt-locale: US`，`article_type=1,publish_year=2023,count=10`：[token 0](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&count=10&page_token=0&order_desc=true) 10 条、`has_more=true,next_page_token=10`；[token 10](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&count=10&page_token=10&order_desc=true) 1 条、`has_more=false,next_page_token=""`；2023 总数 11。[article_type=2 技术博客查询](https://seed.bytedance.com/api/get_article_list_v2?article_type=2&publish_year=2023&count=10&page_token=0&order_desc=true) 为 0 且无后页。邻近目录 ID 18/15 分别在北京时间 05-25/06-13，均有作者 arXiv 链接；2023 的目录字段也可回填到 2022 稿，如 ID 13 → arXiv:2212.10240，不是原始发布日期。11 个目录实体没有 06-02 字段，缺同期机构材料或同期目录这一局限仍在。
- **OpenAI / Anthropic**：窗口相关 OpenAI 官方 RSS 原有 PRM 去重及范围外公告。限官方域、05-30–06-05、对 Research、对齐/训练/模型关键词补检未定位新原件；OpenAI 没恢复独立同期 Research 索引，Anthropic 只确认邻窗 News 与后续已标日 Research，不能由搜索零额外命中证明同期覆盖。
- **Qwen**：[阿里云官方发布](https://www.alibabacloud.com/en/press-room/alibaba-cloud-unveils-new-ai-model-to-support?_p_lc=1) 原生 2023-04-11 已发布 Tongyi Qianwen；[Qwen 原仓](https://github.com/QwenLM/Qwen) 是后续开源线。不能写 06-02 整个品牌不适用，也不将开源模型时间倒算成 06-02 原件。
- **Z.ai / 百度**：两仓默认历史提交接口按 06-01 16:00Z–06-02 15:59:59Z 查 [ChatGLM-6B](https://api.github.com/repos/zai-org/ChatGLM-6B/commits?since=2023-06-01T16:00:00Z&until=2023-06-02T15:59:59Z&per_page=100) 和 [PaddlePaddle/ERNIE](https://api.github.com/repos/PaddlePaddle/ERNIE/commits?since=2023-06-01T16:00:00Z&until=2023-06-02T15:59:59Z&per_page=100)，均为 JSON 空数组。ChatGLM 作者原仓把升级公告列为 06-25；[百度官方模型时间线](https://agents.baidu.com/docs/develop/model/ERNIE_bot_introduce/) 区分 03-16 邀测、5 月 3.5 内测与 08-31 全社会开放。提交校验不代替同期发布和其他分支历史。
- **MiMo**：[小米官方披露](https://ir.mi.com/static-files/ad8fe815-6b9f-4ee5-bd3c-5a83c1c76f9a#page=3) 明确 2025-04 引入 Xiaomi MiMo，[MiMo 作者仓](https://github.com/XiaomiMiMo/MiMo) 对应该后发项目入口。仅注册的 MiMo 窗口不适用，不断言小米从未有其他相关研究。
- **DeepSeek / Kimi / MiniMax**：分别用 [DeepSeek-Coder 作者仓](https://github.com/deepseek-ai/DeepSeek-Coder)、[Moonshot 官网](https://www.moonshot.cn/)及现行 Blog、MiniMax 英/中文技术博客对照早期发布。现可核文件不覆盖北京 06-02；后来的首个能读到的版本及目录下界都不等机构从未发表，暂不判不适用。腾讯停查，未恢复动态目录。

## Books 实际比较与交接

- **TOTO 已去重。** [DistShift 2022 作者稿](https://openreview.net/pdf?id=VMspd1RnI_0#page=1)的 §4、Appendix Tables 2–3 与 [arXiv v1 §VI 的 Tables II–III](https://arxiv.org/html/2306.00942v1#S6)主要对照相同。虽该附件未列消融，Averroes 从[同期 Deep RL Workshop 议程](https://sites.google.com/view/deep-rl-workshop-neurips-2022)恢复了[另一份 2022 作者稿](https://openreview.net/pdf?id=eqrVnNgkYWZ#page=8)，§6.3 Table 4 与 2023 v1 Table IV 的五个数据子集和两个指标逐行相同，§6.4 的离线评价也已有。原始抽样同时改变数据量和成功组成，不证明纯规模效应。2023 arXiv 公告只证明该版上线，不重收基准、旧消融或 Books；无需用 IEEE 会期或后到 DOI 登记日倒推正文首发。

- **SnapFusion，已有覆盖**：[Ch24 统一成本](../../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#一个统一的成本模型) 把编码、循环生成/修正、解码拆分并区分设备阶段和墙钟；[Output Decoder](../../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#output-decoder-是独立的版本化-generation-artifact) 明写剪枝、算子替换与蒸馏可以独立优化并要求独立最终质量；本日实机数字作为报告例证，不需改书。
- **Würstchen，已有覆盖**：[Ch24 Pixel Diffusion Decoder](../../../../../books/part-03-multimodal-world-models/24-multimodal-generative-paradigms.md#pixel-diffusion-decoder-需要独立的重建与预算-gate) 明确分开上游 latent 提案与有独立采样预算的生成式重建，要求连同上游评估最终媒体；Ch24 跨尺度状态段另说明在 latent 空间接入高分辨率生成，无需先回像素。Würstchen 的 Stage B 生成的是较大 VQ latent 而不是直接生成像素，不能反过来当该节像素 decoder 的实现；需要保留的责任分界和净成本判断已覆盖。
- **StableRep，拟整合，等协调及 PRE**：[Ch27 Synthetic Data](../../../../../books/part-04-training-system/27-data.md#synthetic-data从先生成再打分到-specification-compilation) 已拆生成条件、监督资格与覆盖；[Ch27 图文去重](../../../../../books/part-04-training-system/27-data.md#去重为什么改变梯度而不只是节省磁盘) 区分图像簇、描述簇及频率，却未承接「同一生成条件的不同图像可作为有意保留的跨图正样本」这项对比损失接口。建议唯一 owner `TRAIN-DATA`，在合成节开头三项合同总述之后、可执行任务的分支之前补一个最小段。只写同提示不同采样形成弱正例，独立提示数与每提示采样/批内曝光分开、保 generator/采样强度/provenance；表 4 的相同批内策略下收益饱和、表 5 的选点依赖固定实验，不能把同提示当每图语义真值或把图数当独立条件数。生产成本含生成和训练，不声称合成数据普遍优于真实。等待主协调确认 owner、精确位置及独立 PRE；未写共享 Books，POST 不能预签。
