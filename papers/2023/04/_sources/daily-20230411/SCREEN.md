# 2023-04-11 Daily：2023-04-10 北京时间作者记录

## 公告原件与首批校准

- 独立重放 [arXiv cs/new](https://web.archive.org/web/20230410003323id_/https://arxiv.org/list/cs/new)，CDX 取 `url=arxiv.org/list/cs/new&from=20230410000000&to=20230410100000&output=json&fl=timestamp,original,digest&filter=statuscode:200`。重放的三个段落头均为 `Mon, 10 Apr 23`，New 209 / Cross 30 / Replacements 118，页首尾均为 1–357/357。抓取日期不单独作为公告日。2023 同期[公告与发号规则](https://github.com/arXiv/arxiv-docs/blob/5bf2461bdc0a40e007fff29302c1ff39d52e36d5/source/help/availability.md)给出纽约周日晚公告，北京周一；晚于本批的日历修订需用共享原件对照。无法重放的另两次请求（不带 `id_`、任意非选定时间戳）返回 TLS 错误，不影响以上成功快照。
- 范围：CL/LG/DC/AI 为主线，CV/RO、AR/PL、OS/PF、IR/MA 按路标主题补检；浏览三段相关分类的标题，再对可能相关且不触发安全边界的条目读清单全摘要。条数是页面规模，不是已审论文数；段落间以 arXiv ID 去重。登记元数据不是替代覆盖的来源。

首批发给主协调者/独立准入复核（以下是拟准入，不是已确认候选或复核结论）：

| ID | 具体准入理由 | Books 对照与 PRE 提示 |
| --- | --- | --- |
| [2304.03442](https://arxiv.org/abs/2304.03442v1) | 仅把近邻对话续入上下文不能回取跨时段事件；观察按相关性、新鲜度、重要性回取，再由反思产生可重新检索的派生记忆；值得核对移除记忆类型的消融是否支持此结构。 | `AGENT-MEMORY` Ch77 已点名 observation/reflection，先比对是否已有三项排序和派生记忆的因果边界；不要在 Ch82 再讲机制。媒体称周五发布的说法不是更早公开正文原件，需对照作者项目证据。 |
| [2304.03401](https://arxiv.org/abs/2304.03401v1) | 双塔一起适配噪声会使文档索引失效；冻结文档塔，用干净/噪声查询的对比对齐改变 query encoder，值得核对不重建索引是否仍能在同条件提升稳健性。 | `AGENT-RAG` Ch76，对照索引升级/查询与文档向量空间版本约束；若现有只讨论成对重嵌入，核验冻结文档侧加锚定的例外适用条件。 |
| [2304.03456](https://arxiv.org/abs/2304.03456v1) | 预训练表征的 linear probe/kNN 排名不一定区别表征质量和探针输入尺度；BN 干预及上游/下游 weight decay 反例改变评价协议选择。 | `PLATFORM-EVALUATION-SYSTEM` Ch66，先对照评价配置可比性与代理指标边界；证据局限在视觉 SSL 时可仅报告。 |
| [2304.03609](https://arxiv.org/abs/2304.03609v1) | 只用梯度微调作对照会高估自动找 prompt 的贡献；六任务、不同 K 的直接比较支持把朴素人工 prompt 作为独立基线。 | `AGENT-PROMPT` Ch74 的 prompt baseline/评估设置；旧模型结果不写成普遍自动化排序。 |
| [2304.03639](https://arxiv.org/abs/2304.03639v1) | 递推状态能表示计数不等于梯度能学到精确计数；单状态线性模型存在精确条件，Dyck-1 型实验证明有必要分开构造容量与长度外推。 | `MODEL-LONG-CONTEXT` Ch22 的有限状态对历史取回/精度边界；具体模型太窄，不直接外推给 SSM。 |
| [2304.03717](https://arxiv.org/abs/2304.03717v1) | 同对拉近不仅改变两模态间对齐，也可能恶化单模态特征条件数；成对负样本在特定线性设置下改变训练动态，值得检验假设。 | `MULTIMODAL-REPRESENTATION` Ch23 的对齐与表示保持；不能把理论设定下的平衡命题写成 CLIP 在任意配置的保障。 |
| [2304.03768](https://arxiv.org/abs/2304.03768v1) | 稠密 patch 计算后裁 token 仍有前缀成本；少量潜变量直接采样稀疏区域改变视觉编码的计算分配，核验同协议精度/吞吐。 | `MULTIMODAL-REPRESENTATION` Ch23 的视觉端压缩；分类模型结果不直接证明 MLLM 信息保真。 |

代表性排除：读过全摘要的 [2304.03589](https://arxiv.org/abs/2304.03589) 是训练加速的五类整理，未提出新机制、可比负面结果或已知结论的纠错；[2304.03325](https://arxiv.org/abs/2304.03325) 用现有 QA/相似度和 NLI 观察闭源模型错误，摘要未给出可独立验证的机制或足以修正评价方法的混杂证据；[2304.03464](https://arxiv.org/abs/2304.03464) 把视觉/OCR 对比双塔用于同源记录链接，应用收益没有改变基础模型融合或索引设计判断；[2304.03487](https://arxiv.org/abs/2304.03487) 是通用 HPC OpenMP region 变换，未建立服务大模型 workload 的选型边界。

首批校准由主协调者在当前对话确认 7/7，作者已读精确 v1 关键正文与可比对照，落在 [报告 §4](../../11/README.md#4-证据与知识整合)。共同 DataCite 记录以 `client.id:arxiv.content` 查询 `2023-04-09T16:00:00Z` 到 `2023-04-10T16:00:00Z`，两分页 482 DOI；此元数据不重复计入公告条目。共享 Google Atom 的同窗 published 查询应答 `totalResults=0`，与月档邻日边界一致，仅证 Research 博客 feed。

## 第二批准入与排除

- 拟准入、已读全题摘：[2304.03373](https://arxiv.org/abs/2304.03373v1) 以扩散 cross-attention 在无再训时控制布局，前向直接修改与反向目标引导的代价不同；[CoPaint](https://arxiv.org/abs/2304.03322v1) 与硬替换已知像素不同，联合后验近似再逐步收紧观察一致性；[InstantBooth](https://arxiv.org/abs/2304.03411v1) 把逐概念优化换为全局提示 token 和局部 adapter 制约，需区分预训练摊销与测试耗时；三项归 Ch24。
- 拟准入、已读全题摘：[Vita-CLIP](https://arxiv.org/abs/2304.03307v1) 冻结图文 backbone 后同时适配帧、视频及文本侧，有监督和零样本需分别报告，归 Ch23；[跨模态检索反例](https://arxiv.org/abs/2304.03391v1) 控制对象共现并独立计不存在对象，区别常规 retrieval gain 和偏差，归 Ch66；[概念理解探针](https://arxiv.org/abs/2304.03659v1) 检验跨模态模型的关系、组合和语境，不以通常分类平均代理这三者，归 Ch66。
- 拟准入、已读全题摘：[GPT 逻辑推理对照](https://arxiv.org/abs/2304.03439v1) 比较既有题、后建与分布外题，保模型身份和协议混杂，不直接宣称训练污染，归 Ch66；[ECL](https://arxiv.org/abs/2304.03767v1) 用指令与交互重建语义/几何、明确地图与执行责任，归 Ch26；[MultiON](https://arxiv.org/abs/2304.03696v1) 把 PointGoal 控制重用于多目标导航并保随机探索胜出反例，归 Ch26。
- 待定点核：[GenExpan](https://arxiv.org/abs/2304.03531v1) 受限生成替代逐词表枚举，需区分 trie 预建和单次查询成本；[METR](https://arxiv.org/abs/2304.03580v1) 标签空间不手工归并、代之以类别专属 query 与匹配，需核新问题是否超出 DETR 域内正例；[宽网 NTK 有限宽近似](https://arxiv.org/abs/2304.03385v1) 应先核定理适用的参数化，不能从大参数量类推实际大模型；[边缘分布 diffusion](https://arxiv.org/abs/2304.03446v1) 要判断把哪些步骤移过网络、实验是否包含通信能耗与延时。
- 代表性排除建议，已读题摘：[2304.03320](https://arxiv.org/abs/2304.03320) 测 in-sensor 组件能耗，不给出基础模型执行的证据；[2304.03410](https://arxiv.org/abs/2304.03410) 地标识别几何重排不是项目的 RAG 查询语义问题；[2304.03493](https://arxiv.org/abs/2304.03493) 结论限医学分割；[2304.03738](https://arxiv.org/abs/2304.03738) 观点综述未提供实证评价修正；[2304.03679](https://arxiv.org/abs/2304.03679) 中文相关性数据和人工等级本身不是已观察到的 RAG 协议失效/机制变化；[2304.03753](https://arxiv.org/abs/2304.03753) 形式化优先级反转有效对象是通用线程程序，Memcached 案例没有建立模型运行时与 GPU 路径边界。

第二批 9 项的独立精确 v1 题摘于本对话通过准入；作者标准审阅与逐条 Books 处置见 [§4](../../11/README.md#4-证据与知识整合)。其中 CoPaint 与 MultiON 的 v1 正文从 arXiv exact HTML 恢复，链接返回 exact v1 PDF/摘要，未用未完成下载。

修订逐项处置：[G-Eval v1](https://arxiv.org/pdf/2303.16634v1) 与 [v2](https://arxiv.org/pdf/2303.16634v2) 的 §4 均以同一人工偏好拆分，均报告 judge 偏爱 GPT-3.5 文本、标注一致性 alpha 0.07；Tables 1–3 未显示新实验，本窗不重复计。已读 PaCa-ViT 的分割头与 cluster 消融、DynMM 同 λ 的训练设定消融、连续视频预测扩窗反证，三项按重要修订入草稿；不单凭摘要变化。

- [ENTL v1→v2](https://arxiv.org/html/2304.02639v2) 实际主要差异在介绍/总结措辞，PointGoal、ObjectGoal、序列/encoder 表的每行相同；[ETPNav v1→v2](https://arxiv.org/html/2304.03047v2) 两份正文段落及图表标题对齐，均未见新机制或对照，不承诺 PDF 指纹相同。
- [PINTO v2→v3](https://arxiv.org/html/2211.01562v3) 不只是排版：附录新增 Tables 8–9 对已有 ID/OOD 结果的方差，主表 ID/OOD 和噪声消融、人评的原始表格仍同；未见新增对照、变更训练机制或推翻原关键差额，方差不能当新方法独立结果。[文学翻译 v1→v2](https://arxiv.org/html/2304.03245v2) 自动指标、主错误表与按语言的人工偏好数相同，附录 Table 12 新增日语误译粒度细分，不能说完全没数据变化；没有改变段级/句级对照的分母与主结论，也未建立可归其他系统的机制差额。
- GenExpan 和 METR 精确现证据入正文。NTK 的 [2304.03385v1](https://arxiv.org/html/2304.03385v1) 把有限宽修正设在初始化与特定训练近似，材料没有说明对本项目非线性大模型训练方案的可核改变；无线扩散 [2304.03446v1](https://arxiv.org/html/2304.03446v1) 的分层卸载是条件架构与数值说明，未建立带真实链路和相同质量的端到端比较；二者在当前项目范围不准入。DeLag v4 与一般队列调度未建立与项目推理负载的直接关系。

## CAPOT Books PRE

唯一 owner `AGENT-RAG` [Ch76 的表示兼容边界](../../../../../books/part-07-agent/76-rag.md#条件表示随消费者变化旧对象向量不自动兼容)。建议放在冻结 teacher 检索投影的相邻论证之后、讨论输入与任务条件变化之间。原文届时以实际磁盘为准：已有例是以生成模型隐状态投影到冻结 teacher 检索空间，保留文档索引但有召回反退；本差额是保留普通查询塔架构、为现实输入噪声只训练查询侧，并以原干净表示作锚。可并存，不把冻结与保持旧语义等价。

拟采用一句：当噪声来自查询侧、文档向量版本不变时，可只适配查询塔，显式让噪声与干净查询对齐并约束向原空间漂移；这保留文档索引，却不保证原分布或任意噪声的质量。文档 encoder、metric/normalization、锚的 checkpoint 和查询 adapter 一起版本化；用同一候选库分测干净、域内噪声、迁移长尾与末端证据支持，不达标回退原查询塔或匹配重建。只采 v1 §4–5 的条件性设计，保 NQ 对增强重训和 MSMARCO 部分深度反退，不采任何服务加速或无需重新验证。需要独立 PRE；若决定写入，再由主协调落实和安排非作者 POST。当前文件只提出方案。

## 机构恢复和 ChatGLM 具名版本

- 主协调者实取 11 个精确 CDX URL（OpenAI Research、Anthropic Research、DeepMind Publications、Google Publications、Meta Research Publications、Qwen、DeepSeek、Kimi、英文 MiniMax、Z.ai Research、文心 Blog），`matchType=exact`、`from=20230409160000`、`to=20230410155959`、`statuscode:200`、每键 limit 5，返回 200 空。Atom 与 RSS 仍限现有切片；ERNIE develop 日期 API 为空。空目录不否定具名代码事件；不代 Seed 或中文 MiniMax。
- 作者独立复跑上述 11 键，均 200 空；继续查了中文 MiniMax 精确 URL 同窗 CDX 空与 Seed 四年档。Generative Agents 的 [DOI 对象](https://api.datacite.org/dois/10.48550/arXiv.2304.03442) 为 `arxiv.content/findable`、registered 04-10 01:59:09Z，与实榜同窗；04-07 是 v1 提交记录。v1 所链 `reverie.herokuapp.com/arXiv_Demo/` 精确 CDX 查 04-07 至 04-09 15:59:59Z 空，未得更早独立公开正文，不用空记录证明没有其他项目事件。该论文以实际榜归属，具体更早原件若恢复再重开。
- [cbb9f44](https://github.com/zai-org/ChatGLM-6B/commit/cbb9f44e30944971da5110747dd22618003d6793.patch) 的作者 README 明标 2023-04-10 更新，承诺仅存 PrefixEncoder 并兼容旧全参。代码实际新增 base + prefix checkpoint 的分离加载，evaluate 脚本确实分开两条路径；无 prefix 参数时保留旧整参加载。但本提交普通 `_save` 仍传未过滤的 `state_dict`；[2a5250f](https://github.com/zai-org/ChatGLM-6B/commit/2a5250ffcb358023fb362761ad13b75ea72e9c0a.patch) 开始按 `requires_grad` 构造字典仍未传给保存；[173ccd8](https://github.com/zai-org/ChatGLM-6B/commit/173ccd8d27d593372a9fe34c2815be1aa580fc53.patch) 才将字典交给普通 `PreTrainedModel` 保存分支。过滤条件是可训练参数，不是一概验证各包装/分布式分支、历史制品或实际保存结果。潜在长期 owner 为 `TRAIN-LORA` 的参数高效制品与基座身份边界；当前不发 PRE、不改书。
- [47a5ec1](https://github.com/zai-org/ChatGLM-6B/commit/47a5ec121eb2c092a6347b503eb9f2540595a963.patch) 新建脚本及配置，用既有 DeepSpeed ZeRO-2 组装微调，未见新的并行策略、可比性能或数据边界，按变更内容排除。仓唯一主支日索引的 7 个 Git 对象可读；两目标 sha 的关联 PR 空、官方 releases API 空，不等没有当日公开。主协调者确查 GH Archive 本窗 UTC 09/10/11/14：09 请求 404，另外三档在 40 秒仅获部分压缩流、未见目标；不当成完整阴性。README 的日期仅证作者声称变更属于该日，Git 元数据不补造首公开时刻。
