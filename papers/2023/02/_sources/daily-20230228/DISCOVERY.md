# 2023-02-28 Daily：同期公告与首批准入

本容器只处理北京时间 2023-02-27，UTC `[02-26 16:00, 02-27 16:00)`；归 02-28 日报。不改已分开的 02-26、02-27。原件缓存 `/tmp/asd-0228.7t6o1jm_`。

## 公告与机构入口

- [CDX 02-27～28 定点查询](https://web.archive.org/cdx/search/cdx?url=arxiv.org%2Flist%2Fcs%2Fnew&from=20230227&to=20230228&output=json&filter=statuscode%3A200)返回 20230227231226，实际 [HTTP 200 的原榜](https://web.archive.org/web/20230227231226/https://arxiv.org/list/cs/new)已取得，SHA-256 `be5d99cbfd660edb5ad6933f2839ce419f496d2a558fa1c43c170fc3499fb226`。页内 `Thu 23 Feb 23→Fri 24 Feb 23, announced Mon, 27 Feb 23`，一页 422 条，New #1–206、Cross #207–248、Replace #249–422。捕获换算为北京 02-28 较早时段，是近邻实物，不是首次发布时刻。目标窗 DataCite 普通页超时后用[同窗字段投影](https://api.datacite.org/dois?client-id=arxiv.content&query=registered%3A%5B2023-02-26T16%3A00%3A00Z+TO+2023-02-27T15%3A59%3A59Z%5D&fields%5Bdois%5D=doi%2Ctitles%2Csubjects%2Cregistered%2Cstate&page%5Bsize%5D=650&page%5Bnumber%5D=1)实取 576 项且下一页空，只作专题补证，不拿登记替确切上榜。未用 Catchup。
- 论题先收窄至基础模型训练/适配、文本推理/检索评价、多模态扩散/实体表征、普通场景的 VLA 和推理数据流；只看题名后对具体候选读完整题摘。并列归一 arXiv 家族；原榜不是逐项深审队列。有限类别里的分层排除例如表格 DNN 的蒸馏/营销生产吞吐没有对应主线可归因的比较，Graph prompt 学习和纯领域检测没有迁移到本主线的对照，Video-Text Retrieval review 是既有分类综述。受限领域不深读或采用。
- OpenAI RSS 实取 1492 项按 pubDate 裁窗零；Google Atom 为零，Google Pubs/DeepMind 精确历史入口恢复受限。Meta 窗内 Newsroom 一条政策/产品层内容，范围外；FAIR Availability 指向 02-28 05:57Z 的近邻，不能替本窗。GLM-130B、ERNIE 的具名同窗仓查询实返空，只限所查分支；Anthropic 当前旧归档的近邻为 03-09，不替本日。后续只做具名目录/同日材料补证。Hunyuan 按用户暂停未访问。

## 首批拟入选与边界

| 精确原件 | 当时位置 | 机制或判断变化 |
| --- | --- | --- |
| [Cross-modal retrieval leakage v1](https://arxiv.org/abs/2302.12258v1) | New #1 | 按录音来源/近重复成组隔离取代逐条随机拆分，改变对检索提升的归因；对某些既有评价的纠错信号须看实际 split 与指标。仅研究设计和数字，不取用数据集的音频。 |
| [Temporal Benchmarking of MLMs v1](https://arxiv.org/abs/2302.12297v1) | New #6 | 把新事实、变化事实及不变事实分开，并以不同读出观察记忆漂移；不凭总体分改写更新策略，后续核对 Wikidata 快照、模型时间和实际对照。 |
| [MUX-PLMs v1](https://arxiv.org/abs/2302.12441v1) | New #64 | 复用一条网络前向处理多个输入，不是扩大普通 batch；合并前的编码、联合预训和拆分改变隔离与吞吐边界，须核同模型/同质量路径，不套成生成端普遍加速。 |
| [Semantic Latent Directions in Diffusion v1](https://arxiv.org/abs/2302.12469v1) | New #81 | 用输出特征空间诱导的局部方向读去噪 latent，不必为每一语义固定改 prompt；比较早晚时步、近邻与跨样本保真，两者不等全局因素解耦。 |
| [Joint Vision-Language-Action v1](https://arxiv.org/abs/2302.12610v1) | New #137 | 语言定位与手爪候选不再硬绑串联的一次视觉决策；普通取物对象状态和权重共享改变控制接口。限家务物体/实验台架评测，不作开放环境执行、泛化或安全保证。 |
| [Modulating Pretrained Diffusion Models v1](https://arxiv.org/abs/2302.12764v1) | New #182 | 不重训基座时在反向采样读出加模态小模块，改变接入代价与基座保持假设；对照冻结与额外运行，不把二次条件当作无损且免费。 |
| [LLM-Augmenter v1](https://arxiv.org/abs/2302.12813v1) | New #199 | 外部证据读取与后续回答质量判定分开，按效用返回修改请求；只核事实问答/普通对话及误差传播，不将质量反馈变为自治执行或真值。 |
| [Automate-CoT v1](https://arxiv.org/abs/2302.12822v1) | New #201 | 用已有标签过滤机器生成的解题链，再组合选择；不是省掉采样和筛选成本，也不能用标签一致认证解释忠实。用于限定普通问答。 |

## 具名更版与停止条件

- #326 [Spotlight v3](https://arxiv.org/html/2209.14927v3)→[v4](https://arxiv.org/html/2209.14927v4)：原榜实际 Replace，v4 提交为 02-24 01:41:32Z，不把提交日或 02-26 Blog 的候选搬入本窗。两份确版 HTML 在版本资源路径和水印日期之外，正文、表格和图注没有变化；未核图像像素或 PDF 视觉差异，不从文件尺寸推新实验。未见该版重要采用事件。
- #328 [F-VLM v2](https://arxiv.org/html/2209.15639v2)较 [v1](https://arxiv.org/html/2209.15639v1)新增 App. B 缩短训练/减小 batch 的比较（Table 10，五次平均）和 App. D 迁移词表重叠（Table 11）；这改变训练成本和「跨数据集」对新类的解释，拟仅按实质更版纳入。226× 本身非 v2 首次，不能当墙钟/服务提升。
- #336 [Knowledge-in-Context v2](https://arxiv.org/html/2210.16433v2)对 [v1](https://arxiv.org/html/2210.16433v1)新增分类知识与仅文本提供的精确消融（App. Tables 12 等），未见旧知识路由方案变为新机制；拟只审新增消融/转移波动，不能用最佳 prompt 分数全量归因检索。
- #352 [Dynamic Vision Transformer Inference v2](https://arxiv.org/html/2212.02687v2)较 [v1](https://arxiv.org/html/2212.02687v1)改实测 GPU 口径（锁频 TITAN V→RTX A5000），加 DETR 不同 batch 的耗时构成及硬件空间探索（Table II、Figs. 10/11）；拟用于独立审具体质量/面积/功耗取舍，不用跨设备直接除数或把仿真当芯片实测。
- #384 [2302.04415](https://arxiv.org/abs/2302.04415)官方版史显示本窗 v2 撤回，v3 后续也标撤回，v1 不倒填撤回；v2 不纳入、不给分、不写书。#393 [Efficiency 360 v3](https://arxiv.org/html/2302.08374v3)新增已公开模型的综述表和结构图，相对 v2 不是新相同协议的 winner 或可归因实验。仅闭这批已命名的更版信号，不逐项审 Replace 全量。

确版补核：#328/#336/#352 现行官方历史的 v2 收件分别为 02-23 19:14:52Z、02-24 02:42:53Z、02-23 21:25:53Z；只采用实际 Mon 27 Feb 的 Replace 事件日期。#384 官方 v2 收件 02-24 05:50:08Z，仍按原榜与撤回状态处理。F-VLM 有[具名 ICLR 定版 PDF 路线](https://openreview.net/pdf/7d9f5b2672aa5a14a75728dc195e5033b0f308aa.pdf)，直达 HTTP 403，精确 CDX 至窗尾实返 `[]`；不据公开定稿索引证明新增实验的全球首披露日。如取得早于本窗、带日期的同实验公开正文，定点复核两张表是否已公开，不迁移既有日期。这些只是准入与去重准备，不是对增量下结论的证据审阅。

待非作者首批校准；依据回执推进确版证据/Books 判断。无 Books 写入。
