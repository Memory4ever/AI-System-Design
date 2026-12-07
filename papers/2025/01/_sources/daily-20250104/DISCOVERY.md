# 2025-01-04 Daily 恢复停点：arXiv 首稿发现

**报告窗口：** 2025-01-03（北京时间）
**状态：** 33 个 v1 与 Ch49 写后均经独立复核；当日完成，具体终态保留项及重开条件以日报 §5 为准。

## 已完成的检索

检查 [arXiv 高级搜索](https://arxiv.org/search/advanced)（公告筛选只支持年月）和 [2025-01 cs.CL 月目录](https://arxiv.org/list/cs.CL/2025-01?skip=0&show=25)（显示 1361 项，取首 25 项做边界样本，不作本窗枚举）。[catchup 历史入口](https://arxiv.org/catchup?subject=cs.CL&date=2025-01-03&include_abs=True) 实际返回 HTTP 400，不能视为零命中。Wayback 的 arXiv cs.CL/new CDX 在目标日前后未给出该日期的列表；1 月 16 日首次可见缓存不能倒推 1 月 3 日。

[DataCite API](https://api.datacite.org/dois)：固定查询前缀为 `prefix:10.48550 AND registered:[2025-01-02T16:00:00Z TO 2025-01-03T16:00:00Z} AND (subjects.subject:"Computation and Language (cs.CL)" OR subjects.subject:"Machine Learning (cs.LG)" OR subjects.subject:"Distributed, Parallel, and Cluster Computing (cs.DC)" OR subjects.subject:"Artificial Intelligence (cs.AI)" OR subjects.subject:"Computer Vision and Pattern Recognition (cs.CV)" OR subjects.subject:"Robotics (cs.RO)" OR subjects.subject:"Hardware Architecture (cs.AR)" OR subjects.subject:"Programming Languages (cs.PL)" OR subjects.subject:"Operating Systems (cs.OS)" OR subjects.subject:"Performance (cs.PF)" OR subjects.subject:"Information Retrieval (cs.IR)" OR subjects.subject:"Multiagent Systems (cs.MA)")`，
即仅选注册时间落入北京时间 1 月 3 日的记录做发现，再分别 AND 下列标题主题。同源结果按 DOI 去重，两件事不能混淆：**138 次查询命中、117 个注册身份**，不是已确认公告量、需全文审阅量或候选量。每组 `page[size]=500`，都实际返回 1/1 页。整库未按主题约束的 1428 条只核了总量和注册样本，未逐项扫描。

本次列表请求字段为 `doi,titles,subjects,dates,descriptions,url,registered,state,publisher,created`；138 行原登记字段均在 UTC 01-03 03:25:39～04:00:02，列表稀疏字段未给 `relationships.client`。只有逐项查询下方具名精确 DOI 原件的结果用于日期上界，不从列表 publisher、v1 `Updated` 或识别号月份替代证据。

| 入口主题 | 查询条件 | 首末页返回 / 总数 |
| --- | --- | ---: |
| 模型与训练 | `(titles.title:"language model" OR titles.title:"foundation model" OR titles.title:"Transformer" OR titles.title:"mixture of experts" OR titles.title:"tokenizer" OR titles.title:"pretraining" OR titles.title:"distillation" OR titles.title:"reinforcement learning" OR titles.title:"context window" OR titles.title:"neural memory")` | 49/49 |
| 多模态 | `(titles.title:"multimodal" OR titles.title:"vision-language" OR titles.title:"world model" OR titles.title:"vision language action" OR titles.title:"diffusion transformer" OR titles.title:"video generation" OR titles.title:"visual tokenizer")` | 22/22 |
| 训练与推理基础设施 | `(titles.title:"inference" OR titles.title:"GPU" OR titles.title:"serving" OR titles.title:"attention" OR titles.title:"KV cache" OR titles.title:"quantization" OR titles.title:"sequence parallelism" OR titles.title:"kernel" OR titles.title:"state space model" OR titles.title:"accelerator")` | 28/28 |
| Agent与评测 | `(titles.title:"agent" OR titles.title:"tool use" OR titles.title:"tool calling" OR titles.title:"retrieval" OR titles.title:"RAG" OR titles.title:"benchmark" OR titles.title:"verifier" OR titles.title:"language model evaluation" OR titles.title:"memory")` | 39/39 |

本次返回的 DOI 后缀（属发现记录，不表示逐项通过贡献或日期审阅）：

- 模型与训练：2501.00020、2501.00039、2501.00042、2501.00046、2501.00052、2501.00068、2501.00106、2501.00107、2501.00135、2501.00165、2501.00226、2501.00360、2501.00378、2501.00381、2501.00520、2501.00530、2501.00593、2501.00745、2501.00750、2501.00785、2501.00790、2501.00805、2501.00852、2501.00882、2501.00884、2501.00895、2501.00906、2501.00930、2501.00935、2501.00958、2501.01007、2501.01014、2501.01023、2501.01073、2501.01085、2501.01100、2501.01136、2501.01140、2501.01163、2501.01182、2501.01216、2501.01238、2501.01246、2501.01273、2501.01320、2501.01342、2501.01346、2501.01372、2501.01394。
- 多模态：2501.00029、2501.00226、2501.00296、2501.00321、2501.00330、2501.00457、2501.00654、2501.00750、2501.00785、2501.00795、2501.00848、2501.00917、2501.00958、2501.01034、2501.01094、2501.01120、2501.01282、2501.01320、2501.01346、2501.01377、2501.01425、2501.01428。
- 训练与推理基础设施：2501.00011、2501.00032、2501.00049、2501.00124、2501.00210、2501.00312、2501.00436、2501.00751、2501.00755、2501.00816、2501.00823、2501.00882、2501.00890、2501.00935、2501.01005、2501.01023、2501.01039、2501.01059、2501.01097、2501.01108、2501.01119、2501.01123、2501.01144、2501.01182、2501.01212、2501.01242、2501.01406、2501.01407。
- Agent与评测：2501.00042、2501.00083、2501.00110、2501.00160、2501.00165、2501.00279、2501.00309、2501.00312、2501.00321、2501.00332、2501.00353、2501.00358、2501.00513、2501.00559、2501.00571、2501.00593、2501.00750、2501.00773、2501.00826、2501.00848、2501.00867、2501.00879、2501.00888、2501.00906、2501.00982、2501.01031、2501.01116、2501.01120、2501.01136、2501.01140、2501.01149、2501.01168、2501.01205、2501.01243、2501.01259、2501.01266、2501.01290、2501.01326、2501.01349。

## 已验证具名日期样本

用 [2024 年末公告和假期原件](https://raw.githubusercontent.com/arXiv/arxiv-docs/20e652c581c6248077c25b80bcc54fadbb30c09b/source/help/availability.md) 与 [2025 年公告规则原件](https://raw.githubusercontent.com/arXiv/arxiv-docs/46793211923f3e84140efe04524a250a93b2577b/source/help/availability.md) 核对时钟。12 月 31 日和 1 月 1 日美东为延期公告日；1 月 2 日 20:00 EST 对应 1 月 3 日 01:00 UTC / 09:00 北京。本表均从具名 DOI 原件确认 `relationships.client.data.id=arxiv.content`、`publisher=arXiv`、`state=findable`，`registered` 仅作公告上界。最早可能公告扣除当期假日后，与上界同在北京时间 1 月 3 日；不证明全球首次公开。

| 具名 v1 | DataCite 的原 v1 Submitted / registered（UTC） | 初步贡献信号，非最终准入 |
| --- | --- | --- |
| [FlashInfer](https://arxiv.org/html/2501.01005v1) · [登记](https://api.datacite.org/dois/10.48550/arxiv.2501.01005) | `2025-01-02T02:02:20Z` / `2025-01-03T03:49:46.000Z` | §3.1–3.3 区分 KV 布局、内核变体与动态调度；下一步核同机制早稿/工件和 §4 的运行条件。 |
| [Titans](https://arxiv.org/html/2501.00663v1) · [登记](https://api.datacite.org/dois/10.48550/arxiv.2501.00663) | `2024-12-31T22:32:03Z` / `2025-01-03T03:41:28.000Z` | §3–4 有测试时更新的参数化记忆；区分临时更新状态、静态持久前缀和外部 Agent 记忆。非 NeurIPS 终稿。 |
| [BlockDialect](https://arxiv.org/html/2501.01144v1) · [登记](https://api.datacite.org/dois/10.48550/arxiv.2501.01144) | `2025-01-02T08:57:00Z` / `2025-01-03T03:53:10.000Z` | §3 逐块选格式、权衡离群值与常用数值分辨率；进一步核 §4 评价是何种硬件证据。 |
| [Adjoint sharding](https://arxiv.org/html/2501.00692v1) · [登记](https://api.datacite.org/dois/10.48550/arxiv.2501.00692) | `2025-01-01T01:10:59Z` / `2025-01-03T03:42:12.000Z` | §4 把状态轨迹保留成本换成局部重算，并区分精确与截断伴随；下一步核状态依赖和验证限制。 |
| [ToolComp](https://arxiv.org/abs/2501.01290v1) · [登记](https://api.datacite.org/dois/10.48550/arxiv.2501.01290) | `2025-01-02T15:10:52Z` / `2025-01-03T03:56:42.000Z` | 检查能否把工具链过程验证与最终答案成功分开；未决定准入。 |
| [2501.00210v1](https://arxiv.org/html/2501.00210v1) · [登记](https://api.datacite.org/dois/10.48550/arxiv.2501.00210) | `2024-12-31T01:24:52Z` / `2025-01-03T03:30:28.000Z` | 见[日报 §4](../../04/README.md#4-证据与知识整合)。 |
| [2501.00321v1](https://arxiv.org/html/2501.00321v1) · [登记](https://api.datacite.org/dois/10.48550/arxiv.2501.00321) | `2024-12-31T07:32:35Z` / `2025-01-03T03:33:07.000Z` | 见[日报 §4](../../04/README.md#4-证据与知识整合)。 |
| [2501.00654v1](https://arxiv.org/html/2501.00654v1) · [登记](https://api.datacite.org/dois/10.48550/arxiv.2501.00654) | `2024-12-31T21:33:38Z` / `2025-01-03T03:41:15.000Z` | 见[日报 §4](../../04/README.md#4-证据与知识整合)。 |
| [2501.01168v1](https://arxiv.org/html/2501.01168v1) · [登记](https://api.datacite.org/dois/10.48550/arxiv.2501.01168) | `2025-01-02T09:40:31Z` / `2025-01-03T03:53:45.000Z` | 见[日报 §4](../../04/README.md#4-证据与知识整合)。 |
| [2501.01320v1](https://arxiv.org/html/2501.01320v1) · [登记](https://api.datacite.org/dois/10.48550/arxiv.2501.01320) | `2025-01-02T16:19:48Z` / `2025-01-03T03:57:26.000Z` | 见[日报 §4](../../04/README.md#4-证据与知识整合)。 |

本地日期工具没有假日参数，Titans 和 Adjoint sharding 得到保守的 `cross_bjt_dates`，以上两个日期必须用官方假日日程单独收紧，而非把脚本失败忽略。更早交稿的 2501.00032 与 2501.00073 即使用当期假日也仍跨自然日，先隔离，需当期公告原件或具名等价证明。版本历史不能单靠 DOI 查询枚举：另定点补真实旧 ID 修订、撤回与纠错线索。题名“Atmospheric Chemistry Components”与“Pediatric/medical”等领域词不代替语义判断；只在完整题摘足够清楚或标题明确超出范围时关闭，不生成全类别逐项出入池队列。

已读原件片段，待准入复核后可复用：

- FlashInfer v1 §3.3.1 和 Listing 1：CPU 依据长度分配 CTA 工作与结果映射，再把 plan 写入固定地址工作区，GPU 的固定网格做 Attention 与 partial 归并。聚合顺序的确定性前提是长度信息相同，不是跨 batch 位级不变。[2024-12-16 官方 v0.2 发布](https://flashinfer.ai/2024/12/16/flashinfer-v02-release.html)已经披露 JIT、稀疏布局和 MLA；不得写成这些机制在本窗首次发布。续跑应验证本窗新披露的是调度技术证据或评价合同，而不是重收旧版本公告。
- Titans v1 §3.1 式 (8)–(12) 的关联记忆以 K→V 的损失梯度更新；梯度依赖已观察输入，但式中的求导量是记忆参数。§5.4 分 few-shot 和微调评价，不可混成同一前提。Ch22 已引用该论文，是否有确切章节差量尚待读现有论证。
- BlockDialect v1 §4.1、表 6 用 45 nm 库合成 MAC 并估计面积功耗，不是芯片实测或端到端 serving。§4.2 中 SmoothQuant 的最优 perplexity 和准确率未对应同一校准取值，不能宣称两条方法可以独立叠加收益。
- Adjoint sharding v1 §4.3–4.5：精确伴随的理论等价不外推给截断版。限制明确说截断收敛待证、朴素并行在短上下文反受开销拖累，优化 CUDA kernel 尚未实现；H100 的峰值推算不可当作已跑的集群吞吐。

## 修订与机构补查停点

- [arXiv 官方 OAI](https://arxiv.org/oai2?verb=ListRecords&from=2025-01-03&until=2025-01-03&metadataPrefix=arXivRaw&set=cs)：返回 710 条现存记录、无续页。按合同分类和主题题名只作快速线索回收，47 个多版本身份并非 47 个当日修订。已打开 [Large Language Monkeys v3](https://arxiv.org/abs/2407.21787v3)、[RetrievalAttention v3](https://arxiv.org/abs/2409.10516v3)、[Video Diffusion Scaling v2](https://arxiv.org/abs/2411.17470v2)、[Mulberry v2](https://arxiv.org/abs/2412.18319v2)、[HumanEval Pro v2](https://arxiv.org/abs/2412.21199v2)；精确版本页只标 12 月 30 日或 31 日修订提交，Comments 未说明实质变化。续跑时只在当前版本定位与原判断相关的改动信号，并为确有实质信号者确认实际公开日期；不能以 OAI header 作公告，不能把所有多版本身份升级为深审队列。当前目录覆盖不了被后来更新覆盖的旧日状态。
- HumanEval Pro 家族的 [v1 已在 1 月 1 日日报草稿列项](../../01/README.md#3-候选与判断)；本次只定点核同 ID 归属，不沿用另一日的审阅进度。即便以后确认 v2 是本窗实质修订，也不再次把它当首稿评分。
- [OpenAI 官方 RSS](https://openai.com/news/rss.xml)：解析全 1434 条 `pubDate` 转北京时间，最近邻为 12 月 27 日与 1 月 14 日，1 月 3 日无 RSS 条目；还未把 RSS 与研究入口、实际变更触发合并。[Google Research 一月 Blog](https://research.google/blog/2025/01/) 返回 3 条，最早 1 月 16 日；不代替 Publications 或 DeepMind 历史页。[Qwen 第 4 页](https://qwenlm.github.io/page/4/) 看完 5 项，最后一条 1 月 14 日；[第 5 页](https://qwenlm.github.io/page/5/)首条 12 月 25 日，余 4 项更早，官方博客切片跨窗停止。[DeepSeek 变更序列](https://api-docs.deepseek.com/updates/)可见 12 月 26 日与 1 月 20 日邻接，尚未核具名研究工件。[Anthropic News](https://www.anthropic.com/news)、[Meta Blog 第 5 页](https://ai.meta.com/blog/?page=5)的现代目录已打开，所取切片没有到 1 月 3 日，继续定点查当期归档。
- Seed 官方 `GET https://seed.bytedance.com/api/get_article_list_v2`，`x-tt-locale: US`，`page_token=0&count=20`；type 1 论文、type 2 Blog 各核 2024 降序、2025 升序的首批。论文 19/19 条，边界 ID 274 (`1734537600000`, 12-19 BJT) → ID 178 (`1736784000000`, 01-14 BJT)；Blog 2/17 条，ID 2450 (`1733932800000`, 12-12 BJT) → ID 2458 (`1736092800000`, 01-06 BJT)，四查询续页 token 均 20，日期顺序足以在首屏停，不声称翻完两年，也不把目录日期当首次发布。
- [百度千帆历史变更](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj) 2025 年 1 月 3 日为 SDK 行：补 Qianfan-Agent-Speed-32K 推理调用（行内明确模型于 1 月 2 日发布）、定制服务下线/扩缩容、模型评估更新及导出状态。后四项记录 SDK 文档增补，本行没有新调度政策、服务状态保证或评估机制；不因 1 月 3 日 SDK 出现而给旧模型重设首公开日期，也不把行内产品评价当系统证据。其他机构暂无覆盖结论。

独立 PRE `/root/jan04_pre` 已核首批五个精确 v1 及公告/登记区间；[日报 §4](../../04/README.md#4-证据与知识整合)保留了五项证据。另抽样四个待写证据项：`2501.00296v1` 的视觉谓词提议与真值分类只在混合状态、两个仿真环境评价，不是纯像素实机结论；`2501.00358v1` 的 pose/depth 几何定位与 VLM 对象状态分工，附录仍使用动作标注；`2501.00848v1` 的陷阱负样本可拆出对旧模式的猜测；`2501.01149v1` 的增量是实时 XML/动作匹配与 LLM 判终态/序列、人工处理分歧，并对照静态真值历史与在线错误级联，§5 反而明确不能核中间子目标。原索引对 A3 的 essential-state 标题来自后版，不能倒灌。四项的同一日登记上界顺序为 UTC `03:32:30`、`03:34:01`、`03:45:58`、`03:53:18`，与当期假日修正后的 `01:00` 下界同在北京时间 1 月 3 日。`2501.00750v1` 无代码企业组合、`2501.00906v1` Kafka/AutoGen 的 POC、`2501.01266v1` 专门多智能体探索环境未给可迁移的系统增量，独立抽样支持先关闭。`2501.01282`、`2501.01349` 等评价条目尚需按评价贡献判断，不以领域名排除。没有把索引命中当入选配额。

## 续跑

### 机构与触发窗口补查

- OpenAI：[Research 入口](https://openai.com/research/)和[新闻 Research 目录](https://openai.com/news/research/)为选择性目录，合并上文 RSS 相邻边界。定点补查 [gpt-4o-mini-2024-07-18 微调原帖](https://community.openai.com/t/fine-tuning-fail-on-gpt-4o-mini-2024-07-18/1068918)第 8 帖：站方参与者说内部错误漏过监控，认为修补已在 01-02 13:48 PST 部署，即 01-03 05:48 BJT，并请用户重跑。原帖只够确认事后事件、有限归因和站方建议，不披露修复设计、失败总体、输入边界、恢复保证；不把用户猜测的消息数或部分恢复当新 API/微调契约。没有从现代状态页回推当年零事故。
- Anthropic：[Engineering 的 Research 子集](https://www.anthropic.com/engineering?type=research)最邻近的可见条目为 12-19 Building effective agents → 01-06 Raising the bar on SWE-bench Verified；分别为窗外。现存 Research/News 选择性目录、定点发布日期/主题查找不恢复完整 1 月初日历。
- Google Research 和 DeepMind：分别查[正式 Publications 入口](https://research.google/pubs/)和 [DeepMind Publications](https://deepmind.google/research/publications/)，补本窗日期与模型、训练、系统的限定检索；所见入口按题目、领域或较新结果展示，不含可校验的历史日级发布切片。与上文 Blog 结果合并仍不宣称目录无遗漏。此前指定停查家族及其替代材料完全不访问，不把停查当作结果。Meta 的两个现代列表未恢复完整历史研究顺序，保留原范围限制。
- DeepSeek：[V3 官方主支日期页](https://github.com/deepseek-ai/DeepSeek-V3/commits/main/?since=2025-01-02&until=2025-01-04)返回三项，嵌入原字段按 BJT 切出 01-03 09:48:03 合并 #206 与 15:30:48 README。合并的[精确比较](https://github.com/deepseek-ai/DeepSeek-V3/commit/0d16ea24c8030a30d4fe8a75b28e05b03b4e0970.patch)只把几段原注释换成 NOTE 格式，所含 authored 原提交为 01-02 22:02:52 BJT，不重算为新技术；[精确拼写修正](https://github.com/deepseek-ai/DeepSeek-V3/commit/9b288b86ccaff8f29318cf198427838246f74904.diff)仅改模型名字拼写。没有变更代码、权重、评测数字或声明的兼容性；与 API 发布邻界一起关闭这条精确事件线索，不逐仓遍历。
- Moonshot：[组织页](https://github.com/MoonshotAI)上具名近期相关工件 [Kimi-k1.5](https://github.com/MoonshotAI/Kimi-k1.5) README 发布字段为 2025-01-19，配合 Kimi 变更两侧邻界处理，不解释成全组织无发布。
- Z.ai：[Research 第 2 页](https://www.zhipuai.cn/zh/research?page=2)原嵌入字段 `hasMore=false`，最早现有条目标 2025-12-07；[GLM-4 Releases](https://github.com/zai-org/GLM-4/releases)无发布，[主支窄日期页](https://github.com/zai-org/GLM-4/commits/main/?since=2025-01-02&until=2025-01-04)返回 `No commits history`。目标窗未在这些正向入口恢复；仅接受可审的当期论文/技术快照重开。
- 百度：[目前指向 ERNIE Research 的技术入口](https://ernie.baidu.com/research)可解析 `time[datetime]` 的 19 项，最早 2025-06-30；[具名仓 Releases](https://github.com/PaddlePaddle/ERNIE/releases)也只见 ERNIE 4.5，不用现代目录补 1 月。官方千帆 01-03 SDK 行已按上文关闭。
- MiniMax：[中文技术博客](https://www.minimax.cn/blog)三条技术文章卡片的原始日期为 2025-12-23、10-27、01-15（最早），英文 [MiniMax-01 正文](https://www.minimax.io/news/minimax-01-series-2)也标 01-15。现代 sitemap 无历史日级目录；不以当前缺页判本窗没有其他论文/工件。
- 仅定点检查 FlashInfer 论文触发的精确 [v0.2.0 tag](https://github.com/flashinfer-ai/flashinfer/releases/tag/v0.2.0)：页面显示 release `2024-12-17T12:59:20Z`，12-16 Blog 为更早版本说明，均窗外。Ch49 已由 owner 写入论文明确的 host 调度与 GPU 固定图对照，非作者写后复核通过。没有因此扫描每周工程列表。

### 具名修订版差与未决日期

用官方精确 HTML 对照变化的节题、相关正文和上游结果位置，不用提交数量选题，也不根据正文转换器的格式差给实质修订贴标签：

- [RetrievalAttention v3](https://arxiv.org/html/2409.10516v3) 扩充 v2 §4.3 已有的 decode latency 对照；新增 §4.4 的索引 recall 与扫描量，以及附录 E（额外 baseline）、F（动态检索预算）、G（较大模型）。动态分配会改变固定检索预算的性能/质量解释，不能当文案修订。[同一 DOI](https://api.datacite.org/dois/10.48550/arxiv.2409.10516)的 v3 提交 `2024-12-31T07:11:00Z`，当期节假日规则只能给出公告下界 01-03 01:00 UTC；`Updated=2025-01-03T01:20:13Z` 不作公开时间，`registered=2024-09-17T03:34:30.000Z` 只用于原 v1。精确版本 history 不标公告，域内题名/技术词、机构检索和日列表路径未给 v3 的当期公开原件。仅在取得对应公告/具名版本公开更新、足以定 BJT 日时重开，未进候选和 Books。
- [Large Language Monkeys v3](https://arxiv.org/html/2407.21787v3) 对 [v2](https://arxiv.org/html/2407.21787v2)：采样覆盖增长而 verifier 收益较小的定性判断两版均有，但 §1/Fig. 7 的 MATH/Llama3-8B 关键覆盖与 verify 数值有变，不能按纯文字改版关闭。具体改动的试验条件和 v3 公告日尚未核定，不把原 v1 DOI 或 `Updated` 用作 v3 时间。若取得相应公告／公开原件和配置差异，再定点重开；不采用新版数值或泛化结论。[Video DiT Scaling v2](https://arxiv.org/html/2411.17470v2)、[Mulberry v2](https://arxiv.org/html/2412.18319v2) 和 [HumanEval Pro v2](https://arxiv.org/html/2412.21199v2) 继续按已核核心主张无独立新事件触发关闭，不给所有段落写同版声明。
- 2501.00032 / 2501.00073：精确 v1 和 [00032 DOI](https://api.datacite.org/dois/10.48550/arxiv.2501.00032)、[00073 DOI](https://api.datacite.org/dois/10.48550/arxiv.2501.00073)已核身份；原 Submitted 分别 12-23 03:44:29 UTC 与 12-30 03:35:41 UTC，注册上界为 01-03 03:26:09 与 03:27:08 UTC。按假日后的最早允许公告日仍可能早于本窗，current `Updated` 和论文上的提交字样不能闭合；分别等目标论文的历史公告或可确定北京时间的同核心公开原件。

### 余下题摘准入

按保存的 117 个登记身份作有界主题初筛：先读去重题名，只有标题含糊或可能改变机制才展开摘要；对 38 个较强或边界身份读到 arXiv 官方 v1 题摘，22 个进一步定点查看方法/对照。不强求给明确范围外的医学、遥感、地方任务、通用推荐和常规工程材料查全文或日期。较有歧义的关闭例：`2501.00042` 常见缩 embedding、剪枝、量化的组合未隔离可迁移机制；`2501.00309` GraphRAG survey 给分类框架、不提供新证据；`2501.00330` 把已有模型用于实体扩增的任务排名；`2501.00750 / .00906 / .01266` 已有独立抽检。其余按具体判断继续，不能任选若干即把未判登记当排除。

优先按下列小组接续，已逐项读精确 v1 题摘和必要的部分方法节，无需重新抓 117：

| 精确 v1 | 已定位的贡献判断及续读 |
| --- | --- |
| [PQD](https://arxiv.org/html/2501.00124v1) | **关闭、不入选。** §3.3–3.5 已承认既有多步 calibration；新增主要是在噪声轨迹中按时间分布抽样，仍用每算子固定量化参数及 QDrop。没有引入运行中切换精度或各步不同的服务合同；单独重点证据是校准样本选择，不以低比特替代实测推理设计。 |
| [BLAS Device First-Use](https://arxiv.org/html/2501.00279v1) | **关闭、不入选。** §3.2.3／§4.1–4.3 是以未改写 CPU 程序的矩阵重复使用摊销 GH200 物理页迁移；两项科学计算应用不核动态 KV 所有权、可并发回收或者训练/推理层间驻留的关键代价。可通用映射到 coherence 不足以过本轮项目贡献准入。 |
| [RAG-Instruct](https://arxiv.org/html/2501.00353v1) | **标准审阅完成。** [精确 DOI](https://api.datacite.org/dois/10.48550/arxiv.2501.00353) v1 `2024-12-31T09:00:51Z` / `2025-01-03T03:33:54Z`；官方首可能公告起点为 `01-03T01:00Z`，[作者仓](https://github.com/FreedomIntelligence/RAG-Instruct)未给更早日级原件。§3.1、§4.3/4.4 的有限对照见日报。[MAIN-RAG](https://arxiv.org/html/2501.00332v1) 的 query 相关度反馈属于独立推理机制，仍待题摘。 |
| [FIBER](https://arxiv.org/html/2501.00513v1) | **标准审阅完成。** [精确 DOI](https://api.datacite.org/dois/10.48550/arxiv.2501.00513) v1 `2024-12-31T15:53:50Z` / `2025-01-03T03:37:47Z`；公告下界 `01-03T01:00Z`。只采 §3.2.2 和表 3 的 S/T 操作定义，不倒灌后版 CaReBench。 |
| [MSWA](https://arxiv.org/html/2501.01039v1) | **已标准审阅，见日报。** [精确 DOI](https://api.datacite.org/dois/10.48550/arxiv.2501.01039)为 `arxiv.content`/`findable`，v1 Submitted `2025-01-02T03:41:32Z`，2025 年首个可能公告 `01-03T01:00Z`，registered 上界 `01-03T03:50:36Z`，两端均 1 月 3 日北京时间；精确论文只见 v1。逻辑窗口规模和实际运行开销分开。 |
| [DREB](https://arxiv.org/html/2501.01349v1) | **关闭、不入选。** 与既有同类型实体替换相比，增加窄任务的 bias evaluator 和 GPT-2 PPL 选择；标签比例不变和二维 embedding 重叠并不证替换后事实/关系仍成立。只在 TACRED 系关系抽取证明受限升降，未提供可独立改写大模型评测合同的持义检验。 |
| [FMC](https://arxiv.org/html/2501.01425v1) | **标准审阅完成。** [精确 DOI](https://api.datacite.org/dois/10.48550/arxiv.2501.01425) v1 `2025-01-02T18:59:45Z` / `2025-01-03T03:59:57Z`。公告下界 `01-03T01:00Z`；§4、表5区分相机/对象的窄生成控制，不泛化为状态可辨识或实机闭环。 |
| [GPT4Scene](https://arxiv.org/html/2501.01428v1) | **具体归属冲突，暂不入选。** §5.1/§5.3 只有场景 QA 可拿掉显式对象标记，定位/描述仍依赖，不作通用推理边界。[精确 DOI](https://api.datacite.org/dois/10.48550/arxiv.2501.01428)为 `arxiv.content`/`findable`，v1 提交 `01-02T18:59:59Z`、可能公告 `01-03T01:00Z`、登记 `01-03T04:00:02Z`；[作者仓回顾记录](https://github.com/Qi-Zhangyang/GPT4Scene-and-VLN-R1#-news)却标 `2025/01/01` 为 arXiv 论文发布，[当期正文的现有作者项目页](https://gpt4scene.github.io/)无可定位首公开日。GitHub 历史 API 返回 HTTP 403；只在有当时的原文公开公告、准确官方批次或作者日期更正时重开，不因今日仓标题或 arXiv 提交倒填。 |

其余初筛题名分组来自当时的补查停点；下方「题摘续查的分流记录」已经取代这一停点。新增候选以日报、其余以具名关闭理由为准，不把 117 个登记还原为待审核队列。

### 官方月录主题补检及停止位置

直接请求 [arXiv 各分类 2025-01 月录](https://arxiv.org/list/cs.CL/2025-01?skip=0&show=50)，每页 50，按本次已见的低位分配号码做**补发现**（边界样本到 `2501.01428`，不是日期条件或声明 ID 完备）。CL/LG/CV 查 skip=0、50、100，末页末 ID 分别 02432/01653/01645；DC/AI/RO/AR/PL/OS/PF/IR/MA 只查首屏，分别返回 50/50/50/50/50/22/48/50/50。优先只看模型、训练、推理、生成、Agent 与评测相关题名并去重，没有把整月或跨列分组的后半部分称作当日官方全量。列表含 primary/cross-list 分组且题名可能是最新版本，精确日期仍只对有意义家族补；确切旧日公告仍缺。

这次月录实际补出的精确题摘队列：`2501.00254` LLM 并行策略搜索、`.00343` chunk-distilled LM、`.00712` equivariant PE、`.00868` 同步生成读写策略、`.01264` ProgCo、`.00103` LTX-Video（优先分离早期 release 与本篇）、`.00289` Dual Diffusion、`.00375/.00946` 扩散 cache/token 选择的不同机制、`.00603` DiC、`.01423` latent diffusion 的重构/生成冲突、`.01426` 视频 encoder 组合；均仅到题名或课题定位，先读精确 v1 摘要，必要时找日期，不能因补检命中直接入册。边缘任务如地学/专门识别、通用 HDL/编译与 LLM 仅作为工具、只整理行业案例的材料不建立无关深审队列。历史日级公告缺口及停查不是普通题摘任务。

### 题摘续查的分流记录

独立抽检的 [Superposition v1](https://arxiv.org/html/2501.00530v1) 已追加标准审阅，精确 DOI [2501.00530](https://api.datacite.org/dois/10.48550/arxiv.2501.00530) 的 `arxiv.content/findable` v1 Submitted `2024-12-31T16:28:23Z`、registered `2025-01-03T03:38:12.000Z`，按上节公告下界同为北京时间 01-03。其余初判不生额外全文任务：`.00226` 是集体预测编码的理论解释，无面向语言系统的动作条件状态转移；`.00917` 组合既有全局／对象投影、粗到细布局和 LoRA，未隔离改变生成接口的增量；`.01136` 是四旋翼专用对称策略，`.01140` 只在固定两体 RWARE 中量 surprise feature，均不足以改变语言代理、具身基础模型或通用感知控制合同。

新增标准审阅四项的具名 DOI 原始字段（均 `arxiv.content`、`findable`，正常日程给最早界 `2025-01-03T01:00Z`，联合包络均为 01-03 北京时间）：[00254](https://api.datacite.org/dois/10.48550/arxiv.2501.00254) v1 `12-31T03:51:14Z` / registered `01-03T03:31:31Z`；[00332](https://api.datacite.org/dois/10.48550/arxiv.2501.00332) v1 `12-31T08:07:26Z` / `01-03T03:33:23Z`；[00868](https://api.datacite.org/dois/10.48550/arxiv.2501.00868) v1 `01-01T15:20:35Z` / `01-03T03:46:26Z`；[01264](https://api.datacite.org/dois/10.48550/arxiv.2501.01264) v1 `01-02T13:59:20Z` / `01-03T03:56:05Z`。ProgCo 的 [ACL 短文](https://aclanthology.org/2025.acl-short.73/)是 2025 年 7 月正式版，不取代本次 v1。TAPE [DOI](https://api.datacite.org/dois/10.48550/arxiv.2501.00712) v1 `01-01T03:23:00Z` / `01-03T03:42:41Z`，但命中[同机制 OpenReview 稿](https://openreview.net/pdf?id=6oQDDcW2gY)，论坛当前为验证页；需确认是较早公开稿还是仅在后段公开，不入本批候选。

同口径核完下一批四稿，v1 Submitted / registered 均来自同名 DOI 的原件：[00289](https://api.datacite.org/dois/10.48550/arxiv.2501.00289) `12-31T05:49:00Z` / `01-03T03:32:20Z`（[作者项目页](https://zijieli-jlee.github.io/dualdiff.github.io/)引用 2024 arXiv 书目而未给更早公开正文原件）；[00375](https://api.datacite.org/dois/10.48550/arxiv.2501.00375) `12-31T09:56:40Z` / `01-03T03:34:27Z`；[00603](https://api.datacite.org/dois/10.48550/arxiv.2501.00603) `12-31T19:00:01Z` / `01-03T03:39:59Z`；[01426](https://api.datacite.org/dois/10.48550/arxiv.2501.01426) `01-02T18:59:45Z` / `01-03T03:59:59Z`（[PMLR 终稿](https://proceedings.mlr.press/v267/chung25a.html)为 2025 年 7 月的不同版本，不能借其表值）。四者均为 `arxiv.content`、`findable`；不是全球首公开时刻，未见具名更早公开稿。各只核正式入选主张必要小节和表，不读全版本。

- 已打开上一段 12 个月录线索的精确 v1 题摘，分清同机制早稿、待证日期与普通证据工作。[Chunk-Distilled LM](https://arxiv.org/abs/2501.00343v1) 的 chunk 提案、混合单 token 与 chunk 生成已在 [NeurIPS 2024 ENLSP 同作者稿](https://neurips2024-enlsp.github.io/papers/paper_90.pdf)说明，排除本窗重复首发；只有能指出 arXiv 新增的独立机制或改变结论的对照才作为修订重开。[LightningDiT](https://arxiv.org/abs/2501.01423v1) 当前[作者记录](https://github.com/hustvl/LightningDiT)声称 1 月 1 日已放代码和论文，须核当时同核心正文或仓固定快照，再决定是否本窗；不能以项目当前 README 反推发布时刻。[LTX-Video](https://arxiv.org/abs/2501.00103v1) 与 2024 年 11 月[官方初始 Release](https://github.com/Lightricks/LTX-Video)重合，先看当时文件是否已经有移位 patchify 和 decoder 的最后去噪，不能把论文当新模型首发。
- 已按题摘排除：`.00958` 用既有 OCR、ASR 和时间排序构造课程视频预训数据，题摘未隔离这些环节相对现有交错语料的系统增量；`.01120` 组合邻样本填补与 prompt，没有把检索贡献与确实缺测的可迁移增量分开。两个都不进入全文队列。`.01407` 已由独立抽检指出同 Q-Former/同训练量的固定 value 对照，修正早期过严的「须改变多实体安全合同」判断，转标准审阅。[精确 DOI](https://api.datacite.org/dois/10.48550/arxiv.2501.01407) 为 `arxiv.content/findable`，v1 `2025-01-02T18:52:11Z` / registered `2025-01-03T03:59:31.000Z`，与同一公告下界均为 01-03 北京时间。
- 末批有证据的五稿已标准审阅：[00946](https://api.datacite.org/dois/10.48550/arxiv.2501.00946) v1 Submitted `01-01T20:16:27Z` / registered `01-03T03:48:22Z`；[01059](https://api.datacite.org/dois/10.48550/arxiv.2501.01059) `01-02T05:07:06Z` / `01-03T03:51:06Z`；[01163](https://api.datacite.org/dois/10.48550/arxiv.2501.01163) `01-02T09:33:13Z` / `01-03T03:53:38Z`；[00879](https://api.datacite.org/dois/10.48550/arxiv.2501.00879) `01-01T15:57:34Z` / `01-03T03:46:42Z`；[01097](https://api.datacite.org/dois/10.48550/arxiv.2501.01097) `01-02T06:46:13Z` / `01-03T03:52:01Z`。均 `arxiv.content/findable`、最早 `01-03T01:00Z` 与最晚界落同一北京日。CA-ToMe 因独立指正重开：缓存待 merge 索引而非数值，预算适切的刷新代价确有可迁移变化，覆盖早期摘要排除。
- 余下题摘按边界关闭：`2501.00805` 文本→音素→时长→声学的离线串接，已有稳定接口，不支持实时双工/可中断提交的新结论；`.00823` v1 重述存储为权重与可写外部状态的假设，理论构造未提供实验来反证已有读写权威；`.01282` 扩文化切片、按固定语料监督并报告泛化，尚不能把合成题、多来源场景与不同协议的差异分解为新的跨文化评估合同；`.00457` 是冻结 CLIP 任务适配的两层配置搜索，并非零机制，但缺少支持跨骨干/预算架构选择的对照。此前代表性旧范围或弱边界不进全文队列，不追无关题目的确切日期。
- [LTX-Video 原稿](https://arxiv.org/html/2501.00103v1) 区别原模型 Release；同一 [Lightricks 官方 README](https://github.com/Lightricks/LTX-Video/blob/main/README.md#december-31st-2024-research-paper)还说论文于 `2024-12-31` 公开，和 [arXiv DOI](https://api.datacite.org/dois/10.48550/arxiv.2501.00103) v1 Submitted `2024-12-30T19:00:25Z`、登记 `2025-01-03T03:27:53Z` 配合假期得到的 1 月 3 日公告界有冲突。作者当期正文公开工件、版本公告或日期更正到达时只重开这份论文。TAPE 与 LightningDiT 同理，只剩精确公开日归属，不重读模型结论。`2501.01428` 的作者回顾日期冲突已在上表标明。
