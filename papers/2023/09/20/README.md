# Daily Research — 2023-09-20

**规范：** V3
**窗口：** 2023-09-19 ～ 2023-09-19
**状态：** 完成
**Books：** 纳入本次
**检查时间：** 2026-12-16T13:53:23+08:00

## 1. 结论

原九项和五项补筛已验收（13 项标准、1 项深入），候选日期未动。Struc-Bench 与 PDFTriage 的长期判断已有章节覆盖，其余十二项仅报告，不改 Books。已独立确认现有来源切片及停止点；原榜和制品公开时钟的残余缺口在 §5 隔离，不支撑全覆盖断言。

## 2. 来源覆盖

[查询、日期原字段和筛选记录](../_sources/daily-20230920/DISCOVERY.md)保留本窗实际停止位置。

| 来源 | 检查范围与依据 | 结果 | 缺口 |
| --- | --- | --- | --- |
| SRC-OPENAI | [OpenAI RSS](https://openai.com/news/rss.xml)：1,470 条中当日为 15:00 BJT 外部评估网络公告；仅为招募和流程说明。 | 已检查 | 不当作新增防御效果或操作细节。 |
| SRC-ANTHROPIC | [Anthropic News 回放](https://web.archive.org/web/20240117110819id_/https://www.anthropic.com/news)：当日为 RSP（22:00 BJT）与 Long-Term Benefit Trust（20:00 BJT），后者为组织治理背景。 | 已检查 | 限刊目及首版政策，后版不回填。 |
| SRC-GOOGLE-AI | [Google 月档](https://research.google/blog/2023/09/)跨 09-15/21；[DeepMind 刊目](https://deepmind.google/research/publications/page/9/)具名生命科学项排除；[Bard 产品原页](https://blog.google/products/bard/google-bard-new-features-update-sept-2023/)的 `article:published_time` 为日期级 09-19，只有产品接口说明。 | 已检查 | Research Publications 历史日级快照未取回；限定已见栏目画面，不声明全站零条。 |
| SRC-META-AI | [Meta 刊目第 24 页](https://ai.meta.com/results/?content_types%5B0%5D=publication&page=24)：当日目录两项：EgoTV 属 03 月原著再刊，另一项为专用在手旋转。 | 已检查 | 限目录切片与具名排除，不覆盖未归档工件。 |
| SRC-QWEN | Qwen 主仓及 Qwen-VL 日参数切片无续页、显示的 3 条都实际为北京 09-18；HF 四仓日切片无更新证据，ModelScope 四仓 revisions 可读。 | 已检查 | HF 的两个文本仓可见提交从 09-24 起；ModelScope revisions 非完整提交归档。仅限已查切片。 |
| SRC-DEEPSEEK | [DeepSeek](https://www.deepseek.com/)定点查当日模型/推理发布，官网同期精确 CDX 空。 | 受阻 | 需北京 09-19 的同期技术目录或带公开日期的具名工件；不计零命中。 |
| SRC-MOONSHOT | [早期官网仓 master](https://github.com/MoonshotAI/moonshotai.github.io/commits/master/?since=2023-09-18T16%3A00%3A00Z&until=2023-09-19T16%3A00%3A00Z) commitGroups 空且无续页，Kimi 入口同期 CDX 空。 | 受阻 | 需同期博客/部署归档或具名发布；空代码分支不代替机构快照。 |
| SRC-TENCENT-HUNYUAN | 用户暂停，未访问。 | 受阻 | 只由授权方恢复。 |
| SRC-ZAI | [Research](https://www.zhipuai.cn/zh/research) 同期 CDX 空；[ChatGLM2 main](https://github.com/zai-org/ChatGLM2-6B/commits/main/?since=2023-09-18T16%3A00%3A00Z&until=2023-09-19T16%3A00%3A00Z) commitGroups 空、无续页。 | 受阻 | 需可定窗的研究页或作者发布；不外推其它分支。 |
| SRC-BYTEDANCE-SEED | [2023 论文 API](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&count=20&page_token=0&order_desc=true) 实取 11/11、无续页，日期邻点 09-09、10-20，Research 同期 CDX 空。 | 受阻 | 论文切片已核；缺同期技术博客，不从论文档推断无发布。 |
| SRC-BAIDU-ERNIE | [release/v1.5 日切片](https://github.com/PaddlePaddle/ERNIE/commits/release/v1.5/?since=2023-09-18T16%3A00%3A00Z&until=2023-09-19T16%3A00%3A00Z) commitGroups 空、无续页，技术博客同期 CDX 空。 | 受阻 | 需同期技术博客、具名发布或可核归属的工件。 |
| SRC-XIAOMI-MIMO | [厂商披露第 3 页](https://ir.mi.com/static-files/ad8fe815-6b9f-4ee5-bd3c-5a83c1c76f9a#page=3)确认 MiMo 于 2025-04 推出。 | 不适用 | 仅限此项目。 |
| SRC-MINIMAX | [中文博客](https://www.minimaxi.com/blog)与[英文入口](https://www.minimax.io/blog)按本窗具名主题定点，英文同期 CDX 空。 | 受阻 | 缺 2023-09-19 的日期切片或具名技术正文。 |
| SRC-ARXIV | [arXiv Atom](https://export.arxiv.org/api/query) 主题提交切片 134/134；论文以精确 DOI 公告包络和 v1 核归属。CS 与 CL/LG/AI/CV/DC 的近期榜首页实取但未及 Tue 19，拍摄日与栏头未混。 | 受阻 | 主题具名补筛经 §6 回执；未恢复 09-19 完整原榜三栏，分页尝试及外部重开条件见[来源记录](../_sources/daily-20230920/DISCOVERY.md#验收前补查)。 |

## 3. 候选与判断

单项证据与 Books 处置见 §4，独立证据回执的写审分工见 §6。单项完成不代替日级结论。

| 材料 | 公开时间 | 项目贡献与评分 | 审阅结果 | Books决定 |
| --- | --- | --- | --- | --- |
| [Anthropic RSP v1.0](https://www-cdn.anthropic.com/1adf000c8f675958c2ee23805d91aaade1cd4613/responsible-scaling-policy.pdf) | 2023-09-19 | 将评测证据、最低保障和继续训练／部署的授权绑定；2 + 2 + 2 = 6。 | 标准完成 | 仅报告：`PLATFORM-SECURITY` Ch72；首版机构门禁协议，不是评测有效性或控制实施回执。 |
| [Vocabulary-level Memory Efficiency v1](https://arxiv.org/pdf/2309.08708v1) | 2023-09-19 | 已知输入集合可先确定实际 token ID 支集，裁输入 embedding 行并重映射；2 + 2 + 2 = 6。 | 标准完成 | 仅报告：`MODEL-EMBEDDING` Ch12；批前可见和不依赖全词表输出是必要条件。 |
| [Contrastive Decoding Improves Reasoning v1](https://arxiv.org/pdf/2309.09117v1) | 2023-09-19 | 重要修订式证据：同一 expert 比较有／无旧对比目标，新增推理任务与过强 amateur 惩罚的反例，不重复评分。 | 深入完成 | 仅报告：`MODEL-SAMPLING` Ch20，实验扩展不改旧算子的定义。 |
| [Sorted LLaMA v1](https://arxiv.org/html/2309.08968v1) | 2023-09-19 | 把共享输出头下的多个 layer 前缀作为 SFT 目标，使中间层能单独输出；2 + 2 + 2 = 6。 | 标准完成 | 仅报告：`MODEL-DECODER-ONLY` Ch18，覆盖训后前缀代价，不建议任意 token 直接切深度。 |
| [CulturaX v1](https://arxiv.org/html/2309.09400v1) | 2023-09-19 | 将多语言清洗和去重按语种体量分开核算，暴露长尾语料的治理覆盖边界；2 + 2 + 2 = 6。 | 标准完成 | 仅报告：`TRAIN-DATA` Ch27，清洗账本而非因果训练收益。 |
| [Reading Comprehension Domain Adaptation v1](https://arxiv.org/html/2309.09530v1) | 2023-09-19 | 同一领域继续预训里，将已有原料转换为可问答文本，区分知识探针与提示可用性；2 + 2 + 2 = 6。 | 标准完成 | 仅报告：`TRAIN-PRETRAINING` Ch28；领域任务口径不等部署能力。 |
| [Scaling Instruction-Tuned LMM v1](https://arxiv.org/html/2309.09958v1) | 2023-09-19 | 在同份指令数据上对比主干规模、全参和低秩适配所付训练费用；2 + 2 + 2 = 6。 | 标准完成 | 仅报告：`TRAIN-LORA` Ch30；限模型、epoch 与评审口径，不宣布 LoRA 优于全参。 |
| [Struc-Bench v1](https://arxiv.org/pdf/2309.08963v1) | 2023-09-19 | 将结构合法性与单元格内容匹配拆成分项，避免仅用串相似度决定产物可消费；2 + 2 + 2 = 6。 | 标准完成 | 已有覆盖：`PLATFORM-EVALUATION-SYSTEM` [Ch66](../../../../books/part-06-ai-infrastructure/66-evaluation-system.md#benchmarkevaluation-与-testing-不是同一个层次)，TabReX 区分事实关系与行列/表头/合并单元的结构检查，专用结构检查不替原文语义核对。 |
| [OWL v1](https://arxiv.org/html/2309.09298v1) | 2023-09-19 | 在冻结主干上按表示选择多个低秩适配器，比较同项目固定 LoRA 分支；2 + 1 + 2 = 5。 | 标准完成 | 仅报告：`TRAIN-LORA` Ch30；领域选择题反侧，不作为成本与普适证据。 |
| [PDFTriage v1](https://arxiv.org/html/2309.08872v1) | 2023-09-19 | 结构地址读取与语义检索并存，图表 caption 不能替代单元格；2 + 2 + 2 = 6。 | 标准完成 | 已有覆盖：`AGENT-RAG` [Ch76](../../../../books/part-07-agent/76-rag.md#文档结构查询改写与答案核验必须分层消融)，文档导航、原页回取及证据核验已有分层。 |
| [nn-JIT.web v1](https://arxiv.org/html/2309.08978v1) | 2023-09-19 | 将前置编译和端上快搜分账，以受限搜索空间适配实机；2 + 2 + 2 = 6。 | 标准完成 | 仅报告：`INFER-TENSORRT-LLM` Ch49；旧浏览器/模型工作负载不够改变现有后端与冷启动决策。 |
| [LoRA-RLHF v1](https://arxiv.org/html/2309.09055v1) | 2023-09-19 | 偏好胜率与对参考分布的偏离可走势不同，不能用胜率代替 KL 验收；2 + 2 + 2 = 6。 | 标准完成 | 仅报告：`TRAIN-RLHF` Ch31；没有 full FT 无 KL 配对，不能把结果升级为低秩隐式正则。 |
| [Cross-Lingual Knowledge Editing v1](https://arxiv.org/html/2309.08952v1) | 2023-09-19 | 放宽目标语言读出后仍有编辑迁移差距，须把语义正确与输出语言分开；2 + 1 + 2 = 5。 | 标准完成 | 仅报告：`WORLDVIEW-REPRESENTATION` Ch5 的表示/读出诊断，有限中英任务不引入通用编辑规则。 |
| [Selecting Dense Retrievers v1](https://arxiv.org/html/2309.09403v1) | 2023-09-19 | 多数无监督代理不能超过朴素选型，最优项损失和全排序相关性不能互代；2 + 1 + 2 = 5。 | 标准完成 | 仅报告：`AGENT-RAG` Ch76；指定 BEIR 目标域切片与候选池的反例，不给代理定通用排名。 |

## 4. 证据与知识整合

### [Anthropic RSP v1.0](https://www-cdn.anthropic.com/1adf000c8f675958c2ee23805d91aaade1cd4613/responsible-scaling-policy.pdf)

原 PDF 标 09-19 生效并与[作者刊目](https://www.anthropic.com/news/anthropics-responsible-scaling-policy)匹配，刊目历史字段 07:00 PDT 即 22:00 BJT。只保留防御性制度判断：证据达不到所需保证时暂不升级训练或部署，并按审批程序复核。是规范承诺，不能外推控制在实际项目全部落实或阈值可直接移植；不提取攻击、测试操作或危险能力细节。

### [Vocabulary-level Memory Efficiency v1](https://arxiv.org/pdf/2309.08708v1)

§4–6、Table 2：SQuAD 验证的 XLM-RoBERTa 峰值 allocated memory 1186→471 MB、该表 F1 均 89.2，这些是受测已知输入种群。词表扫描、重映射、生成端 weight tying 与流式新 token 会改变合同。不将裁已知输入行写成通用缩词表、输出概率等价或服务级净省。

### [Contrastive Decoding Improves Reasoning v1](https://arxiv.org/pdf/2309.09117v1)

[旧论文](https://arxiv.org/abs/2210.15097) 已有强弱模型对比，非本次首发机制。[v1 §3.2–3.3](https://arxiv.org/html/2309.09117v1#S3) Table 3 的 LLaMA-65B 8-shot GSM8K 同一行，β=0（贪心）、0.25、1 依次为 51.0、57.7、44.6，按表头而非正文错引；HellaSwag 是 Table 6 的另一口径。Table 4 的 65B 单次解码在默认 β=0.5 下，MATH 10.6→10.3、SVAMP 69.1→67.8。双模型成本、提示和 β 选择分开；不写必增益或生产吞吐。

深入边界：§2.1 先用强模型相对最大概率的门限限定候选，再在候选内调整强弱模型分数，并非让弱模型单独决定截断。§4.2 单把门限用于采样不能在增加候选路径后保留全部收益，§4.1 的 100 例人工分析还发现算术错更多，故不从采样后答案改善推出算术能力或所有任务更强。附录 C 是计算量估算，不是双模型的延迟、显存或并发实测。

### [Sorted LLaMA v1](https://arxiv.org/html/2309.08968v1)

§3 同一主干多个深度共享读出和 RMSNorm；不是训练不变的前向截断。Table 2–3 校正评审顺序并对比调整后的 SFT head，浅层仍不能替全部 40 层。结果依赖打分协议和训练目标；KV 的逐 token 跨深度连续性、真实跨档时延及服务吞吐未据此通过。

### [CulturaX v1](https://arxiv.org/html/2309.09400v1)

§2.2 对清洗后超过 100K 文档的语种做语言内 MinHash/URL 去重，范围为作者所列语种的一部分。Table 1 只列到 token 占比阈值的 42 语种；长尾未经相同算子，不能把 167 语种、总 token 数当词元质量、全语种去重或抗污染保证。

### [Reading Comprehension Domain Adaptation v1](https://arxiv.org/html/2309.09530v1)

Table 1 把 raw continued pretrain 的 probing、prompting、加监督微调分列，不能只选正侧。§3.2/§4 加通用指令并按不同域选混合比，原料改写、额外数据和输入格式一起变化；不认某种混合比适合其它域，也不采用任何临床、法律或金融结论。

### [Scaling Instruction-Tuned LMM v1](https://arxiv.org/html/2309.09958v1)

§2–3、Table 4 统一 LLaVA-80K/1 epoch，报告节点归一化 GPU 小时而非只看可训练参数。ZeRO 阶段、batch、LR 变化必须单列，65B 在受测 ZeRO2 下普通 LoRA OOM 而 QLoRA 可放入不是通用容量界；表 1 beam=5 的排序也不支持规模单调。

### [Struc-Bench v1](https://arxiv.org/pdf/2309.08963v1)

§2.2 的 100 例 Rotowire 人审按内容、元素格式、结构命名、行列结构分账，错误可共现；§3.3、Table 2、§6 和 Appendix D 区分双序输入平均的 GPTscore 与格式启发式，均不替机器 schema、数值和解析判断。Appendix A 的 Suns 胜场 3 vs 0 是值错，Grizzlies 50 vs 50.0% 是格式缺陷。Ch66 的 TabReX 段已分开原文事实关系与行列/表头/合并单元的结构检查；不再补同一规则，不采后版扩项。

### [OWL v1](https://arxiv.org/html/2309.09298v1)

§5.2 与 §6.4 Table 6：路由从层表示评分，选一组 LoRA 增量由冻结主干消费；与固定 LoRA 和直接训练的选择题对照中均值有所提高，但有类别退步，未报告等活跃参数、路由算力和端到端时延拆分。只采用路由条件与对照的边界，不研究 IT 运维动作、攻击流程或安全自动化；不把作者对混合适配器的局部验证当成这类机制首次发明。

### [PDFTriage v1](https://arxiv.org/html/2309.08872v1)

§3/Table 2 将页和章节地址与语义检索并排，图表读取工具用 caption，不读表格单元。§5.3 的 12 名英语标注者比较回答，路由、取回片段、上下文量共同变化；只支持结构读口值得单独验，不把总体差额归给单个检索算法或宣称完备恢复版式。

### [nn-JIT.web v1](https://arxiv.org/html/2309.08978v1)

§§4–5 的 tensor IR→Wasm 和 WebGPU 的目标端编译不是同一成本。§7 的 MatMul 微基准、端到端模型和 §7.5 单 kernel 的 69–728 ms 候选评价是不同统计，离线微测的不足 1 秒另计；端侧候选选择、下载及部署摊销都不能省略。受测浏览器和设备不能代表新的生产 LLM 或任意驱动。

### [LoRA-RLHF v1](https://arxiv.org/html/2309.09055v1)

§3.2/Figs. 2–3 与 §4：AlpacaFarm PPO 的 LoRA 无 KL penalty 配置仍有局部 win rate 正侧，而实测 token-level KL 更快增长，二者不是同一量尺。没有全参数微调同样取消 KL 的对照，不能将差额归因于低秩的隐式正则，也不应因此删除线上参考策略约束。

### [Cross-Lingual Knowledge Editing v1](https://arxiv.org/html/2309.08952v1)

§4.3 Table 6 给目标语问题的两个等义 gold（中文／英文）分别评分并取最高。Chinese-LLaMA-2-7B 的 SERAC (En) 跨语 generality F1/EM 32.28/20.06→38.10/21.22，放宽显示有语言错配，但不消除全部迁移差距。不同语言的读出须单独验，不能由字符串分数诊断权重唯一落点或跨语种普遍保证。

### [Selecting Dense Retrievers v1](https://arxiv.org/html/2309.09403v1)

§§5.2–5.6 Tables 2–4 区分 Kendall 排序相关与所选 top-1 相对真实最佳的 nDCG@10 损失。Binary Entropy 在 ArguAna/NFCorpus 的相关为正，在 DBPedia 为负；绝对损失平均与相对损失平均也可能给不同排序。多数代理打平或不及 in-domain 朴素基线，但该基线也并非各域最优。只作为无标注选型需要目标域抽样的反例，不将某代理单域有效变成任意域可用。

## 5. 缺口与下一步

- **本窗终态保留项：** Tue 19 Sep 的 arXiv 原榜三栏缺原页和对应续页；只用公告包络支持有精确原件的具名 v1，不据此宣称 Cross/Replacements 已覆盖。取得当时官方 HTML、同期带分栏邮件或对具体修订的可定日公告后，重开相应切片。§2 各机构缺档按各行列出的官方原件重开；混元只由授权方恢复。CulturaX 论文与 HF 制品分开；commits 401，取得可读历史 card 或同期发布才重新核制品首次公开。这些外部项不用于正面证据、不进入 Books、不支撑无遗漏断言。

## 6. 复核

复核者：Codex 主线程（非日报作者；原稿九项另复用 Euler 的独立证据回执）

结论：通过

独立局部回执（Codex，非 Hegel 原稿作者）：对照首版政策、8 篇 exact v1 与有效 DOI 包络，原稿九项的窄贡献均可保留，不给期刊后版、工件首发或运行结果背书。抽查 OpenAI 招募、EgoTV 再刊、剪枝预测的代理与真实预算区别；暂停源未访问。

独立证据回执（主线程，未写上述 §§3–4 的新证据；续跑者按收到的核点录入）：Struc-Bench v1 原 PDF 的四类共现错误、计分方法和 Ch66 已有覆盖；CD Table 3/4 的字段和反侧；PDFTriage 的 caption/十二人人评，nn-JIT 的计时分账，LoRA-RLHF 的缺少全参无 KL 对照，跨语言编辑的双 gold，Dense Retriever 的损失/秩分账，以及 Bard 产品排除。未代签整日；§5 的来源停止和最终处置仍要独立核。

整日复核：核齐十四项的归属、所用证据层和最终 Books 处置；Ch66 的原文关系和专用格式检查、Ch76 的导航/原页回取/答案证据分开，未重复改书。重跑原 Atom 请求得 134/134、无续页，读取同批保存的各原始近期榜并区分页头、总条数和采集日；抽查 Anthropic 两条政策原页、Bard 产品及 ChainForge 的确版与五月首发。详情及未复验范围见[独立来源回执](../_sources/daily-20230920/DISCOVERY.md#独立来源与最终判断)。格式校验不替代以上复核。
