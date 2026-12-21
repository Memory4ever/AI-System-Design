# 2023-11-10 Daily：新增落稿独立复核

主线程非日报作者复核，北京窗口 2023-11-09；本次只核 Boyle 后到的实际稿、四条受影响比较和三项具名补筛，不重做 Noether 的原记录。复用 [同期原榜及分层抽检](INDEPENDENT_REVIEW.md#覆盖抽核与待作者处置)，核原榜的 New #69/#96/#110、Cross #288、Replace #350/#387/#391/#453/#484 与实际确版标题一致。

| 实际稿 | 必要原件、采用边界与判断 |
| --- | --- |
| #110 COVAP | [v1 §IV / Table VII](https://arxiv.org/html/2311.04499v1#S4.T7)：8 个实例 × 8 枚 16 GB V100、30 Gbps；GPT-2 的 overlap baseline/COVAP 28296.9/9635.4 秒、loss 1.922/1.937，BERT 729.8/336.4 秒、准确率 94.58/94.44。时间是整体受测训练时间，质量不是严格相等；落稿通过。[Ch36 通信压缩段](../../../../../books/part-04-training-system/36-distributed-training.md#通信压缩必须把编解码写进-critical-path)已按关键路径比较通信、编解码与收敛，不写相似规则或通用倍数。 |
| #391 MultiFusion | 实读 [v1 Table 2](https://arxiv.org/html/2305.15296v1#S4.T2) 与 [v2 Tables 2/6](https://arxiv.org/html/2305.15296v2#S4.T2)。旧版没有同模型纯文本臂，双对象双颜色 v2 纯文本/交错 21.66/58.35，纯文本 SD 29.92；动物子集两个 MultiFusion 条件均 21.38，不得只报主表。差额成立，但 [论坛原 note](https://openreview.net/forum?id=9ych3krqP0)的 `odate=1698949714875`（北京 11-03），当前 note 的 `mdate=1703095418530`，且同族会议附件已不可当时点固定证据。本次不给该表的本窗正面证据或 Books 判定；保留原 arXiv 事件日期。只需取得可绑定 11-03 的固定附件或独有本窗增量证据重开。 |
| #484 Long Meeting Summarization | [v2](https://arxiv.org/html/2310.19233v2)无该附录；[v3 App. A.1 Table 5](https://arxiv.org/html/2310.19233v3#A1.T5)的 862 个 MeetingBank 片段中，GPT-4 重汇总/截断 ROUGE-L 18.93/18.68、ROUGE-2 10.85/10.87；GPT-3.5 的 ROUGE-L 由 18.31 降到 17.52。版本增量、成对且非同向的结果及仅报告判断通过；词面分数不能取得 Ch75 的事实保真判断权。 |
| #387 Generation Robustness | [v1](https://arxiv.org/html/2305.14453v1)主要是分类，[v2 Tables 2、4](https://arxiv.org/html/2305.14453v2#S4.T2)加入生成。GPT-2/T5 的 XSum 干净 ROUGE-L 0.209/0.283；相对分母各自独立，同一对照的保持率 .94/.98，SQuAD 的 ROUGE-1 对应 .91/.98。仅验防御侧基线和比值计算，不记形成变体的操作。独立证据与 Ch66 报告内处置通过，不据此批准生产选型、安全或语义保持。 |
| #69 FCVP | [v1 Table II](https://arxiv.org/html/2311.04390v1#S6.T2)：十人重复 24 次、两种衣物，覆盖 .81/.71、约束违例量 .089/.39 N；均为试验统计和特定量，不是最大力或受伤率。通过只报告职责拆分与测量，不采用控制细节、动作或安全承诺；Ch26 无需重写。 |
| #96 SAFE | [v1 Table III 与 Fig. 5](https://arxiv.org/html/2311.04464v1#S4.T3)：ViT-B/16 16-shot，SAFE 的原域/Sketch/R 74.2/50.2/78.1；额外 adapter 75.2/49.8/77.4，不同分布方向不一致。零样本 CLIP 与训练读出不同，不能用作只换某 pooling 控制。实稿及 Ch23 仅报告处置通过。 |
| #288 Blurry Video Compression | [v1 §4、Fig. 3(c)/5](https://arxiv.org/html/2311.04430v1#S4.F3)：10.80/7.86 是曲线两个端点跨码率的 dB/Bpp，不是各点的 PSNR 增量。不同重建对象使用不同参考，定性图不验未经观测的原图；该归属和 Ch23 不添新机制通过。 |
| #453 TextBind；#350 MarioGPT | [TextBind v3 Table 4](https://arxiv.org/html/2309.08637v3#S6.T4)的 MIM/LLaVA 均分 3.39/2.93、平均分至少 3 比例 .70/.89；[v2 Table 4](https://arxiv.org/html/2309.08637v2#S4.T4)是多轮指令和响应多样性，校正后正文区分通过。[MarioGPT v2 Table 3](https://arxiv.org/pdf/2302.05981v2#page=5)已含 scratch/adapter 等 200,000 样本设置；[v3](https://arxiv.org/pdf/2302.05981v3#page=6)仅重列与小幅修数，未见设计同步改变，复用原排除。 |

该批回执要求作者同步一处 #391，不代整日。

## 改后与整日复核

- 读取作者改后的实际主表及证据段：#391 保留原链接和北京 11-09 的 arXiv 事件日期，明确隔离，不把数字作本窗贡献，不入 Books；#267 原隔离不动。33 个材料家族和 33 个证据小节逐项对齐，31 项有本窗正面证据，两个表内保留项不是完成审阅的新增贡献。七项旧通过、前序六项 New/Cross 与九项 Replace、DeepSeek #24/Oobleck、TextBind 改后及本轮后到六项的本窗正面证据加总 31；两项保留的定位与恢复条件均在 §5。各 Books 行为已有覆盖或仅报告，没有需要写前/写后收据的实际改书。
- 来源独核：重解原榜 gzip 得 SHA-256 `6ab60a8b6f4a9311609c165e37281315a5af346998dcd860ac87ac150420d202`，以 267/47/205 复对 CL/LG、系统、跨模态和评测主题边界，复用 Noether 的实际排除抽检（含 10 项和另 #459/#502）、当窗制品与名单内各来源停点。作者已消费七个漏查线索，已核 #350 旧表。未把历史宽榜变成全文队列，不重跑单分类回放；后续只以有效公告原件补实际覆盖的缺口。
- **OpenAI。** [同期研究载荷晚样本](https://web.archive.org/web/20231109072225id_/https://openai.com/research/_payload.js)与 [较早样本](https://web.archive.org/web/20231108165456id_/https://openai.com/research/_payload.js)只静态读取，均解码 199,791 bytes、20 个出版字段（2022-05-28～2023-10-03）；8 条 CDX / 5 个摘要，另外 3 个不同摘要重放未得有效正文（编码协商后仍为 503 或无可读正文）。[真实 Twill API CDX](https://web.archive.org/cdx/search/cdx?url=openaicom-api-bdcpf8c6d2e9atf6.z01.azurefd.net%2Fapi%2Fv1%2Fresearch-publications%2A&from=20231108160000&to=20231109155959&output=json&filter=statuscode%3A200)为同窗 4 条 / 3 个摘要，均实取 JSON：默认降序首屏 4/166（最新 10-03），language 关联首屏 4/29（最新 05-09），product/announcements 0；没有第 2 页或覆盖全天的捕获。RSS 的 Data Partnerships 单独由原公告收尾，不证明 Research 全覆盖。
- **Meta 与 Google。** [旧域 FAIR 本窗回放](https://web.archive.org/web/20231109061141id_/https://research.facebook.com/)实读 83,286 字节（HTTP 200，压缩传输 24,632 B），只六张旧精选论文卡和三条旧新闻；另外 4 个同窗首页捕获回放超时，确址 `/publications/`、`/feed/` 当窗 CDX 均实返空数组。没有把首页或空索引算完整覆盖。Google Pubs、DeepMind 新域 publications 当窗确址 CDX 亦空，复用当月博客、邻窗页面和只重开具名技术原件的条件。
- 余下日源均有实际入口与恢复条件；已触发 OpenReview 只接受原时间点附件或可核版本差额，不用现在的论文倒签早附件。暂停来源未访问；当前无未处理的可执行候选或 Books 动作。外部保留是范围限制，不支撑覆盖、证据、Book 采用或性能结论。此处独立整日通过只针对现有实际稿与上述恢复边界；未审阅全附件、代码或复现实验。
