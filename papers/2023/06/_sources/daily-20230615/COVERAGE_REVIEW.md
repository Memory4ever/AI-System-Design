# 2023-06-15 Daily：独立来源、排除项与书稿写前

复核者：主协调，非本日证据作者。窗口北京时间 06-14，自 06-13 16:00Z 至 06-14 16:00Z（不含末点）。承接[首批](FIRST_BATCH_REVIEW.md)和[第二批](NEXT_BATCH_REVIEW.md)，不扩大至域外原件；写后通过须另录。

## 来源和排除

- OpenAI 原始 RSS 独立重计 1,481，本窗 0；重解析两份同期 Research 和两份旧 Blog：去 _payload.js 后有 21 路径含 overview，Research 的非 overview 文章为 20，原两侧各同序。函数调用原档与官方当前正文一致，两条当窗时间证据在第二批；不拿 RSS 原字段错置日期，不补造小时。Anthropic 同两份原主页均仅见同一个具名 index 路径，旧 News 可见 06-13/29 夹界；同期日目录仍受限。
- 重解析保存的 Google Research 两份原页，去 /pubs/ 主页后 10 张卡同序；旧 DeepMind 两份有 18 个符合路径的名目含栏目路由。独立读 [Google NeRF 公告](https://research.google/blog/reconstructing-indoor-spaces-with-nerf/)的真实新增交付是选定路径离线渲染 360° 视频，由现有视频服务承载。局部边界仍受采集和逐场景训练影响，不证明通用实时自由视点或净服务优势；不收为当前学习/运行机制。BiLex 和普通语音分离只核较早作者稿位置，不把首页卡换成当天。
- FAIR 本地保存五份原 HTML 独立提取有序文章路径，计数 7→8，唯一新增的动画路径已有较早作者稿；这不替代 Publications。独立读 [I-JEPA 官方](https://ai.meta.com/blog/yann-lecun-ai-model-i-jepa/)和[一月 v1](https://arxiv.org/abs/2301.08243v1)：同一 masked representation 预测，而非新架构；开放代码/权重公告不证明技术第一次出现、所有 artifact 准确上传时刻、或者指标口径与新评测变化。已有作者发布记录仅用于约束事件身份和日期，不重复做论文候选。
- 复看国内七家历史 CDX 响应和日期依据：Qwen、DeepSeek、Moonshot、ERNIE、MiniMax 精确键有效空仅指相应档案索引，现代分支、成立日期或月份级发行人材料不作旧机构全集。ERNIE 保存的 develop 日期 API 实取数组为空。Z.ai 三个保存的 GitHub commit JSON 实际改 README、配图、README，具名 WebGLM 与原榜 #258 不重复。Seed 实际原 JSON 11 条并无本窗日（清单为回填），不代同期目录。MiMo [发行人报告](https://www1.hkexnews.hk/listedco/listconews/sehk/2025/0527/2025052700616.pdf#page=3)只确认 2025-04 首个开放推理模型，不代小米所有研究。腾讯暂停未查。
- arXiv 当窗 520 项同序原榜已经实核；本轮对十二个专题 CDX 逐份复析为空，并保持窄主题和版本边界。该空是 CDX 响应而非论文总数。普通抽检限资料标注、资产出处、视觉语言推理和 in-context 选择等相关领域；强信号排除另逐件核关键增量，不展开其它无关论文。
- #254 [众包摘要来源案例](https://arxiv.org/abs/2306.07899v1)读确版摘要/原文本任务边界，标注辅助的人群比率为行为代理估测，不认证单条出处或训练数据分母、不构成可迁移整体验收。
- #394 [v1](https://arxiv.org/pdf/2211.13892v1)→[v2](https://arxiv.org/pdf/2211.13892v2)：v2 Table 5/6 的权重扫描与 5 个顺序才是新证据，原 MMR 方法保留。BERTScore、code-davinci-002 和一套样例池，GSM 的 66.7 / 68.2 / 63.5 为不同权重切片；顺序随机均值是另一张表，不泛化为顺序无关或通用最优 λ。只作局部设计反例排除。#441 [v1](https://arxiv.org/pdf/2303.11403v1)→[v2](https://arxiv.org/pdf/2303.11403v2)独立对照确认新增 Table 7/8；eP-ALM-L 3→5 beams 的 54.90→54.92 与 42.99→42.95 是同模型两个任务、方向不同，无配对时延实测，不足以新造 adapter 或调度原则。
- #468 [v3](https://arxiv.org/pdf/2305.10855v3)→[v4](https://arxiv.org/pdf/2305.10855v4)都是 32 页，规范化文本差额范围仅数据集/图注命名、已有图书来源描述重写、书/海报的附录标识和参考文献更新；过滤总体措辞改数据集名称、未见新采样和指标变化。保留窄排除，不写成正文质量、数据授权或具体过滤实测改变。#406 读回主稿确已撤回新增实验主张，原记录日期仍为 06-14；#486 读回新增分组 OPTQ 行与既有 OWQ 行已拆开。

## Ch8 写前独立复核

实读 [确版 §3.2.2/Fig.1–2 与 §4.2](https://arxiv.org/html/2306.07384v1#S3.SS2)、Ch8 的两侧完整段落与 Ch7/Ch9 衔接。[原草案](DISCOVERY.md#ch8-写前复核草案37)的唯一新增段通过：在评分函数和横轴之后加入“保持打分、去掉能力线索”的匹配负控，固定同个续词的比较另说；不承诺一般语言能力，也不照抄确版式 (4) 与示例方向不一致的符号。限所示正文、标记和一条证据边界注；未变更两侧、相邻章节或其它 owner。仅为写前通过。

## Ch8 实际写后复核

非写作者读回 [Ch8 Emergence](../../../../../books/part-01-worldview/08-why-llms-show-intelligence.md#emergence现象指标与解释必须分开) 的新增段、两侧完整段落及[实际 Review note](../../../../../books/part-01-worldview/08-why-llms-show-intelligence.md#review-notes)。新增段逐字对应 PRE 选择：先比较同一评分下缺少量词是否仍留有原趋势，再明确用同一个续词的变化检查对量词的敏感性。这两个问题不合并成一个准确率。现有等损失反证与下一段“不能将所有能力变化归为度量幻觉”仍原样，注释标出精确 v1 的符号不一致，不扩大认知结论或引入新数字。写后通过；只采用这一个匹配负控机制。
