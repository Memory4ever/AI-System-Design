# 2023-02-08 Daily：原榜与首批准入停点

作者发现记录。北京时间 2023-02-07，UTC `[2023-02-06T16:00:00Z, 2023-02-07T16:00:00Z)`。

- [Wayback CDX](https://web.archive.org/cdx/search/cdx?url=https%3A%2F%2Farxiv.org%2Flist%2Fcs%2Fnew&from=20230207&to=20230208&output=json&filter=statuscode%3A200&fl=timestamp,original,digest)返回一条捕获；取 [10:10:11Z 原页](https://web.archive.org/web/20230207101011id_/https://arxiv.org/list/cs/new)，检查页头是 `Submissions received from Fri 3 Feb 23 to Mon 6 Feb 23, announced Tue, 7 Feb 23`。单页 New 1–440 / Cross 441–512 / Replace 513–877，877 唯一 ID；临时实物 `/tmp/asd-daily-20230208/cs-20230207101011.html`，SHA-256 `536bb17d57c0f2146c3ed2c5c89e25ce85dcb2b1d9903fed9b72e223b3c6d375`。只以公告头判断该榜，不拿回放或提交字段替代。
- 从项目分类的语言建模、基础模型训练/系统、量化、条件生成、模型行为评测主题标题定位候选，读下列完整题摘；只做相关主题的有界检查，不把大榜扩为题摘/全文队列。受限题材不深入。确版、固定机构与具名更版补查见下；腾讯混元用户暂停，不访问。

| 原榜 | 作者拟裁与证据问题 |
| --- | --- |
| New #52 [Representation Deficiency in Masked Language Modeling v1](https://arxiv.org/abs/2302.02060v1) | 拟入：将占用掩码符表示的解释，与不让遮盖 token 进编码器、仍保留重建监督的设计分开。核实际维数度量、表征解释与算量/训练目标改变，不能以 GLUE/SQuAD 直接证明全部 encoder 都浪费维数。 |
| New #64 [Theory of Mind May Have Spontaneously Emerged in Large Language Models v1](https://arxiv.org/abs/2302.02083v1) | 拟作评价边界入证据：不同 model snapshot 在特定 false-belief 协议下的答案差异不证心理机制。核对照的题式、单元计数与近似改写敏感性；若早稿改变归属，按实际版本处理；不拿作者年龄映射或心理归因作证据。 |
| New #91 [PMT v1](https://arxiv.org/abs/2302.02136v1) | 拟入：分开轴向时空分解和自顶向下语义结合，[Table 5](https://arxiv.org/html/2302.02136v1#Sx3.SSx4.SSSx2)存在同模型去分解与替换融合的比较，TGIF-QA Action 87.6 对去分解 85.4；不是以榜单高低准入。异骨干算量用 16 帧，部分外部检测器未计，不能声称端到端是同预算或推理加速。 |
| New #129 [Oscillation-free Quantization for Low-bit Vision Transformers v1](https://arxiv.org/abs/2302.02210v1) | 拟入：训练量化边界两侧的跳动不只由权重决定，也与尺度更新、Q/K 耦合有关；分验静态尺度、置信冻结与重参数化的作用，不能从精度或更少跳变推一般内核速度。 |
| New #202 [ShiftDDPMs v1](https://arxiv.org/abs/2302.02373v1) | 拟入：将条件明确放入正向轨迹与终端分布设计，不只在逆过程传给去噪器。核不同轨迹约束、训练/采样端点是否一致及消融归因，不能从受测生成结果普推其他通路。 |
| New #208 [Quantized Distributed Training of Large Models v1](https://arxiv.org/abs/2302.02390v1) | 拟入：FSDP 权重交互占主导时只压梯度不够，QSDP 同时改权重与梯度量化。核何处保存优化状态/量化权重、实际步时和收敛假设，不能由通信减小推任意训练无损。 |
| New #292 [MAP v1](https://arxiv.org/abs/2302.02599v1) | 拟入：并行规划可先用符号画像计算操作量、激活与内存，而非每候选实跑。与只缩搜索树的方法分开，核模版覆盖、模型/真实配置、搜索与执行的双重费用。 |

分层样本：#234 [FineDeb v1](https://arxiv.org/abs/2302.02453v1) 的窗口题摘只显示既有上下文化去偏后再用 LM 目标微调，暂未见能把通用公平性指标变化分解归于新机制的对照，未拿偏差分数代替上线判断。未读受限实例全文。#91 从不确定变为作者拟入，依据仅是上述定点确认的模型内拆分，并不采用跨骨干算量宣传。

官方来源续查：[OpenAI RSS](https://openai.com/news/rss.xml)原件 1492 条，按北京 02-07 为 0；[Google Research Atom](https://blog.research.google/feeds/posts/default?published-min=2023-02-06T16%3A00%3A00Z&published-max=2023-02-07T16%3A00%3A00Z&max-results=50)的 self 参数正确、无下一页、无条目。[Google CEO 的 Bard 预览](https://blog.google/technology/ai/bard-google-ai-search-updates/)是另一原始渠道，原 HTML datePublished 与 meta named published_time 均为 `2023-02-06T18:00:00+00:00`，即北京 02-07 02:00。文字确认是面向受邀测试者的轻量 LaMDA 与网页信息结合，不公开模型缩减方法、检索管线或受控资源/质量对照；记录产品范围与日期，不将其算作模型机制首发。两个 Google 渠道结果分别保存，不把 Atom 为零等同整家为零。

## 具名更版与分层排除

- Replace #667 [AQuant v2](https://arxiv.org/html/2208.11945v2#S4.SS1)相对 [v1](https://arxiv.org/html/2208.11945v1#S5)不只改名：v2 明确报告 BERT/GLUE W4A4 的新增对照和量化张量范围，但 §4.3 Fig.3 仍是 ResNet-18 卷积融合证据，不能把该实测迁给 Transformer。拟审这个适用边界，不重报原 rounding border，不重复打分。
- Replace #673 [UniVL-DR v2](https://arxiv.org/html/2209.00179v2#A1.SS6)相对 [v1](https://arxiv.org/html/2209.00179v1#A1)增加 A.6 视觉表示和图像文字表示组合的三种对照，A.7 增加靠前排名指标。拟审改表示组合与改用浅位指标的区别，避免把原统一空间或同候选集重计；新 Table 7 的 Sum 行 MRR@10 大于 MRR@20，与同一标准 MRR 定义的单调性不合，绝对数值不先采用，定点核其他表和作者指标说明。
- Replace #687 [Sap v2 Table 2 / Limitation](https://arxiv.org/html/2209.14500v2#S4)相对 [v1](https://arxiv.org/html/2209.14500v1#S4)修订 FLORES-101 的 HR/LR 分桶，182 个方向总数未变，四档 56/48/48/30 → 110/33/33/6；mT5 Sap 总体的 2-shot 12.3、zero-shot 13.2 不变，不能将分组分数变化视为训练收益。v2 明说长生成计算负担不宜，逐输出重复前向原版已有，不重新包装为新机制。以更正评价群组送核，不重复打分。
- 排除样本：#749 [CHIMLE v2](https://arxiv.org/html/2211.14286v2#S3.SS2)对比 [v1](https://arxiv.org/html/2211.14286v1#S3.SS2)加入同输入的已有结果展示视频引用、改文字；现有定量表、分层搜索和消融证据不变，不另立更版。#833 [MILO v2](https://arxiv.org/html/2301.13287v2#S4)与 [v1](https://arxiv.org/html/2301.13287v1#S4)技术段和表格的结构化文本一致，不以版号重报数据子集选择。#635 源榜明说改排字，正式 ICML 2022 的 Hessian fine-tuning 不变更为本日新工作。
- 六项 New 的 [DataCite](https://api.datacite.org/dois)确切 DOI 入库均为 `arxiv.content/findable`；按 #52/#64/#129/#202/#208/#292 的顺序，`registered` 分别为 `2023-02-07` UTC `02:15:34 / 02:16:07 / 02:19:14 / 02:23:13 / 02:23:37 / 02:28:35`。辅助只复核身份和一致性，不取代公告，也不补宽榜覆盖。

## 每日来源补查

- [FAIR 当日首屏](https://web.archive.org/web/20230207100515id_/https://research.facebook.com/publications/)有十卡，其中两个标签为 02-07。一件 [Fully Dynamic Online Selection](https://arxiv.org/abs/2301.03099v1)是有退出时刻的在线选择而非 LLM 训练/服务，且 [官方 DOI 已于 01-10 入库](https://api.datacite.org/dois/10.48550/arXiv.2301.03099)。另一件通用视觉动作生成 [MultiAct v1](https://arxiv.org/abs/2212.05897v1) [官方 DOI 早在 2022-12-13 入库](https://api.datacite.org/dois/10.48550/arXiv.2212.05897)，当前没有该卡对应的新技术正文，不把目录标签作首发或擅改日期。次页 Availability 只给 02-06 的回放，缺本窗不同内容。Meta [Newsroom 原生查询](https://about.fb.com/wp-json/wp/v2/posts?after=2023-02-06T16%3A00%3A00Z&before=2023-02-07T16%3A00%3A00Z&per_page=100&_fields=link,date_gmt,title)四条是 Friulian 语言设置、WhatsApp 产品状态、政策与活动，未见可采用研究，不代 FAIR。
- Seed [官方年档](https://seed.bytedance.com/en/public_papers)四份地区与内容类型原响应 `11/0/0/0` 无续页；北京 02-07 `[1675699200000,1675785600000)` 均无记录，只限现存官方目录。[通义首发](https://alihome.alibaba-inc.com/en-US/document-1582482069362049024)日期为 2023-04-11；[MiMo 首开记录](https://ir.mi.com/static-files/ad8fe815-6b9f-4ee5-bd3c-5a83c1c76f9a#page=3)为 2025-04，仅用于这两个公开项目的历史适用性。
- Google Pubs Availability 最近为 02-06 21:13Z 后的页面和年度聚合资产，不能按日筛；旧 DeepMind 目标附近两次查询均报 `client timeout at 5.0 seconds`，现 DeepMind URL 最早邻近只给 2024-10 回放。Anthropic 目标邻近为 03-09；ERNIE/智谱/Kimi/两处 MiniMax 入口仅给后年代结果。DeepSeek 原域名目标查询超时，另外 `www` 入口只给 02-01 死挡；不将会话页或更晚资料当同期成果。各处以同窗正式目录或具名、可核日的官方原件为重开条件。腾讯混元保持用户暂停。
