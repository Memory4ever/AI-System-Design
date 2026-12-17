# 2023-09-27 Daily：2023-09-26 来源窗

北京时间 2023-09-26，UTC `[2023-09-25T16:00:00Z,2023-09-26T16:00:00Z)`。不使用 Catchup，不访问暂停来源；本日不扫描每周来源。

## arXiv

- [同期公告规则](https://raw.githubusercontent.com/arXiv/arxiv-docs/5f9f48f0258fb8d961674381e3e532062b1c6ea4/source/help/availability.md)：常规最早 09-26 00:00Z，前后 EDT 截止为 09-22 14:00 与 09-25 14:00。CS new exact CDX 09-25～28 无；[CS recent 近邻回放](https://web.archive.org/web/20230927184230id_/https://arxiv.org/list/cs/recent)实见 09-27 最新栏的首 25/364，页面导航列 09-26、09-25，不显示目标栏条目。不能把它当 09-26 覆盖；只作公告日期近邻对照。
- [DataCite 2309 窗内查询](https://api.datacite.org/dois?query=doi%3A10.48550%2Farxiv.2309.*+AND+registered%3A%5B2023-09-25T16%3A00%3A00Z+TO+2023-09-26T16%3A00%3A00Z%5D&page%5Bsize%5D=1)为 1,299 条登记。与 `titles.title` 的 language model/multimodal/foundation model/mixture of experts/retrieval augmented/inference/diffusion model/vision language/transformer/world model/attention 做并集得 52，另查 kernel/GPU/quantization/distillation/pretraining/speculative/cache/in-context/instruction tuning/evaluation/retrieval/scheduling/world model/agent 得 31；各 `page[size]=100` 读至一页末，组间有重叠，未把宽索引逐篇送审。先核主线机制、明确反例与高关联新标题；主要分类见逐件 arXiv 页。具体版更不由登记决定。

| v1 原件 | 提交 UTC | DOI 登记 UTC |
| --- | --- | --- |
| [2309.13575](https://arxiv.org/abs/2309.13575v1) | 09-24 08:04:28 | [09-26 02:19:09](https://api.datacite.org/dois/10.48550/arXiv.2309.13575) |
| [2309.13633](https://arxiv.org/abs/2309.13633v1) | 09-24 13:19:38 | [09-26 02:20:31](https://api.datacite.org/dois/10.48550/arXiv.2309.13633) |
| [2309.13638](https://arxiv.org/abs/2309.13638v1) | 09-24 13:35:28 | [09-26 02:20:38](https://api.datacite.org/dois/10.48550/arXiv.2309.13638) |
| [2309.13701](https://arxiv.org/abs/2309.13701v1) | 09-24 17:15:58 | [09-26 02:22:05](https://api.datacite.org/dois/10.48550/arXiv.2309.13701) |
| [2309.13782](https://arxiv.org/abs/2309.13782v1) | 09-25 00:20:50 | [09-26 02:23:56](https://api.datacite.org/dois/10.48550/arXiv.2309.13782) |
| [2309.13850](https://arxiv.org/abs/2309.13850v1) | 09-25 03:28:01 | [09-26 02:25:29](https://api.datacite.org/dois/10.48550/arXiv.2309.13850) |
| [2309.14174](https://arxiv.org/abs/2309.14174v1) | 09-25 14:33:47 | [09-26 02:32:59](https://api.datacite.org/dois/10.48550/arXiv.2309.14174) |
| [2309.14289](https://arxiv.org/abs/2309.14289v1) | 09-25 16:52:59 | [09-26 02:35:44](https://api.datacite.org/dois/10.48550/arXiv.2309.14289) |
| [2309.14320](https://arxiv.org/abs/2309.14320v1) | 09-25 17:45:31 | [09-26 02:36:27](https://api.datacite.org/dois/10.48550/arXiv.2309.14320) |
| [2309.14322](https://arxiv.org/abs/2309.14322v1) | 09-25 17:48:51 | [09-26 02:36:30](https://api.datacite.org/dois/10.48550/arXiv.2309.14322) |
| [2309.14327](https://arxiv.org/abs/2309.14327v1) | 09-25 17:53:29 | [09-26 02:36:37](https://api.datacite.org/dois/10.48550/arXiv.2309.14327) |

以上登记均为 `arxiv.content/findable`；最早名义公告和登记均在本窗，不命名为实际公告时刻。2309.14327 的 v2 提交为 09-29，独立对读的 PDF 页眉为 v1，没用较晚的宣传或示例补 v1。代表范围排除：`2309.13476` 的应用终点是健康状态检测；`2309.13237` 是专用视频场景图任务，题名无通用视频基础模型证据；`2309.13696` 的决策对象是投资组合而不是模型推理或训练。

## 具名来源分支

- [Llemma 34B Hub 历史](https://huggingface.co/api/models/EleutherAI/llemma_34b/commits/main)的最早提交是 09-27 04:50:04Z，同时 [模型元数据](https://huggingface.co/api/models/EleutherAI/llemma_34b)的创建值也在那一刻；首个可见讨论 10-20 00:58:28Z，作者 [2310.10631v1](https://arxiv.org/abs/2310.10631v1)是 10 月。第三方所标 09-26 不作本日首发依据。
- PLaMo-13B 的 [Hub 元数据](https://huggingface.co/api/models/pfnet/plamo-13b)显示 09-25 12:47:05Z 创建，作者[实质技术发布](https://www.preferred.jp/en/blog/tech/llm-plamo)与[同日正式公告](https://www.preferred.jp/en/news/pr20230928)均明确 09-28，公开讨论 #1 同日 02:02:36Z。不把第三方回看或仓库创建字段写成 09-25/26 的模型已经公开。
- [OpenAI RSS](https://openai.com/news/rss.xml)的 2023-09 日期过滤中，09-25 两条同为 07:00Z，09-26 无条；Anthropic 核 09-25、09-28 近邻；[Meta 长上下文作者稿](https://ai.meta.com/research/publications/effective-long-context-scaling-of-foundation-models)显示 09-27。百度[平台更新](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj)查到 2023-09-26 的 maxSeqLen 与插件新条目，仅限日志能支持的字段身份。
- Seed [2023 目录 API](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&count=20&page_token=0&order_desc=true)用 EN 前端的 `x-tt-locale: US`，论文 11/11、`has_more=false`，按官方目录字段转北京无 09-26；技术博客 type 2 为空，目录和博客范围不合并。

## 本窗续查

- GitHub 官方 HTML `payload.commitsRefRoute` 实得 Moonshot `4501715…`、ChatGLM2 `cb8e8b4…`、ERNIE `c5d8c03…`，参数 `since=2023-09-25T16:00:00Z`、`until=2023-09-26T16:00:00Z`，各有效且提交分组为空；不判机构历史为零。Qwen main 的当前可见页面 35 条、实际 BJT 09-26 三条（`04ee3ec` 三语下载/许可说明、`1dc9efa` 二维码、`5334ae9` 中文缓存段排印），VL master 8 条中一条 `139b008` 仅 README。已逐 patch 核，不把网页日期参数返回的前一日混入本日。
- Hub 三仓各两版分别为：14B（`ea1640e` 09-25 16:07:41Z、`afc134b` 09-26 09:57:31Z，前 `319ed0f`），14B-Chat（`ce2da0f` 09-25 16:08:09Z、`a5c7dd6` 09-26 09:57:45Z，前 `b7f19ef`），14B-Chat-Int4（`0f5e18f` 09-25 16:10:07Z、`45eb93c` 09-26 09:57:58Z，前 `a828abf`）。三套可见列表 30/34/36 条；[`VL-Chat`](https://huggingface.co/api/models/Qwen/Qwen-VL-Chat/commits/main) 50 条当窗空。前/首改/末改文件的 SHA-256 在各仓分别一致，以 `4730ee9`、`c96ce6e`、`8018638` 开头；逐代 raw 差分见报告，不把更改时间称为新权重发布。
- DataCite 同窗 1299 登记，`fields[dois]=doi,titles,registered` 与每页 700 的第 1/2 页；和 [stat.ML 同月榜](https://arxiv.org/list/stat.ML/2023-09?skip=0&show=500) 相交 29。BAMBOO `2309.13345v1` 提交 09-23 11:36:15Z，[DOI](https://api.datacite.org/dois/10.48550/arXiv.2309.13345) `arxiv.content/findable` 09-26 02:13:51Z，最早同批 09-26 00:00Z。临床/交通/纯统计条目按主题裁剪，原始 1299 不设逐篇队列。
- 同批 [SSM 2309.13414v1](https://arxiv.org/abs/2309.13414v1) 投稿 09-23 15:55:12Z，[登记](https://api.datacite.org/dois/10.48550/arXiv.2309.13414)09-26 02:15:27Z；[泛化代理 2309.13658v1](https://arxiv.org/abs/2309.13658v1) 09-24 14:53:51Z，[登记](https://api.datacite.org/dois/10.48550/arXiv.2309.13658)09-26 02:21:05Z；[GreenTrainer 2309.13192v1](https://arxiv.org/abs/2309.13192v1) 09-22 21:55:18Z，[登记](https://api.datacite.org/dois/10.48550/arXiv.2309.13192)09-26 02:10:18Z。三篇 `arxiv.content/findable`，最早 09-26 00:00Z，同窗入选；理论纠正和关键反例见正文。

## 第二主题切片的补查与分栏恢复

复用同窗登记两页，共 1,299 个原始登记行；在两页标题补查 `knowledge storage/extraction`、`demonstrations/world models`、`low-level vision/quality assessment`、`speech encoder/connector`、`adapter`、`calibration/quantization`、`input sampling`、`masked image`、`distillation/table reasoning`、`detection/attribution` 和低资源语言评估，不把 1,299 当候选数。以下 v1 日期链的最早界均为 09-26 00:00Z。新增 15 项到日报 §3–4，待独立校准。

| v1 原件 | 提交 UTC | DOI 登记 UTC | 准入及版本边界 |
| --- | --- | --- | --- |
| [2309.14316](https://arxiv.org/abs/2309.14316v1) | 09-25 17:37:20 | [09-26 02:36:22](https://api.datacite.org/dois/10.48550/arXiv.2309.14316) | 采用实体留出及存储/提取分责；[作者项目](https://physics.allen-zhu.com/part-3-knowledge/part-3-1)改链到后发稿不等 arXiv 撤回，内部讨论与后续版本不计本窗 |
| [2309.14236](https://arxiv.org/abs/2309.14236v1) | 09-25 15:51:29 | [09-26 02:34:28](https://api.datacite.org/dois/10.48550/arXiv.2309.14236) | 采用安全事件和在线质量分项、真机无匹配基线；Meta 2024 记录不另算 |
| [2309.14181](https://arxiv.org/abs/2309.14181v1) | 09-25 14:43:43 | [09-26 02:33:10](https://api.datacite.org/dois/10.48550/arXiv.2309.14181) | 采用分项读出以及相同模型跨质量数据集反转；不倒读 09-28 提交版 |
| [2309.13963](https://arxiv.org/abs/2309.13963v1) | 09-25 08:57:07 | [09-26 02:28:08](https://api.datacite.org/dois/10.48550/arXiv.2309.13963) | 采用长度分档、整段和成功子集的分母反例；v2 09-26 11:09:25Z 提交，最早 09-27 00:00Z，不是本窗版更 |
| [2309.13625](https://arxiv.org/abs/2309.13625v1) | 09-24 12:56:40 | [09-26 02:20:19](https://api.datacite.org/dois/10.48550/arXiv.2309.13625) | 采用冻结编码器上的双侧关系适配与分支消融，不把图当知识库或生成保证 |
| [2309.13353](https://arxiv.org/abs/2309.13353v1) | 09-23 12:03:30 | [09-26 02:14:02](https://api.datacite.org/dois/10.48550/arXiv.2309.13353) | v1 HTML 不可取，实际读 PDF §§3–5；区分位置、尺度和覆盖，不倒填 2024 v2 |
| [2309.14136](https://arxiv.org/abs/2309.14136v1) | 09-25 13:45:28 | [09-26 02:32:08](https://api.datacite.org/dois/10.48550/arXiv.2309.14136) | 采用深浅解码器的残差目标与深层替换反例；Baidu VIS 为作者单位，不等 ERNIE 发布 |
| [2309.13866](https://arxiv.org/abs/2309.13866v1) | 09-25 04:30:18 | [09-26 02:25:51](https://api.datacite.org/dois/10.48550/arXiv.2309.13866) | 比较 v1/v2 的 §2–3 与图注，核心校准反例仍在；v2 09-26 05:33:41Z 是提交，最早 09-27 00:00Z，不是本窗版更 |
| [2309.13682](https://arxiv.org/abs/2309.13682v1) | 09-24 16:11:58 | [09-26 02:21:38](https://api.datacite.org/dois/10.48550/arXiv.2309.13682) | 合成风格扰动作为训练约束，采真实数据对照与损失过强反退，不承接泛化因果宣传 |
| [2309.13773](https://arxiv.org/abs/2309.13773v1) | 09-24 23:01:00 | [09-26 02:23:44](https://api.datacite.org/dois/10.48550/arXiv.2309.13773) | 采用目标精度约束在参数生产者；不把 W2/A2 模拟或未见网络当部署结论 |
| [2309.13182](https://arxiv.org/abs/2309.13182v1) | 09-22 21:15:28 | [09-26 02:10:02](https://api.datacite.org/dois/10.48550/arXiv.2309.13182) | 采用有条件的表到文证据与系统评委限制；v2 为 2024，不能补 v1 的推理期依赖 |
| [2309.13339](https://arxiv.org/abs/2309.13339v1) | 09-23 11:21:12 | [09-26 02:13:43](https://api.datacite.org/dois/10.48550/arXiv.2309.13339) | 采用两侧解释与再生成的正反实验，不作形式证明；后续三个版本均 2024 |
| [2309.13256](https://arxiv.org/abs/2309.13256v1) | 09-23 04:41:55 | [09-26 02:11:48](https://api.datacite.org/dois/10.48550/arXiv.2309.13256) | 只采防御评价分母、Table 2 反例与适用域，不录攻击或规避 |
| [2309.13322](https://arxiv.org/abs/2309.13322v1) | 09-23 09:51:37 | [09-26 02:13:19](https://api.datacite.org/dois/10.48550/arXiv.2309.13322) | 只采被动归属结果与标签身份不一致，不取规避构造；2024 v2 不回填 |
| [2309.13173](https://arxiv.org/abs/2309.13173v1) | 09-22 20:29:34 | [09-26 02:09:49](https://api.datacite.org/dois/10.48550/arXiv.2309.13173) | 采用严格标签/语言约束反例及 EM/F1 分工，2024 v2 不回填 |

- 代表排除：[2309.13315v1](https://arxiv.org/abs/2309.13315v1)是面向语义通信与物理链路的分层设计比较，不采用作模型运行时/并行的新机制；[2309.13684v1](https://arxiv.org/abs/2309.13684v1)是观察开发者论坛帖子并分类使用体验，可说明感知信任，不构成同一任务下的实现、质量或工作量因果对照；[2309.13476v1](https://arxiv.org/abs/2309.13476v1)局限在应用级健康检测，题摘没有会改变主线设计的增量。这三条的新闻/搜索日期不作公开日结论。
- 日期保留：[2309.13063v1](https://arxiv.org/abs/2309.13063v1)提交 09-14 20:46:48Z，最早候选公告 09-18 00:00Z，[`arxiv.content/findable` 登记](https://api.datacite.org/dois/10.48550/arXiv.2309.13063)09-26 02:07:11Z，跨北京日；[微软原机构报告](https://www.microsoft.com/en-us/research/publication/using-large-language-models-to-generate-validate-and-apply-user-intent-taxonomies/)仅标月，现挂文件非可定当时原件。外部人审校准这一线索保留，不进 §3–4/Books；只用同期 arXiv 公告栏或有精确公开时钟的 MSR-TR-2023-32 原件重开。
- 千帆的 [2023-09-26 历史日志](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj)仅确认创建任务运行新增字段及插件有 API；[现行参数文档](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/clwgbz367)标 2025-09-15，默认值随模型/训练方法而变，不代理 2023 年约束。外部恢复条件为当窗 API 请求/响应定义、固定 SDK schema 或有日期的作者变更原件；不以名称推导最大可用模型上下文、截断、packing 或平台性能。

- 对 [CS recent](https://web.archive.org/web/20230927184230id_/https://arxiv.org/list/cs/recent) 的带参数路径、`cs/new`、`cs.CL/new`、`cs.LG/new` 以及 `export.arxiv.org/list/cs/recent` 重查 09-25～27 CDX；只返回原有 recent 快照，其它无 200 记录。另核 `export` 的 `cs/new`、`cs.AI/new`、`stat.ML/new` 也为空。不存在可用的目标页分页；只保留 `New/Cross/Replacement` 及条目序号的缺口，以同期公告邮件或当日分栏原件重开，不用本轮 DOI 窗登记宣称版更已查尽。
- [Google Research 09 月档](https://research.google/blog/2023/09/)的目标条是鼠脑绘制计划，范围排除；[DeepMind 出版第 9 页](https://deepmind.google/research/publications/page/9/)的相邻记录为 09-23 影响函数研究与 10-02 TAPIR，目标段无额外条目；[Google Publications](https://research.google/pubs/)当前入口提供年份排序，不给当时上线时钟，路径前缀 CDX 超时，不记作零快照。
- Meta 的 `ai.meta.com/research/publications*` 在 09-25～27 的 200 CDX 结果为三页： [Code Llama 09-26 20:17:57Z 抓取](https://web.archive.org/web/20230926201757id_/https://ai.meta.com/research/publications/code-llama-open-foundation-models-for-code/?_fb_noscript=1)，[长上下文 09-27 23:34:31Z 抓取](https://web.archive.org/web/20230927233431id_/https://ai.meta.com/research/publications/effective-long-context-scaling-of-foundation-models/)，[Emu 09-27 20:30:01Z 抓取](https://web.archive.org/web/20230927203001id_/https://ai.meta.com/research/publications/emu-enhancing-image-generation-models-using-photogenic-needles-in-a-haystack/)。Code Llama 早在 [08-24 机构发布](https://ai.meta.com/blog/code-llama-large-language-model-coding/)，这次抓取还已过本窗 16:00Z；其它两份是下一自然日的机构披露，不能倒填。[MoDem-V2 机构页](https://ai.meta.com/research/publications/modem-v2-visuo-motor-world-models-for-real-world-robot-manipulation/)标 2024-04-02，v1 已按本窗 arXiv 计一次。未取到当窗目录，不能用三条推机构全覆盖。
- 同样三 UTC 日期查 `www.deepseek.com/`、`platform.kimi.com/blog`、`www.zhipuai.cn/zh/research`、`www.minimax.io/blog`，exact CDX 均为成功空响应；和已有项目仓分支是独立证据，只约束所查旧址和日期，不代表机构当窗零发布。待有同期官方目录或具名作者发布原件重开对应行。

## 新增十五项的独立复核：Archimedes

复核者 Archimedes，非本日新增内容作者；仅复核上表 15 条在 [§3–4](../../27/README.md#3-候选与判断) 的日期、准入、证据及 Books 处置。复算 15 个精确 DOI 的原始 DataCite 响应，均为 `arxiv.content/findable`，逐项 v1 Submitted 和 registered 与上表一致。[同期 arXiv 规则](https://raw.githubusercontent.com/arXiv/arxiv-docs/5f9f48f0258fb8d961674381e3e532062b1c6ea4/source/help/availability.md)的周五/周一截止均为 18:00Z（EDT），该批最早界 09-26 00:00Z，最晚登记 09-26 02:36:22Z；全部落北京 09-26。此处不将登记当公告精确时刻，不用这个范围证明全球首公开或原榜覆盖，也不接原 15 项、Qwen、覆盖或整日报结论。

### 第一批：事实提取、具身、质量评价、长语音与原型适配

- **.14316 通过，维持仅报告。** [v1 §4.1–4.2、Figs. 2–4、§5](https://arxiv.org/html/2309.14316v1#S4)的留出是没进 QA 微调、但有 BIO 预训练传记的人；9.7%→96.6% 是 Fig. 3 的 bioS 逐属性生成准确率，不是新事实或真实问答总体，单份仅打散反退。五份联合变了曝光与表达，probe 可读也不等证明唯一因果存储。对照 Ch7「数据质量改变 D」，保留这个受控反例，不追加通用造数策略。作者项目页当前指向较后版本，未见撤回，不能替代 v1。
- **.14236 通过，维持仅报告。** [v1 §III、§VI 和 Figs. 5–6](https://arxiv.org/html/2309.14236v1#S6)中仿真违规与真机需人工介入的硬件故障不是同一分母，单项消融在仿真有反侧；真机是十条示范初始化的 BC 对训练中最佳策略，原 MoDem 真机曾尝试但无可比完整结果。两小时只指在线数据。Ch26 保留独立约束、接管与真实闭环，不用局部任务替安全承诺。官方代码仓创建值晚于本窗，未将其当作 2023 制品。
- **.14181 通过，确认已有覆盖。** [v1 §2.2–2.4、Table 5、App. A.4](https://arxiv.org/html/2309.14181v1#S2)的感知、文字描述和人评相关性不是一个构念；Table 5 的 SRCC/PLCC 取前者，mPLUG-Owl 对 CLIP 在 AGIQA-3K 为 .687/.436、CGIQA-6K 为 .148/.285。二词归一受提示与词选择约束，非概率校准或统一画质。实读 Ch66「让 EvalSpec 的构念、参照与信息通道逐步闭合」，当前分责已覆盖，不新增这套固定读法。
- **.13963 通过，维持仅报告。** [v1 §5.2 与 §6.6/Table 6/Fig. 3](https://arxiv.org/html/2309.13963v1#S6.SS6)的 120 秒是拼接上限，QF/Seg-QF 的 32.24/22.25 是全 test-other 切片，5.40/5.37 是原分段，带星号的 19.63 有不同初始化。成功子集不能排掉重复/删除失败后声称全体变好；两塔冻结，只调整连接器，不把能收长输入当作流式时限证明。Ch23 的表示与读出分工足够，作为受限论文对照保留。v2 09-26 UTC 提交不等本窗公开。
- **.13625 通过，维持仅报告。** [v1 §3.2/§4.3 Tables 2–3](https://arxiv.org/html/2309.13625v1#S4) 的边是同模态类原型余弦关系，双图主要调节文本分类原型；76.22/76.25 是跨 11 个数据集均值、Food101 为 78.63/78.40，不能把双图当必然更好或迁移到生成。Ch23「标签参考、历史缓存与当前读出」已有冻结 encoder 与类别支持分责；保留相似图的局部实例，不写成外部知识。

### 第二批：弹性采样、深层重建和三项量化边界

- **.13353 通过，维持仅报告。** [v1 PDF §§3–5](https://arxiv.org/pdf/2309.13353v1)区分缺块、连续位置和采样区域尺度；§5.2 的交叉约在删过半随机 token 后，§5.3 的 patch shake 同时引入重叠/缺口，Fig. 11 的 EDGE 相对 GRID/CENTRAL 优势绑定低图块预算。训练方式也变了，不能分给坐标本身、替代检测/分割或写成端到端加速。Ch23 的等预算覆盖与空间保留要求已能承载，论文留作输入分布反例。
- **.14136 通过，维持仅报告。** [v1 §3.1 Eq. (6)、§4.2 Tables 2–3](https://arxiv.org/html/2309.14136v1#S3)把成对深浅输出相加再监督掩码像素，不是各自重建、固定频段或普通恒等支路。Table 2(d) 为独立多 decoder 对照，随机深层不掉分是该对照的观察，不是 MIRL 的结论；Table 3 的 ViT-B、800 epoch、ImageNet-1K 为 83.1/84.1。Ch23 现有预测残差分支已讲清深层增量而非名义深度；该像素目标是受限实例，不能据独立多 decoder 的失败新立通用优化规律或写成固定节省。
- **.13866 需作者做一处准确性修订，准入及仅报告可保留。** [.13866v1 PDF §2.1、§3、Figs. 1–5](https://arxiv.org/pdf/2309.13866v1)先训练分类器，再做 PTQ，三个配置是 W8/A8、W4/A8、W4/A4；§4 中的“量化训练位宽”应改为“PTQ 权重/激活配置”。原文同段另称量化推理采用 8-bit，未提供物理低位执行证据。CIFAR-100 上 MobileOne 的 FP32 校准较好但低位落差大，温度缩放既不把其全部修回，也不恢复 top-1。Ch49 对实体量化与执行先分开，Ch66 再按人口校准；不新增 INT4/LLM 说法。
- **.13682 通过，维持仅报告。** [v1 §§3.2–3.4/§4.2–4.3、Table 2/Fig. 5](https://arxiv.org/html/2309.13682v1#S4)的有限增量是合成内容/风格干预下约束 teacher/student 的输出，不由合成器识别真实因果结构。ResNet-50/ImageNet W4A4 的 72.49±0.22 仍低于真数据 FT 72.89，强损失权重亦反退；无原始样本不等没有 teacher/统计、预训练先验或合成成本。Ch49 已分校准产物、运行时与质量回归，不为此改部署合同。
- **.13773 通过，维持仅报告。** [v1 §§2–3/Table 1](https://arxiv.org/html/2309.13773v1#S2)表列同分布未见 CNN 图的 W4/A4 top-1 均值 37.2→52.5，BN-free 异分布 21.5→24.8；均值非最佳，W2/A2 的 BN-free 10.6 近十分类机会值。W2/A2 受测版本采用按 2-bit 误差定义的 NoiseQuant 训练，不能把每项都写成同一种 fake-quant；训练按位宽独立适配，旧对照为已有结果。只保留“目标精度可进入参数生产者”与跨图差额，不宣称低位 kernel、变换器可迁移或含超网络成本的净节省。

### 第三批：条件蒸馏、修订证据、被动防御与语言评价

- **.13182 通过，维持仅报告。** [v1 §§3.1–3.3/Eq. (3)、§4/Tables 1–2](https://arxiv.org/html/2309.13182v1#S3)的学生训练输入是 `T + R`，教师生成并筛选 R；v1 未提供同配额的仅表输入测试清楚拆出 R 的贡献。SciGen 1,038 测试条上 T5-large 常规大集/CoT 的 TAPEX-Acc 56.32/81.97 是另一模型判分，METEOR 0.18/0.07 是不同构念；训练数据规模/来源也变了。Ch66 的参照与信息通道分项足以承载，不从 v2 回填仅表输入的部署合同，不推无教师成本或独立事实核验。
- **.13339 通过，维持仅报告。** [v1 §§3.2–3.3、Tables 1–3](https://arxiv.org/html/2309.13339v1#S4)的同模型两侧解释与后缀重生成不是独立逻辑验证器。Table 2 的 GPT-3.5-turbo GSM8K 78.75/77.67/80.15 分别是原 CoT/单侧/双侧，Table 1 的 Objects 60.75→58.25 是原 CoT 到双侧。Table 3 修坏率条件在原答对人口、改善率条件在原答错人口，不能直接相减为净提升；额外调用也没有用长度上限配平。Ch66 的判分与修订分责保留原方案，不增形式正确性承诺。
- **.13256：确版防御证据通过、仅报告；论文首公开归期暂缓。** [v1 §5.1–5.3/Table 2](https://arxiv.org/html/2309.13256v1#S5)的五任务、RoBERTa-large、每类训练/验证各 16 和五份训练集平均已核；训练集允许 5% 误拒只定阈，不是测试保证。表内匿名 SUBJ 切片 MDP 测试漏放 10.90%、某对照 7.40%，确实反驳“一律最低”；误拒、漏放和跨阈值 AUC 互不代签。不采用攻击、复现或规避操作；Ch66 的阈值/实际人口分账已覆盖。但 [NeurIPS 2023 投稿规则](https://nips.cc/Conferences/2023/CallForPapers)说明录用稿在 09-21 通知截止后公开，[官方论文页](https://neurips.cc/virtual/2023/poster/72193)确指 [OpenReview GqXbfVmEPW](https://openreview.net/forum?id=GqXbfVmEPW)。该论坛返回 challenge，按 id 和 forum 查公开 API 亦未取到可核对的历史可见字段；规则和通知不足以证明该 PDF 当天已公开。保留北京 09-26 的 arXiv v1 公告日，不签首公开。以公开版备注的历史权限/发布日期和初稿正文，或同时期可访问的 PDF 快照重开；若证实同贡献前版已公开，再比较 arXiv v1 是否有实质修订，不按通知日直接搬候选。
- **.13322 通过，维持仅报告。** [v1 §4.3.2/§5.2、Figs. 4–5](https://arxiv.org/html/2309.13322v1#S5)的 family 是 12 类（含人类）、每类验证 400、F1 37%；具体源 §4.3.2 定义 50 个模型加人类共 51，而 §5.2 把 F1 17.7% 写成基于 44 标签。未获变更人口的说明，不能自行补齐或把两个 F1 当成同一任务的提高；图按预测类支持归一，也不代表实际发文人口。仅采被动评估、不授责任认定或拒绝服务资格；Ch66 的标签空间与实际验证人口足够。
- **.13173 通过，维持仅报告。** [v1 PDF §§2–3、Table 2、§3.1](https://arxiv.org/pdf/2309.13173v1)报告同 SQuAD_Bangla 的 ChatGPT/BanglaBERT EM 为 44.85/72.63、F1 为 78.67/79.34，原文还说明 QA 需要人工介入；保持两个量尺和基线训练条件。§3.1.6 后的越界示例中，「12」是新闻分类出现的额外类别种数，不是 12 次样本或百分比；换英语的摘要不能只算语义差。Ch66 已承载解析、语言、任务语义与真实分母的分开验收，不把特定语言的人口外推。

本轮新增 15 项均已独立核；13 项现有处置通过，.13866 留一处准确性修订，.13256 留一个特定首公开条件。两项均保留已成立的证据边界，不签整日，不修改日报或 Books。

## 原十五项、Qwen 与来源停止的独立复核：Archimedes

复核者 Archimedes，非上述原批及 Qwen 作者。范围：[日报 §2–5](../../27/README.md#2-来源覆盖) 的原 15 篇、Qwen 两代执行代码、受查来源停止和具名排除。不重开已由非作者核过的 Ch28 书稿，不接后收 15 项中 PTQ 或 MDP 的作者修正，不签整日。15 篇各自读取精确 v1 并复算 DataCite 的 Submitted 和 `arxiv.content/findable` registered；均由 09-22 周五 18:00Z 截止后、09-25 周一 18:00Z 截止前提交，按[同期规则](https://raw.githubusercontent.com/arXiv/arxiv-docs/5f9f48f0258fb8d961674381e3e532062b1c6ea4/source/help/availability.md)常规最早 09-26 00:00Z，登记 02:10:18–02:36:37Z，均落北京时间 09-26。不把投稿日、登记时刻或同期具名快照写成全球首公开。BAMBOO 的 [09-23 仓库初次提交](https://api.github.com/repos/RUCAIBox/BAMBOO/commits/cead822a4f6980e3bba66651c7525bc20c403c98)只有一个标题，不能证明该日已有论文、数据或实现。

| 提交 | 独立结果与采用边界 |
| --- | --- |
| [.14322](https://arxiv.org/html/2309.14322v1) | 通过。§3.1 Figs. 2–4 区分早期 Attention logit 增长与晚期输出 logits 过负；§3.4 Figs. 11–13 区分 grad RMS 代理和实际 update RMS，AdamW 比较 `sqrt(u)` 与 epsilon。4.8B、LR 0.3 下两个 epsilon 方向不互换，不把局部对照升为默认值。维持 Ch28 整合，书稿范围沿用 §6 已有独立 POST。 |
| [.13638](https://arxiv.org/html/2309.13638v1) | 通过。§6.1 Fig. 6.1 的 ROT13 解码 GPT-4 为 0.51/0.13，GPT-2 估输出概率且 Table 8 检输入近似匹配；§6.4 重叠字符串的共线性，§7.1/7.3 的输入效应和精确匹配地板，均限制因果解释。模型概率不等训练频率，仅报告。 |
| [.14327](https://arxiv.org/pdf/2309.14327v1) | 通过。实取 v1 PDF，读 §4.1–4.2、§5.2–6 并视觉对照第 4 页 Fig. 4 的三种 mask。图文可见性与文字分别向图像/文字归一是两个约束，不据图注的示意乘法补完整 mask 实现。5 epochs/batch 128/FP16 限 7B 单图 caption/VQA 比较；70B 结果和混合数据指代反侧不支持系统 benchmark 或规模收益，仅报告。 |
| [.13633](https://arxiv.org/html/2309.13633v1) | 通过。§5/7 为 12 人两任务交叉、每条件 35 分钟；不同输出 20.42/10.08，而尝试 prompt 5.00/8.42；人为评估计数含只评部分标准，目标匹配自评不显著。探索可改 rubric，固定题和评分身份属于独立验收；实际 Ch66「Evaluation Identity 必须包含 Harness 与 Environment」已承载。 |
| [.13850](https://arxiv.org/html/2309.13850v1) | 通过。§§1–3 的排序用线性项，偏置进选中项的权重；近参数阶是确指定的 Hellinger 和指定参数度量。过指定是估计混合模型的 Voronoi 分组：选择预算至少为相关 K 个 cells 总大小的最大值，并有组对齐条件，非生产神经 MoE 容量或调度保证，仅报告。 |
| [.13782](https://arxiv.org/html/2309.13782v1) | 通过。§2.2/Thm. 4 的两视图双射与联合多项式算法，单侧难度限 proper PAC 的半空间交构造和复杂度前提；不是给任意数据新增信息或实测训练提速，仅报告。 |
| [.14320](https://arxiv.org/html/2309.14320v1) | 通过。§3 Fig. 2 的六种输入和视频锚、式 (1) 重复 speech goal 的印式限制成立。Table 2 真机 5 任务×10 trials 的 Text Goal 52→64、Speech Goal 32→50；Table 1 模拟 Speech Instructions 不做 cross-modal matching 46.8 对全量 46.0 是边界，不据均值差声称显著或安全，仅报告。 |
| [.14174](https://arxiv.org/html/2309.14174v1) | 通过。§3.1–3.4 的低维选址、稠密 KL、跨层共享支集不共享 K/V；Table 2 TCP 44.1→44.0，时态退、代词升，“5%”并非每层同一保留率。实际 Ch14「路由权重不等于独立的知识贡献」已有低维 indexer、主读取、二次打分和回退，维持已有覆盖。 |
| [.13575](https://arxiv.org/html/2309.13575v1#S4) | 准入与仅报告通过，§4 指标用词待修。Table 1 的 78.1/78.5/79.9 及 ResNet-50 77.5/76.1 对应；但 §4 的作者表头 Ensemble 是从已学权重分布抽 20 组，各自打分后取平均，不是集成预测。将「20 次随机集成口径」改为「20 次权重采样的平均 top-1（原表称 Ensemble）」。不写部署节省。 |
| [.13701](https://arxiv.org/pdf/2309.13701v1) | 通过。CogEval 504 responses 的 Figs. 3/6/7c：例数非单调，teleDetour 移除 cluster 1 有利、移除 cluster 2 有害；未隔离出「不相关性」这一唯一成因。SummEval 人标对照实在 §5 Fig. 8，可补定位。训练纠偏与独立 holdout 分开，仅报告。 |
| [.14289](https://arxiv.org/html/2309.14289v1) | 通过。§3 Eqs. (1)–(2) 的冻结 CLIP 多尺度局部向量和独立前景代理分开；Table 1 所引 B/32 与 TCL+PAMR 的 B/16 不同；对应 B/16 同方向（VOC 59.0/55.0、COCO 30.4/31.6），Table 2 去 objectness 大退。不给冻结即无成本的结论，仅报告。 |
| [.13345](https://arxiv.org/html/2309.13345v1) | 通过。§3.2 的完整 prompt 4K/16K 是组间而非逐题配对；Table 2 的 GPT-3.5-16k MeetingPred 73→57、ShowsPred 53→55；§4.2 的 CI、accuracy 与 P/R/F1 各有消费者；§4.4 给金证据亦可退。Ch22 的名义窗口、位置与有效读取已承载，不加综合榜规则。 |
| [.13414](https://arxiv.org/html/2309.13414v1#S3.SS4) | 准入及仅报告通过，§4 定理表述待收紧。Prop. 3.6/3.9 只取给定长度下的连续近似、宽度/阶数/低秩成本。Thm. 3.13 使用的 Prop. 3.11/Appendix B.6 实写连续核 `C exp(Wt) U` 并用可积性，不是只在离散式 (2) 上推导。单位根 `W=1` 反例可明确标作离散；连续边界直接用式 (4) 的 `W=0, U=C=1, D=0` 得常数核。只保严格衰减的动态（离散单位圆内、连续实部负为线性例）及相应激活条件下的受限结论，不把原稿证明当无条件保证；Ch22 现有状态/可读取/时距衰减分账足够。 |
| [.13658](https://arxiv.org/html/2309.13658v1) | 通过。正式 Thm. 1 在 realizable、shattered set 上均匀输入边际及算法不可见的统一估计条件给 `(d-n)/(4d)-o(1)`，对 `n≤d/2` 得约 1/8 的量级；约一半成功条件也不能统一保证。固定输出算法的反例说明不会推翻算法约束估计或真正独立留出，仅报告。 |
| [.13192](https://arxiv.org/html/2309.13192v1) | 通过。§§2.3/3.1–3.3 分计完整前向、张量更新和穿过下游层的反传，初始重要度与动态选取需付费。Table 5 的 OPT-2.7B/DialogSum 0.6 对 LoRA 与 0.4 质量反退的数值无误；SciTLDR 紧预算反侧比较全量基线，不笼统声称输给 LoRA。实际 Ch30 完整 step 与输入梯度分账已承载，仅报告。 |

**Qwen：通过，仍仅报告。** 逐仓查 Hub 提交时钟，三仓前版、首改、末改各自的原始 `modeling_qwen.py` 三组逐代 SHA-256 相等；两代实际均在北京时间 09-26，非权重首发。对 [前版](https://huggingface.co/Qwen/Qwen-14B-Chat/raw/b7f19ef/modeling_qwen.py)、[首改](https://huggingface.co/Qwen/Qwen-14B-Chat/raw/ce2da0f67e98e106c646f97ce0ffba28e7eb19ff/modeling_qwen.py)、[末改](https://huggingface.co/Qwen/Qwen-14B-Chat/raw/a5c7dd6d8c5175bd573f6a0bb516ab3d56b2a79e/modeling_qwen.py) 逐代读取：首改只捕获可选扩展的 ImportError，量化 K 打分和 V 聚合各检查配置和扩展，否则反量化；量化本身未被关闭，原先量化禁用 FlashAttention 的构造设定不是本改动新增。末改是独立 mask 路径：Q 已展平、K 先按 mask 解填充；训练或此时首维相等才复用 K 索引及累计偏移，并同步最大 `seqlen_q`。相等的是聚合行数，不证明逐样本布局对齐或 pad-back 正确；没有编译、运行或速度结论。Ch42/45 的运行身份和缓存消费者边界匹配，不添版本矩阵。GitHub 三个 main patch 与一个 VL patch 的北京时间和变更路径独立核过，均仅文档/图片；VL-Chat 50 条实际可见提交在本窗无命中。

**来源停止与具名排除：** 独立实取 [DataCite 窗内查询](https://api.datacite.org/dois?query=doi%3A10.48550%2Farxiv.2309.*+AND+registered%3A%5B2023-09-25T16%3A00%3A00Z+TO+2023-09-26T16%3A00%3A00Z%5D&page%5Bsize%5D=1)为 1,299；[nearby recent](https://web.archive.org/web/20230927184230id_/https://arxiv.org/list/cs/recent)实为 09-27 首 25/364，09-26 只有指向 `pastweek?skip=364&show=25` 的导航。该 exact 路径、recent 同参数、`cs/new`、`cs.CL/new`、`cs.LG/new`、export `cs/new` 的日期切片均未取到目标 200 快照；不以登记或近邻覆盖 New/Cross/Replacement。两条题名搜索计数来自作者已处理切片，本轮不称重新筛完 1,299。确版摘要复核以下排除均合理：.13315（语义通信/物理链路）、.13684（Reddit 使用体验主题分类）、.13476（健康筛查专用）、.13237（专用视频关系标注）、.13696（投资组合）。不从标题命中推基础模型系统差额。

- 独立重查 OpenAI RSS，仅有 09-25 07:00Z 两条近邻；Anthropic 的 [09-25 合作公告](https://www.anthropic.com/news/anthropic-amazon)和 [AWS 09-28 GA](https://aws.amazon.com/about-aws/whats-new/2023/09/amazon-bedrock-generally-available/)是不同机构/事件。Google 月档目标项是范围外科学应用；DeepMind 发布索引两条日期夹住目标空段，仍不等于历史全覆盖。Meta 的 200 CDX 三条复得：08-24 Code Llama 旧发布的 09-26 抓取还在 16:00Z 之后；长上下文和 Emu 作者页标 09-27；MoDem-V2 的 2024 年机构收录不重复计。未获得同期机构目录。
- Llemma 最早可见 Hub 提交 09-27 04:50:04Z，PLaMo 的 09-25 创建字段不作可见证据，[PFN 作者发布](https://www.preferred.jp/en/news/pr20230928)为 09-28；维持不采。Seed EN 论文 11/11、`has_more=false`，转北京无 09-26；同 API 技术博客分支 0，不推广历史。千帆日志可核 09-26 的创建任务 `maxSeqLen`、错误码及两插件项；仅凭该条不写截断/packing，回到同期 API 请求/响应、固定 SDK schema 或作者变更原件。DeepSeek、Kimi、Z.ai、MiniMax 具名路径的同期 exact CDX 都复得空响应，只约束这些路径；未独立重跑 Moonshot/ChatGLM2/ERNIE 的全部项目筛选。暂停项未访问。
- [.13063 DOI](https://api.datacite.org/dois/10.48550/arXiv.2309.13063) 除已列 Submitted 和 registered，另给 `v1 Updated=2023-09-26T00:00:37Z`，`Available` 只有 2023-09。[MSR 原页](https://www.microsoft.com/en-us/research/publication/using-large-language-models-to-generate-validate-and-apply-user-intent-taxonomies/)也只标月。该窗内 Updated 是线索，不是已核的公开时钟；§5 宜把「暂无证据落入本窗」收紧为「有窗内元数据线索，未能证明首次公开落入本窗」。仍不入 §3–4/Books，不移日期；同期公告、历史公开记录能解释该时钟，或具精确公开日期的 MSR 正文才重开。

本轮结果：原 15 篇准入和 Books 处置均通过，现有证据表述 13 项通过、2 项待上述小修；Qwen 差分通过，来源停止可作具名外部保留，不授无遗漏。日级剩余是读核上述两处正文与 .13063 停点的实改，确认主会话处理的 PTQ 与 MDP 边界及 §2/5/6 状态一致；终态缺口不充当已恢复。只记录独立范围，不改报告状态或自代 §6 整日签。
