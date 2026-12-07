# 2024-02-29 Daily｜首批准入与续跑点

当前对话先做作者侧。只查北京时间 2024-02-28 自然日（UTC `[2024-02-27T16:00Z, 2024-02-28T16:00Z)`）；启动时无当天日报或来源停点。换日已重读 AGENTS、统一入口、三个合同、ROADMAP 及本批游标。不重复处理已验收日期，不使用 Catchup，不访问暂停的混元，不扫描 Weekly。

## arXiv 现场与校准

只用[当期 arXiv CS 官方公告快照](https://web.archive.org/web/20240228031538id_/https://arxiv.org/list/cs/new)中的发布日，非收稿日或抓取时刻。原样本地缓存 `/private/tmp/asd240102-boards/20240228-20240228031538.html`，SHA-256 `e2ef393f8ef393bcd172ca89d8b47f6903413948a92d564e2e69cdbfad782b1c`；三个标题均为 Wed, 28 Feb 24，New #1–438、Cross #439–493、Replace #494–754。下列是从标题主题命中后实际读完整题摘的局部校准，不将 754 个位置转为逐篇深审队列。

| 原榜 / 身份 | 首批作者判断与待核边界 |
| --- | --- |
| #22 [BESA v1](https://arxiv.org/abs/2402.16880v1) | 层间等比例或局部最优不等 block 输出误差最小；已核 block 重建损失和可学习分配，区分 50% 非结构权重稀疏的 PPL/任务收益与硬件可兑现提速（`INFER-TENSORRT-LLM`）。后续发现较早同一家族信号，不用于本窗正面证据，恢复条件见日报 §5。 |
| #137 [HSTU v1](https://arxiv.org/abs/2402.17152v1) | 只拟取通用可借鉴的高基数、变长流式序列及计算布局证据；任务级 NDCG、线上指标和参数规模留在推荐器边界，不把定制注意力与 FlashAttention2 看成同表达式或通用文本结论。若无法隔离设计差异则不进候选。 |
| #161 [When Scaling Meets LLM Finetuning v1](https://arxiv.org/abs/2402.17193v1) | 把预训练尺度、下游样本数、LoRA/提示可调容量拆开，拟核双语翻译和摘要各自的交互、基座范围及拟合反侧，不能泛化到 RL 或普适小样本阈值（`TRAIN-LORA`）。 |
| #261 [Investigating Continual Pretraining in LLMs v1](https://arxiv.org/abs/2402.17400v1) | 域排序同时影响当前适应和旧域回归；拟核 GPT-2/不同模型族、前后向 PPL 定义、同 budget 与 latest checkpoint 反侧，不把旧任务评估等同参数遗忘测量（`TRAIN-PRETRAINING`）。 |
| #290 [Training-Free Long-Context Scaling v1](https://arxiv.org/abs/2402.17463v1) | DCA 区分块内、相邻块和更远块的位置处理；拟核对照准确率和兼容 FlashAttention 所指实现，不把无再训练写成不改语义或减少全局成对关系（`MODEL-LONG-CONTEXT`）。 |
| #400 [RAVEL v1](https://arxiv.org/abs/2402.17700v1) | 同时核干预目标属性和保留相邻属性，比单属性激活热图多一个选择性判据；拟核干预对象/模板和层的泛化范围，不把选中子空间当通用真实知识位置（`WORLDVIEW-REPRESENTATION`）。 |
| #427 [LoCoMo v1](https://arxiv.org/abs/2402.17753v1) | 长会话评价控制时间、角色与事件，分别衡量检索召回、事件记忆与答案；拟核人审过的对话生成协议、RAG 粒度与先前工件归属（`AGENT-MEMORY`）。 |
| #432 [Massive Activations v1](https://arxiv.org/abs/2402.17762v1) | 少量巨大激活在受测层可能起隐式偏置；拟核消除、替换和追加显式 bias 的干预对照及加载位置，不能泛化到任意离群值或用成因解释全部 attention sink（`MODEL-SELF-ATTENTION`）。 |
| #434 [BitNet b1.58 v1](https://arxiv.org/abs/2402.17764v1) | 三元原生训练与模型部署阶段的后量化设计不同；拟核同 token 数据的多尺寸对照、embedding/输出例外，以及估算 kernel/内存/能耗与部署指标的分账（`INFER-TENSORRT-LLM`）。 |
| #20 / #108 | 已读完整题摘，代表排除：前者 mHyER 是对语言练习的假想文档改写，缺独立的新通用检索机制；后者是小企业培训的参与者访谈和工作坊，不是训练或 serving 机制。 |

下一步先由非作者校准这批准入/排除；其余按主线核完整题摘、可疑版本/撤回及每日机构来源。本文件不是日级验收。敏感项只判断项目范围和非行动性防御证据，不记录实施或复现细节。

## 已定位的官方来源边界

- OpenAI [官方 News RSS](https://openai.com/news/rss.xml)缓存原件解析到 1,444 条，02-15 `08:00Z` 的[视频生成技术报告](https://openai.com/index/video-generation-models-as-world-simulators)至 03-05 `08:00Z` 的[公司公告](https://openai.com/index/openai-elon-musk)夹住本窗，feed 内没有本窗条目。不外推到历史 Research 入口或未收录的发布。
- Anthropic [官方 News 旧渲染](https://www.anthropic.com/news?subjects=alignment)显示 02-16 的政策条目、02-29 Prompt engineering for business performance、03-04 Claude 3 发布。02-29 的官方日期不移入 02-28；当代 News 页面分页不同，不能以其首屏代当时的完整 Research 范围。
- [Google Research 二月 Blog](https://research.google/blog/2024/02/)实际月档最新为 [02-22 VideoPrism](https://research.google/blog/videoprism-a-foundational-visual-encoder-for-video-understanding/)；[DeepMind publications p5](https://deepmind.google/research/publications/page/5/) 与 [p6](https://deepmind.google/research/publications/page/6/)在本次网页正文未取到历史分日边界。待原厂历史切片和具名作者原件定点检查；Blog 不替代 Publications。
- [Meta Engineering 二月档](https://engineering.fb.com/2024/02/)实际命中 02-20 Velox/Arrow 和 02-12 Python 等普通系统条目；不能据此关闭 Meta FAIR。#137 HSTU 先核精确 v1 与 Meta 原始发布，有界比较不从二手机构卡片定首公开。
- Qwen [官方 Blog RSS](https://qwenlm.github.io/blog/index.xml)原件 44 条，窗口最近前后分别是 Qwen1.5（02-04）和 Qwen1.5-MoE（03-28），源站索引无本窗条目。GitHub 公共 API 的默认分支 UTC 日窗 `since=2024-02-27T16:00:00Z&until=2024-02-28T15:59:59Z`：旧 Qwen 0，新 Qwen 仓 4 条；逐个核 [`ccbfa2d7dd`](https://api.github.com/repos/QwenLM/Qwen2/commits/ccbfa2d7dd)、[`bb563c07b0`](https://api.github.com/repos/QwenLM/Qwen2/commits/bb563c07b0)、[`7ffdd4de39`](https://api.github.com/repos/QwenLM/Qwen2/commits/7ffdd4de39)、[`a3168e8df4`](https://api.github.com/repos/QwenLM/Qwen2/commits/a3168e8df4)，差额是导航、GGUF 文档链接、vLLM 样例的模型仓命名和文字，不是 serving 机制或模型发布。
- DeepSeek MoE、LLM 默认分支同窗无提交，DeepSeek-Coder 有 [147170214b](https://api.github.com/repos/deepseek-ai/DeepSeek-Coder/commits/147170214bccecd5856bdeeb039f0eb460b28d1c) UTC 02-28 `04:27:00Z`，单一 `demo/app.py` 变更：向 `apply_chat_template` 补 `add_generation_prompt=True`，其他 token 截断等未改。若证实该历史 tokenizer 在此前缺输出起始标记，可作为窄的接口纠错；不从当前模型 card 或仅一次 GitHub 差分推运行时结果，Books 仍核已覆盖。机构级研究覆盖另查。
- Moonshot 官方网站仓、智谱 ChatGLM3、百度 PaddlePaddle/ERNIE 的默认分支均按同一 UTC fence 实查 0；这只是三个代码入口，不当厂商同期研究目录。须分别到官方发布档、Seed 对应公开分页或明确外缺位置；混元不访问。

### 官方目录补查

- Anthropic 实读[同期 News 快照](https://web.archive.org/web/20240229121208id_/https://www.anthropic.com/news)的 64 个 News 入口，以及 03-02 的[Research 快照](https://web.archive.org/web/20240302122948id_/https://www.anthropic.com/research)的 33 个 News 链接；可见列表未命中，靠近窗口的具名文章仍是 02-16 与 02-29，不外推到未收录工件。
- Google Research 两份官方 Publications 首屏[02-27 快照](https://web.archive.org/web/20240227123947id_/https://research.google/pubs/)与[03-04 快照](https://web.archive.org/web/20240304013910id_/https://research.google/pubs/)实际解析到相同 16 个去重 `/pubs/` 链接。DeepMind [Publications p5](https://deepmind.google/research/publications/page/5/) 实读列表在 02-29 两项视觉研究之后是 02-27 Set Learning，[p6](https://deepmind.google/research/publications/page/6/)继续接到 02-26。可见目录不等于全部项目。arXiv #161 和 [DeepMind 原页](https://deepmind.google/research/publications/49667/)是同标题、作者、数据范围和中心结论，后者标 02-22，故不认定 02-28 为该工作首次公开；还需判断 arXiv 是否有独立的实质证据变化。
- Meta 实读[02-23 Research 快照](https://web.archive.org/web/20240223003648id_/https://ai.meta.com/research/)只取到 6 个选列的较早研究链接，无法形成同期前后边界。#137 HSTU 的 arXiv v1 §3.1–3.4 / §4.2 Figure 5 实际比较的是变长序列和推荐任务点式聚合机制下的 encoder 与 FlashAttention2-based Transformer，不是同一数学表达式或通用 Serving 的提速对照。
- CDX 对 Kimi Blog、智谱 Research、Seed 英文论文入口以及 ERNIE 中文 Research 的 exact URL、`2024-02-22…2024-03-05`、HTTP 200 条件未返回同期页面。[MiniMax 02-22 快照](https://web.archive.org/web/20240222112907id_/https://www.minimax.io/blog)与[03-05 快照](https://web.archive.org/web/20240305102558id_/https://www.minimax.io/blog)返回的短 HTML 没有文章入口。不能把目录未恢复计为零；后面的具名补查不自动关闭整源覆盖。
- [Seed 英文论文目录](https://seed.bytedance.com/en/public_papers)源站同组分页可见 19+18+10=47 个条目，API 声称总数 52；头尾过窗锚点是 MegaScale（站点日期 02-23）与 SDXL-Lightning（03-02），可见结果没有 02-28。未返回的 5 项和 Blog 结果另列边界，不能算全量零命中。

### 补批准入与 Replace 父子比较

已读对应条目的完整题摘和下列 v1 必要区域。与第一批一样先交非作者校准；命中编号不是候选数量。

| 原榜 | 建议处置和确版限制 |
| --- | --- |
| #36 [Reactive Synthesis](https://arxiv.org/html/2402.16905v1) | 入选。§§5–8 把确定的时序约束交给合成控制器；只能约束被谓词/动作接口表示的承诺，不能担保 LLM 解释、现实状态和意图。评估主要为有限次数游戏，不援引非实际测试的领域示例。 |
| #37 [LDB](https://arxiv.org/html/2402.16906v1) | 入选。§2、Table 1 和 §3.5 用实际执行可见测试的中间状态诊断普通编程题，CodeLlama-34B 在各数据集相对无调试和自解释有不同增益，成本随可见 trace 与重复生成。不是形式证明，不涉及漏洞复现或入侵。 |
| #74 [Auditory Representations](https://arxiv.org/html/2402.16998v1) | 入选。§3.2/3.4、Figure 3 冻结两侧特征，70 类学习线性对齐，30 个留出类在 144 个候选上检索，另用置换的语言 embedding 作控制。可读语义相关不证明文本模型处理了波形或学到因果听觉。 |
| #124 [FaR](https://arxiv.org/html/2402.17124v1) | 入选。§2.3/Table 1 同一生成的 token score、P(True)、自报信心在两种指标下排名不同；§3.2/Table 3 反思路径比较用可控条件，模型生成的所谓事实和来源不是独立真实性核验，不能据 calibration 决定高风险自动放行。 |
| #183 [MathSensei](https://arxiv.org/html/2402.17231v1) | 入选。§§3–5/Table 4 把知识获取、符号/程序计算和终答合成当不同模块；MATH 的多个学科有异质结果，没有宣称更多工具必然单调或已证完整数字推理。 |
| #201 [MELoRA](https://arxiv.org/html/2402.17263v1) | 入选。§3.3/Table 2 的分块低秩相同参数对比（RoBERTa-base，平均 87.52 vs 86.79，任务单项并非全胜），不能把较高 rank 上界作无约束全矩阵适应；不等于合并多个独立部署的 LoRA。 |
| #310 [REAR](https://arxiv.org/html/2402.17497v1) | 入选。§§4.1–4.2/Table 3 的 relevance 训练与结果路由在 NQ top-1 噪声下可拆测；irrelevant 文档下所测 20.09 vs Self-RAG 6.23，未判来源真实，也不能从组合实验拆成单个评分器的因果。 |
| #315 [Interactive MHSA](https://arxiv.org/html/2402.17507v1) | 独立复核后窄入：§4.3 T8 在固定分解时开关跨头交互、固定交互时开关分解，分离出准确率和执行成本；只限 ViT-Tiny/ImageNet-1K，不推标准自回归计算。 |
| #319 [Latte](https://arxiv.org/html/2402.17512v1) | 入选。§2.5 固定 latent 数时递归状态与单步成本不随历史长度长大；Table 2 的非因果 Retrieval 在所报两设置都为 50.60，低于原 attention 57.46，因果性能需读 §3.2，不把两种 mask 和任务结果混用。 |
| #376 [QRData](https://arxiv.org/html/2402.17644v1) | 入选。§§2–5/Table 2 把需附数据的题和自然语言题分离，也分统计/因果和真/模拟数据人群；有 Python 不保证问题建模、识别假设或工具用法正确，汇总不证明干预。 |
| #431 [Optimal Learning](https://arxiv.org/html/2402.17759v1) | 入选。§§2–4 用样本权重控制训练轨迹并优化目标损失曲线面积，定理在连续极限给必要条件，不给全局可达保证或任意训练在线最佳权重；实证与额外求权重成本另算。 |
| #435 [ShapeLLM](https://arxiv.org/html/2402.17766v1) | 入选。§§2.2–2.3/4.2/5.2 与 Table 3：点云、多视角对齐和具部件词义的 3D QA/grounding；指标不能证明视觉坐标已跟真实机器人执行坐标对齐或闭环成功。 |
| #652 [Cascade Speculative Drafting v4](https://arxiv.org/html/2312.11462v4) | 比对 [v3](https://arxiv.org/html/2312.11462v3)：核心 3 张表、级联停止与目标核验路线不改；§3 两处文字和 §6 相关工作变化未变更工程结论，不重复立项。 |
| #716 [ProSparse v2](https://arxiv.org/html/2402.13516v2#S4) | 重要纠错，入选但不重复评分。对 [v1 §4](https://arxiv.org/html/2402.13516v1#S4)，常识组、BoolQ 和 AGI-Eval 的指标说明从 PPL 改 accuracy；T1–3 数值不变，v2 加一节 AGI-Eval 说明。影响读数解释，不是重新训练或新加速；此前工作日期不移动。 |
| #754 [LoRA Asymmetry v2](https://arxiv.org/html/2402.16842v2) | 对 [v1](https://arxiv.org/html/2402.16842v1)拟排除：正文章节规范化后方法、关键界和 9 张数值表不表现为新增设计或证据；不移动既有家族日期。 |

### 原榜最后一轮筛选

- 独立于关键词命中数，从 New/Cross/Replace 实际读到最后一个项目。题名多义时回到完整摘要，特别沿优化尺度和参数预算、生成与表示、评测与 agent 控制三条线复过一次。#33/#46/#119/#198/#251/#283/#288/#328/#370/#393/#404/#437 读完整题摘与确版必要机制/对照，入日报；#79 的 SOS 与 #268 的一致性工具未隔离系统设计改变；#145 后按状态和数据不变约束的独立对照窄入，见下。#174 在离线模拟器用条件满意度训练，未把时序偏好变成可验证的执行门，具体模拟比较不代受控 Agent 系统。
- #403 的混合位宽低成本 proxy 对照以视觉网络训练/分类为主，不能兑现相同 LLM kernel 或服务负载；#20/#108 等代表排除见上。安全信号 #28/#29/#42/#44/#59/#82/#182/#200/#335 只做主题与权限边界判断；不提取攻击、复现、自主对抗或规避步骤；仅题名风险明确或原题摘不足以隔离可采防御证据时关闭。#128/#129/#138/#153、Cross #440/#443 与 R742 的生物分支不进入本项目研究，不以相邻工程术语保留。
- #419 [Tower v1](https://arxiv.org/html/2402.17733v1)对 [Unbabel 1 月 11 日官方发布、2 月 9 日更新](https://unbabel.com/announcing-tower-an-open-multilingual-llm-for-translation-related-tasks/)里的 LLaMA2 7B/13B、20B token、继续预训练→多任务 SFT、TowerBlocks/TowerEval 同家族。论文 §3 有更完整的语言组排序说明，但未把这些表与原评测数据拆成新的训练机制或受控证据；不重新当成 02-28 首发。同理 #161 是作者更早公开的既有结果，不见足以变更长期认知的额外实验，不用 OpenReview 验证页补结论。
- #427 [LoCoMo 原榜 v1](https://arxiv.org/html/2402.17753v1#S6)采用的事件是带 Tables 2–3 的正式论文正文，首次已核 arXiv 公告 02-28。[作者网站仓历史](https://github.com/snap-research/locomo/commits/main/)有更早的页面准备和[数据链接差分](https://github.com/snap-research/locomo/commit/c729d9ec49755ffd40584bb39e2119deb729be26)，并不证明在同一日公开正文或已有所有实验表；[ACL 正式版](https://aclanthology.org/2024.acl-long.747/)更晚。不将早期数据站发放日期与本次论文合成一个新材料。
- #447 核 [stat.ML 精确 v1](https://arxiv.org/abs/2402.16991v1)唯一提交 02-26 19:52:33Z，错过 14:00 EST 截止。按[同期公告规则](https://github.com/arXiv/arxiv-docs/blob/f5ae15ba6afd7151d45e950355595a2fc0875458/source/help/availability.md#L10-L51)最早名义界 02-28 01:00Z；[DataCite 官方对象](https://api.datacite.org/dois/10.48550/arXiv.2402.16991)同 DOI、client `arxiv.content`、state `findable`、`registered=2024-02-28T03:51:53.000Z` 是最晚界。整个可能区间在北京 02-28，不能把这些边界叫作精确公告时分；未找到具名更早论文正文，不因 Cross 单独定日。
- Replace 具名补查：#573 [v1](https://arxiv.org/html/2306.17492v1)→[v2](https://arxiv.org/html/2306.17492v2)主表新增三组 DPO，组别反侧入报告；#685 [v1](https://arxiv.org/html/2402.03563v1)→[v2](https://arxiv.org/html/2402.03563v2)v2 T3 把已存 v1 T13 的分隔符表换位置并标明 BOS/EOS，四行 AUC/Acc 不变；v2 改用部分 Pythia 读数和列示格式，在 v1 附录已能对回相关层/任务，不当作新切片，也未能定点确证统一换层或重跑；撤回重要修订。#675 [v1](https://arxiv.org/html/2401.17464v1)→[v2](https://arxiv.org/html/2401.17464v2)同 14 张表内容重排、核心公式和效果口径未见新结论；#713 [v1](https://arxiv.org/html/2402.12563v1)→[v2](https://arxiv.org/html/2402.12563v2)十张表的数值按顺序皆同，主要为评价命名与说明；#742 同表与公式，安全无关的通用更新未见变化，不打开应用域；#752 仅核 GAIA 正常用途的 T1/2，v1/v2 主值与对照相同，不视为新机制，未审其对抗附录。
- 当窗 DeepSeek Demo 只补参数；33B 与 6.7B 的作者模型历史均有 2023-12-13 的确版 tokenizer（日报 §4 固定链接），实读两个 JSON，确认默认不加 assistant 起始字符串、开关开启才加，不从现行 API 猜过去的模板。当前再次读同一 GitHub REST URL 返回 403，未绕过；前次成功的差分与合法取得的模型作者工件是不同证据。未运行 checkpoint 或模型比较。
- #145 [DSEval v1](https://arxiv.org/html/2402.17168v1#S6)、#414 [Latent Aligners v1](https://arxiv.org/html/2402.17723v1#S4) 独立复核后窄入：前者 §6/T2 确实隔离参考状态重置、错误累积与原数据/呈现约束，后者 T1 同一 Landscape 的 MM-Diffusion 对照可独立看 FAD 与 FVD 的相反方向。只采用离线评价契约或有限模态对照，不转为普适保证。#405 [ProxConnect++ v1](https://arxiv.org/pdf/2402.17710v1)另取得精确 PDF，§3.1 的前后量化分解、Table 2–4 与 E2E BWAA 发散均可核，却早在 [NeurIPS 2023 同家族正式稿](https://proceedings.neurips.cc/paper_files/paper/2023/file/7f70331dbe58ad59d83941dfa7d975aa-Paper-Conference.pdf)已见；维持原榜日，无本窗新增。
