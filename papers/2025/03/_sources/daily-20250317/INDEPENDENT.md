# 2025-03-17 Daily 独立复核

复核者：独立复核 Codex（本日非作者）

## 窗口与百度准入

- 北京 2025-03-16 周日对应 UTC `[03-15 16:00, 03-16 16:00)`、美东 `[03-15 周六 12:00, 03-16 周日 12:00)`（EDT）。实读 [arXiv 2025 官方固定版日程](https://raw.githubusercontent.com/arXiv/arxiv-docs/46793211923f3e84140efe04524a250a93b2577b/source/help/availability.md)：上一档美东周四 20:00 是北京 03-14 08:00，下一档美东周日 20:00 是北京 03-17 08:00。新稿、交叉及替换不在本窗常规公告；不扫相邻榜、不用 Catchup，也不以此否定机构发布。
- [百度署名 03-16 通稿](https://www.prnewswire.com/news-releases/baidu-unveils-ernie-4-5-and-reasoning-model-ernie-x1--makes-ernie-bot-free-ahead-of-schedule-302402490.html)的 `04:36 ET` 是北京 16:36，两款当日均进入文心一言。逐行核 [千帆官方模型更新表](https://cloud.baidu.com/doc/qianfan/s/Kmh4stnjp)的 2025 年 3 月：`ERNIE-4.5-8K-Preview` 是 03-16 上新的 `推理服务API V2-对话Chat`；03-21 是图像理解请求新增 `detail`，不是同日字段。通稿写 X1 千帆 API 后续上线，预告价也不证明已可调用。原表的调用文档现跳通用入口，不从当前接口反推当日支持的全部模态、参数或上下文。
- [FlashMask exact v1](https://arxiv.org/abs/2410.01359v1)已有列向稀疏掩码表示、避免显式二次空间与跳过掩码计算的边界；[DOI](https://api.datacite.org/dois/10.48550/arXiv.2410.01359)的 `findable` 上界是 2024-10-03 UTC，非 03-16 新机制。通稿标题级的异构 MoE、时空压缩、思维与行动联合训练、多面奖励，未区分本轮如何路由、压缩、收集轨迹或分配奖励；厂商比较、价目和工具清单没有给可改变的一条系统设计判断。可用 API 是交付变化，但所核接口无独立的新执行、兼容性或权限机制可采用。排除不是因为没论文或没开权重。
- 复核 [06-30 开源官文](https://ernie.baidu.com/research/posts/ernie4.5/)及 [06-30 UTC 的技术报告 PDF 原回放](https://web.archive.org/web/20250630183037id_/https://ernie.baidu.com/blog/publication/ERNIE_Technical_Report.pdf)：归档正文实际 27,382,069 bytes、72 页，SHA-256 `0d508d9d5e27ece15434f0fec5f38e59fdad69d5a5cb192356aaf64aa9737ee8`。PDF 封面署 06-29，不把署日或抓取时刻当公开起点；06-30 官文实际链接报告和开源制品。实读 PDF §2.1 / pp. 5–7 区分文本、视觉各自路由与共享专家，§3.4 另有路由正交损失和 token 平衡，明确超出 3 月通稿。确认同家族的后续技术披露与权重事件；没有本窗证据给这套实现与 8K Preview 做逐项等同，不回填为 03-16 已知。旧 `/blog/zh/posts/ernie4.5/` 现跳首页，回执用可读官文的新路径。

## 来源切片与排除抽检

| 切片 | 实际复核与停止 |
| --- | --- |
| Google | 解包 [03-20 Publications 原件](https://web.archive.org/web/20250320200151id_/https://research.google/pubs/) 270,417 bytes，按 `row-card__heading` 的文章链接去重，15 卡，末卡 SSDTrain。五个主线题名回精确 arXiv 家族，核到 DataCite `findable` 登记上界（以下是 UTC 日期，非宣称精确公开时分）：[From Few to Many](https://arxiv.org/abs/2502.00330v1) 2025-02-04、[TokenFormer](https://arxiv.org/abs/2410.23168) 2024-10-31（下一版 2025-03-24 才提交）、[Keep Guessing](https://arxiv.org/abs/2410.15466v1) 2024-10-22、[广告图像审核](https://arxiv.org/abs/2412.16215) 2024-12-24、[SSDTrain](https://arxiv.org/abs/2408.10013) 2024-08-20（v2 在 2025-02 已提交）。没有本窗新公开或重大修订的证据，首页露出不能替代公开。以首卡生产力量表及乳腺摄影实施研究代表抽查其余主题，不逐篇扩审；[Google Research 月表](https://research.google/blog/2025/03/)和 DeepMind 后档仅作近窗切片，未来会期不计公开。 |
| OpenAI / Anthropic | 读 OpenAI 历史 Research 的 9 张真实卡（03-10 至 01-31；抓取在本日北京 21:02，不覆盖余下三小时），并逐条解析官方 News RSS 的 1,434 个 `pubDate`；03-14 09:00 GMT、03-18 00:00 GMT 夹住本窗，零 RSS 条目。实解包 [Anthropic 03-19 Research](https://web.archive.org/web/20250319161904id_/https://www.anthropic.com/research) 342,784 bytes，读取近窗 `publishedOn=03-13T16:00Z`；04-04 News 至近邻 03-13/03-19，非技术资源更新时间不计。结论限所读入口。 |
| Meta / Seed 与其他官源 | Meta 历史 Blog 与 FAIR p9 作近窗检查；[Subobject-level Image Tokenization](https://ai.meta.com/research/publications/subobject-level-image-tokenization/)为 03-13 官卡，[reWordBench](https://ai.meta.com/research/publications/rewordbench-benchmarking-and-improving-the-robustness-of-reward-models-with-transformed-inputs/)为 03-17 官卡；后者 03-14 UTC 是 arXiv 提交而非公开，最快常规档也到北京 03-17。Seed 原件的 ClassDiffusion 与 FlexWorld 为北京 03-14/03-17；Qwen p3、DeepSeek API 与 Kimi Blog 只认各邻接和已读范围；小米首代是 04 月具名边界，不外推其他团队或全仓。 |
| 终态保留 | ERNIE 具名接口和通稿可证，历史技术目录仅 06-30 后档；智谱、MiniMax 的历史技术目录恢复跨到 2026，现行目录、仓对象和 News 不替代目标日。由本日协调者取得同窗带日期技术原件或可夹窗官方目录时单项重开。混元未访问，只有用户可恢复。上述缺失不用于正面证据、Books 或无遗漏断言。 |

## 整日结论

结论：通过

确认窗内有百度产品和交付事件，但不满足长期机制准入。规定来源的有界检查未发现确定漏项，候选 0，无 Books 改动。此判断不包括未恢复历史目录，也不声称全网无遗漏。
