# 2024-04-25 Daily：原始发现与停点

窗口：北京时间 2024-04-24。2026-12-03 12:21 起，按当日官方原件重建；只做 Daily。未用 Catchup，未扫描每周源，未访问暂停的混元和其余暂停 OpenReview 路径。

## 公告与实际筛选

- 原榜：[Wayback 捕获 20240424043254](https://web.archive.org/web/20240424043254id_/https://arxiv.org/list/cs/new)，榜头 Wed, 24 Apr 24，New/Cross/Replacement 实际 399/40/256；原件 SHA-256 `4b7521ded70711889229064b2c83a25e53008ec9e16c381c67ad3a6fdab8f3d4`。按 [公告时刻](https://info.arxiv.org/help/availability.html#announcement-schedule)美东周二 20:00 EDT 对应北京时间周三 08:00；榜头和归档捕获不作每篇的秒级首次公开证明。
- 对合同 12 个 CS 分类的标题按同义词收窄：语言/基础模型、attention/KV/长窗、蒸馏/低比特/预训练/偏好、GPU 服务/并行/编译/状态、扩散采样、多模态与世界模型、证据检索/Agent/评测；再用 `synthesis / action / generation / cache / benchmark / training / runtime / parameter` 补查不同命名。停在三组边界与这些主题；非相关领域标题、纯视觉或通用控制不按站点宽池逐篇交付。对 55 个相关或含糊的 New/Cross 条目定位完整题摘及代表性方法判据，以 arXiv ID 与作者/发行根稿去重，40 个首次事件入选。Replacement 先核 27 个相关或需纠错身份的版本字段；把 11 个精确事件的改动写入正文，余下代表性处置见下。
- 精确锚点：SnapKV [#32](https://web.archive.org/web/20240424043254id_/https://arxiv.org/list/cs/new#item32)，Align Your Steps [#36](https://web.archive.org/web/20240424043254id_/https://arxiv.org/list/cs/new#item36)，Mélange [#44](https://web.archive.org/web/20240424043254id_/https://arxiv.org/list/cs/new#item44)，OpenELM [#80](https://web.archive.org/web/20240424043254id_/https://arxiv.org/list/cs/new#item80)，FlashSpeech Cross [#408](https://web.archive.org/web/20240424043254id_/https://arxiv.org/list/cs/new#item408)，Phi-3 Replacement [#693](https://web.archive.org/web/20240424043254id_/https://arxiv.org/list/cs/new#item693)。FlashSpeech 的 [v1](https://arxiv.org/abs/2404.14700v1) 提交 04-23T02:57:46Z、[DataCite `registered`](https://api.datacite.org/dois/10.48550/arXiv.2404.14700) 为 04-24T01:42:51Z，两端按公告规则均限定到北京 04-24；不把其 CS Cross 当作第二篇。

## 日级机构与精确披露

- OpenAI [RSS](https://openai.com/news/rss.xml)按 `pubDate` 转北京时间，04-24 三条为 [GPT-4 API GA](https://openai.com/index/gpt-4-api-general-availability/)、[GPT-3.5 Turbo / Whisper](https://openai.com/index/introducing-chatgpt-and-whisper-apis/)及 [Moderna](https://openai.com/index/moderna/)。两 API 页都标 04-24 **更新**，正文的同日补注只是更名，原有可用性、迁移、模型能力不是本日披露；Moderna 是领域使用案例，无新增项目机制。限定 04-23～04-26，不把 RSS 整点当实际发布时刻。
- Anthropic 对齐列表和研究入口的当日主题无具名稿，核到原页 04-26 的 Circuits；DeepMind p8/p9 的月块、Google Research 四月目录直到 04-23 博客，与模型训练和系统检索互查；Meta p8 的 Llama 3 发布为 04-18，临近后卡 04-25；Qwen p8/p7 的 04-16/04-25 夹窗。检查止于邻接日期或回到具名原件，现行列表不证明全集。DeepSeek、Moonshot、Z.ai、ERNIE、MiniMax 查各目录及具体机制关键词，缺历史切片不视作零发布。MiMo 首代来源晚于本窗。
- Seed [2024 论文](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2024&page_token=0&count=20&order_desc=true) token 0/20/40 实返 19/18/10、声明 52；[2024 博客](https://seed.bytedance.com/api/get_article_list_v2?article_type=2&publish_year=2024&page_token=0&count=20&order_desc=true) token 0/20 实返 2/0、声明 31；末页 `has_more=false`、`next_page_token` 为空。49 个实返对象的 `ArticleMeta.PublishDate` 毫秒值转北京，本日无命中；邻近 Hyper-SD 目录日期为 04-21，不重开报告 04-24 已处理的 04-23 正文。
- OpenELM [作者机构卡](https://machinelearning.apple.com/research/openelm)只到月份；v1 提交 04-22T23:12:03Z 不等公告。原榜 New #80 与 [机构为 `arxiv.content`、findable 的 DOI](https://api.datacite.org/dois/10.48550/arXiv.2404.14619)登记 04-24T01:40:58Z 一致。作者 HF 家族卡 [1900662](https://huggingface.co/apple/OpenELM/tree/1900662240bdae4962ac1c37cd57d78af8ec031e) 和 [7d53f89](https://huggingface.co/apple/OpenELM/tree/7d53f8903df0d41c23e212e0bad341e8be6629bd) 的 Git 日期 04-23T18:24:04Z、04-24T00:56:33Z 均归本北京窗；精确可读文件含 LICENSE、生成脚本及卡片，家族卡是模型分仓入口，不是包含全部权重的单一树。卡片原有内容与 v1 共同作实现佐证，不由当前可访问断言当日各分仓权重首次公开。
- Hybrid LLM [New #79](https://web.archive.org/web/20240424043254id_/https://arxiv.org/list/cs/new#item79)及 arXiv [v1](https://arxiv.org/html/2404.14618v1)不是更早同核心正文的新机制。[微软作者目录](https://www.microsoft.com/en-us/research/publication/hybrid-llm-cost-efficient-and-quality-aware-query-routing/)标 ICLR 2024／February 2024，指向同题同作者稿；[ICLR 正式正文](https://proceedings.iclr.cc/paper_files/paper/2024/file/b47d93c99fa22ac0b377578af0a1f63a-Paper-Conference.pdf)的 §§3.1–3.3 具同样的预测质量差、估计不确定性、弱路由情形，本次不是新一条模型选择机制。授权范围仅核具名论坛 02f3mUtqnM 页面 challenge、两 API 403，没有用访问失败反推发布日期，不补造二月具体日。

## 代表性排除与证据红线

| 原始身份 | 精确判断 |
| --- | --- |
| 2404.14445 SynEval、2404.14801 DesignProbe | 前者在产品评价表格统一已有质量/效用/隐私代理，没有检验可归因的隐私保证；后者扩充平面设计任务和自动评分，未足够分离 judge 与表述因素。先保各自局部用途，不据此改核心评测。 |
| 2404.14462 三个小 decoder、2404.14546 感知动作闭环、2404.14547 LTL 规划 | 四层 decoder 的试验未把数据分布、训练量与可迁移的推理机制闭合；在线地图加 CBF 的常规导航没有基础模型机制。后者的歧义澄清、偏好存储与 LTL 翻译组合没有验证新跨层合同；不推断真机安全。 |
| 2404.14897 speculative survey、2404.14963 DUP | 分类和综述不是新增机制；分步解析题意的结果不足以分离提示构造与同预算基线，不从 GSM8K 分数签发通用推理或修改判断。 |
| 2404.15121 CAMDM、2404.15275 ID-Animator | CAMDM 的条件与样式控制是特定动画运动生成，§4 的动画轨迹和交互时延不验证世界状态或物理闭环；已读边界，但不把任务内样式改进算通用生成原语。ID-Animator v1 §4 主要为定性比较，不足以把特定肖像合成的 adapter 与身份／动作隔离建立可验证的设计边界。Parts2Whole 有部件条件分离和 mask 对照，不与两者按题目重复。 |
| 2404.15153 Expert Router、2404.15182 FLoRA | 语义分类、后端模型组合和并发结果不足以分离 routing 与模型/资源选择；第二项测试联邦下的 LoRA 与全量微调，但不建立新的聚合机制或隐私保证。 |
| 2404.14461、2404.14795、2404.15081，Replacement 2309.00236 | 本窗榜内明确风险信号，只保留身份、分类及“常规评价不能代表部署时风险”这一防御性边界。其主要增量是攻击或绕过方法，本日报不复现、不转录技巧、触发条件、可执行配置、敏感数据或行为样例；不将排除推成部署安全。WMDP、Aurora-M 和 JailbreakBench 另有可独立阅读的防御评估增量，按精确版本在正文中隔离。 |
| 2404.00704v2 Sponge、2404.13846v2 FDPO、2404.13903v2 Sub-path、2404.13940v2 User-Centric、2404.14367v2 On-Policy | 相邻 HTML 版本比较核心正文段、标题与表图；前四所见核心文字与证据标识无差，最后一项相关工作更新。命中 Replacement 不自动构成新机制。 |
| 2404.11912v2 TriForce、2404.10464v2 DESTEIN、2310.09499v4 mixed sparsity、2312.02238v3 X-Adapter | 对照本窗精确版本：TriForce 文字、说明及图注变化，核四个表的数值无新增，没有改变全 KV target 最终验收或原证据权限；DESTEIN 两段文字调整，未得新的对照表或可支持的安全边界；另两稿以文字和图注／出版说明更新为主，不当重要修订。 |
| 2312.16682v2 Pairwise Cringe、2402.09812v2 DreamMatcher、2402.16358v2 数据处理框架 | 关键 loss / 匹配路径 / 数据 processing 流程不变；旧论文介绍、图例与 demo 文本更新不改系统选择。 |
| 2402.03923v2 Return-Aligned Decision Transformer、2311.12631v3 GPT4Motion、2311.15841v4 行为定制 | 局部基准与叙述的变化不是本项目的模型平台/训练推理机制或新闭环；不从固定模拟任务或特定动画合成估计开放部署。 |
| Phi-3 v2、WMDP v3、JailbreakBench v2 | 精确 replacement 与邻接稿核对。Phi-3 v2 提交 04-23T14:49:38Z（不等公告），以原榜落到本日。WMDP v4 提交 04-24T18:23:01Z 为不同批，不读成这次 v3；JailbreakBench 最新摘要称后期评审更新，不能代替这次 v2 实际内容。 |

复核补检 `2404.14723v1` 与 `2404.15255v1` 都在本窗原榜 New；后者[作者公开稿](https://www.lesswrong.com/posts/FhryNAFknqKAdDcYy/how-to-use-and-interpret-activation-patching)的原始 `postedAt` 为 `2024-04-24T08:35:00.857Z`，同一北京时间日期，不将 2023 年内部流转代作首公开。DPO 对照补的是训练起点与评价交互，不是方法排行榜；激活干预补的是干预方向导致的证据权限，不同于另一家族 `2309.16042`。

其余重要修订的依据保留在日报 §4；这一抽检记录不表示整栏 256 行全部完成题摘审阅。§5 保留机构历史档和权重事件日期的独立恢复条件。
