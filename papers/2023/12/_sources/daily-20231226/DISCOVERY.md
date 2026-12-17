# 2023-12-26 Daily：发现与首批准入

窗口：北京时间 2023-12-25（UTC 左闭右开：2023-12-24 16:00 至 2023-12-25 16:00）。检查开始：2026-12-09 22:10 +08:00。

## 来源与日期

- [同期 arXiv 规则（2023-12-19 Git 快照）](https://raw.githubusercontent.com/arXiv/arxiv-docs/f5ae15ba6afd7151d45e950355595a2fc0875458/source/help/availability.md)：常规周日 20:00 ET 对应 12-25 09:00 BJT，是本窗的最早公告槽之一；ET 12-25 的假日影响次日 BJT 名义槽。两者均非单篇公告证明。
- [DataCite 窗内登记查询](https://api.datacite.org/dois?query=doi%3A10.48550%2Farxiv.2312.%2A%20AND%20registered%3A%5B2023-12-24T16%3A00%3A00Z%20TO%202023-12-25T16%3A00%3A00Z%7D&page%5Bsize%5D=1000)：HTTP 200，第 1 页 772/772 个 DOI，无下页，原字段均在 2023-12-25T02 UTC 小时。该数量是登记命中，不是论文公开数；查询不覆盖后来登记或无 DOI 的公开事件。[字段释义](https://support.datacite.org/docs/what-is-the-difference-between-the-created-and-registered-date-in-the-datacite-rest-api)。
- 对同一批结果按分类 `cs.CL/LG/DC/AI/CV/RO/AR/PL/OS/PF/IR/MA` 提取身份并浏览标题查漏；首批只判断下表，完整的主题词发现、重要修订和机构入口另行补查。
- [Wayback CDX（arXiv CS 原公开列表）](https://web.archive.org/cdx/search/cdx?url=arxiv.org%2Flist%2Fcs%2Fnew&matchType=exact&from=20231225&to=20231225&output=json&filter=statuscode:200) HTTP 200，有 UTC 05:02 与 15:48 等记录，重放需核实正文和分段标签；CDX 本身不算列表证据。

## 首批拟入选与代表排除

下表以精确 v1 题摘为依据；各正样本对应 DOI 记录的 `client=arxiv.content`、`state=findable`，并与 arXiv v1 记录对应。`registered` 是最晚界，不是实际公告时刻。

| 材料 | v1 Submitted / registered（UTC 原字段） | 首批筛选及理由 |
| --- | --- | --- |
| [InternVL](https://arxiv.org/abs/2312.14238v1) · [DOI 原件](https://api.datacite.org/dois/10.48550/arxiv.2312.14238) | `2023-12-21T18:59:31Z` / `2023-12-25T02:18:28Z` | 拟入选。视觉表示规模落后于语言端；扩展到 6B 独立视觉骨干，再做逐步语言对齐并用于不同任务；需要比较独立视觉骨干和单一对话桥接的复用边界（Ch23）。 |
| [Parrot Captions Teach CLIP to Spot Text](https://arxiv.org/abs/2312.14232v1) · [DOI 原件](https://api.datacite.org/dois/10.48550/arxiv.2312.14232) | `2023-12-21T18:46:46Z` / `2023-12-25T02:18:20Z` | 拟入选。图文相似度常用于训练和过滤；作者改变训练子集的 caption 与图内文字重叠，观察 CLIP 的 OCR 捷径；需要重估 CLIP score 对图文语义匹配的代理资格（Ch23）。 |
| [Context-aware Decoding Reduces Hallucination in Query-focused Summarization](https://arxiv.org/abs/2312.14335v1) · [DOI 原件](https://api.datacite.org/dois/10.48550/arxiv.2312.14335) | `2023-12-21T23:42:13Z` / `2023-12-25T02:20:54Z` | 拟入选。已有 CAD 在新闻摘要上试验；该复现扩到问句驱动摘要和多模型，同时比较超参及解码成本；需要判断事实性收益是否值得额外前向（Ch20）。 |
| [Understanding the Regularity of Self-Attention with Optimal Transport](https://arxiv.org/abs/2312.14820v1) · [DOI 原件](https://api.datacite.org/dois/10.48550/arxiv.2312.14820) | `2023-12-22T16:47:10Z` / `2023-12-25T02:32:38Z` | 拟入选。固定长度和有界输入的稳定性并非同一条件；v1 用测度框架处理输入长度变化并给出随半径快速增长的下界；需要把稳定性保证限定在适用约束内（Ch14）。DOI 索引现名 How Smooth Is Attention?，v1 采用 arXiv 原题。 |
| [Pangu-Agent](https://arxiv.org/abs/2312.14878v1) · [DOI 原件](https://api.datacite.org/dois/10.48550/arxiv.2312.14878) | `2023-12-22T17:57:57Z` / `2023-12-25T02:34:00Z` | 拟入选。结构提示能提供先验但不自动适应环境；作者把结构化推理放入可学习的内外部模块；需要比较测试时脚手架与可训练决策结构（Ch79，待核对实验）。 |
| [A Survey of Reinforcement Learning from Human Feedback](https://arxiv.org/abs/2312.14925v1) | `2023-12-22T18:58:06Z` / `2023-12-25T02:35:04Z` | 代表排除：完整题摘表明其工作是 RLHF/PbRL 基础与跨域趋势综述，未指出能够修正 Ch31 既有解释的反例、方法或比较；不是因没有 Ch31 对应而排除。 |
| [Clustering and Uncertainty Analysis to Improve the Machine Learning-based Predictions of SAFARI-1 Control Follower Assembly Axial Neutron Flux Profiles](https://arxiv.org/abs/2312.14193) | 日期未核实 | 代表排除：反应堆中子通量预测，领域应用；无当前模型系统贡献线索，不适用本轮范围。 |
| [WaveCoder](https://arxiv.org/abs/2312.14187v1) · [DOI 原件](https://api.datacite.org/dois/10.48550/arxiv.2312.14187) | `2023-12-20T09:02:29Z` / `2023-12-25T02:17:17Z` | 四类代码任务和生成器-判别器数据处理值得核对。最早常规公告为 ET 12-20 20:00（BJT 12-21）；登记组合跨日。下节的同期新稿榜 #9 独立证实 12-25 arXiv 公告。 |

[独立校准](CALIBRATION.md)后纠正时区计算：CAD、OT Attention、Pangu-Agent 的下界为 2023-12-25 01:00 UTC，至各自 DOI 上界均在 BJT 12-25；InternVL 与 Parrot 均在 ET 12-21 14:00 之前提交，最早常规公告为 BJT 12-22，组合跨日，只用实榜。实榜证明 arXiv 公告日；InternVL 的早期 artifact 是另一事件，首正文仍待检查更早同核心原件。

## 同期实榜恢复

[UTC 03:02 快照](https://web.archive.org/web/20231225030240id_/https://arxiv.org/list/cs/new)、
[05:02 快照](https://web.archive.org/web/20231225050228id_/https://arxiv.org/list/cs/new)与
[15:48 快照](https://web.archive.org/web/20231225154805id_/https://arxiv.org/list/cs/new)均实取 HTTP 200，
正文三段均标 Mon, 25 Dec 23。05:02 和 15:48 的条目 ID 顺序一致：新稿 [1–309]、交叉列 [310–349]、修订 [350–510]，页面计数 1–510，无下一页。
仅从报告目标分类及主题切片发现，不把 510 条作为逐条审阅队列。登记组合阳性对照：CAD 复现 [75]、OT Attention [272]、Pangu-Agent [294] 均在新稿段。WaveCoder [9]、Parrot [37] 和 InternVL [40] 也在新稿段，解决其 DOI 界跨日后的 arXiv 公告日期。RLHF 综述 [308] 为代表排除。

主题切片查询对上述分类分别使用 `language model/LLM/foundation/transformer/attention`、
`generation/diffusion/CLIP/multimodal/vision-language/caption`、`training/instruct/alignment/reinforcement learning`、
`inference/GPU/quantiz/compile/parallel`、`agent/retriev/reason/prompt`，另浏览关键词覆盖不足的标题（如 `Reasons to Reject?`、`Turbulence`）。除日期已校准材料外，以下是题摘拟判，不等同于证据审阅。

| 榜单与精确版 | 首筛增量或排除理由 |
| --- | --- |
| [9] [WaveCoder v1](https://arxiv.org/abs/2312.14187v1) | 拟入选；代码指令数据存在覆盖和重复问题，四类任务与生成-判别分工改变在固定标注预算下如何分配数据（Ch29）。 |
| [15] [BIPIA v1](https://arxiv.org/abs/2312.14197v1) | 拟入选；外部内容与授权指令不等价，提出隔离外部内容的防御评估，对单凭模型能力判安全构成反证（Ch72）。仅审防御结论及适用边界，不保存攻击操作。 |
| [32] [Deep de Finetti v1](https://arxiv.org/abs/2312.14226v1) | 拟入选；在可交换主题假设下将下一个 token 预测与隐变量后验联系起来，并比较合成及自然语料的主题表示（Ch5）；不是自然文本一般可交换。 |
| [38] [VCoder v1](https://arxiv.org/abs/2312.14233v1) | 拟入选；分割/深度是额外感知输入，不将计数失效笼统归因于语言端；需审同源评测及误差传递（Ch23）。 |
| [93] [Generative AI Beyond LLMs v1](https://arxiv.org/pdf/2312.14385v1) | 拟入选；对八种生成模型比较阶段/算子占比，提示文本推理的瓶颈优先级不能直接迁移到图像和视频（Ch24）。 |
| [193] [Non-Denoising Forward-Time Diffusions v1](https://arxiv.org/abs/2312.14589v1) | 拟入选；以前向 bridge mixture 构建目标分布，不需要先指定反向去噪路径；检查它与既有扩散生成论证的关系（Ch24）。 |
| [195] [Reasons to Reject? v1](https://arxiv.org/abs/2312.14591v1) | 拟入选；语言判断提供整条偏好标签丢失的内容归因，CUT 利用局部不适当内容信号；应比较反馈采集成本与单一自动评估的局限（Ch31）。 |
| [283] [Turbulence v1](https://arxiv.org/abs/2312.14856v1) | 拟入选；模板参数邻域配可执行 oracle 能暴露均值正确率掩盖的局部失败（Ch66）。 |
| [297] [NPHardEval v1](https://arxiv.org/abs/2312.14890v1) | 拟入选；按算法复杂度分层并周期刷新实例，改变静态推理榜的复测口径；问题类别复杂度不能替代实例难度（Ch66）。 |
| [159] [Theory of Hallucinations based on Equivariance v1](https://arxiv.org/abs/2312.14504v1) | 排除；玩具替换密码证明模型可在该任务获得等变性，论文摘要未显示在 LLM 幻觉上验证不等变是成因。 |
| [179] [Aurora v1](https://arxiv.org/abs/2312.14557v1) | 代表排除；合并现有中文 SFT 数据提升 Mixtral 中文分数，题摘未见针对 MoE 路由、训练机制或迁移边界的独立增量。 |
| [250] [Hazards from Increasingly Accessible Fine-Tuning v1](https://arxiv.org/abs/2312.14751v1) | 排除当前首次公开：[OpenReview 同题作者稿](https://openreview.net/forum?id=QbXf5BqyXp) 标示 10-23 公开，摘要同核心风险与治理取舍。题摘未显示本窗变化改变部署约束；理由不是缺少实验。不保存操作细节。 |
| [286] [YAYI 2 v1](https://arxiv.org/abs/2312.14862v1) | 暂未判定；题摘多语料管道与预训练规模是已公开事实线索，需定点看是否有配比/架构原文比较；仅同规模榜分不足准入。 |

待关闭：标记近邻条目、替换段中的 MMMU [463]、CogAgent [480]、Frontier [492] 和 AppAgent [504] 等只按具体版本的更改信号核对，不重新收先前 v1；机构原始目录及触发条目尚未收尾。常规按需项不得借此次转为全站逐库扫描。

## 抽检替换段与追加候审

- 按标题、正文段落及图注的文本序列比对：[MMMU v2](https://arxiv.org/html/2311.16502v2)→[v3](https://arxiv.org/html/2311.16502v3)仅见 Figure 6 图注移位；[CogAgent v1](https://arxiv.org/html/2312.08914v1)→[v2](https://arxiv.org/html/2312.08914v2)只见致谢加注；[Frontier v1](https://arxiv.org/html/2312.12705v1)→[v2](https://arxiv.org/html/2312.12705v2)改摘要和结论的范围措辞、标题格式与致谢，未见方法或结果差额；[AppAgent v1](https://arxiv.org/html/2312.13771v1)→[v2](https://arxiv.org/html/2312.13771v2)的 62 项文本同序相同。四项都不重列首稿；不是像素或全部历史版本检验。
- YAYI 2 #286 [v1 §2](https://arxiv.org/html/2312.14862v1#S2)有超出模型榜分的机制：训练前建立全局文件索引并给各 GPU 配发文件，通过索引重权静态知识与动态内容。可审的是把数据混合前移到预分配阶段；未见等算力下隔离该索引方案的学习/吞吐对照，不声称消除幻觉或保证可复现。拟 owner `TRAIN-DATA`。
- [Qwen GPTQ 主支确版](https://github.com/QwenLM/Qwen/commit/ea86f6136a0432ed82933fda88a5aea76757ef11)的提交记录为 12-25 20:24:57 BJT。[三文件补丁](https://github.com/QwenLM/Qwen/commit/ea86f6136a0432ed82933fda88a5aea76757ef11.patch)用 AutoGPTQ 增加 Qwen 微调后校准和 safetensors 导出桥接，并要求合并 LoRA、匹配模型配置和文件名。候审的是产物能否被既有 loader 接手的局部版本约束，不是新量化方法或运行验证。另 [Dockerfile](https://github.com/QwenLM/Qwen/commit/65c73034c3656a18af30494628b219874639380d.patch) 是依赖约束，不重计。
- [Qwen-VL-Plus MathVista 文本订正](https://github.com/QwenLM/Qwen-VL/commit/a02e349d563e3b7e0790771e1f86e69759c1d7f6.patch)在 12-25 主支把同一 README 的 MathVista testmini 单元格从 41.0 改成 43.3，只见 README。缺模型版本、系统变更或重新测量解释。候审能否仅记文档订正，不采新分数或推断能力提升。

## 本窗机构日证补检

- OpenAI RSS 1,450 项按 BJT 无 12-25；Research exact CDX 12-24～25 HTTP 200 空。Anthropic 当前 Research 和旧路由 CDX 当次 503；Meta Research 第 9 页和旧 Blog exact CDX 503，具名 Audiobox 为 12-11。不将动态续页当同期覆盖。
- [Google 12 月博客](https://research.google/blog/2023/12/)无 12-25 项，[当日 09:00:32Z Google Publications](https://web.archive.org/web/20231225090032id_/https://research.google/pubs/)实回放 200，未取得按日名录。[DeepMind 出版第 7 页](https://deepmind.google/research/publications/page/7/) 12-25 的具名条是天气预测 [GenCast](https://deepmind.google/research/publications/68149/)，按 AI for Science 暂缓，不推其 arXiv 日。
- DeepSeek-Coder 主支及 67B-Chat、Coder 33B Instruct 两个作者工件履历按 UTC 无本窗变动；Qwen 72B-Chat 可见 12 条无变动，仓内命中见上。ChatGLM3/CogVLM 分支命中换算后均在 BJT 12-26；智谱本窗有 CogAgent arXiv 修订但差额如上。
- Moonshot 平台回顾指 2024-01-31 公测，12-24～25 旧主页 exact CDX 当次 503。Seed 年切 US 11/12，最新 12-12，CN 无对象。千帆月表有 12-26 和 12-21，无 12-25；PaddlePaddle/ERNIE 的分支日切无提交，不代 ERNIE 历史研究。小米原披露 MiMo 2025-04 首发，对本窗不适用；MiniMax 当前双语目录缺 2023 日档；混元保持暂停。
- InternVL 复算分发：[12-23 确版卡](https://huggingface.co/OpenGVLab/InternViT-6B-224px/raw/58b870633359ccd216077ba05537823c0510738b/README.md)只有用途、标题与项目链接，不承载同核心完整正文；[12-26 确版卡](https://huggingface.co/OpenGVLab/InternViT-6B-224px/raw/9b19153bab9c53eaf45274132526117a0733569a/README.md)才见明确 arXiv 链接。已证 12-22 初期权重上传及 12-25 实榜，尚无更早完整正文可核；迁站页眉不能填这个缺口。

## 补检收口

- 12-24～26 UTC、exact、状态 200 的 CDX 独立路径复取：[Anthropic Research](https://web.archive.org/cdx/search/cdx?url=www.anthropic.com%2Fresearch&matchType=exact&from=20231224&to=20231226&output=json&filter=statuscode:200)、Meta Research/Blog、Moonshot 公司根路径、DeepMind Research、旧 ERNIE Blog 与 MiniMax 中文 Blog 均 HTTP 200 返回空。明确缩小为指定路径无当期捕获，取代上面本次首次 503，不能作活动零。[Google Publications CDX](https://web.archive.org/cdx/search/cdx?url=research.google%2Fpubs%2F&matchType=exact&from=20231224&to=20231226&output=json&filter=statuscode:200) 1 条，实际回放仍为 26,299 bytes 的 Publications 通用页；不冒充日档。
- [Seed US／CN 原端点](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2023&count=20&page_token=0&order_desc=true)本轮 CN 头 HTTP 200、104 bytes，仅有状态和计数，无实体，US 的既有 11/12 保留；重开为取得漏条、同期多语目录或具名博客附日期，不把是否返回数组当活动量。
- [定点独立校准](CALIBRATION.md#追加三项独立准入)已处理三个增量：YAYI 2 #286 本窗 arXiv 公告与具体索引机制可以报告，1 月回指 12-22 不能充全球首次；Qwen #863 是合并后产物交付，非新量化算法，下游 AutoGPTQ #495 当窗仍未合。Qwen-VL MathVista 的 09:55:44Z PushEvent 只证 README 订正，未支持改后评测值或机制，关闭为代表排除。四个具名替换已在上节结束，不扩成整榜历史调查。
