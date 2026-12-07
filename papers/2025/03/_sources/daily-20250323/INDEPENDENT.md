# 2025-03-23 Daily：独立复核

复核者：主协调 Codex（当日作者为 Harvey）。只验北京 2025-03-22 的既定窗口和应处理来源；未用 Catchup、未访问暂停源、不外推全网召回。

## 公告与日期

- 独立实取并读 [2025 年有效的 arXiv 公告日程](https://raw.githubusercontent.com/arXiv/arxiv-docs/46793211923f3e84140efe04524a250a93b2577b/source/help/availability.md)：目标北京日是 EDT 周五 12:00 到周六 12:00（不含），前后普通批次在周四、周日 20:00。独立取得 [窗内](https://web.archive.org/web/20250322000059id_/https://arxiv.org/list/cs/new) 1,455,981 bytes 和[窗后、下一批次前](https://web.archive.org/web/20250324000527id_/https://arxiv.org/list/cs/new) 1,488,746 bytes，均为 HTTP 200 但随后下载超时；整份响应的 SHA 未复得，不冒全量下载。两段共同前缀逐字节相同，实际页头均为 Friday, 21 March 2025，New 469、Cross 45；作者另实取的全响应、完整段数及留存结果见 [DISCOVERY](DISCOVERY.md#arxiv-公告日期)。日程与跨窗实见同一旧榜足以支持「无正常新批次」，不把旧榜数当当窗观察量；仅凭明确例外官榜或公告定点重开。
- 独立重算 [OpenAI 官方 RSS](https://openai.com/news/rss.xml) 的 1,434 条原始 item，目标 UTC 半开窗 `[03-21 16:00,03-22 16:00)` 零命中；同窗对应后、前的历史 Research 卡由作者原档限定。[Qwen 官博 p3](https://qwenlm.github.io/blog/page/3/)和 [FAIR Publication p9](https://ai.meta.com/results/?content_types%5B0%5D=publication&page=9)直接读到 03-06/03-24 和 03-17/03-24 两侧，不将它们当机构历史全覆盖。

## 代表排除与覆盖边界

- 独立确认 [Seed 机构论文 API 第 2 页](https://seed.bytedance.com/api/get_article_list_v2?article_type=1&publish_year=2025&order_desc=false&count=20&page_token=20)的实取值 40,489 bytes、15 个真实条目，SHA-256 `4065107a17b3b9e47bfd513dcc004c373d86b2d321a5b4a45d2300e41e4c938e`，语言参数为英文。时间相邻 ID216 / **243** / 246 分别是北京 03-20 / 03-22 / 03-24；技术文章类型首屏是 17 条，保作者的两页夹窗。ID243 [SeedVR 官卡](https://seed.bytedance.com/en/public_papers/seedvr-seeding-infinity-in-diffusion-transformer-towards-generic-video-restoration)确实当日有目录事件，不是假定周末零活动。[v4 版史](https://arxiv.org/abs/2501.01320v4) 是 03-22 提交非公告；实读 v3/v4 的摘要、主方法和代表对照，早版已有分窗设计，v4 保主对照且省去 v3 的 HTML 补充细节，不提供新机制或操作约束。只做请求的日期/技术变化比对，未遍历附件或复现。
- 核 [TensorRT-LLM 维护者原公告](https://github.com/NVIDIA/TensorRT-LLM/discussions/3047) 的 03-24 显示日与实质内容，是内部先行转为直接进 public main；作者原 HTML 字段折北京 03-25，均窗外。README 历史短标签不能证明 03-22 新 kernel 或新兼容语义，两个带日期版本和根许可的定点证据同样不能支持该主张。作者查到的 AMD 日时字段和官文一致归窗前，不能用相关报道重定。确认这些有纠错风险的排除不入 Books。
- 对照 §2 与 [分源实录](SOURCES.md)：14 条应查行、1 条真实触发、1 个表外具名源位置齐全。按层抽检的来源是官榜/RSS、带日卡片（Seed/Qwen/FAIR）、具名发布（TensorRT-LLM/AMD/SeedVR）；其余条目核作者停止依据，不重扫当日所有现行列表。DeepMind p3 夹窗不代 Google Research 单独目录；Anthropic、FAIR、智谱、ERNIE、MiniMax 各旧站缺档不当零命中。没有可执行的剩余当窗核验；必要外部原件缺失按日报 §5 明确隔离，新证据到达只定点重开。独立同意在这一有限范围内零候选、零 Books 改动，不等于所有原始来源完整或无遗漏。

结论：通过。
