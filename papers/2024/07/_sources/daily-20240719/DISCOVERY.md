# 2024-07-19 Daily：发现、日期与筛选停点

- 目标北京时间自然日 `2024-07-18`；作者检查 2026-12-03 02:15–02:29（+08:00）。授权只覆盖历史 Daily；本记录不代表其他日期或 Weekly。共享缓存只复用来源原始响应。
- [CS new 原公告](https://web.archive.org/web/20240718014944id_/https://arxiv.org/list/cs/new)目标为官方 `https://arxiv.org/list/cs/new`，存档取样 `2024-07-18T01:49:44Z` 是抓取时间，非逐篇公开时刻。原始正文 SHA-1 `54e5714a2e24316c305132b127fd1f8355720b06`，Base32 `KTSXCSROEQYWYMCRGKYSP7I7QNKXECYG`。三个标题为 Thursday, 18 July 2024，分别显示 434 of 434 New、34 of 34 Cross、323 of 323 Replacement，无后页；没有用 Catchup、提交日期阈值、检索引擎日期或后续 Weekly 推归属。
- 原公告按 arXiv ID 合并跨分类。同一 ID 的论文、项目、权重、后来会议出版不是日报里额外家族。打开精确原稿的相关方法、对照与局限，现有 abs 只查版本/公开纠错，不把后来稿反投 7 月 18 日。有具体撤回信号才核该版本状态；不为没有信号的条目遍历全史。

## arXiv 主题与停止范围

在 `cs.CL/LG/DC/AI` 主线和 `CV/RO/AR/PL/OS/PF/IR/MA` 补检，执行标题/摘要定位。使用如下词族，再浏览每段相关标题补新命名、同义与跨类；命中后读相应完整题摘，再做语义判断。无关分类条目不是待关闭队列，没有逐篇打开 791 条或声称主题召回完备。

| 切片 | 查询词族与补检停点 |
| --- | --- |
| 模型 / 训练 | language/foundation model、in-context/compositional、n-gram、tokenizer/embedding、ternary/binary/INT4、pre-training/fine-tuning、LoRA、multi-expert、patch prediction、long sequence、state space/recurrent；补读 GoldFinch、MEMO、Spectra 等非通用标题与可见 Replacement |
| 执行 / 硬件 | inference/serving、draft/verification、cache、activation offload/recompute、parallel、GPU、accelerator/PIM/DRAM/FPGA、compiler/tiling；针对重复稿只比机制、限制和实际评价变更 |
| 表示 / 多模态 / 具身 | multimodal/vision-language、representation/probe、token compression、diffusion/reflow/sampling、policy/flow/occupancy、navigation、camera control、contact；视觉和机器人补检停在基础模型/生成机制、状态或执行契约，不扩成通用控制论文 |
| 检索 / Agent / 评估 | retrieval/rerank/RAG、diversity/relevance、knowledge-graph、task intent、feedback、tool、coordination、evaluation/generalization；留修改检索目标、可辨识失败条件、验证/权限边界的证据，不扩成模型应用列表 |

公告中候选按报告 §3 精确链接登记；下列排除是按主题/理由留存的代表性或有版本信号的定点记录，不是全量条目表：

| 事件或线索 | 判断/停点 |
| --- | --- |
| [LLM Inference Serving Survey](https://arxiv.org/abs/2407.12391v1) | 完整摘要是已有 2023 年以来系统方法与实务考虑的分类；未见独立受控证据改变运行设计，不因方向相关入选。 |
| [Optimizing Query Generation](https://arxiv.org/html/2407.12325v1) | §§3–4 虽用 top-k BM25、dense 或 hybrid 对改写候选作平均相关排序，但原始评价是三个 BEIR 检索分数/有限增量，不控制端到端生成、成本或 query drift。没有把摘要声称的减少幻觉当作证据；分清与本日被纳入的集合覆盖目标及固定生成器 QA 对照。 |
| [Indic 数据与分词](https://arxiv.org/html/2407.12481v1) | §3/§4 的清洗、MinHash、BPE 与按语种收集配方同受测 token/word 比；与基线词表和训练库并未配平，未给受控 LM/跨域证据分离分词法与训练分布。只记本地语料事实，不把作者的整体质量叙述当结论。 |
| [AIOpsLab 早期愿景报告](https://arxiv.org/abs/2407.12165v1) | 题摘层面只记录为平台工程线索；不从可操作的安全相关内容导出复现配置、步骤或自动化流程。可安全采用的框架宣称不证明与既有编排相比实际生产可靠性增量；不倒用后续正式完整论文。 |
| [CHOSEN 对照外的通用集群干扰](https://arxiv.org/abs/2407.12248v1) | 现有微服务评分问题不直接给大模型训练/推理阶段的关键资源和模型状态条件。 |
| [多 Agent 意向传播](https://arxiv.org/html/2407.12532v1) | §§3–4 确认用组内目标消息组织意向；§4.1 的交通流标签和网页活动文本样例不是有独立环境状态和提交时序的 Agent 轨迹，§4.4 单组数字不足以独立地验证活跃 Agent 动态加入/故障或真实事务的机制收益；不把角色命名当作状态契约。 |
| [OpenRLHF v3](https://arxiv.org/html/2405.11143v3) | v2→v3 含安装示例/工件链接、训练技巧列表调整与 Appendix A 新 Iterative DPO 概述；未给新增 rollout-更新协议、精确运行版或其同预算结果。按修订判断，不把框架 v1 既有 Ray/vLLM 机制搬来。 |
| [Think Big, Generate Quick v3](https://arxiv.org/html/2402.16844v3) | 对照 v2/v3 Appendix D：两版已有固定 prompt、变 generation 长度的 runtime/FLOPs 图；核目标段落，图号与表述变化无新的同配置 end-to-end 对照。 |
| [OPT-Tree v2](https://arxiv.org/html/2406.17276v2)、[Self-play with Execution Feedback v2](https://arxiv.org/html/2406.13542v2)、[QVD v2](https://arxiv.org/html/2407.11585v2)、[Knowledge boosting v2](https://arxiv.org/html/2407.11055v2) | 定点比较这些家族 v1/v2 的方法、主实验图表和限制；未见改变当前设计结论的差额。会议/元数据和引用变化不作新技术贡献；不由此说全文或 PDF 字节一致。 |
| [Skywork-Math v2](https://arxiv.org/html/2407.08348v2) | 原 [07-13 v1](../../13/README.md)已审。核附录 D/F 表、数值及主结论，两版本变化见标题/作者引用等格式，表 12、14 的相关数据相同；不改变难度桶或训练数据扩展结论。 |
| [GIVT v4](https://arxiv.org/html/2312.02116v4)、[Diffusion-ES v2](https://arxiv.org/html/2402.06559v2) | v4 与 v3 已有连续 latent/GMM、CFG/采样、生成和 panoptic 主实验；camera-ready 新增说明与比较附录表主要标第三方 FLOPs 缺失而非新匹配机制验证。Diffusion-ES v2 对照 v1 主机制/关键实验不变，结论措辞及致谢不重计。 |
| CCoE（arXiv 2407.11686） | [官方版本史](https://arxiv.org/abs/2407.11686)标当日 Replacement 对应的 v2 withdrawn；不采用 v2，也不拿后一版补成当日证据。 |

替换公告没有精确版本号的关键项，使用当前 abs 历史的 v2/v3 提交顺序与当日列表共同归日。入选的 TaylorShift v2 和 AR Universal Learners v2 构成两个修订事件；对照旧版只为定位本次增量。新论文的 arXiv 日榜决定日期；如 ADED 与 N-gram v1 提交早于日榜，不额外移动归属。组合 ICL/Mamba-PTQ 工作坊评论与 NavGPT-2/LookupViT/SlimFlow 的 ECCV 状态不足以立独立会议事件；按已发现论文核精确稿，不扩扫工作坊。GoldFinch 作者项目当前 README 回指同一 arXiv，仍未核历史权限/代码运行，不用仓库建立日期替代首次公开正文。

明确处于暂停范围的 AI for Science 和敏感操作路线停在范围线，不跟进材料链；混元整源及不可拆分证据、用户指定的 OpenReview 唯一对象不访问、不列候选。公开论文普通作者单位名或其他论文的目录引用本身不等于混元来源。

## 每日官方入口与具名补检

- OpenAI 从 [Research](https://openai.com/research/) 到 [官方 RSS](https://openai.com/news/rss.xml)，按窗口查日期切片。`Thu, 18 Jul 2024 10:00:00 GMT` GPT-4o mini = 07-18 18:00 +08；`Thu, 18 Jul 2024 00:00:00 GMT` Enterprise = 07-18 08:00 +08；上一 [07-17 Prover-Verifier Games](https://openai.com/index/prover-verifier-games-improve-legibility/)是窗口外。日内两条原文均读，合规页上的 2025-12-11 更新与首次披露分开。
- [Anthropic Research](https://www.anthropic.com/research) → [News 日期近邻](https://www.anthropic.com/news?subjects=alignment)：07-09 prompt evaluation、11 Haiku 授权微调、16 Android、17 基金、08-01 地区发布。定点 `site:anthropic.com research July 18 2024 model Anthropic Claude July 18` 至可见首屏，无可定位的当日技术正文；不是整站完整历史。
- [Google Research 月档](https://research.google/blog/2024/07/)共 7 行，07-16 与 22 间两行标 07-18，其中一条属暂停范围，不打开；另一条代码迁移读机制与评价、由原文回查 [2023 DIDACT](https://research.google/blog/large-sequence-models-for-software-development-activities/)和[2024-04构建修复](https://research.google/blog/safely-repairing-broken-builds-with-ml/)，以及针对标题搜索找到的 [2025 作者报告](https://arxiv.org/abs/2501.06972v1)。[DeepMind Blog 第 9 页](https://deepmind.google/blog/page/9/)与[Publications 精选第 4 页](https://deepmind.google/research/publications/page/4/)定位本周近邻，ICML 预告为 07-19，不替代未恢复的全部出版目录。
- [Meta 当前 FAIR Research Publications](https://ai.meta.com/research/publications/)未提供历史日切片。日期一侧 [06-18 发布](https://ai.meta.com/blog/meta-fair-research-new-releases/)与[07-23 Llama 3 论文发布](https://ai.meta.com/research/publications/the-llama-3-herd-of-models/)已核；官网域 `July 18 2024 FAIR Meta language model multimodal technical` 首屏有效旧命中为窗外，动态 [Blog 导航](https://ai.meta.com/blog/?page=9)不作为当日完备证明。
- [Qwen RSS](https://qwenlm.github.io/blog/index.xml)字段 `+0800`，近界 `Fri, 07 Jun 2024 00:00:00 +0800` / `Thu, 08 Aug 2024 00:00:00 +0800`；[DeepSeek 更新](https://api-docs.deepseek.com/updates/)则 06-28 → 07-24/25，[Kimi API changelog](https://platform.kimi.com/blog/posts/changelog) 07-10 → 07-31。核 [DeepSeek](https://github.com/deepseek-ai)/[Moonshot](https://github.com/MoonshotAI)组织项目入口与官方域 `2024年7月18日 DeepSeek Kimi 智谱 GLM` 首屏；末两者不是研究历史索引。
- [Z.ai Research](https://www.zhipuai.cn/zh/research)与[Release Notes](https://docs.z.ai/release-notes/new-released)可见条目未回溯到目标日，官方[新闻页 3](https://www.zhipuai.cn/zh/news?page=3)的 07-12 ICLR 转载/企业类消息不是 07-18 技术正文；与上条日期定点共用查询，未将新闻列表当 Research 档案。
- Seed [技术论文列表](https://seed.bytedance.com/en/public_papers)与[技术 Blog](https://seed.bytedance.com/en/research)的官方接口 `get_article_list_v2?publish_year=2024&count=20&order_desc=true`：论文 `article_type=1`，US `page_token=0/20/40` 返回 19/18/10（总数字段 52、末页 has_more=false），CN 同三页 0/0/0，不能记成零发布。US 第 20 页 07-10 的 `1720540800000` 与 07-29 的 `1722182400000` 中无 07-18。Blog `article_type=2`，US 0/20 为 2/0（total 31），CN 0/20/40 为 2/0/0（total 43），均至 has_more=false；可见日期 10-11 / 12-12，停在入口实际返回。
- [百度千帆更新](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj)2024-07 的 07-18 三行：DPO 扩展低秩可训练部分、算力计费 API、定制服务命名/QPS 取值与付费方式。首项是已知目标下的产品选项，未公开优化本身或等质量开销，不扩展 release 审阅；后两项缺少当前研究范围内的执行机制变化。核 [ERNIE Blog](https://ernie.baidu.com/blog/zh/) 与百度域日期补检；当日产品手势摘要不代表新模型机制。
- [小米 MiMo 项目](https://github.com/XiaomiMiMo/MiMo)与[2025 第一季披露 §AI](https://ir.mi.com/static-files/ad8fe815-6b9f-4ee5-bd3c-5a83c1c76f9a#page=3)将首代开源推理产品置于 2025-04；仅 MiMo 项目作为不适用，不断言公司当时没有相关研究。
- [MiniMax 中文](https://www.minimaxi.com/blog)与[英文](https://www.minimax.io/blog)技术入口当前下界较窗晚，[Agent Tech archive](https://agent.minimax.io/docs/techblog)仅更晚的 Code 研究；与百度共用 07-18 官网域技术词定向补检至首屏，未恢复当期材料。
- 仅对 Mistral NeMo 具名发布核对 [Mistral 原公告](https://mistral.ai/news/mistral-nemo/)、[NVIDIA 当日消息](https://nvidianews.nvidia.com/news?page=115)及 [base 卡](https://huggingface.co/mistralai/Mistral-Nemo-Base-2407) / [instruct 卡](https://huggingface.co/mistralai/Mistral-Nemo-Instruct-2407)。作者卡当前状态证 artifact 身份，不能证明精确到秒的历史可见；发布日期按两方原始公告的日期级口径，保留 [NVIDIA 07-26 技术文章](https://developer.nvidia.com/blog/power-text-generation-applications-with-mistral-nemo-12b-running-on-a-single-gpu/)为窗外，不倒作首发证据。无周频扫描、无固定 HF Papers 扫描，只有该家族触发的官方证据。

## 外部保留与定点重开

如下为来源级外部缺口，不作为正面支持、Books 采用或无遗漏结论。现有公开页面与当日具名检索结果不足以恢复：

| 来源及回开位置 | 必需原件 / 可接受替代 |
| --- | --- |
| [Meta FAIR](https://ai.meta.com/research/publications/) | 07-18 技术出版历史列表，或同日原始归档/作者完整技术正文与日期。只定点核该日 FAIR。 |
| [DeepSeek](https://api-docs.deepseek.com/updates/) 与 [Moonshot](https://platform.kimi.com/blog/posts/changelog) | 各自该日历史研究条目和可复核日期；若得官方发行页/项目同日公开正文，只重开该家族。不能用更晚 API 日志替代。 |
| [Z.ai](https://www.zhipuai.cn/zh/research) | 目标日 Research 归档或当日 GLM 提出新机制的版本化发布/技术正文；当前迁移后的新闻/Release 仅作线索。 |
| [Seed](https://seed.bytedance.com/en/research) | 覆盖七月的技术 Blog 原档和造成论文接口 total/返回不同的缺页原件；若只有新具名作者稿，限目标日实际事件。 |
| [百度文心](https://ernie.baidu.com/blog/zh/) | 07-18 技术目录旧版、千帆具名 DPO+LoRA 若另有不同训练机制/同质量对照的正式发布；不再查相同表项。 |
| [MiniMax](https://www.minimax.io/blog) | 当时中英文官方历史截图/原始技术稿和日期字段，不以当前 Blog 无匹配补作零命中。 |

混元整源与不可拆分路线、指定 OpenReview 对象和 AI for Science 必须由用户恢复研究范围，不当作抓取失败。无访问失败被当成零命中。
