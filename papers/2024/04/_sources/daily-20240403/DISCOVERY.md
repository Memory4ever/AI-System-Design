# 2024-04-03 历史 Daily：发现与筛选依据

报告日 2024-04-03，仅处理 2024-04-02 北京时间自然日；执行于 2026-12-03 10:10 +08:00 起。Daily 与实际具名触发分开，不扫 Weekly 源，不用 Catchup。腾讯混元、OpenReview 暂停对象和不可分等价材料未访问。AI for Science 按 ROADMAP 暂缓。

## 当日原榜与主题筛选

- [arXiv 全 CS 官方公开公告的历史捕获](https://web.archive.org/web/20240402065359id_/https://arxiv.org/list/cs/new)；显示 `New submissions / Cross-lists / Replacements for Tue, 2 Apr 24`，分组数 681 / 67 / 546，HTML SHA-256 `602eb72f40486147944363937e54e8e0a9b53e5a2ed21cbb49f0d0a75b4eb84e`，至 [#item1294](https://web.archive.org/web/20240402065359id_/https://arxiv.org/list/cs/new#item1294)（2403.20297）。UTC 捕获键非发布时间。此日历史真实公告不是按摘要页提交日期构造；按[日程](https://info.arxiv.org/help/availability.html)纽约夏令时晚间公告对应北京时间此日，且原捕获当日已含精确 New/Cross-list/Replace 行。
- 先按下列主题检索页内题名、分类和相关近义表达，再按类别有界补览题名。对可能入选者与语义不清命中取公告完整题摘，对具名条目打开对应版本；对安全与暂缓范围不提取攻击、毒害或生物双用方法。按 arXiv ID 合并跨类别，再按正文家族对作者正式发表、原项目或同日报候选去重。不是逐项审查全榜。

| 主题入口 | 实际查询线索和停止边界 |
| --- | --- |
| cs.CL / cs.LG / cs.AI | `language model`、`foundation model`、`LLM`、`Transformer`、`in-context`、`calibration`、`knowledge editing`、`reward`、`alignment`、`continual`、`LoRA`、`data`；补同预算、语音 token 化、源标识与未来表示；只读涉及模型形成、评价或决策的条目 |
| cs.DC / cs.AR / cs.PL / cs.OS / cs.PF | `GPU kernel`、`throughput`、`quantization`、`speculative`、`Flash`、`inference`、`distributed`、`KV`、`cache`；补树/稀疏、all-to-all、重物化与按硬件拆分的工作点；不扩一般 OS 与分布式应用 |
| cs.CV / cs.RO / eess.AS 具名 cross | `vision-language`、`diffusion`、`video`、`world model`、`motion`、`multimodal`、`VLA`、`speech LM`；补视觉输入保义、长视频读取、动作表示与感知解耦；无科学应用扩池 |
| cs.IR / cs.MA / cs.AI / cs.SE、cs.CR 具名补检 | `retrieval-augmented`、`rerank`、`collaboration`、`agent`、`planning`、`generation`、`evaluation`；SE/CR 限检测、定位、软件系统的防御性评估，攻破类不取操作 |

拟入选的 exact 版本、评分、原件和处置见 [日报 §3–4](../../03/README.md#3-候选与判断)。入选不是终局证据，首批准入含潜在漏收的反例（事实解码后编辑失败、同预算验证器失效、长文 false-negative）。

## 代表性排除、归属和重要修订

| 身份 | 处置理由 |
| --- | --- |
| 2404.00225 / 2404.00227 / 2404.00282 / 2404.01077 / 2404.01230 | 异构对比学习、IaC、LLM+RL、prompting、策略推理的综述；题摘的价值是汇总/趋势，没有可单立的本窗设计对照。IaC 综述也不因 Claude/GPT 字样进入执行机制。 |
| 2404.00122 / 2404.00376 / 2404.00578 / 2404.01013 / 2404.01165 / 2404.01260 | 医疗图像、医学教材、地球观测或生态科学应用暂停；不将应用预测或领域数据移去通常的预训练、评价 owner。 |
| 2404.00026 / 2404.00027 / 2404.00207 / 2404.00573 | 所读题名与题摘的写作体验、互动因果 estimand 和陪伴对话调查不足以证明基础模型的代理记忆正确性、状态归因或共享执行合约。00573 有动态回忆/整合的原型，但没有稳定长期身份与恢复、无同组件预算的错误追溯，不把拟人“理解”当状态 correctness；同榜 00246 有受控共享状态和依赖反例所以留。 |
| 2404.00188 / 2404.00457 / 2404.00943 / 2404.01023 | DataAgent 的问数能力、MetaIE 信息抽取、Evalverse 聚合已有接口、初步多 Agent judge 对比；未从这些应用/组件接线得到稳定 schema、执行和可靠性决策。与 FABLES 同任务同分母下的检验反例不同。 |
| 2404.00236 / 2404.00245 / 2404.00702 / 2404.00903 / 2404.01014 | 推荐、推荐知识、推荐服务或视频异常检测的领域应用，不将提高业务指标等同框架能力。 |
| 2404.00279 / 2404.00288 / 2404.01089 / 2404.01154 / 2404.01294 | 图像复原、试衣和人体条件生成偏应用；01154 对 embedding 的干预确读 §§3–5，支持编辑/可视样本中部分语义方向，比较主要是定性外观并无独立语义维度可信度、一般 denoise 或消费接口的对照。本窗保 00234 的成本/时序明确差异与 01284 的跨任务共享动作表示作为反侧。 |
| 2404.00399 / 2404.00699 / 2404.00929 / 2404.01157 | Aurora-M 是 StarCoderPlus 的多语继续训练报告，并非可独立归因的通用防遗忘控制，不採安全操作；污染与多语综述的规模、训练碳足迹讨论不替代可比的证据实验。 |
| 2404.00056 / 2404.00461 / 2404.00486 / 2404.00495 / 2404.01099 / 2404.01295；替换 2310.00322 / 2310.07676 / 2311.17516 | 不整理攻击编码、模型绕过、生成、放松护栏、毒化或利用工作流。00486 的中毒上下文主题只记录“防御对外部证据的信任不能由可接受率推断”，现有独立验收不从攻击配方派生；其余未取得可分离且支持本次新增长期机制的安全证据。对照本日留 Anthropic 的无操作防御评估反例及 00287/01101 的防御检测边界。 |
| 2404.00914 / 2404.00934 | 前者的单一 tuning 策略/选择主要给具名数据指标，§3–4 不提供稳定跨域机制；后者的同骨干参考 reward 消融与不同样本人群须分开，准入。 |
| 2404.01226 Stable Code Technical Report | [01-16 基础模型](https://stability.ai/news-updates/stable-code-2024-llm-code-completion-release)已发；[03-25 Instruct](https://stability.ai/news-updates/introducing-stable-code-instruct-3b)原页 UTC `2024-03-25T19:07:00+0000` 并链[厂商全文](https://stability.ai/s/Stable_Code_TechReport_release.pdf)，和 [03-25 CDN 原资产](https://static1.squarespace.com/static/6213c340453c3f502425776e/t/6601c5713150412edcd56f8e/1711392114564/Stable_Code_TechReport_release.pdf) 实取字节同 SHA-256 `8a71dca269328fb82036ca984410afb8004770a3da2715cd8ab332cece9d2c9f`。低精度工件/端侧结果不能仅凭后来同名 arXiv New 重新归档。 |
| 2404.00228 InfLoRA | [代码首个公开仓可见 README commit](https://github.com/liangyanshuo/InfLoRA/commit/884b5247328842fda3f063bf9c068d087ad9c9a8) 日期早于 arXiv；代码/commit 创建不证明完整论文早已公开，同作者 CVPR 会议稿是较晚正式发表。保原榜 New 的论文事件。 |
| 2404.00242 DeFT | [arXiv 首版](https://arxiv.org/html/2404.00242v1)有本日 New 行；[作者仓](https://github.com/LINs-lab/DeFT)的 2024-03 接收触发先查 [HqfLHoX8bR](https://openreview.net/forum?id=HqfLHoX8bR)，现 forum/API challenge 后定点从 CDX 找到 [07-21 原 forum](https://web.archive.org/web/20240721211444id_/https://openreview.net/forum?id=HqfLHoX8bR)与 [12-08 原 forum](https://web.archive.org/web/20241208001543id_/https://openreview.net/forum?id=HqfLHoX8bR)；两份同标题、同家族原件均载 `Published: 05 Mar 2024`、`pdate=1709631032663`，换北京时间 03-05 17:30:32.663，另有创建、修改时间，不以任一代作公开日。arXiv v1 的共享树 attention 主线与 workshop 家族相同，不重计；05-31 已审 v2 不挪。 |

### 修订定点

- 保留新增证据：2206.09557 v4 多卡 AWQ 与较多模型工作点；2310.03294 v2 少/不规则头、RSA/Ring；2311.07772 v4 trained/untrained sanity check；2311.08968 v2 按关系的 SVM 对照；2311.09476 v2 AIS 与真实系统排序；2402.10038 v2 同数对照；2403.07378 v3 校准域/制备；2403.13802 v2 位置/路径消融；2403.15388 v3 空间保留的反侧；2403.15638 v2 隐私邻接/放大；2403.19135 v2 替代模型消融；2403.19647 v2 近似干预、人评与附录。均按 exact 版本，不重新计首次贡献。
- 有界对读后不重收：2305.09781 v3→4 加 artifact 与重排，目标 token 树验证与既存评价未变，未运行 artifact；2308.01263 v2→3 安全评估只核标签制度、阈值意义和分母，主体双向分类结果无共同新机制；2309.14592 v1→2 重排精度表，宏观 FP8 对照与量化流程已在 v1；2310.08461 v1→2 的主图、on-policy/距离、exact–lossy 限制在早版已有，只按可证新增的切片判断；2311.01017 v3→4 方法段标记变化、近窗主要实验不变，旧附录条目取消不按增证；2312.06742 v1→2 主要补横比表，projector 局部消融仍是原方法；2402.00976 v1→2、2403.15796 v1→2 的正文/关键表提取相同；2403.18647 v1→2 核心实验未见差额；2403.19928 v1→2 的权重采样/特征展开重排，关键方法与表的对照并非独立新增结果。未把全 546 个 Replacement 当待逐项结案的材料。

## 机构范围、按需线索和停止点

机构历史目录和公告原件按本窗邻界查找，另用 `site:官方域 2024-04-02 模型／论文／推理`、`"April 2, 2024" research model` 限日补检，仅取有作者和真实日期的原件；搜索排序不算覆盖。各源结果及缺口见日报 §2/5。

- OpenAI 官方 RSS 的 03-29/04-01/04-02/04-04 可见条目与 [Harvey](https://openai.com/index/harvey)，后者是定制行业案例，不采通用机制，下一批 fine-tuning API 在 04-04。Anthropic 作者发布页同时见 `article:published_time` 和 `datePublished` 为 `2024-04-02T00:00:00.000Z`，使用原站声明的公开日，不声称恰在 00:00 实际上架；作者同日当地时间推广在北京时间次日，不移动论文日期。只检查防御观察、缓解边界及日期。
- [Google Research 四月归档](https://research.google/blog/2024/04/) 和 [DeepMind Blog 第 9 页](https://deepmind.google/blog/?page=9) 跨月初；作者单位资料对到 2404.01041，非另一个发布日。[Meta Blog p8](https://ai.meta.com/blog/?page=8)近窗从 March 技术与 Llama 域应用到 04-18；医疗材料暂停。[Qwen Blog p8](https://qwenlm.github.io/blog/page/8/)前见 Qwen1.5-MoE，后有 Qwen1.5-32B 与 CodeQwen1.5。
- DeepSeek 模型目录、DeepSeek-VL 与 DeepSeek-V2 可见边界，区分研究论文/使用其 checkpoint 的他方工作；限日命中政策文不是本日新模型附证。Z.ai 首查 Research，旧版本源目录与 release notes 可见时间边界；THUDM 作者行核 2404.00934 同一家族。
- Moonshot/Kimi Blog 早期可见下界 2024-05-29，具名项目或回顾未恢复本日正文；ERNIE 中文 Blog 主要覆盖新版、GitHub 技术代际不能代替旧站；MiniMax 中英文目录和代码公开件可见切片晚于目标，限日命中未恢复可认作者原件。它们不计“当天零结果”。
- Seed API 的 `publish_year=2024`, `count=20`, `order_desc=true` 可见条目按 `PublishDate` 重筛；[论文页 0](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2024&page_token=0&count=20&order_desc=true) 19、[20](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2024&page_token=20&count=20&order_desc=true) 18、[40](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2024&page_token=40&count=20&order_desc=true) 10、第三页 `has_more=false`；[博客页 0](https://seed.bytedance.com/api/get_article_list_v2?article_type=2&publish_year=2024&page_token=0&count=20&order_desc=true) 2、[20](https://seed.bytedance.com/api/get_article_list_v2?article_type=2&publish_year=2024&page_token=20&count=20&order_desc=true) 0、`has_more=false`。合计 47/52 与 2/31 是可见返回数 vs 后台总数，不推全覆盖；补检官方域/组织和 arXiv 切片，未恢复缺行日期。
- MiMo 按财报原件起点晚于本窗。TensorRT-LLM 是三月近邻引发的精确 tag 定点：`v0.9.0` [GitHub API](https://api.github.com/repos/NVIDIA/TensorRT-LLM/releases/tags/v0.9.0) `published_at=2024-04-16T04:38:00Z`（不是 created_at），[PyPI](https://pypi.org/project/tensorrt-llm/0.9.0/) 的上传亦在 04-11；没有把底层 TensorRT EA 或该版本计入本日。OpenReview 只核具名 DeFT 的日期线索，不扫 workshop/会议全文；用户暂停对象不恢复。其他按需未识别本日触发。
