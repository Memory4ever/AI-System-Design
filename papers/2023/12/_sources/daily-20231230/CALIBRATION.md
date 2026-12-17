# 2023-12-30 Daily：独立首批准入校准

- 复核者：Codex 01a25b22-0d3a-7032-a3dc-dc7be61cbeec（非本日报作者）。范围：[首批发现](DISCOVERY.md)；只做准入校准，不签 §6，不审定全文结论或 Books。
- 来源窗：北京时间 2023-12-29 全天，即 `[2023-12-28T16:00:00Z, 2023-12-29T16:00:00Z)`。同期规则的 12-27 ET 假日不能移植到本窗；12-28 ET 20:00 的名义时刻落本窗。分别重放 [05:06:06](https://web.archive.org/web/20231229050606id_/https://arxiv.org/list/cs/new) 与 [15:33:01](https://web.archive.org/web/20231229153301id_/https://arxiv.org/list/cs/new)，两份均为真实 Fri 29 Dec 页，同序 754 个 ID：New 413、Cross 70、Replacement 271。覆盖边界仅为可重放的这份 CS 实榜。
- 独立重跑 [DataCite 登记查询](https://api.datacite.org/dois?query=doi%3A10.48550%2Farxiv.2312.%2A%20AND%20registered%3A%5B2023-12-28T16%3A00%3A00Z%20TO%202023-12-29T16%3A00%3A00Z%7D&page%5Bsize%5D=1000)：两页 1000+78，ID 去重仍 1078；对照 2312.17173 的 registered 为 03:16:31Z。登记不等于公告，不外推到相邻月份 ID、其他榜或机构；提交日期也不单独作公开日期。

## 可推进与须隔离

- 首批 13 项 arXiv New 的机制筛选可推进准确版本证据：#22、#44、#57、#69、#98、#129、#159、#207、#224、#294、#398、#404、#409。#69 仅写对数据污染的防御性测量边界，不能由检测结果直接证明哪些样本进入训练；#224 是定制图像 DNN 服务，不能外推为 LLM serving；#129 不属于暂停来源。#15、#269、#334 的领域应用代表排除保留；不由三例推算全表。
- #478 机制可进入证据，但其明确是 Cross，不是 New。已证当日 arXiv 公告及 v1 DOI；[OpenReview 同题记录](https://openreview.net/forum?id=7QRaAfbium) 有 NeurIPS 2023 workshop 线索，公开访问挑战未能核验早期正文发布时间。先隔离首公开结论；恢复条件是可访问的同期 workshop 接收页/正文及能对齐正文版本的公开时钟，不能用会议日期替代。
- [ChatGLM3 #669](https://github.com/zai-org/ChatGLM3/commit/26fd71412dbb9630268cb2f95080b1ea4b28b812) / [#670](https://github.com/zai-org/ChatGLM3/commit/6428a0754be6b6b5444675ea7128e136caa04e87) 合为同个本窗发布家族。直接 patch 中服务端请求对象显式接收 `tools`，`tool_choice="auto"` 仅在示例客户端出现；#670 主要为使用说明。允许写本地 demo 转接意图与兼容边界，不允许断言服务端兑现 tool_choice、完整流式工具协议、实际调用或权限保证。不执行攻击或不可信动作。
- [千帆同期更新记录](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj#2023%E5%B9%B412%E6%9C%88) 的 12-29 API 行明确只列 ERNIE 3.5/4.0 增加 `response_format`、用于指定响应内容格式；独立于 ChatGLM3 版本。没有足够证据认定严格 schema、强约束解码或权限验证；移动端测试不单独增加机制。

首批准入不替代候选全文、替换版、机构缺口及 Books 独立复核；作者工作尚未结束，不签收。
