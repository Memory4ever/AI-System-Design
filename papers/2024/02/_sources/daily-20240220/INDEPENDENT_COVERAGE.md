# 2024-02-20 Daily：独立来源、排除与末批写后回查

复核者：Nash（非本日报作者）。范围仅 [02-20 Daily](../../20/README.md) 的前一完整北京时间日 2024-02-19，UTC `[2024-02-18T16:00Z, 2024-02-19T16:00Z)`。**日级结论：按约定来源和采用范围通过。** 现稿 21 项候选均有独立证据，Books 无写入。无待作者补实质证据或新增候选；§2/§5/§6 仍有正文状态和回执链接待 owner 同步。下列外部保留不属于正向证据，不以本结论宣称全站、全榜或全出版渠道无遗漏。

## 实际正文回查

- [首批准入及精确补丁](INDEPENDENT_FIRST.md)和[首批 14 项证据及处置](INDEPENDENT_PAPERS_FIRST.md)复用于实际日报前 14 项，不重评实验或复现接口。GLA v4 只采用无争议的物化/不物化 I/O 权衡，伪码行序未拿作执行配方；视觉偏好只留确版可定位的表、分组含糊的配对细节不采用。两项不依赖相应外部勘误才能保留已核的部分。
- [末批回执](INDEPENDENT_LAST.md)对回 §3/4：七个 v1 均保留 02-19 源日和原分。N128/N243/N254 的 3 项已有覆盖连接 Ch49/66/22；N179/N252/N301/N306 的 4 项仅报告。前三档和末位裁决均按实际正文，而不是继承「待审阅」。合计 21 行全有审阅结果、均在源日，去除 R407，无「整合」写入项。
- BitDistiller 已分 Fig. 6 多损失比较与 Fig. 7 同配置 CAKLD/TSLD 配对，并保留低位质量反侧；N243 已将 0.60/0.52 准确标作英语/瑞典语 ROUGE-L 对人评的 Spearman ρ，不拼成 GPT-4 参考条件。其余保留关键限定：N128 六档与六份分别部署分母，N252 固定 W4A4 与动态激活试验分开，N254 完整测试至 1M/10M 仅首 100、预算不代实时 SLO，N301 同判别器下搜索可退且 oracle 门槛非通用，N306 60k/250k 仅第二阶段、不等配平总开销。建议 N254 的 App. A/Table 2 顺手显式加「RMT」以免误读为 RMT-R；该表的 1,000 例、单 A100 80GB 与含输入处理口径已在正文，不是待补取证。
- R407 的 02-19 公告仍存，实测技术差额与更早公开的候选归属分开。当前只在 §5 隔离，未给候选、评分、Books 或覆盖信用；固定 ALOE/ICLR 早期附件的恢复条件由末批回执点名。不重试受限附件。

## 来源范围

- 重新实读 [05:12:43Z 回放](https://web.archive.org/web/20240219051243id_/https://arxiv.org/list/cs/new)，原体 SHA-256 `6f8421dcb8098c0402ab18e7ac827ea78952955fdcb8c25d63e2776481fa7069`；另读 [06:23:03Z 原榜](https://web.archive.org/web/20240219062303id_/https://arxiv.org/list/cs/new) 的共享副本，SHA-256 `f08432b9c4609eddea17c315f879a427c52aaa5cbdae8af4df73d7ad6ca0a76f`。两次三段均 Mon 19 Feb、306/46/252；06:23 的 604 个位置连续、ID 唯一，首批/末批和具名修订只按原位置定点核。认可 [发现记录](DISCOVERY.md#原榜与有界首批) 的 CS 三段主题取样和具名补检：模型训练、推理/编译、多模态、上下文、规划与检索，不以 604 作审阅分母，不把两个抓次加总，不遍历 DataCite 全分页或另启宽列表。
- [llama.cpp 精确 UTC 窗主线第 1 页](https://api.github.com/repos/ggml-org/llama.cpp/commits?since=2024-02-18T16%3A00%3A00Z&until=2024-02-19T15%3A59%3A59Z&per_page=100)实返 32 条，页内 committer 时分 02-18 16:16:55Z 至 02-19 14:14:07Z；项目触发限定于推理、接口与可信运行，首批六项采用精确合入。OpenReview 仅用于 R407 与 N293 身份、公开札记和可定位附件，不扩大到会议全量。

| 每日来源分组 | 实查所及与保留边界 |
| --- | --- |
| OpenAI / Anthropic | [OpenAI 02-18 Research 回放](https://web.archive.org/web/20240218145510id_/https://openai.com/research) 实得 Research Index，[Sora 正文](https://openai.com/index/video-generation-models-as-world-simulators/)日期 02-15；[Anthropic 02-10 Research 回放](https://web.archive.org/web/20240210054736id_/https://www.anthropic.com/research)得到可读研究列表，两者都不能代 02-19 全目录。仅在恢复覆盖本窗的日期索引或具名确版时重开。 |
| Google / Meta | 实读 [Google Research 二月博客](https://research.google/blog/2024/02/)的 02-14→02-21 断面及 [DeepMind Publications 第 6 页](https://deepmind.google/research/publications/page/6/)，Simulacra 见下；Comparator 只计 arXiv 同家族，LMPC 用原日正文判定。独立复得 [Meta 02-20 回放](https://web.archive.org/web/20240220095248id_/https://ai.meta.com/research/)专题和 NLLB 等精选旧稿。Google 普通论文库及 Meta FAIR 均缺有序日级切片或本窗具名原件，不称零命中。 |
| Qwen / DeepSeek / Kimi | [Qwen 02-20 Blog 回放](https://web.archive.org/web/20240220050852id_/https://qwenlm.github.io/blog/)逐标题五项，最近 [Qwen1.5](https://qwenlm.github.io/blog/qwen1.5/)为 02-04；[旧仓 Releases](https://api.github.com/repos/QwenLM/Qwen/releases?per_page=50)实返空数组，结论只及两入口。[DeepSeek 02-22 回放](https://web.archive.org/web/20240222013928id_/https://www.deepseek.com/)及 [Kimi 02-21 回放](https://web.archive.org/web/20240221183057id_/https://kimi.moonshot.cn/)分别为项目、产品入口；[Moonshot 首 5 个仓库](https://api.github.com/orgs/MoonshotAI/repos?sort=created&direction=asc&per_page=5)窄读相邻新仓 02-06/03-08，创建字段不覆盖既有仓提交。两机构待日级技术档或具名首发正文。 |
| Seed / Z.ai / ERNIE / MiniMax | Seed [官方分页](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2024&order_desc=true&count=20&page_token=0)按网站 `x-tt-locale` 的 US/CN 及 `article_type=1/2` 取 2024，循 token 至 `has_more=false`；US 论文 19+18+10 为 47 个、接口声明 52，CN 论文无实体，博客返回条目两语各 2；实体 `PublishDate` 转 BJT 无本窗日，不代缺项。定点复得 [ChatGLM-Math 仓](https://api.github.com/repos/THUDM/ChatGLM-Math) 04-04 创建、[ERNIE 仓 Releases](https://api.github.com/repos/PaddlePaddle/ERNIE/releases?per_page=50)只见 2025-06-30、[MiniMax 英文技术入口](https://www.minimax.io/blog)非同期档。其它邻期/产品页面限 [作者具名停点](DISCOVERY.md#作者补检正式来源)，复开只需同期技术目录或具名机制原件。 |
| MiMo / 混元 | MiMo 按 [2025Q1 官方披露 p.3](https://ir.mi.com/static-files/ad8fe815-6b9f-4ee5-bd3c-5a83c1c76f9a#page=3)的是指定 MiMo 产线，窗口内未存在，不扩成所有小米项目。混元是用户暂停范围，未访问，不以解封作本日完成条件。 |

## 具名关键排除与隔离

| 具名项 | 实际核对及结果 |
| --- | --- |
| N63 DataDreamer | [v1 §4/Table 3](https://arxiv.org/pdf/2402.10379v1)的 step fingerprint、续跑与卡片 lineage，对上 [02-14 0.12.0](https://github.com/datadreamer-dev/datadreamer/releases/tag/0.12.0) 的 [Step 实体](https://raw.githubusercontent.com/datadreamer-dev/DataDreamer/0.12.0/src/steps/step.py)：旧版已有相同 fingerprint 判恢复、合并上游卡片及元数据。[到 0.18.0 的确版比较](https://api.github.com/repos/datadreamer-dev/datadreamer/compare/0.12.0...0.18.0)实返 6 commits，变更文件是文档、包元数据和测试，不是这些执行路径。维持同机制去重；不由新增实验叙述或出处追踪担保远端重算可复现。 |
| N293 Robust agents | [02-01 DeepMind 原目录](https://deepmind.google/research/publications/49666/)已有在广分布偏移约束下由低 regret 推近似因果模型的命题，与 [02-19 v1](https://arxiv.org/html/2402.10877v1)核心一致。实读 [03-18 OpenReview 回放](https://web.archive.org/web/20240318222844id_/https://openreview.net/forum?id=pOoKI3ouv1)的 `readers=[everyone]`，`odate=2023-10-13T16:17:52.796Z`、`pdate=2024-01-16T13:14:10.319Z`、`tmdate=2024-03-15T10:09:32.223Z`，现存 PDF 路径不能反推完整早稿。保留 arXiv 公告事实，不重算核心；只在得到可定日旧正文并能定位受影响定理或确证当窗新增时重开。 |
| R407 CRITIC | 复用[末批固定 ALOE 附件排查和 Table 7 分母](INDEPENDENT_LAST.md#r407-critic-v3技术差分深入完成本窗重要修订资格暂缓)，本次只验 §5 已隔离；不重复受限查询，不把旧论坛创建时间或当前 PDF 索引作为表格日期。 |
| R428 FLASK | 对读 [v2](https://arxiv.org/html/2307.10928v2)、[v3](https://arxiv.org/html/2307.10928v3)的 §3.2/3.4、App. E：top-3、每例洗牌、89 项 Hard 的逐题检查表已有。v3 补 top-K 动机和以参考能力解释元认知的归类；提取的 14 表、256 行中仅两个出处表序号变化，未见新实验读数。维持释义修订排除，不凭 Spotlight 或字数。 |
| #5555 与相邻 #5581 | 实读 [#5555 的固定补丁](https://github.com/ggml-org/llama.cpp/commit/f3f28c5395cd25b371617981b341616dbdd31e85.patch)：只校正已存在的 SYCL 标志定义拼写；另读同窗 [#5581](https://github.com/ggml-org/llama.cpp/pull/5581)删除另一 Intel 编译器分支的旧选项，两者不可混作同一补丁。实际编译器选项确有变化，但未见该两补丁独立给出 kernel、可支持架构的新合同或受控效果，也不把编译调整作 ALiBi #5488/#5574 的运行证明。不采用安全操作或复现，不因同为 SYCL 漏算现稿已收入的独立纠错。 |
| LMPC | 复用[原日正式验收](../../19/README.md#lmpc-作者首份公开稿)的公开 PushEvent 与精确作者 PDF；[DeepMind 原文](https://deepmind.google/research/publications/74007/)也标 02-18 并链接 [2402.11450v1](https://arxiv.org/abs/2402.11450v1)。后发 arXiv 不是 02-19 的新事件或 02-18 正文的替代，不在本日重评分。 |

## 普通排除分层抽样

仅核 8 个明确样本：arXiv New 4、Cross 1、主线提交 1、机构入口 2。下面是有记录样本的复查，不将未抽条目写成逐项通过；未重筛剩余 New/Cross/Replace 或未列的主线提交。技术修订类另由上表具名覆盖。

| 层与样本 | 检验理由 |
| --- | --- |
| New N53 [2402.10350v1](https://arxiv.org/abs/2402.10350v1)、N80 [2402.10409v1](https://arxiv.org/abs/2402.10409v1) | 完整题摘：前者是预测/异常检测综述与前景；后者在 144 篇 LLM 综述的分类任务测图结构与弱标签，不能把领域分类结果转成一般 weak-to-strong 训练或判真机制。 |
| New N125 [2402.10511v1](https://arxiv.org/abs/2402.10511v1)、N165 [2402.10597v1](https://arxiv.org/abs/2402.10597v1) | 完整题摘：车轴模拟振动预测的混合结构与临床下游任务的轻量模型测量，各为特定场景，没有可独立支持本库模型训练或推理基础设施决定的增量。 |
| Cross #325 [2402.10456v1](https://arxiv.org/abs/2402.10456v1) | 完整题摘确有混合类型表格的边际惩罚 Wasserstein 目标与条件合成，不是「没有方法」。但控制与采样收益均限表格分布，未连接到本库基础模型训练数据、表示或执行约束；维持范围排除，不将速度泛化。 |
| 主线 #5353 [文件差分](https://github.com/ggml-org/llama.cpp/pull/5353/files) | 只更正 Windows 安装文档中的示例路径，没有实际编译或运行改动。 |
| 机构 DeepMind / OpenAI | [Simulacra](https://deepmind.google/research/publications/79663/)的完整摘要是模拟意识的概念论证，未给验证模型机制的实验或系统边界；[OpenAI 社区讨论](https://community.openai.com/t/training-loss-good-validation-loss-good/641113)属用户训练提问，不是官方技术原件。 |

## 日级交接

本轮未发现需要新增的候选；与首批及末批回执合并后，21 项实证和 Books 处置可验收。R407、N293、GLA 不物化伪码争议、视觉偏好配对及机构档案缺口按现有精确条件隔离，不作为本窗正向或全覆盖声明。请日报 owner 在 §2 更新 arXiv 已核（约定主题范围），§5 删除「待回查」的可执行尾项并保留真正外部缺口，§6 引本回执并同步日级状态。`validate_research.py --report papers/2024/02/20/README.md` 已通过格式一致性检查，非运行或语义证明。未改日报、Books、旧回执或其它日期。
