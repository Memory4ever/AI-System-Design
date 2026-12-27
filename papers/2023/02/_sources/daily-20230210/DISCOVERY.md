# 2023-02-10 Daily：公告重建与首批校准停点

作者发现记录。目标日是北京时间 2023-02-09，UTC `[2023-02-08T16:00:00Z, 2023-02-09T16:00:00Z)`。

- [Wayback CDX](https://web.archive.org/cdx/search/cdx?url=https%3A%2F%2Farxiv.org%2Flist%2Fcs%2Fnew&from=20230209&to=20230209&output=json&filter=statuscode%3A200&fl=timestamp,original,digest)所指 [11:22:56Z 同期原页](https://web.archive.org/web/20230209112256id_/https://arxiv.org/list/cs/new)实物已复读页头 `Submissions received from Tue 7 Feb 23 to Wed 8 Feb 23, announced Thu, 9 Feb 23`。单页 New 1–221 / Cross 222–253 / Replace 254–411，411 个唯一 ID；缓存 `/tmp/asd-daily-20230210/cs-20230209112256.html`，SHA-256 `e9bd85b00b2d05091f280b5e4a6f964ec9757e15f706bd5a83cb5061f07a5d85`。同一原始字节曾用于排除另一日的错窗，不沿用其他日的候选或处置。
- 按项目主题限定语言模型训练与压缩、性能、生成模型及评测，读取下列候选的精确 v1 完整题摘并核提交史，不把提交时刻当公告时刻。不从宽榜计算有效材料或要求逐项关闭。Daily 固定机构、DataCite 与受影响的具名更版见下；腾讯混元用户暂停，未访问。

| 原榜 | 作者拟裁与下一级证据 |
| --- | --- |
| New #24 [What Matters in Structured Pruning v1](https://arxiv.org/abs/2302.03773v1) | 拟入：随机剪枝能逼近既有基线是实质反侧；分开神经元冗余量尺、删减结构的规则及 GPT 生成任务质量。未先认定 GUM 是服务级最优。 |
| New #78 [Coherent Storybook v1](https://arxiv.org/abs/2302.03900v1) | 拟入：经文本反演与检测条件先约束跨图角色身份，再做逐图生成，不把单图编辑成绩当序列一致性；核条件、失败样本和每图制备/搜索成本。 |
| New #130 [Multitask ChatGPT Evaluation v1](https://arxiv.org/abs/2302.04023v1) | 拟入：同一系统能理解文本、生成执行媒介、对话修订，分别测跨语输入输出、推理题、外部支持与多轮预算。旧 API 版本与人工交互条件不能外推到现产品；不复用任何代码题例或原生成内容。 |
| New #141 [Offline Compression v1](https://arxiv.org/abs/2302.04045v1) | 拟入：反对压缩必是层内线性矩阵分解，离线使用自动编码器并比较跨层联合压缩；需区分解码还原、实占权重与计算，不由压缩质量推出在线加速。 |
| New #159 [ZipLM v1](https://arxiv.org/abs/2302.04089v1) | 拟入：按指定设备的可达速度来收缩结构，不以名义稀疏度替硬件约束。与 #24 的证明目标分开；核具体形状、硬件、真实速度及搜索/蒸馏费用。 |
| Cross #226 [Conformal Risk Control for Diffusion v1](https://arxiv.org/abs/2302.03791v1) | 拟入：生成样本用独立标注校准给像素区间，在受控风险下优化区间长度，不批准任意视觉事实。只核通用数学与普通图像协议，不读 CT 应用详情或用其提供医学建议。 |

分层样本：New #13 [2302.03735v1](https://arxiv.org/abs/2302.03735v1)完整题摘聚焦推荐领域综述与分类，未提出可证的新模型机制。New #29 [STAR v1](https://arxiv.org/abs/2302.03780v1) 有形式逻辑接口；既有分层思路本身不是其新贡献，只在普通合成问题范围核目标导向求解与提取端是否另有可检验差额，不由证明树当然得到输入解读正确。尚未据题名或版本号裁绝具有实质信号的修订。

机构与 DataCite 续查：[OpenAI RSS](https://openai.com/news/rss.xml)1492 条，按北京 02-09 为零；[Meta Newsroom 日窗](https://about.fb.com/wp-json/wp/v2/posts?after=2023-02-08T16%3A00%3A00Z&before=2023-02-09T16%3A00%3A00Z&per_page=100&_fields=link,date_gmt,title)为 JSON 空。Google [Research Atom](https://blog.research.google/feeds/posts/default?published-min=2023-02-08T16%3A00%3A00Z&published-max=2023-02-09T16%3A00%3A00Z&max-results=50)实际一项 [Data-centric anomaly detection](https://research.google/blog/unsupervised-and-semi-supervised-anomaly-detection-with-data-centric-ml/)，原 `published=2023-02-08T10:41:00.003-08:00`，北京 02-09 02:41；原文是两篇已经发表于 TMLR 的 SRR 和 SPADE 对照回顾，不是本窗的新实验或模型机制，不展开应用细节。以上仅各自频道。Seed 四份官方 2023 目录的北京本日毫秒窗 `[1675872000000,1675958400000)` 均空、到末页；只论现存目录切片。

[评测 #130 精确 DOI](https://api.datacite.org/dois/10.48550/arXiv.2302.04023)和 [ZipLM #159 精确 DOI](https://api.datacite.org/dois/10.48550/arXiv.2302.04089)均 `arxiv.content/findable`，登记 UTC 分别 02-09 01:52:00 与 01:53:36。只作身份与公告上界补证，具体公告由原榜直接判，不把两个具名 DOI 当完整补检。

## 代表性具名更版

- Replace #286 [TemporalWiki v2](https://arxiv.org/html/2204.14211v2)相对 [v1](https://arxiv.org/html/2204.14211v1)中 LM 更新的 8×32GB V100、batch 64、512 序列以及轻调设定不变，附录 Table 6 的 F1 条件/结果不变。变动在引文、措辞、致谢与正式出版信息，不重报原来的时序知识基准。
- Replace #293 [Improved VQ-Diffusion v2](https://arxiv.org/html/2205.16007v2)相对 [v1](https://arxiv.org/html/2205.16007v1)的新增引文导致 Table 4 引文编号整体位移。三组 FID 行及 `*` 所指的采样条件未变，未发现新采样试验或新的实测成本边界；原榜说明更新引文，不重复计原机制。
- Replace #332 [ViLPAct v2](https://arxiv.org/html/2210.05556v2#S5)相对 [v1](https://arxiv.org/html/2210.05556v1#S5)细化 Table 3 的人类是直接回答多选题、Table 4 的 seen/unseen 比较与限制讨论；Tables 3–6 数据行一致，自动质量/多样性指标不能复现人类排序的主反例在 v1 已存在。只保留评测定义的澄清，不重报为新结论；不读取行动示例。
- Replace #400 [PLACES v2](https://arxiv.org/html/2302.03269v2)比 [v1](https://arxiv.org/html/2302.03269v1)的 74 个技术段及 26 张表的结构化文本一致；后续 v3 不在本事件，不把出版标签、待发代码或版号重作技术更新。

## 机构源停止位置

- [OpenAI Research 同期原首页](https://web.archive.org/web/20230209022533id_/https://openai.com/research/)返回 200，`Memento-Datetime: Thu, 09 Feb 2023 02:25:33 GMT`。实际 HTML 的 12 个 `time` 均早于本窗，最新为 2023-01-11；原 gzip 缓存 `/tmp/asd-daily-20230210/openai-research.archive`，SHA-256 `de99751094379b9caecd854038cea2d7a8fe0934ac63977cb9a1fd86b01da6f3`。原页的 [`/blog/tags/research/` 精确窗 CDX](https://web.archive.org/cdx/search/cdx?url=openai.com%2Fblog%2Ftags%2Fresearch%2F&from=20230208160000&to=20230209155959&output=json&fl=timestamp,original,statuscode,digest)是空数组，[最近快照](https://archive.org/wayback/available?url=https%3A%2F%2Fopenai.com%2Fblog%2Ftags%2Fresearch%2F&timestamp=20230209022533)为 `20230207012813`，窗外。只核日期字段与目录路径，不读取无关归档内容；News RSS 与首页均不代标签目录。只在取得北京时间 02-09 的标签目录实物或具名、可核公开日的同窗官方原文时重开。
- [FAIR Publications 当日首页](https://web.archive.org/web/20230209082012id_/https://research.facebook.com/publications/)原件有十张卡，标签在 02-09 之外；并且首页不能当作正式发布目录。后续 `/publications/page/1/?s` 最近捕获 02-06，不取得 02-09 分页正文。[Newsroom](https://about.fb.com/wp-json/wp/v2/posts?after=2023-02-08T16%3A00%3A00Z&before=2023-02-09T16%3A00%3A00Z&per_page=100&_fields=link,date_gmt,title)原生时区窗为空。只在有同期的实际分页或具名、可确证首公开的正式正文时重开 FAIR。
- Anthropic Research Availability 的最近捕获为 03-09；Google 两个 Availability 请求超时后补检 [Pubs](https://web.archive.org/cdx/search/cdx?url=research.google%2Fpubs%2F&from=20230208160000&to=20230209155959&output=json&fl=timestamp,original,statuscode,digest)与[旧 DeepMind Research](https://web.archive.org/cdx/search/cdx?url=www.deepmind.com%2Fresearch&from=20230208160000&to=20230209155959&output=json&fl=timestamp,original,statuscode,digest)的本窗精确 CDX，均为原始空数组，不能用邻近回放代本窗。Z.ai Research、ERNIE Blog、Kimi Platform Blog、MiniMax 中文 Blog 目标日期最近仅 2025–26。DeepSeek 的 `www` 只给 02-01 同域转址到会话检查，不读取脚本、不能定项目日期。分别以当窗正式目录、带可核日期的原发布或明确历史存续界限为重开材料；不把现代目录、精确 CDX 空或超时列作技术发布无命中。
- [通义官方首发](https://alihome.alibaba-inc.com/en-US/document-1582482069362049024) 2023-04-11；[MiMo 首开记录](https://ir.mi.com/static-files/ad8fe815-6b9f-4ee5-bd3c-5a83c1c76f9a#page=3) 2025-04。仅这两个具名公开项目当窗不适用。腾讯混元直到用户改变授权均不访问。
