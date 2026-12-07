# 2024-08-27 Daily：发现停点

仅北京时间 2024-08-26。以下保留原始入口、筛选和版本处置；冻结候选和可采用证据集中于[日报](../../27/README.md)，不是独立验收。

- [官方 cs.AI 日榜回放](https://web.archive.org/web/20240826131631id_/http://arxiv.org/list/cs.AI/new)是 Monday 08-26，34 New / 84 Cross / 52 Replacement，`WWNIE6ESGYKWVGGDXXZCCRD4ARNNZPDE`；本地 `/private/tmp/asd-julaug24.Wfv7wY/20240826-AI.alt.html`。其余分类及完整 CS 非从该分榜补零；见[恢复记录](../ARXIV_ARCHIVE_RECOVERY.md)。分榜先按当前合同主题与相关题名检查，不扩大为全题摘队列。
- [定日 CDX 查询样例](https://web.archive.org/cdx/search/cdx?url=arxiv.org%2Flist%2Fcs.LG%2Fnew&from=20240825160000&to=20240826155959&filter=statuscode%3A200&fl=timestamp%2Coriginal%2Cdigest&output=json)：按同一 UTC 区间 `20240825160000–20240826155959` 与 `statuscode:200` 查另外 11 个当前分类各 `/new`，实际均返回空数组。可定位的 `cs.AI` 正控已重放原件；空 CDX 只说明所查入口没有返回匹配抓档，不是当天零论文。具名缺口的 `cs/recent`、`cs.LG/recent`、`cs.CL/recent`、`cs.DC/recent` 查询遇 TLS 失败，尚未当作已按历史全表枚举。
- [DataCite 官方登记 API](https://api.datacite.org/dois)用 `client-id=arxiv.content`、`page[size]=100`、`registered:[2024-08-25T16:00:00.000Z TO 2024-08-26T15:59:59.999Z]`。核心 `cs.CL/LG/DC/AI` 配题名 `language model / transformer / foundation model / mixture of experts / LLM / speculative decoding / KV cache` 或摘要 `LLM inference / distributed training / model serving / KV cache / language model evaluation`；其它 `cs.CV/RO/AR/PL/OS/PF/IR/MA` 配题名 `vision-language model / world model / language model / transformer / LLM / diffusion transformer / video generation`，或摘要 `language model inference / distributed training / foundation model / LLM agents / GPU kernel / retrieval-augmented generation`。以 `subjects.subject:(英文分类 OR …) AND (titles.title:(… OR …) OR descriptions.description:(… OR …))` 收窄；实得 16 和 7，均单页，12616 及 13201 重复，合计 21 个目录身份（不是全部公告）。缓存 `20240826-DC{0,1}.json`。
- [NanoFlow 精确 DOI](https://api.datacite.org/dois/10.48550/arXiv.2408.12757) `arxiv.content/findable`，Submitted v1 `2024-08-22T23:00:40Z`（纽约周四截止后，最早周日 20 EDT），registered `2024-08-26T01:30:59Z`；[MME-RealWorld](https://api.datacite.org/dois/10.48550/arXiv.2408.13257) v1 `2024-08-23T17:59:51Z`、registered `2024-08-26T01:42:56Z`。按时代公告/发号规则两例下界为 `2024-08-26T00:00:00Z`，与 respective 上界同北京 08-26，仍需查更早作者原件、角色、正文版本及撤回，不把 DOI 时间直接改称精确首发。12857 另在本日 AI Cross，metadata 也只作日期核对。其余可用相同方法定点判断 v1，绝不由 `Updated` 判实质修订。
- 具名初步线索：12757 NanoFlow 调度/KV 与异构算子重叠、12857 子空间持续在线更新及状态成本、12902 frozen LM 的中间模态接口、13006 judge 指标/模板、13257 高分辨率输入与评估盲区、13256 compositional diffusion、13233 长序梯度近似、12763 模态依赖盲测、12799 数据选择的可比性、13040 speech prompting。属于外部数据权限/隐私的只评估可分割的防御边界，不提供收集用户数据、绕过隔离或攻击方法。医疗、材料、科学任务与操作性攻击在范围外；暂停混元及不可分割内容和指定 OpenReview/替代不扫。
- [OpenAI RSS](https://openai.com/news/rss.xml)在 08-26 有[微调 webinar](https://openai.com/business/fine-tuning-gpt-4o-webinar/)（08:00+08）和 [ASU 部署案例](https://openai.com/index/asu/)（12:00+08）。前者厂商实录日期不同于 RSS 时间证据的含义；可见说明未给出新的训练机制或发版合同，不重记 08-20 微调开放。后者是应用部署经验而非新训练或推理机制。未用 2026 开发文档倒填。
- [Anthropic 解释性目录](https://www.anthropic.com/research/team/interpretability)的 `Circuits Updates – August` 实为 07-31，下一篇为 09-06；[历史 API 日志](https://platform.claude.com/docs/en/release-notes/overview)的可见相邻界为 08-22 SDK 与 09-04 停用公告；当日 Research 历史截面仍缺，不能以定点零命中代替。核 [Google 月档](https://research.google/blog/2024/08/)至 08-22，[DeepMind 论文](https://deepmind.google/research/publications/page/4/)相关旧页的该月可见边界及官方域 08-26 主题线索；缺出版日截面。[Meta FAIR 第 13 页](https://ai.meta.com/results/?content_types%5B0%5D=publication&page=13)有 Tango 2（08-23）/Transfusion（09-05）的目录边界，已知 08-29 Llama 公告是采用情况而非本窗架构变更。KDD 的当日会期本身不是每篇论文首日，只考虑具名新评价或正式发布的真实增量，不触发全会议。
- [Qwen 官方 feed](https://qwenlm.github.io/blog/index.xml)相邻是具 +08 日期的 08-09 Audio、08-29 Qwen2-VL；[DeepSeek 官方日志](https://api-docs.deepseek.com/updates/)08-02 Context Cache 至 09-05 V2.5；[Kimi 历史日志](https://platform.kimi.com/blog/posts/changelog)07-31 至 08-28。限可见作者发布；不把相邻日期搬入。
- [Seed 2024 论文目录接口](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2024&count=20&page_token=0&order_desc=true)中英均核 0/20/40，英语实际 19+18+10=47、返回总计 52，中文三个回包没有条目；按回包原 `PublishDate` 换 BJT 未见 08-26。英文博客 0/20 实 2/0 对总计 31；中文博客 0/20/40 实 2/0/0 对总计 43。捕获结尾不证明全量，待取目标日官方目录原件或可解释差额的分页。智谱 [Research](https://www.zhipuai.cn/zh/research)旧日未恢复，作者 [CogVideo](https://github.com/zai-org/CogVideo) 08-06 的 2B 和 08-27 的 5B 不在当窗。MiniMax [Video-01](https://www.minimax.io/news/Video-01)公告是 08-31，不能替代此前研究日档。

## 8 月 26 日原件核验

作者检查始于 `2026-12-03T05:25:54+08:00`。按模型架构/优化、GPU 执行、评价偏差和多模态生成浏览已得原榜；不把 `34+84+52` 或 21 个去重登记定义为候选。已恢复的 `cs.AI` 原件分开看 New、Cross 与 Replacement，并对具名变化定位精确版本。对其余 11 分类的空 CDX 与 `/recent` 失败以真实覆盖限制处理；不再泛扫归档。日期组合使用当年 arXiv 纽约公告日程（[历史规则](https://github.com/arXiv/arxiv-docs/blob/46793211923f3e84140efe04524a250a93b2577b/source/help/availability.md)）与 [DataCite 登记语义](https://support.datacite.org/docs/what-is-the-difference-between-the-created-and-registered-date-in-the-datacite-rest-api)。`python3 -B scripts/arxiv_publication_date.py <单 DOI record> --arxiv-id <ID>` 复算如下；不把上下界说成精确公开时刻。

| 身份 | 本日日期及版本锚 |
| --- | --- |
| 2408.12757 v1 | v1 Submitted `2024-08-22T23:00:40Z`、[registered](https://api.datacite.org/dois/10.48550/arXiv.2408.12757) `2024-08-26T01:30:59Z`，`arxiv.content/findable`；纽约周四截止后，最早日 `2024-08-26T00:00:00Z`，整个区间为 BJT 8/26。GitHub 现站可见不代替历史 revision，未确认较早正文。 |
| 2408.13006 v1 | Submitted `2024-08-23T11:49:01Z`，[registered](https://api.datacite.org/dois/10.48550/arXiv.2408.13006) `2024-08-26T01:36:55Z`，同发号下界与 BJT 日期；审 exact v1，不用缩短的后版。 |
| 2408.13257 / 13239 v1 | Submitted 分别 `2024-08-23T17:59:51Z` / `2024-08-23T17:26:06Z`；[MME DOI](https://api.datacite.org/dois/10.48550/arXiv.2408.13257)、[CustomCrafter DOI](https://api.datacite.org/dois/10.48550/arXiv.2408.13239)登记上界分别 8/26 `01:42:56Z` / `01:42:30Z`，同最早 `00:00:00Z`。MME 仅用可分离的协议和评价，不引暂停对象或横跨其结果。 |
| 2408.12857 / 12902 / 12763 / 13256 / 13233 / 12799 / 12742 / 12734 / 12637 v1 | 当日官方 New/Cross；核对原题与 v1，文章中的后续收录/版本不改变当窗原件。12637 先前模型问题 `#1` 8/08、Docmatix 样本问题 `#4` 7/30；官方 Cross 是本日新技术正文进入 arXiv 的证据，不把 HF 8/26 索引动作当成论文首次公开依据，也不重采旧权重或数据工件。 |
| 2404.07917 v2 / 2407.19094 v2 / 2402.14874 v2 / 2407.13833 v2 | 均由 cs.AI Replacement 与各 arXiv 版本史结合得到，前版只是增量对照。DesignQA 增加 GuaranteedRAG，Wonderful Team 补真实桌面实验对照与流程约束，DCD 补弱模型消融，Phi 扩展多语言聚合防御评估；不计作新家族的首次事件。 |

## 排除与定点修订

| 身份 | 具体理由或检查范围 |
| --- | --- |
| 2408.12638 / 12832 / 13031 / 13243 | 车辆故障预测、轨迹外推、局部识别、常规多视角跟踪是专域模型使用，非 VLA 表示、生成或运行机制。 |
| 2408.12779 / 12834 / 13201 / 12981 | 电商用例汇总；实体识别上组合 LoRA/对比训练；音频分类上的 external attention 与视频检索模块组合，未支持通用设计改变。 |
| 2408.12695 / 13184 / 13010 | 传统约束求解器用 learned multiplier，精确可行性是内层原求解器保证，不是 LLM 系统证据；迷宫将既有 Q-learning 与文字路径组合，没有改变环境权限或执行接口；Web 联邦学习集成客户端与 LLM 配方，未建立新的 FL 正确性或执行边界。 |
| 2408.12748 | 小模型判别加 LLM 解释，补读核心对照只支持特定输出的一致性/速度折中，没有独立解释正确性或跨域错误门限的新验收。 |
| 2408.12692 / 12942 | 提示期或配置上的模型偏差改善，前者的词条件操作不证明公平性源于单一机制，后者从模型推断的偏差标签不足以辨识因果；未提出当前章节保证应被更改的证据。 |
| 2408.12777 / 12957 | 一项对给定桌面状态扰动重新定义观察边界，未从单场景建立学习到的世界状态或跨任务安全验证；后者为现有分割框架综述。 |
| 2408.12787 / 13247 及操作性风险条目 | 不打开、传播或使用攻击／自动提取操作；所见防御性摘要没有与这些流程可安全分离的本项目新结论。暂停对象与不可分割内容不采用。 |
| 2408.13040 | 作者[正式稿项目](https://kwchang.org/SpeechPrompt/speech-prompt-journal.html)和 [IEEE DOI 登记](https://api.crossref.org/works/10.1109/TASLP.2024.3436618)匹配同题同作者；登记于 8/02，有早期正式刊载信号，但未把 DOI 创建时刻写成公开时间。语音单元提示机制已见[2022 作者稿](https://arxiv.org/abs/2203.16773)，本次 arXiv Cross 不得凭摘要重记最早机制；无需追寻不影响处置的精确早期时间。 |
| 2408.11824 v2 | [版本记录](https://arxiv.org/abs/2408.11824)标注当日 v2 withdrawn，仅核状态，不打开其正文；v3/v4 有内容不改当日状态。 |
| 2406.06571 v5 / 2407.09105 v5 / 2408.11609 v2 / 2404.00276 v4 | 原榜显眼的模型架构、packed training 或推理候选。SUBLLM 比 v4 同正文主要机制与所有关键表；Packing 比 v4 的主要实验表没有新数值，章节/图注澄清而非新 kernel 语义；Xinyu 与 Instruction-Driven Game Engines 前后核心文本/表未出现新机制。 |
| 2407.08164 v2 / 2408.05284 v2 / 2406.00380 v2 | 定点查主要论证、对照与安全修订信号：机器人协作实验表未变；Bayesian oracle 数处措辞与安全论证的前后关键条件未变；HonestLLM 主要实验表不变。没有把同题或字数相近当唯一依据。 |
| 2310.07637 v4 / 2404.10981 v2 | OpsEval 增加局部 IT 运维模型、语言和任务展示，未把额外排行榜升级成可迁移的控制机制；RAG Survey 增补分类与覆盖，无独立新对照。 |

## 实际触发及档案终点

- [Fair-Speech 作者原稿](https://arxiv.org/html/2408.12734v1)的 Meta AI 归属可由[后续出版者署名](https://www.isca-archive.org/interspeech_2024/veliche24_interspeech.html)核对；不重收会刊。文心 [原始日志](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj#2024年8月)8/26 的 SDK 只新增对已有关联服务的客户端入口；没有把 8/22 和 8/29 的模型训练改动搬进来。MiMo 的[独立官方项目](https://github.com/XiaomiMiMo/MiMo)当时未出现。
- [KDD 当日良性工作坊议程](https://kil-workshop.github.io/)只用以确定实际窗和是否有具名发表批次，未用工作坊日期替论文数据。NVIDIA AI Workbench [原文](https://developer.nvidia.com/blog/nvidia-ai-workbench-simplifies-using-gpus-on-windows/)是工具集成和官方样板，不把 RAG 样板关卡当新研究。没有对周源、按需会议全表或正式发表目录进行无触发扩扫。
- 本轮不另开平行账本。仍需外部官方文档或历史原件的范围见日报 §5；它们不支持候选、Books 或无遗漏的正面宣称。
