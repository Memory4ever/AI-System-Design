# 2023-12-27 Daily：独立首批准入校准

复核者：`01a25b22-0d3a-7032-a3dc-dc7be61cbeec`（非本日作者）。
核查时间：2026-12-09T22:33:45+08:00。
结论：首批的 Qwen 主支合入准入成立，两组代表排除维持；**须明确它不是 12-26 首次公开的 PR，并补一条千帆窗口内原始文档事件。** 不签最终验收。

## 窗口和覆盖

- 报告前一日 12-26 BJT 等于 UTC [12-25 16:00, 12-26 16:00)。[同期规则](https://raw.githubusercontent.com/arXiv/arxiv-docs/f5ae15ba6afd7151d45e950355595a2fc0875458/source/help/availability.md) 所列 12-25 周一 EST 假日对应 12-26 BJT 名义批次。独立重放 [05:19:11Z](https://web.archive.org/web/20231226051911id_/https://arxiv.org/list/cs/new) 和 [15:48:39Z](https://web.archive.org/web/20231226154839id_/https://arxiv.org/list/cs/new) 实见同一 Mon 25 榜，两个 510 项序号/ID 序列相同（309 New、40 Cross、161 Replacements）。已恢复上一期榜，不重筛旧日、不把它用作业内零发布证明。
- 独立执行 [DataCite 全窗登记查询](https://api.datacite.org/dois?query=doi%3A10.48550%2Farxiv.2312.%2A%20AND%20registered%3A%5B2023-12-25T16%3A00%3A00Z%20TO%202023-12-26T16%3A00%3A00Z%7D&page%5Bsize%5D=1000)，HTTP 200，`meta.total=0`、无下一页。实际重放和日程提供常规榜边界，登记空只补充，不证无延迟登记、订正或站外发布。
- [作者报告](../../27/README.md) 自列多项可执行的机构覆盖工作，尤其 Meta 后半月、Qwen 公告/产物、Seed 历史 API、百度原始日志；本回执不签它们终态。小米可用 [官方披露](https://ir.mi.com/static-files/ad8fe815-6b9f-4ee5-bd3c-5a83c1c76f9a#page=3) 核对同名 MiMo 于 2025-04 首发，再判本窗不适用。混元仍维持暂停。

## 逐项校准

| 材料 | 结论 |
| --- | --- |
| [Qwen #606](https://github.com/QwenLM/Qwen/pull/606)、[主支合入差分](https://github.com/QwenLM/Qwen/commit/54bca4fcd6c6ae00fd7fe03fc4d33a147087afe4) | **保留为 12-26 的主支合入事件**。GitHub PR 时间线显示 11-09 已建 PR、12-26 07:25:45Z 合入；精确补丁作者时钟也是 11-09；不是首次公开设计或正式 tag。变更仅在启用时给参考 HTTP demo 装入可选 Basic Auth 中间件，居于 API 信任入口；不声称覆盖所有 Qwen 服务、提供用户级授权或生产隔离。单 owner 建议 `PLATFORM-GATEWAY`（Ch62），Ch72 不重复拥有。该边界值得作为窄兼容性事实处理，不从安全标签反推架构或高分，不复现攻击。 |
| [Qwen-VL 21abff81](https://github.com/QwenLM/Qwen-VL/commit/21abff81b2d2ecd893795ac8c49fb72b3e6ce5f3)、[5ffae05a](https://github.com/QwenLM/Qwen-VL/commit/5ffae05ab30fa45f6b9c09541feadc4821e8e6ba) | 两个原补丁可读，前者改变 web demo 的分段展示、调用已有 `chat_stream`，后者修改 demo 依赖。支持范围内贡献排除：既非新增生成执行机制，也非实测引擎性能变化。 |
| [ChatGLM3 部署示例](https://github.com/zai-org/ChatGLM3/commit/2ed3a442faf2063ffbd577f47f2909f110254186)、[版本固定](https://github.com/zai-org/ChatGLM3/commit/875fac3eca4919804b9c5a915bb1610a7dc63a2d) | 原补丁证实移动/新增部署指导和固定版本；触发原 [TensorRT-LLM v0.7.0 upstream](https://raw.githubusercontent.com/NVIDIA/TensorRT-LLM/v0.7.0/examples/chatglm/README.md)，已有各 ChatGLM3 型号与并行部署示例，维持排除。不把可查安装手册当新的 kernel 或模型运行证据。 |
| [OpenAI Preparedness](https://cdn.openai.com/openai-preparedness-framework-beta.pdf#page=1) | 12-18 版事件窗外；不重收本窗。 |

覆盖到 DISCOVERY 首批 1 个拟入选、3 组代表排除（含窗外），并定点检查已触发的 upstream。没有独立完成报告的证据或 Books 审阅。

## 应补的机构命中

[千帆 2023-12 官方原日志](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj#2023%E5%B9%B412%E6%9C%88) 在 12-26 明列 ERNIE 3.5 和 ERNIE-Bot-8K 的 function 示例说明，加入正常触发与不触发的例子。先在源记录登记为**已有接口的文档增补**；当前证据未给 API 语义、版本兼容或执行行为差分，可说明窄排除或“仅报告”理由。仅补这条和直接相关的历史字段，不能把当前云文档行为倒填。Seed 请另走官方 2023 API 的实际 locale 响应并如实记录缺页，不能以当代 HTML 作无命中。
