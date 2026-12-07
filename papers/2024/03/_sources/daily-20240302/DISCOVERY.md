# 2024-03-02 来源恢复与筛选

报告日期 `2024-03-02`，来源窗为北京时间 `2024-03-01`，等同 UTC `[2024-02-29T16:00:00Z, 2024-03-01T16:00:00Z)`。2026-12-03 06:40～06:46 +08:00 执行首轮。只处理本窗，不使用 Catchup，不扫 Weekly。回到[日报](../../02/README.md)。

## arXiv：原榜、身份与日期

- [3 月 1 日 13:06:08Z 对应的原榜回放](https://web.archive.org/web/20240301130608id_/https://arxiv.org/list/cs/new)状态 200，原始 HTML 1,366,253 bytes，SHA256 `04bfbd64ab80a6eb22b4a3fb9b1570371adde5cad4a43d7baafd04452a72eacb`。三段均实际显示 `Fri,  1 Mar 24`：New 1–380，Cross-lists 381–427，Replacements 428–689。`1–689 / total of 689`，没有第二页，689 个基础 ID 唯一。同期 [01:37:51Z](https://web.archive.org/web/20240301013751id_/https://arxiv.org/list/cs/new)仍显示 `Thu, 29 Feb 24` 和 667 条，且该批在 [2 月 29 日](https://web.archive.org/web/20240229022813id_/https://arxiv.org/list/cs/new)已出现，不据 3 月 1 日抓取时间将上一批移入本窗。
- [当期 arXiv 规则](https://github.com/arXiv/arxiv-docs/blob/fc5e1cee3fd566fce1385e55b578c1f195d628d0/source/help/availability.md)标注周三 14:00～周四 14:00 EST 提交的常规公告为周四 20:00 EST、周五发信；对应 `2024-03-01T01:00Z` / 北京时间 `09:00`。这是批次的公告时窗依据，不把回放时间、提交时间或 DOI 登记时刻写成论文精确发布时间。另看[当前发号说明](https://info.arxiv.org/help/availability.html)确认最终 ID/DOI 在公告时分配。
- [DataCite `arxiv.content` 同窗登记查询](https://api.datacite.org/dois?client-id=arxiv.content&query=registered%3A%5B2024-02-29T16%3A00%3A00Z+TO+2024-03-01T15%3A59%3A59.999Z%5D&page%5Bsize%5D=1000&page%5Bnumber%5D=1&sort=name)第 1 页返回 907 条、`totalPages=1`，均 `findable`，登记区间 `04:18:48Z–04:40:49Z`，含非 cs 文献。具名 New [2402.18668](https://api.datacite.org/dois/10.48550/arxiv.2402.18668)、[2402.18789](https://api.datacite.org/dois/10.48550/arxiv.2402.18789)、[2402.19427](https://api.datacite.org/dois/10.48550/arxiv.2402.19427)、[2402.19446](https://api.datacite.org/dois/10.48550/arxiv.2402.19446)、[2402.19481](https://api.datacite.org/dois/10.48550/arxiv.2402.19481)分别列在原榜 #36、#92、#355、#363、#380，登记分别为 `04:21:07/04:24:02/04:39:30/04:39:57/04:40:49Z`，精确 v1 提交均位于对应常规 cutoff 前。DataCite `created` 和 `Available` 月份不用于首公开；Cross-lists 不当作第二次首发，Replacement 以原榜及版本对照判断本次差分。[官方 OAI](https://oaipmh.arxiv.org/oai?verb=ListRecords&metadataPrefix=arXivRaw&from=2024-03-01&until=2024-03-01&set=cs)同时给 357 条且无后续 token，其日期是元数据口径，含更早家族，不替代公告。
- 用 cs.CL/LG/DC/AI/CV/RO/AR/PL/OS/PF/IR/MA 的主类和交叉类指向 296 New、30 Cross-lists、211 Replacements；仅用于入口定位，不逐篇送审阅。按 LLM 训练与表示（词元、注意力、递归、ICL、偏好、优化）、执行（GPU/编译、PEFT 共服、推理分支与缓存）、评估/Agent（格式、鲁棒性、任务级反馈、多回合）、多模态（生成、压缩、世界模型与视觉动作）对原榜标题与题摘做有界定位。对可能相关的读取完整题摘，明确范围外以题名关闭。关键词与同义词只用于取得线索，补看 New/Cross/Replacement 的相关题名，校正标题、原版摘要与现代元数据不一致。宽表数字不是已初筛数或候选数。

## 首批准入与代表性排除

主会话在作者定稿前独立校准了 [Based](https://arxiv.org/abs/2402.18668v1)、[FlexLLM](https://arxiv.org/abs/2402.18789v1)、[Griffin](https://arxiv.org/abs/2402.19427v1)、[ArCHer](https://arxiv.org/abs/2402.19446v1)、[DistriFusion](https://arxiv.org/abs/2402.19481v1)、[FoFo](https://arxiv.org/abs/2402.18667v1)及以下三个排除切片：

- #212 [TimeXer](https://arxiv.org/abs/2402.19072v1)：外生变量时间序列预测。注意力用于垂域信号特征，未建立通用基础模型训练或推理判断。
- #375 [RAG for AIGC](https://arxiv.org/abs/2402.19473v1)：整理已有检索增强方法，题摘未给新机制或足以修订已有系统判断的反证。
- #9 [LLMs in Recommender Systems](https://arxiv.org/abs/2402.18590v1)：推荐垂域分类与综述，未给通用模型或检索系统的新增机制或设计反证。

校准要求：Based 对照更早的同名预览；FlexLLM 绑定混合负载和设备；Griffin 不把联合结构对照归因给单独组件；ArCHer 绑定离线 replay 与训练支持；DistriFusion 区分同步首段、邻步旧激活和不交换的基线；FoFo 不把独立评估题集的排名差异当统计独立性或因果。

## 后续筛选与修订对照

将 380 个 New 身份与同窗 DataCite DOI 做差集，没有未匹配的 New。原榜还直接显示 `announced Fri, 1 Mar 24`，不把 DOI 登记时刻冒充首发。17 个 New 入选的当前 arXiv 身份页均可读，未见撤回或勘误信号；当前版本号不代替 v1。已核 [Based 旧预览](https://hazyresearch.stanford.edu/blog/2023-12-11-zoology2-based)是短卷积与 Taylor 核，和本次 v1 的局部精确 softmax 窗不同；[后到作者 Blog](https://hazyresearch.stanford.edu/blog/2024-03-03-based)不提前。多头理论的 [COLT 扩展摘要](https://proceedings.mlr.press/v247/siyu24a.html)是后续发表。三段标签、范围及题名筛查停止点是 #380、#427、#689，未重新审查窗外榜。

以下为本窗准入抽检样本，不是宽表逐项审阅统计。

| 原榜切片 | 实际判断 | 理由 |
| --- | --- | --- |
| New #12 [2402.18593](https://arxiv.org/abs/2402.18593v1) | 排除贡献 | HPC 降功耗和温度不等完成单位任务能耗；主要按设施人口和用户反馈估计，未提供本项目具体配置的模型部署 SLO 对照。 |
| New #32 [2402.18659](https://arxiv.org/abs/2402.18659v1) | 排除贡献 | 游戏应用综述及路线图，没有可纠正 Agent 决策机制的新比较。 |
| New #41 [2402.18679](https://arxiv.org/abs/2402.18679v1) | 排除贡献 | 图式规划、工具与经验加入同一数据处理配方；整体成绩未把任务、工具曝光及三类改动分离，未支持独立规划或持久记忆合同。 |
| New #46 [2402.18695](https://arxiv.org/abs/2402.18695v1) | 排除贡献 | 检索 token、候选前缀约束、hard negatives 组成实体识别器，标签合法不等 grounded ID，未改变通用检索接口。 |
| New #104 [2402.18815](https://arxiv.org/abs/2402.18815v1) | 排除贡献 | 探针与 neuron ablation 改变的是指定语言、模型人口下的局部读数，未支持把内部语言或 layer 分工当稳定机制。 |
| New #251 [2402.19166](https://arxiv.org/abs/2402.19166v1) | 排除贡献 | 具名多机器人任务的提示与局部约束组合，未用独立机制对照修订多 Actor 的状态与消息权限。 |
| New #258 [2402.19184](https://arxiv.org/abs/2402.19184v1) | 排除范围／贡献 | 小型独立 MatMul 原型说明 DMA 搬动开销，未连接到基础模型具体负载或改变长期执行先后关系。 |
| New #279 [2402.19248](https://arxiv.org/abs/2402.19248v1) | 排除贡献 | 对动态 QA 加中文新闻和变化频次分组，未公开独立污染控制或足以修订量尺设计的对照。 |
| New #372 [2402.19469](https://arxiv.org/abs/2402.19469v1)、#379 [2402.19479](https://arxiv.org/abs/2402.19479v1) | 排除贡献 | 前者为对齐的 next-modality 目标准备单一动作任务的对照，缺失动作不等已重建；后者用教师生成、少量人工选较好 caption、检索重排形成数据集。未采用其通用控制或大规模数据配方归因。 |
| Cross #383 `2402.18583` | 暂缓范围 | 药物设计，AI for Science 暂缓；按身份与标题隔离，不进入研究。 |
| New #161、#267、#330、#369 | 安全排除 | `2402.18945`、`2402.19200`、`2402.19361`、`2402.19464` 涉操作性攻防／规避，不进入候选、证据或 Books，不扩展其操作机制。 |
| Replacement #540 [2310.08540v4](https://arxiv.org/html/2310.08540v4) | 非实质差分 | [v3](https://arxiv.org/html/2310.08540v3)已有 LLaMA 稀疏、GPT-J 训练切片、顺序敏感与输出分布；v4 调整表述、图序，不把已有设计反证重计。 |
| Replacement #543 [2310.14566v3](https://arxiv.org/html/2310.14566v3) | 比较范围增补、不改量尺 | [v2](https://arxiv.org/html/2310.14566v2)已有问对诊断及反转帧序反例；v3 主要加模型行和展陈，不当作新的评估机制。 |
| Replacement #637／#638 [2402.14614v2](https://arxiv.org/html/2402.14614v2)／[2402.14808v2](https://arxiv.org/html/2402.14808v2) | 非实质差分 | 逐一对照 v1→v2，前者作者信息，后者少量表达或排版；实际对照和核心机制未变。 |
| Replacement #645／#650 [2402.16192v2](https://arxiv.org/abs/2402.16192v2)／[2402.16459v2](https://arxiv.org/abs/2402.16459v2) | 防御差分未改证明 | v1→v2 更新链接、引用或公开说明，不用未改变的旧防御机制重计；不追踪操作性攻击材料。 |
| Replacement #687／#689 [2402.18510v2](https://arxiv.org/html/2402.18510v2)／[2402.18571v2](https://arxiv.org/html/2402.18571v2) | 非实质差分 | v1→v2，前者新增相关工作脉络、已有定理仍在；后者修图注，不改变被测条件。 |

入选的五个 Replacement 的精确双版本均有原文；实际差分和影响分列日报 §4。优先检查评估条件、公式／方法变更、直接反例和正确性，不为证明没有修饰词变化遍历每份旧附录。

## 机构入口与续跑位置

- OpenAI RSS 实际回读 1437 条、最旧 2015-12-11；Anthropic 新闻近邻为 02-29 的客户提示说明和 03-04 Claude 3。Qwen [博客第 8 页](https://qwenlm.github.io/blog/page/8/)覆盖 01-25、02-04、03-28、04-02、04-16；Qwen1.5 仓地址重定向到后续代，不以现代空表作为历史目录。
- DeepMind 官网、Google Research 年级路由及 arXiv 作者原稿交叉核身份；按官方域名、目标日邻近日期及模型／生成／训练／推理主题补检。同日具名 [Tokamak 磁控](https://deepmind.google/research/publications/30578/)为 AI for Science 暂缓，[近似合作博弈核心](https://deepmind.google/research/publications/52090/)没有大模型系统机制。恢复：仅在两官网真实覆盖 03-01 的主线原文或目录段可得时重开该切片。
- Meta [03-09 归档](https://web.archive.org/web/20240309005405id_/https://ai.meta.com/research/)实际是含 LLaMA 初稿等旧作品的精选页，不是按发布日期排的日报清单。[工程 3 月归档](https://engineering.fb.com/2024/03/)最旧为 03-06。恢复：同期 FAIR/Meta 技术目录或具名公开正文。
- DeepSeek [Math](https://github.com/deepseek-ai/DeepSeek-Math/commits/?since=2024-02-29T16%3A00%3A00Z&until=2024-03-01T15%3A59%3A59Z)、[Coder](https://github.com/deepseek-ai/DeepSeek-Coder/commits/?since=2024-02-29T16%3A00%3A00Z&until=2024-03-01T15%3A59%3A59Z)、[LLM](https://github.com/deepseek-ai/DeepSeek-LLM/commits/?since=2024-02-29T16%3A00%3A00Z&until=2024-03-01T15%3A59%3A59Z)三个主干查询均 200、无 commit groups，按该三条历史边界停止。Kimi [旧平台首页](https://web.archive.org/web/20240222112908id_/https://platform.moonshot.cn/)和[旧主站](https://web.archive.org/web/20240229125732id_/https://www.moonshot.cn/)的定位不覆盖 03-01，现 Blog 回放最近匹配为 2026-03-30。恢复：Kimi 当期技术 Blog、官方发布历史或当日可读稿。
- 智谱研究目录与发布说明未回到当日；[CogVLM 主干](https://github.com/zai-org/CogVLM/commits/?since=2024-02-29T16%3A00%3A00Z&until=2024-03-01T15%3A59%3A59Z)为空，ChatGLM3 查询还会返回 02-29 日期组，故用逐项时区字段确定本窗。03-01 实质差分为 [#905](https://github.com/zai-org/ChatGLM3/pull/905)文档澄清，从最后或指定保存点恢复，不含机制代码变更。恢复：智谱同日 Research 发布段或可独立定日的作者稿。
- Seed [一方论文 API](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2024&page_token=40&count=20&order_desc=true)以 x-tt-locale: US 取页标 0/20/40/60，得 19/18/10/0，第三页从 05-01 到 01-19（BJT）、has_more=false。Blog 用同入口 article_type=2，得 2/0/0/0。自报 52/31 多于实返 47/2；遇无下一 token 停止，不虚拟分页。恢复：同期官方日表或带发布日期和主题身份的原件。
- 百度 [ERNIE 工件](https://pypi.org/project/erniebot/0.5.3/)为 02-28；主支限窗为空，官网 Blog 最近回放探针为 2025-06-30。MiniMax 双语技术 Blog 与 Agent Blog 的可见篇目未达 2024；旧中文站探针为 04-05 首页。恢复：指定机构同日 Blog／研究原件或旧刊完整日期段，不能用现代发布回填。
- 实际触发 llama.cpp；核主干带时区日期与精确补丁。StarCoder2 合入字段 2024-03-01T21:30:46+02:00 已是北京时间 03-02，不并回。 [#5810](https://github.com/ggml-org/llama.cpp/pull/5810)与 [#5591](https://github.com/ggml-org/llama.cpp/pull/5591)为同一项目两个合入事件，未声称同一 release。邻近 [JAX 0.4.25](https://github.com/jax-ml/jax/blob/main/CHANGELOG.md)为 02-26，与 04-03 0.4.26 之间未见当窗版本触发。TensorRT-LLM 0.8 文章机器字段为 02-29T09:54:50Z。其余注册触发项没有具名当窗工件建立触发，不开常规会议扫描。

## 续跑点

作者稿和书稿整合均已落盘；主会话已核 Ch56 变更。剩余独立全日报复核，若需重开按前述各源或条目的证据指针。临时缓存 `/private/tmp/asd-20240302.3O25JZ`，若不在按各原件重取。未修改共享学习进度或月份索引。
