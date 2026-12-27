# 2023-04-17：整日独立复核

复核者：主协调，非本日报作者。结论：通过范围内来源、具名代码排除及未定制品时间的隔离。

- 解压[同期原始 CS 公告](20230416.arxiv.20230416010459.html.gz)，三栏均 Fri 14 Apr，496 个有序主 ID，哈希 `c32cd5667739b9e031e14cd9c3b720705fc69058d84f32be846bff4ea1cf8a44`。[同期正式日程](https://raw.githubusercontent.com/arXiv/arxiv-docs/f5ae15ba6afd7151d45e950355595a2fc0875458/source/help/availability.md)、日窗边界与零登记辅证互相支持，没有把旧榜转当本窗。
- 独立实取 [GHArchive](https://data.gharchive.org/2023-04-16-13.json.gz)并解析事件 `28446363442`：`public=true`，官方 `THUDM/ChatGLM-6B`，主支 head `4f95c09a3b505a5d8891ba2b5b3b6319390f52e0`，公开时间北京 04-16 21:38:36，push 起点是 `e182e13`。起点不等被分析提交的直接父版本；Git 对象实见 `90f2e47` 为直接父。比对[确切补丁](https://github.com/zai-org/ChatGLM-6B/commit/4f95c09a3b505a5d8891ba2b5b3b6319390f52e0.patch)，按设备的模型分派与 Accelerate offload 调用在旧版已有；新暴露入口、删旧耦合和单卡 helper 改动本身不足以建立首次多卡支持、可用性回归或吞吐改善。
- [INT8 制品独立原件](https://huggingface.co/api/models/THUDM/chatglm-6b-int8/commits/main)早期字段确列 04-14 上传/创建，不能给公网首次可用性定时。保留本窗公告与实际版本公开边界，不以 HTML 历史页冒充具体性能证据。无候选、无 Books 写入。
- 抽核日级 Google Atom 为零、Seed 年档 11/0/0/0 的真实切片、官方档失败与可见代码范围彼此独立；按 §5 保留缺失原档并不赋予其正面证据、Books 或无遗漏权利。未访问暂停源。
