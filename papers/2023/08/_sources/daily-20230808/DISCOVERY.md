# 2023-08-08 Daily：发现和筛选停点

窗口为北京时间 2023-08-07，UTC `[2023-08-06T16:00:00Z,2023-08-07T16:00:00Z)`。本次检查于 2026-12-16 北京上午。依据[同期官方日历](https://raw.githubusercontent.com/arXiv/arxiv-docs/5f9f48f0258fb8d961674381e3e532062b1c6ea4/source/help/availability.md)与[00:32:57Z 原榜](https://web.archive.org/web/20230807003257id_/https://arxiv.org/list/cs/new)，美东周日夜间公告落到北京周一。第二捕获 [01:24:13Z](https://web.archive.org/web/20230807012413id_/https://arxiv.org/list/cs/new)同三段、同页界；New #1～231，Cross #232～281，Replacement #282～421。两份都是实际正文。CS New 提供公告事件依据，Cross 需再核主类及早稿，修订不从当前版本号推断；不用 Catchup。

## 首批拟入选与排除样本

从原榜的标签与题名先取机制线索，再读相关或含糊题摘。分类聚组是主题检索入口，不能冒充独立分榜已经复原：

| 主题切片 | 首拟、题摘后具体增量 | 下一步 |
| --- | --- | --- |
| cs.CL/LG/AI：语言表示、蒸馏、生成、评价 | #36 [Baby Llama](https://arxiv.org/abs/2308.02019v1) 小语料上的教师集成可能改变是否值得直接训练小学生；#62 [职位推荐偏差](https://arxiv.org/abs/2308.02053v1) 通过交叉群组而非单属性评价发现可能被总分掩盖的差异 | 分别核 v1 图表、同语料直接训练对照和评估提示/生成设定，明确场景结果不证明普遍结论 |
| cs.CV/RO：基础视觉与多模态、扩散、动态计算 | #15 [DoViT](https://arxiv.org/abs/2308.01944v1) 难 token 前推、容易 token 停止后还要按原位置恢复；#102 [RES](https://arxiv.org/abs/2308.02157v1) 足阶条件解释同 NFE 下质量敏感性；#170 [RegionBLIP](https://arxiv.org/abs/2308.02299v1) 稳定基座、模态 LoRA 与位置辅助区域特征提供局部读出；#13 [CDM](https://arxiv.org/abs/2308.01937v1) 模型/条件分支各读来源、推理组合但不能从组合直接推断权利执行或删除证明 | 核 DoViT 单 V100 Figure 3 中小骨干反例、RES §3.3 与 §4 的配平与平滑假设、RegionBLIP Table 1 与消融、CDM v1 区隔与验证边界；CDM 只需必要的治理与可靠性证据 |
| cs.IR/MA：检索、工具、Agent 环境反馈 | #98 [Retroformer](https://arxiv.org/abs/2308.02151v1) 用环境奖励更新独立的回顾模型，而非仅复写 actor 上下文；#131 [GEMRec](https://arxiv.org/abs/2308.02205v1) 检索对象是模型与提示对，后续再排实际生成结果 | Retroformer 需核 frozen actor/任务奖励与相同基线预算；GEMRec 只查对模型路由与成本的实证，不能以新数据集单独准入 |
| cs.DC/AR/PL/OS/PF：加速器、编译与调度 | #38 [STT-MRAM](https://arxiv.org/abs/2308.02024v1) 将保存张量的介质和写入误差与收敛绑定，现证据为跨层模拟，不作 GPU 或 LLM 实机承诺 | 核等面积/等容量分母、模型及哪些张量可容错；补外部主类和系统别名 |

代表性排除样本：#21 会议参与度分类（多模态是任务输入，不是新基础模型接口）；#115 肿瘤试验匹配（只验证特定临床工作流，不作临床或通用系统结论）；#191 [Google 集群轨迹](https://arxiv.org/abs/2308.02358v1) 完整题摘仅分析通用集群事件相关性，不提供模型阶段、GPU 状态或实际调度反事实；#217 [联邦学习应用 SOK](https://arxiv.org/abs/2308.02454v1) 对部署采用障碍作综述，不是可证实本项目训练拓扑的结果。#186 [RobustMQ](https://arxiv.org/abs/2308.02350v1) 不应因为是 ImageNet 排除，仍须定点核不同扰动族是否提供量化评估反证；#190 Text2KGBench 继续确认图谱约束合规与事实一致的独立代价。不要把标签匹配结果误作已审候选数。

独立首批校准（Leibniz）复看当窗原榜、9 个首拟和 6 项代表样本：GEMRec 检验的是已生成图像的排序代理，不按在线模型路由入选；其余八项首拟保留。#190 Text2KGBench、#186 RobustMQ、#115 实体抽取与约束逻辑的不同验收门槛改为窄准入，#115 不引入医疗建议或临床结果外推。#21 DCTM 做参与度回归而非分类，仍缺基础模型接口增量；#191、#217 排除依据不变。校准只代表准入，不替代 §4 确版审阅。

## 原榜与登记补筛

- CS 主档用带转义原 URL 的重放成功，重数 421；New 的 #231 是 MM-Vet，不应因其在页尾省略。对 CL/LG/DC/AI/CV/RO/AR/PL/OS/PF/IR/MA 做 UTC 全窗 exact CDX（HTTP 200），10 个为空；[cs.IR](https://web.archive.org/web/20230807010133if_/http://arxiv.org/list/cs.IR/new)实际是 Mon 7 Aug，整页 3 New、9 Cross、3 Replacement；[cs.LG](https://web.archive.org/web/20230806171032/https://arxiv.org/list/cs.LG/new)虽 UTC 08-06 17:10:32 捕获，三段标题均 Fri 4 Aug、122 条，不能补覆盖。CS/CL/CV Recent 也未取到本窗捕获。
- [arxiv.content 登记查询](https://api.datacite.org/dois?client-id=arxiv.content&query=registered%3A%5B2023-08-06T16%3A00%3A00Z%20TO%202023-08-07T15%3A59%3A59Z%5D&page%5Bsize%5D=1000)实取 583/583、均 findable，ID `2308.01908–2308.02490`，登记 UTC 00:53:06–01:07:11。按十二分类成员及题名、题摘筛 57 条含机制关键词的线索，系统侧额外用加速、带宽、存储、调度等别名；CL 40/CV 61/LG 96/DC 5/AR 3 等标签重叠不相加。筛词会漏掉不带关键词的 Baby Llama，仍保原榜先前的主题扫，不把 57 当覆盖或已精读分母。登记 New 差额不代 Cross/Replacement。
- CS #136 [ESRL](https://api.datacite.org/dois/10.48550/arXiv.2308.02223) v1 提交 08-04 09:35:45Z、登记 08-07 01:00:44Z；CS #231 [MM-Vet](https://api.datacite.org/dois/10.48550/arXiv.2308.02490) v1 提交 08-04 17:59:47Z、登记 08-07 01:07:11Z；前者后续 AAAI 出版，后者的作者仓后续模型及新版不进 v1。两条以 CS New 直接定界，登记交叉佐证。
- CS #101 SDDM 不重列：[7 月 PMLR 同作者稿](https://proceedings.mlr.press/v202/sun23n.html) §4 同时已有去噪/切空间细化和多目标优化，[v1](https://arxiv.org/html/2308.02154v1) Table 1、4–5 的方向与约束是同一方案，Male→Female 仍有不胜的基线，未核出本窗可独立采用的更改。CS #207 卷积 Similarity Matching、监督与 LeNet 初始化由同作者 [7 月 ICML workshop 材料](https://icml.cc/virtual/2023/25805)公开，不借 08-07 arXiv 条目重列。量子模拟库 .01999、特定临床处理 .01929、单任务图分类 .02335 不按标题里的硬件/Transformer/检索当通用机制。
- cs.IR New #3 GEMRec 复用已通过的排除：生成结果排序不是部署路由。Cross #9 [DHS-ConvQA](https://arxiv.org/html/2308.02294v1) v1 提交 08-04 12:59:39Z、登记 08-07 01:02:32Z，后续 [Springer](https://link.springer.com/chapter/10.1007/978-981-99-7254-8_26)为 10-21。同作者[四月 CONVSR §III](https://arxiv.org/html/2304.07125v1#S3)已用结构化实体与 hard history selection 替代整题重写。八月多了单独 rerank、词标记及负例扰动，Table 3 去 rerank 的 QuAC F1 从 67.5 到 67.3，Table 4 的近主题异段负例说明定点噪声风险，不单列为新通用检索架构；缺等价预算或完全不同 reader 的验证。cs.IR Replacement #13 有可采用的具体冷/热设计增量，见下。

## 确版修订与按需

| 原榜定点 | 版本对照和本窗处置 |
| --- | --- |
| CS #320 2212.09196 | [v2](https://arxiv.org/html/2212.09196v2) 已有文本矩阵而非原始像素的限制；[v3](https://arxiv.org/html/2212.09196v3)把解析/解缠代价解释得更明显，并增强统计/方法披露。[出版记录](https://api.crossref.org/works/10.1038/s41562-023-01659-w) online 07-31；未核出本窗新的测试干预，不借新版强措辞重列。 |
| CS #341 2303.07992 | 08-04 10:25:35Z 提交 v2，与 v1 比新增多模型、分推理类型及新稳定性口径；见报告 §4，不重复评分。 |
| CS #346 2303.11098 | v3（提交 08-04 15:18:22Z）对 [v2](https://arxiv.org/html/2303.11098v2) 的确版渲染正文只检出 77.1→77.2 及版本标识差额；不将更晚 12 月 v4 的扩写混入。小数更正不变该日判断。 |
| CS #355 2303.16537 | [v1](https://arxiv.org/html/2303.16537v1)/[v2](https://arxiv.org/html/2303.16537v2) 对比，v2 扩写 Table 3 解释展示和与对照的说明，保留 ConceptNet 路径、图注意及 QA 人口；对模型内部推理的忠实性仍无独立干预。Table 4 的大/小 PLM 比较与增幅未改变，不跨到 2024 v3。 |
| CS #386 2306.06548 | [v3](https://arxiv.org/html/2306.06548v3) 对 [v2](https://arxiv.org/html/2306.06548v2) 的正文差额为代码数据仓地址与版号日期；前提非单调性的反例不在此次新增。 |
| CS #411 2308.01404 | [v2](https://arxiv.org/html/2308.01404v2) 不止引用/致谢：增加公开代码链接、重述未来研究，但与 [v1](https://arxiv.org/html/2308.01404v1) 的 18/24 配对结果及未直接观察组的证据边界一致。未增加现实推断所需对照，不重列，不复现具体玩法。 |
| CS #420 2308.01867 | [v1](https://arxiv.org/html/2308.01867v1)/[v2](https://arxiv.org/html/2308.01867v2) 归一化正文只检出版号日期差；不能把原有权重修正、舍入误差折叠和 MobileNetV2 结果算新增。 |
| cs.IR #13 2303.15595 | v2 08-04 14:42:02Z 提交，目标日精确而完整的 IR Replacement 给公开证据。对 v1 新增第三层与冷查询开销比较，见报告 §4；10 月 ICCV workshop 不是此次公开时钟。 |

## 机构和工件

- OpenAI RSS 实取 1470 条，未给本窗 GPTBot 声明。[08-07 04:00:31Z 的壳](https://web.archive.org/web/20230807040031im_/https://platform.openai.com/docs/gptbot)、[相邻 08-08 00:10:32Z 的壳](https://web.archive.org/web/20230808001032im_/https://platform.openai.com/docs/gptbot)均无正文。沿前者真实 script 依赖复原 [08-07 05:03:07Z 同部署主包](https://web.archive.org/web/20230807050307id_/https://openaiapi-site.azureedge.net/public-assets/d/a344a2af59/static/js/main.fd6d5999.js)，HTTP 200，解压约 1.45 MB，无 `GPTBot`、`robots.txt` 或目标路由正文；当代资产 403，不能用缺词证明当时没有该页。[有精确当日线索的媒体](https://www.seroundtable.com/openais-chatgpt-web-crawler-gptbot-35835.html)不是作者，[现行文档](https://developers.openai.com/api/docs/bots)没有首公开日期。本窗仅隔离，恢复相同构建的 docs 数据响应、有正文的同期档或作者发布记录再重开。
- Anthropic 名称相近的[文章](https://www.anthropic.com/research/influence-functions)和[新闻页](https://www.anthropic.com/news/studying-large-language-model-generalization-with-influence-functions)同为 08-08 家族；DataCite 显示 08-07 04:47:42Z 提交、08-08 01:58:55Z 登记，名义公告和登记均下一北京日。Google Research 八月末页日期 08-09、08-08、08-03；Meta FAIR 版册页 25 邻期是 08-10、08-06，博客和 DeepMind 官方域定点未定位窗内命题，非全站历史枚举。
- Qwen GitHub 主线候选 12 项，按实际 committedDate 重滤有窗内 5 项（两个合并及其内容、一个直接变更）。[#110](https://api.github.com/repos/QwenLM/Qwen/pulls/110) 14:50:17Z 删除旧 demo，[#111](https://api.github.com/repos/QwenLM/Qwen/pulls/111) 14:57:19Z 把 CLI 从 `chat(..., stream=True)` 换到 `chat_stream`；[ad66116f 固定 patch](https://github.com/QwenLM/Qwen/commit/ad66116fe5db6d7777965ccee2c1ed8fa165c896.patch) 13:06:07Z 改 demo 的会话历史保存和清理。只认客户端路径修复，不声称多用户会话隔离得到验证。当前 HF 7B/Chat 可见 main 历史最早只有 09-24，不用于改写 08 月模型首发。后续 18Z 的参数改动不属本窗。
- Anthropic Research/Alignment、DeepSeek、Kimi Blog、Z.ai、ERNIE、MiniMax、Seed Research 的精确 CDX 扩到 08-05 16:00Z 至 08-09 15:59:59Z 均无 200 捕获。ChatGLM2 主线此窗空，32K 的 KV 储存更改在 08-03 12:48Z；不外推其他 Z.ai 目录。Seed 论文 11/11、博客 0/0 均无下一页。Baidu 平台表和 Paddle ERNIE 窗内无条目。其余只保 §2 的具体原档缺口；混元未访问。
- llama.cpp 主线网页给 11 个相邻记录，按 UTC 复算 8 个窗内。#2372 的 [确版 patch](https://github.com/ggml-org/llama.cpp/commit/93356bdb7a324a8f6570f99d02af392cd4c45796.patch)、[#2372 元数据](https://api.github.com/repos/ggml-org/llama.cpp/pulls/2372)及 [release](https://api.github.com/repos/ggml-org/llama.cpp/releases/tags/master-93356bd)闭合；[#2529 patch](https://github.com/ggml-org/llama.cpp/commit/3d9a55181603e85a26378a850a14068034e5002d.patch)和 [release](https://api.github.com/repos/ggml-org/llama.cpp/releases/tags/master-3d9a551)证映射预读改顺着 CPU 驻留范围结算，发布 08:41:03Z。相邻 [60baff7](https://github.com/ggml-org/llama.cpp/commit/60baff7c8584ec369e53469cad5f92e102b1efe4.patch)只为 nbytes 补对齐；[#2416](https://api.github.com/repos/ggml-org/llama.cpp/pulls/2416) 07:52:57Z 合并 Metal 可靠性修改，未取到独立 tag 资产（404），不重演越界。#2544 RoPE 17:07:19Z 落窗外。其余通用构建、指针和 custom op 同步不作新模型路径。

## 两项具名补筛

- CS New #18 [ViT 偏向 v1](https://arxiv.org/pdf/2308.01948v1)：入选命题只限测量定义和表示读出条件。Table 2 的 CDA 在 BEiT 与 ViT-MAE 方向不一；Table 4 的数据来源脚注排除“同数据隔离目标”解释。Fig.5 正文和图注阈值冲突，不采用显著性断言。后续 ICCV 不改本窗 v1。
- CS New #84 [ParaFuzz v1](https://arxiv.org/pdf/2308.02122v1)：仅防御评价。§5 与附录 A 区分 48 个模型母集和 Table 1 的 24 个已标记模型，表中是逐模型对样本计数；#41 recall 66.7%、F1 79.4 对 ONION 75.1，真实 F1 反例是 #46 的 87.1 对 91.9。只将不稳定当待核信号，正常改写有误报；没有保留任何攻击样例、工具参数或规避复现内容。

## 独立来源与排除回执

- 复用同日保存的两个 CS 原始响应并独立解析，首份解码后 856,611 bytes，SHA-256 `59c9e422cc7ca1e465845f5537fd823de9024b5dd6607609c90f1bb433cedd92`。两个响应的 421 项按序全同，段头均 Mon 7 Aug；#231 是 MM-Vet，CS #167 是 DHS-ConvQA，CS Replacement #353 是 2303.15595。实时 cs.IR 回放不同修饰/URL 均 429，不声称由此重复取到 15 条；v2 的时间排序和确版证据不靠一份不可读的实时页面。DataCite 本窗独立重取 583/583 `findable`、无第二页，仅审具名与题摘同义词切片，不作三栏替代。
- 重取 Seed `x-tt-locale: US`，论文 11/11、博客 0/0，`has_more=false`；按 `ArticleMeta.PublishDate` 转北京的最近两侧是 06-13 和 08-28。默认 locale 另有 200/空，不能当同一口径。核 Anthropic 作者页的标日是 08-08，Qwen 固定 patch 仅当前会话历史管理且日期落窗。重读当窗 llama.cpp 的八条 committer 记录；#2529 固定补丁改变 mmap 预读的范围兑现，但未改权重合同、offload 语义或建立可迁性能，仍按局部修复；#2416 保合并身份与局部修复，不扩大安全技术内容。网页壳、旁证与 release 日期字段各按其用途，未恢复的原档仍留 §5。
- 样本：重读模型推荐 GEMRec 的 §§3/5（离线生成结果评价不是生产模型调度）、DHS-ConvQA §§4.2–4.3 Tables 3–4（去 rerank 67.5→67.3 与裁整轮的较大差额分开，旧机制有四月 CONVSR）；对照 SDDM 七月 PMLR 的双阶段设计和 ICML workshop 的 Similarity Matching。按具名修订回读上表六组 v1/v2 或 v2/v3 的正文差额；小数、书目信息、未来建议或同一测试协议的重述不独立准入。没有再扫整个 421 项或将 583 条登记逐篇当候选，未查看的分榜和机构研究记录不授权无遗漏断言。
