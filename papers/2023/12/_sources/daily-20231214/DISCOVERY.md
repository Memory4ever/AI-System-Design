# 2023-12-14 Daily：首批准入交接

北京时间来源窗 2023-12-13；UTC [2023-12-12T16:00:00Z, 2023-12-13T16:00:00Z)。2026-12-09 22:24 +08:00 检查，无 Catchup、未查暂停来源。

- [当日 CDX](https://web.archive.org/cdx/search/cdx?url=arxiv.org%2Flist%2Fcs%2Fnew&matchType=exact&from=20231213&to=20231213&filter=statuscode:200&output=json)，[早段 05:02:44Z](https://web.archive.org/web/20231213050244id_/https://arxiv.org/list/cs/new)、[06:13:06Z](https://web.archive.org/web/20231213061306id_/https://arxiv.org/list/cs/new)、[右界前 15:55:56Z](https://web.archive.org/web/20231213155556id_/https://arxiv.org/list/cs/new)均实际 200，分别 1,295,599 / 1,295,537 / 1,295,606 B；SHA-256 分别 `40bbc1d64eea29cf69b13966ba4dabc1cf46c0fd4d34e2b8a57b3de4c07301eb`、`442734e6c4edfeea9e84dfd4502a4560a23b9f77f9d60fdfb98be968f0d0e180`、`a72f5b7c5836f96d1ee7b7eb814fbf350f4179017d96f187f22403bc568af141`。三份实际栏目/顺序、ID、题名、分类及摘要逐条一致，三栏 Wed, 13 Dec 23，384/31/229。只用日榜作 12 CS 分类的项目主题切片，不把 644 栏目位当需逐篇清理的队列。
- 以 SGLang 检验日期：唯一 v1 提交 `2023-12-12T09:34:27Z`；按[同期表](https://raw.githubusercontent.com/arXiv/arxiv-docs/5f9f48f0258fb8d961674381e3e532062b1c6ea4/source/help/availability.md)，最早界 `2023-12-13T01:00Z`；同 [DOI](https://api.datacite.org/dois/10.48550/arxiv.2312.07104) `arxiv.content`、`findable`、registered `2023-12-13T02:32:39.000Z`，区间全在同一 BJT 12-13，且实际 N198 新榜直接佐证。登记不是公布时分秒。

| 读过的首批精确题摘 / 作者正文 | 拟准入与重点 |
| --- | --- |
| N34 [Counterfactual World Modeling](https://arxiv.org/abs/2312.06721v1) | 拟 2+2+3=7，Ch25；被动视频的遮罩式预测不必把外观/动态融合成不可控表征，定点核时序遮罩及 patch 操作能控制什么。不是外部动作或真实环境干预的泛化证明。 |
| N35 [EgoPlan-Bench](https://arxiv.org/abs/2312.06722v1) | 拟 2+2+2=6，Ch26；任务进展和第一视角现场输入为计划评价加约束，不把静态答题当具身策略。复核负面证据的评估协议、标注与模拟器值，不能把离线动作选择当真实执行。 |
| N51 [Honeybee](https://arxiv.org/abs/2312.06742v1) | 拟 2+2+2=6，Ch23；visual projector 同时负责视觉 token 压缩与局部信息保留，需核 projector 独立对照而非把全部 instruction tuning 收益归给它。 |
| N132 [Hallucination Augmented Contrastive Learning](https://arxiv.org/abs/2312.06968v1) | 拟 2+2+2=6，Ch23；将臆造文本作为显式难负例送入跨模态对比，区别 token 表征可分与最终语言输出是否更忠实，核干预设置和 evaluator。 |
| N161 [HyperRouter](https://arxiv.org/abs/2312.07035v1) | 拟 2+1+2=5，Ch21；固定随机路由可缓和退化而可能选错，固定 hypernetwork 与可训练 embedding 提供可调而受约束的中间方案。核专家分工和训练/推理成本，不把参数可训练比例当执行成本。 |
| N198 [SGLang v1](https://arxiv.org/abs/2312.07104v1) | 拟 3+3+3=9，Ch51；应用程序把生成分支和共前缀显式暴露给运行时，RadixAttention 使 prefix KV 可跨调用自动复用；核原稿 interpreter/compiler/runtime 的分工和对照。原榜题名与后版不同，不能把 v2 的实验结果或 compressed FSM 的具体表述先归给 v1。 |
| N327 [On Diverse Preferences](https://arxiv.org/abs/2312.07401v1) | 拟 2+2+2=6，Ch31；简单混合人类偏好数据可能反而使奖励失校准，以多源目标调权测试共享部分。核 Pythia-1.4B、五份偏好数据和校准口径，不推成受众价值共识。 |
| N353 [MP5](https://arxiv.org/abs/2312.07472v1) | 拟 2+2+2=6，Ch26；保留不能被目标条件一次解释的环境状态，把主动感知输入当前计划执行与修正；核有/无反馈和不同任务成功条件，不把模块清单或 Minecraft 对照外推真实控制。 |
| N377 [VILA](https://arxiv.org/abs/2312.07533v1) | 拟 3+2+3=8，Ch28；控制视觉语言预训练的冻结、交错样本、指令时重配纯文本三个变量，反驳图文 pair 或只加视觉适配就得到同样 ICL 的假设；核具体对照，不把多图理解效果通用于所有训练语料。 |
| N380 [FreeInit](https://arxiv.org/abs/2312.07537v1) | 拟 2+2+3=7，Ch24；训练和推理的时空频谱初始化不匹配，推理迭代校正低频以保时序；核额外去噪次数、频成分与质量/成本，不把无需训练当免费。 |
| [Gemini Pro API 正式披露](https://blog.google/innovation-and-ai/products/gemini-api-developers-cloud/) | 发布者 `datePublished=2023-12-13T15:00:00+00:00`，即 BJT 12-13 23:00；[开发者发布](https://developers.googleblog.com/its-time-for-developers-and-enterprises-to-build-with-gemini-pro/)同一事件。拟 2+1+2=5，Ch78/Ch62 待定唯一 owner。实际 API 暴露的模型和可组合工具/安全配置有明确服务契约；核文本/图文入口能力边界，不能复计 12-06 基座或用发布 API 证明未公开架构。 |

代表排除及未定：

- N5 [LLMPA](https://arxiv.org/abs/2312.06677v1)完整题摘有分解、界面定位、错误检查和支付宝案例，未指出可跨系统采用的新执行机制或可比错误处理证据；先不以用户规模或模块顺序准入。C3 [遗传关联检测](https://arxiv.org/abs/2312.06669v1)标题清楚为暂缓的领域应用。
- N4 [Llama Guard](https://arxiv.org/abs/2312.06674v1)是当窗 arXiv New；[Meta 先行 Purple Llama 正式发布](https://ai.meta.com/blog/purple-llama-open-trust-safety-generative-ai/)已披露输入/输出风险分类，现版本连稿件链接但不能假定同期网页链接完全相同。安全/实质新增信号需定点对照：若当日 v1 新公开跨 taxonomy 适配或可比评估，审该新增证据，不把 12-07 制品发布重计，不把旧稿 API 日期搬入。
- [Imagen 2 on Vertex AI 原页](https://cloud.google.com/blog/products/ai-machine-learning/imagen-2-on-vertex-ai-is-now-generally-available?hl=en)可见日和 datePublished 是 12-13，但原始 HTML `meta[name=published_time]` 为 `2023-12-13T15:00:02-0800`，即 BJT 12-14 07:00:02。是下一来源窗线索，不据本次发现改归属。Google 同日多个页面的时区/时间不同，不能套 Gemini 的时间。

恢复点：首批准入待非作者校准，继续未检查的机构和明确排除；三栏扫描并未闭合重要修订及其它主题。开工后只在 BJT 12-13 处理可执行的剩余切片和事件，不迁移到邻窗。

## 机构日期定点补核

### 历史 Research 与代码日切

- 本窗 2023-12-13 BJT，即 UTC 12-12 16:00～12-13 16:00。OpenAI Research/Blog 的 exact CDX 各三条，但没有落入本窗；[Research 右壁 12-14 00:53:51Z](https://web.archive.org/web/20231214005351id_/https://openai.com/research)实取 200、`Research index`、333546 bytes，可认正文路径；这是窗外定位，不能当窗内覆盖。[官方 2023 新闻索引](https://openai.com/news/?tags=2023)的 Axel Springer 是新闻内容商业合作，无训练/推理方法对照，不入本次技术证据；不追商业新闻时钟。Anthropic Research/News exact CDX HTTP 200，无本窗载荷。
- [Meta Research 左壁 12-12 08:04:57Z](https://web.archive.org/web/20231212080457id_/https://ai.meta.com/research/)实际 200、`Research - AI at Meta`、249728 bytes，但早于本窗。Blog exact 同样只有该日 08:04:53Z 的窗外帧；Purple Llama 文章为窗外具名对照，Llama Guard 的论文新增仍以独立确版比较为准。Kimi Blog、MiniMax 双域博客、ERNIE 研究博客，本次 exact CDX 查询 200 无记录，缺历史实体非发布零。
- [Google Research 2023-12 官方博客](https://research.google/blog/2023/12/)实际 200，177927 bytes，列出当月 12-10 后到 12-15 的条目边界；不能替 Google Pubs 和产品/API 发布入口。本窗 [Gemini API](https://blog.google/innovation-and-ai/products/gemini-api-developers-cloud/) 已确；Cloud Imagen 2 的正式原时区仍属下一 BJT 自然日。
- Qwen 主支日期切实取 200、1 条到末页；[07602f7 确切差分](https://github.com/QwenLM/Qwen/commit/07602f71668f341235df64cb43f300f139e77838.patch) Git 时钟 BJT 23:32:41，仅替换 `assets/wechat.png`，排除无技术变化。Qwen-VL 主支日期页 200、`No commits history`；Qwen 旧博客第 9 页 HTTP 200，不能以一页代全部工件。DeepSeek-LLM/Coder 两个主支日期页均真实 200，检查 `commitsRefRoute` 到结束，无发现本窗提交；只关闭该入口。
- 智谱两仓同日页面均真实 200。ChatGLM3 回带的 [b559b68](https://github.com/zai-org/ChatGLM3/commit/b559b683ce06.patch) 实际 Git 时间 UTC 12-12 02:28:48，窗外，且只补旧文档翻译。CogVLM [b7aa26f 的实际补丁](https://github.com/zai-org/CogVLM/commit/b7aa26f18bc4.patch) Git 时钟 BJT 12-13 16:49:50，确改 CogVLM/CogAgent CLI/Web 入口与模型、chat、language/template 等十个 path，候选只限局部兼容，版本选择与图文模板若有可确认消费者才采。暂未获独立公开时钟：先定位可核的 PR merge、主支发布或当年可见工件，再做独立准入。不得用 Git 时钟代首发，不签代码执行。

- [Seed 2023 接口](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&count=20&page_token=0&order_desc=true)实查论文与博客，分别请求 `x-tt-locale: US`/`CN`，正文年份 2023、页 0、size 20、正/倒序各一遍，均 HTTP 200、`has_more=false`；US 论文实返 11/12，CN 论文声明 12 但无实体，博客 US/CN 各 `total=0` 且无实体（仅该接口，不证历史技术发布全集）。US 两个最近名字/字段是 Vista-LLaMA（ID 52，`PublishDate=1702310400000`，目录归北京 12-12）与 PixelLM（ID 51，北京 12-04）。缺失的一条 US 和 CN 未返实体均保留缺口，只在取到带身份、时间的可见实体或具名同期原件时按日重开。
- [千帆 2023 年 12 月平台变更日志](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj#2023%E5%B9%B412%E6%9C%88)在 BJT 12-13 一条：已有 ERNIE 3.5/4.0 端点新增安全相关响应字段 `flag`。拟按安全/API 变化送独立复核，2+2+1=5，优先 `PLATFORM-GATEWAY`；可核新增了机器可见的响应边界，不能从字段名字推判定算法、枚举、拦截、默认值或覆盖保障。日志的[旧 3.5](https://cloud.baidu.com/doc/WENXINWORKSHOP/s/jlil56u11)和[旧 4.0](https://cloud.baidu.com/doc/WENXINWORKSHOP/s/clntwmv7t)原链当前都重定向平台首页；若需要采用语义/行为，须定点恢复同期 schema、响应样例或版本化接口说明，在当日 §5 隔离。该 changelog 不是旧 ERNIE 研究目录。
