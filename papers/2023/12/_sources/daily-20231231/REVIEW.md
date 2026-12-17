# 2023-12-31 Daily：独立验收

主对话复核，非本日报作者。承接[首批准入校准](CALIBRATION.md)，只核 BJT 12-30，没有重做 12-29 来源窗。

- **常规 arXiv**：对保留在临时区的 [早档](https://web.archive.org/web/20231230035255id_/https://arxiv.org/list/cs/new)与[近右界档](https://web.archive.org/web/20231230154807id_/https://arxiv.org/list/cs/new)重算哈希分别为 `82faaac8ab6693c4e8fb9d7236ed2078085409f77282e2521740fb0964049ae3`、`8e6979bedf38c1aa060eb462b62aef5cfe19cfbbe989a2ba884d62b1bfcb159d`。两份独立解析均有 754 个编号和相同顺序（首 `2312.16174`、末 `2312.16154`），`Fri, 29 Dec 23`；复取 [同窗注册检索](https://api.datacite.org/dois?query=doi%3A10.48550%2Farxiv.2312.%2A%20AND%20registered%3A%5B2023-12-29T16%3A00%3A00Z%20TO%202023-12-30T16%3A00%3A00Z%7D&page%5Bsize%5D=1000) `total=0`。只排除常规 CS 新榜，非旧 754 条逐项排除、亦非全源零。
- **代表排除与 Books**：实取 [6d3a5c7 确版补丁](https://github.com/zai-org/ChatGLM3/commit/6d3a5c749804f8cf9ddd68858f2332f2ba00e81c.patch)，日期 `2023-12-30 13:24:37 +0800`，仅增 Compose 与整理两处依赖。GPU 预留、挂载路径和启动顺序不构成新的模型服务、并行或资源隔离机制；不推运行兼容、安全或 Docker 已执行。无入选和 Books 写入，不需要从这个例子造新原则。
- **来源与停止点**：重取 [DeepMind p7](https://deepmind.google/research/publications/page/7/)确认 2023-12-25／2024-01-04 的跨窗空段；回读作者和首轮非作者对 [OpenAI 近窗旧索引](https://web.archive.org/web/20231227091543id_/https://openai.com/research)、[千帆日志](https://ai.baidu.com/ai-doc/WENXINWORKSHOP/Dlfmc9dxj)与 Seed US 11/12 差额的记录；它们不能承担其他日级论文、缺失的目录对象或完整机构目录的结论。不重抓已有限边界的每个机构查询；仅按 §2 和发现记录支持已检查的具体入口。未找到要新增的按需事件；混元仍暂停。缺档等列 §5，未计正面证据或完整历史覆盖。
