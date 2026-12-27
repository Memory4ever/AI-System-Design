# 2023-03-01 Daily：原始来源与首批准入

北京时间 2023-02-28，UTC `[02-27 16:00, 02-28 16:00)`。分区作者只处理此窗；不动邻日日期。原始材料在 `/tmp/asd-0301.btaparav`。

## 检查范围和原件

- [CS 同窗 CDX](https://web.archive.org/cdx/search/cdx?url=arxiv.org%2Flist%2Fcs%2Fnew&from=20230227160000&to=20230228155959&output=json&filter=statuscode%3A200)与两个 Availability 探针定位 [02-27 23:12:26Z 原页](https://web.archive.org/web/20230227231226/https://arxiv.org/list/cs/new)：实际版头 Mon 27 Feb、Thu 23→Fri 24 收件，New/Cross/Replace #1/#207/#249 至 #422；并非 Tue 28 Feb。独立的 cs.CL 回放索引也只到 02-27 21:57:33Z，实页重试失败，不能用索引判断日头；15:40Z Availability 外包 JSON 实报超时。本窗缺 Tue 28 Feb 原始 New/Cross/Replace 或同期公告邮件，不使用 Catchup。
- 标准页 1/4 读到 total=1221，2/3/5 发生超时；改用同查询范围的 [字段投影与 650 条分页](https://api.datacite.org/dois?client-id=arxiv.content&query=registered%3A%5B2023-02-27T16%3A00%3A00Z+TO+2023-02-28T15%3A59%3A59Z%5D&fields%5Bdois%5D=doi%2Ctitles%2Csubjects%2Cregistered%2Cstate&page%5Bsize%5D=650&page%5Bnumber%5D=1)，两页实获 650/571，唯一 1221。按语言生成、长文/跨模态、训练/推理计算及普通 Agent/机器人机制查题名和邻域，再读具名 v1 完整题摘，不逐条扩审。
- 本日 Atom 与 Meta Newsroom 实返空；FAIR 同窗 CDX 定位 02-28 05:57:31Z 但普通回放与 identity 重试 TLS 失败，留可读正文和真实分页；Anthropic 最新近在 03-09，Google Pubs/DeepMind 近邻接口返回实际超时。OpenAI 官方 RSS、GLM-130B/ERNIE 具名分支原返回已取，后续把日窗与机构题录限制补进报告。Hunyuan 按用户暂停未访问。
- 定点恢复结果：[cs.CL 02-27 21:57:33Z](https://web.archive.org/web/20230227215733/https://arxiv.org/list/cs.CL/new)重试 HTTP 200，实际标题仍为 Mon 27 Feb、同批收件 Thu 23→Fri 24；New #1–25、Cross #26–34、Replace #35–49，不能补 Tue 28 Feb。该实际旧榜也不展开成题摘队列。
- [FAIR 本窗首页 02-28 05:57:31Z](https://web.archive.org/web/20230228055731id_/https://research.facebook.com/publications/)普通与 identity 重试均 HTTP 200；identity 原字节 SHA-256 `bc776d9df6616e28ffbb7307bd9595f6f3d10e39a8f8359fee6da042d3fb50f6`，实取十卡。卡片标签 02-28 的 ArchRepair 同题 [arXiv v1](https://arxiv.org/abs/2111.13330v1) 已在 2021，首页标签不改原归属；其它先按时间及主线边界辨认，未展开无关或受限题摘。[实际 Load More](https://web.archive.org/web/20230228055731id_/https://research.facebook.com/publications/page/1/?s)落到 02-06 11:52:15Z，不能补同窗后页。需要同窗可读取的分页/筛选目录或带日期具名正文才再开，不因首页已读断言机构无发布。

## 首批拟入选

仅限普通 AI、实验、训练和防护机制，不打开无关用途或复现不安全部分。下表逐项核 arXiv v1 唯一提交戳与该 DOI 登记（`arxiv.content/findable`，登记日 02-28 UTC）；按历史 EST 正常发布时间最早界 02-28 01:00Z 与登记之间仍是北京同一日。不是全球首次公开或逐篇公开钟点。

| 精确 v1 | 提交 UTC → 登记 UTC | 实质主题与拟审边界 |
| --- | --- | --- |
| [SpikeGPT](https://arxiv.org/abs/2302.13939v1) | 02-27 16:43:04 → 02:40:42 | 时序稀疏脉冲隐藏状态与线性序列处理改变可用算术，须将数字操作数、硬件能量模型和实测吞吐分开；v1 与较晚版本声明不同，不混用。 |
| [Diffusion-BC](https://arxiv.org/abs/2302.13335v1) | 02-26 15:40:09 → 02:25:37 | 把离线专家行为分布放进 BC 学习约束，而不是上线用扩散器直接逐项发动作；按普通连续控制数据核权重/专家质量及仿真退步。 |
| [Kosmos-1](https://arxiv.org/abs/2302.14045v1) | 02-27 18:55:27 → 02:43:14 | 从头混训交错图文、对齐图文和单模态文本，把多模态 token 纳入一个因果模型；重点看纯文本混训代价、跨模态迁移的有界对照和 OCR-free 的输入条件，不把种种榜单汇总成模型保证。 |
| [Navigating the Grey Area](https://arxiv.org/abs/2302.13439v1) | 02-26 23:46:29 → 02:28:10 | 自然语言确信标记改变答题和校准，并非置信度无损读出；只查普通 QA，分开提示语言、输出不确定性和答题/校准的受控变化。 |
| [Semantic Mechanical Search](https://arxiv.org/abs/2302.12915v1) | 02-24 22:01:20 → 02:15:16 | 用语言先验和视觉位置缩小普通货架的遮挡搜索，语义关联不能取代几何可达性；只限厨房/办公室等普通物体、数据与评测合同，不推广为行动许可。 |
| [Localizing Moments in Long Video](https://arxiv.org/abs/2302.13372v1) | 02-26 18:19:24 → 02:26:31 | 将粗粒度候选裁减与细定位拆开，改变长视频的召回/计算组合；核门控错删和跨后端收益，不复用任何影音内容。 |
| [Systematic Rectification](https://arxiv.org/abs/2302.14003v1) | 02-27 17:47:53 → 02:42:13 | 仅审防护：单独的小监督器按完成序列风险重权候选 token，区别词面屏蔽和全量重训；核受测 endpoint 是否给概率和质量反侧，不涉及规避样例。 |
| [Differentially Private Diffusion Models](https://arxiv.org/abs/2302.13861v1) | 02-27 15:02:04 → 02:38:45 | 只评价防护及通用 CIFAR-10：公开基础模型与隐私预算下继续训练、随后生成不同数量样本；区分可重复后处理、训练预算与度量，不打开临床数据或开展破坏隐私目标。 |
| [Behavior-Tree-Based Task Generation](https://arxiv.org/abs/2302.12927v1) | 02-24 22:53:10 → 02:15:33 | 仅普通任务的层次化候选树及案例级验证分界：生成树可结构化，不确保动作可达、权限或稳定运行；须核提示消融与有限场景前提，不做开放自治落地。 |

分层：视觉补语音稿 [2302.14030](https://arxiv.org/abs/2302.14030v1) 的掩去语音词及 ALFRED 合成指令只证明局部插补，不外推真实噪声或通用评估；暂只核若有反事实能分开视觉捷径与闭环实际成功才纳入。Transformer 推理综述为已有机制分类，阅读/传统情感或个别任务适配未找到新项目决策，不制造配额。不打开不在允许范围的机制和实验。

**LLaMA 去重触发：** 2302.13971 v1 的 arXiv 事件联合界确在本窗（02-27 17:11:15Z 提交，02-28 02:41:27Z 登记），但 [Meta FAIR 官方在 02-24 16:09:19Z 的实际回放](https://web.archive.org/web/20230224160919id_/https://research.facebook.com/publications/llama-open-and-efficient-foundation-language-models/)已经有同题摘要和作者 PDF 路径；[Meta 发布页](https://ai.meta.com/blog/large-language-model-llama-meta-ai/)是日期级且披露受控研究开放。该证据证明核心披露早于本窗，不解决 02-24/25 北京交界的最早公开下界，不据此移 02-25/26。只在 arXiv v1 相对先前官方确版有实质不同的证据时考虑采用同家族更版，不重列机制或误称无条件权重授权。

**确版差分补查：** 从上文 FAIR 具名路径取当前官方 [Meta PDF](https://research.facebook.com/file/1574548786327032/LLaMA--Open-and-Efficient-Foundation-Language-Models.pdf)，另取独立的 [arXiv v1 PDF](https://arxiv.org/pdf/2302.13971v1)，均 HTTP 200、27 页；原件与 PDFKit 提取在本日缓存中。去 arXiv 水印并对照换行后，§2.4 由泛指 xFormers 的有效 causal attention 改为明说 backward 来自 Dao 等人；两稿均已有不保留注意力权重、跳过因果掩蔽位置的解释和同一训练速度上下文，不把表述细化当新内核或新测量。§5.2 删除年龄、性别各约六点的比较说法，Table 12 行逐字一致，两稿均保留对应类别方向；宗教列 79.0 vs 68.6 是 10.4 **百分点**，不能因 v1 正文的百分号解释为相对比例。未发现新的实验表、受测条件或改判方向；拟作为同家族排除下的归因和原表边界记录，送独立复核。如发现当时真正不同的官方 PDF、数值更正或新实验证据，仅重开此家族。当前 Meta PDF 不证明历史部署时间，也不证明与历史 PDF 字节相同。

首批校准和具名机构补证待办；尚未进入整日报验收，没有 Books 写入。
